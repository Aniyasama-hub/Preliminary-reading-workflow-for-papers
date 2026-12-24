"""MinerU authentication preflight and guarded API requests; never print credentials."""
from __future__ import annotations
import argparse
import base64
import ctypes
from ctypes import wintypes
from datetime import datetime, timezone
import getpass
import json
import math
import os
from pathlib import Path
import re
import sys
import time
import tempfile
import shutil
import zipfile
from urllib.parse import urlsplit
import urllib.error
import urllib.request

BASE = 'https://mineru.net/api/v4'
TOKEN_PAGE = 'https://mineru.net/apiManage/token'

class MinerUError(Exception):
    def __init__(self, state: str, **details):
        self.state = state
        self.details = details
        super().__init__(state)

MESSAGES = {
    'missing': '未配置密钥；请登录 MinerU 官网创建短期 Token，再在本机运行 configure。',
    'invalid': '密钥无效或已撤销；请在 MinerU 官网重新生成并配置。',
    'expired': '密钥已过期；请在 MinerU 官网重新生成并配置。',
    'unconfirmed': '网络或服务异常，尚未确认密钥可用；停止远程解析，稍后重试。',
    'limited': '接口限流或额度不足；停止远程解析，按官网额度与限流提示重试。',
    'rejected': '请求被拒绝；鉴权状态未确认，按官网文档检查请求和账户权限。',
    'storage': '本机凭据无法安全读取或保存；重新配置本机凭据或使用环境变量。',
    'expiry': '有效期格式错误；使用官网到期时间的 ISO 8601 格式并附时区。',
}

def credential_path() -> Path:
    base = Path(os.environ.get('LOCALAPPDATA') or Path.home() / '.local/share') if os.name == 'nt' else Path.home() / '.config'
    return base / 'paper-workflow' / ('mineru.dpapi' if os.name == 'nt' else 'mineru.json')

def dpapi(data: bytes, decrypt: bool = False) -> bytes:
    class Blob(ctypes.Structure):
        _fields_ = [('length', wintypes.DWORD), ('data', ctypes.POINTER(ctypes.c_byte))]
    buffer = ctypes.create_string_buffer(data)
    incoming = Blob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_byte)))
    outgoing = Blob()
    crypt32 = ctypes.WinDLL('crypt32', use_last_error=True)
    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    function = crypt32.CryptUnprotectData if decrypt else crypt32.CryptProtectData
    function.argtypes = [ctypes.POINTER(Blob), ctypes.c_void_p, ctypes.c_void_p,
                         ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(Blob)]
    function.restype = wintypes.BOOL
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    kernel32.LocalFree.restype = ctypes.c_void_p
    if not function(ctypes.byref(incoming), None, None, None, None, 1, ctypes.byref(outgoing)):
        raise MinerUError('storage')
    try:
        return ctypes.string_at(outgoing.data, outgoing.length)
    finally:
        kernel32.LocalFree(outgoing.data)

def parse_expiry(value: str | None) -> float | None:
    if not value:
        return None
    try:
        date = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if date.tzinfo is None:
            raise ValueError()
        return date.timestamp()
    except (ValueError, TypeError, OverflowError):
        raise MinerUError('expiry') from None

def jwt_expiry(token: str) -> float | None:
    # Unverified payload is only an expiry hint; online authentication is required.
    try:
        part = token.split('.')[1]
        payload = json.loads(base64.urlsafe_b64decode(part + '=' * (-len(part) % 4)))
        value = payload.get('exp')
        return float(value) if type(value) in (int, float) and math.isfinite(value) else None
    except (ValueError, TypeError, IndexError, AttributeError):
        return None

def normalize_token(value: str) -> str:
    if not isinstance(value, str):
        raise MinerUError('invalid')
    token = re.sub(r'^Bearer\s+', '', value.strip(), flags=re.I)
    if not token or re.search(r'\s|[\x00-\x1f\x7f]', token) or not token.isascii():
        raise MinerUError('invalid')
    return token

def read_credentials() -> tuple[str, float | None]:
    token = os.environ.get('MINERU_API_KEY')
    expires = os.environ.get('MINERU_TOKEN_EXPIRES_AT')
    if not token:
        path = credential_path()
        if not path.is_file():
            raise MinerUError('missing')
        try:
            if os.name != 'nt' and path.stat().st_mode & 0o077:
                raise MinerUError('storage')
            raw = path.read_bytes()
            data = json.loads(dpapi(raw, decrypt=True) if os.name == 'nt' else raw)
            token, expires = data['token'], data.get('expires_at')
        except (OSError, ValueError, KeyError, TypeError):
            raise MinerUError('storage') from None
    token = normalize_token(token)
    dates = [v for v in (parse_expiry(expires), jwt_expiry(token)) if v is not None]
    return token, min(dates) if dates else None

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def transport(request: urllib.request.Request) -> tuple[int, dict]:
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=20) as response:
            try:
                return response.status, json.loads(response.read(1024 * 1024))
            except ValueError:
                raise MinerUError('unconfirmed', http_status=response.status) from None
    except urllib.error.HTTPError as exc:
        try:
            return exc.code, json.loads(exc.read(1024 * 1024))
        except (ValueError, OSError):
            return exc.code, {}
    except (OSError, ValueError, urllib.error.URLError):
        raise MinerUError('unconfirmed') from None

def safe_value(value, token):
    if isinstance(value, str):
        if token:
            value = value.replace(token, '[redacted]')
        return re.sub(r'https?://[^\s<>"\']+', '[redacted URL]', value, flags=re.I)
    return value if type(value) in (int, float, bool) else None

def api_details(status, body, token=''):
    if not isinstance(body, dict):
        return {'http_status': status}
    details = {'http_status': status}
    for key in ('code', 'msgCode', 'err_code'):
        if key in body:
            details[key] = safe_value(body[key], token)
    message = body.get('err_msg') or body.get('msg') or body.get('message') or body.get('api_message')
    if message:
        details['api_message'] = safe_value(message, token)
    return details

def classify(status: int, body: dict, token='') -> None:
    if not isinstance(body, dict):
        raise MinerUError('unconfirmed', **api_details(status, body, token))
    codes = {str(body.get('code')), str(body.get('msgCode'))}
    if 'A0211' in codes:
        raise MinerUError('expired', **api_details(status, body, token))
    if 'A0202' in codes or status == 401:
        raise MinerUError('invalid', **api_details(status, body, token))
    if status == 429 or codes & {'-60018', '-60019'}:
        raise MinerUError('limited', **api_details(status, body, token))
    if status >= 500:
        raise MinerUError('unconfirmed', **api_details(status, body, token))
    if status != 200 or body.get('success') is False or type(body.get('code')) is not int or body.get('code') != 0:
        raise MinerUError('rejected', **api_details(status, body, token))

class Client:
    def __init__(self, token: str, expires: float | None = None, send=transport):
        self.token = normalize_token(token)
        dates = [v for v in (expires, jwt_expiry(self.token)) if v is not None]
        self.expires = min(dates) if dates else None
        self.send = send

    def request(self, method: str, path: str, payload: dict | None = None) -> dict:
        if self.expires is not None and datetime.now(timezone.utc).timestamp() >= self.expires:
            raise MinerUError('expired')
        if method not in ('GET', 'POST') or not re.fullmatch(r'/(?:file-urls/batch|extract/task(?:/batch|/[A-Za-z0-9_-]+)?|extract-results/batch/[A-Za-z0-9_-]+)', path):
            raise MinerUError('rejected')
        request = urllib.request.Request(BASE + path, method=method,
            data=json.dumps(payload).encode('utf-8') if payload is not None else None,
            headers={'Authorization': 'Bearer ' + self.token, 'Content-Type': 'application/json'})
        try:
            status, body = self.send(request)
        except MinerUError:
            raise
        except Exception:
            # Never expose transport exceptions, request headers or response bodies.
            raise MinerUError('unconfirmed') from None
        classify(status, body, self.token)
        return body

    def check(self) -> dict:
        # Reserve a URL only: no document upload, parse submission or polling.
        body = self.request('POST', '/file-urls/batch',
            {'files': [{'name': 'auth-check.pdf', 'data_id': 'paper-workflow-auth-check'}], 'model_version': 'vlm'})
        data = body.get('data')
        if (not isinstance(data, dict) or not isinstance(data.get('batch_id'), str)
            or not data['batch_id'].strip() or not isinstance(data.get('file_urls'), list)
            or not data['file_urls'] or any(not isinstance(url, str) or not url.startswith('https://') for url in data['file_urls'])):
            raise MinerUError('unconfirmed', **api_details(200, body, self.token))
        result = {'state': 'ready', 'message': 'MinerU 鉴权与上传入口检查通过；实际解析以任务响应为准。'}
        if self.expires is not None:
            result['expires_at'] = datetime.fromtimestamp(self.expires, timezone.utc).isoformat()
        else:
            result['expiry'] = '官网接口未返回到期日；已在线核验，不推定剩余有效期。'
        return result

def signed_transfer(url, method, source=None, destination=None):
    if not isinstance(url, str) or urlsplit(url).scheme != 'https' or not urlsplit(url).hostname:
        raise MinerUError('invalid_response', stage=method)
    try:
        headers = {'Content-Length': str(os.fstat(source.fileno()).st_size)} if source is not None else {}
        request = urllib.request.Request(url, method=method, data=source, headers=headers)
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=120) as response:
            if destination is not None:
                shutil.copyfileobj(response, destination)
    except urllib.error.HTTPError as exc:
        raise MinerUError('transfer_failed', stage=method, http_status=exc.code) from None
    except (OSError, ValueError):
        raise MinerUError('transfer_failed', stage=method) from None

def extract(client, files, output, timeout=1800, interval=5, *,
            model_version="vlm", enable_formula=True, enable_table=True, language=None):
    files = [Path(file).resolve() for file in files]
    if not 1 <= len(files) <= 50 or any(not file.is_file() for file in files):
        raise MinerUError('invalid_input', stage='input')
    if not math.isfinite(timeout) or not math.isfinite(interval) or timeout <= 0 or interval <= 0:
        raise MinerUError('invalid_input', stage='input')
    if model_version not in ('vlm', 'pipeline'):
        raise MinerUError('invalid_input', stage='input')
    # Unique data IDs allow matching even files with identical basenames.
    identifiers = {f'file-{i}': file for i, file in enumerate(files, 1)}
    body = client.request('POST', '/file-urls/batch', {
        'files': [{'name': file.name, 'data_id': key} for key, file in identifiers.items()],
        'model_version': model_version, 'enable_formula': enable_formula,
        'enable_table': enable_table, **({'language': language} if language else {})})
    data = body.get('data') or {}
    batch = data.get('batch_id')
    urls = data.get('file_urls')
    if not isinstance(batch, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', batch) or not isinstance(urls, list) or len(urls) != len(files):
        raise MinerUError('invalid_response', stage='allocate')
    # Save the allocation before upload so interruptions retain the recovery ID.
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    manifest = output / f'batch-{batch}.json'
    manifest.write_text(json.dumps({key: str(file) for key, file in identifiers.items()}), encoding='utf-8')
    print(json.dumps({'state': 'allocated', 'batch_id': batch}), file=sys.stderr, flush=True)
    for file, url in zip(files, urls):
        with file.open('rb') as stream:
            signed_transfer(url, 'PUT', source=stream)
    return resume(client, batch, output, timeout, interval, identifiers=identifiers)

def resume(client, batch, output, timeout=1800, interval=5, *, identifiers=None):
    if not re.fullmatch(r'[A-Za-z0-9_-]+', batch) or not all(
            math.isfinite(v) and v > 0 for v in (timeout, interval)):
        raise MinerUError('invalid_input', stage='input')
    output = Path(output).resolve()
    manifest = output / f'batch-{batch}.json'
    if identifiers is None and manifest.is_file():
        identifiers = {key: Path(value) for key, value in json.loads(manifest.read_text(encoding='utf-8')).items()}
    known = identifiers is not None
    identifiers = dict(identifiers or {})
    try:
        return poll_and_download(client, batch, output, timeout, interval, identifiers, known)
    except MinerUError as exc:
        exc.details['batch_id'] = batch
        raise

def poll_and_download(client, batch, output, timeout, interval, identifiers, known):
    deadline = time.monotonic() + timeout
    completed = {}
    while True:
        response = client.request('GET', '/extract-results/batch/' + batch)
        rows = (response.get('data') or {}).get('extract_result')
        if not isinstance(rows, list):
            raise MinerUError('invalid_response', stage='poll')
        seen = set()
        for index, row in enumerate(rows, 1):
            key = row.get('data_id')
            if not known:
                key = key or f'file-{index}'
                identifiers.setdefault(key, row.get('file_name') or key)
            if not key:
                matches = [k for k, f in identifiers.items() if f.name == row.get('file_name')]
                key = matches[0] if len(matches) == 1 else None
            if key not in identifiers or key in seen or not re.fullmatch(r'[A-Za-z0-9_.-]+', key) or key in {'.', '..'}:
                raise MinerUError('invalid_response', stage='poll')
            seen.add(key)
            state = row.get('state')
            if state == 'failed':
                raise MinerUError('parse_failed', stage='poll', **api_details(200, {**response, **row}, client.token))
            if state == 'done':
                completed[key] = row.get('full_zip_url')
            elif state not in {'waiting-file', 'pending', 'running', 'converting'}:
                raise MinerUError('invalid_response', stage='poll')
        if identifiers and len(completed) == len(identifiers) and seen == set(identifiers):
            break
        if time.monotonic() >= deadline:
            raise MinerUError('timeout', stage='poll')
        time.sleep(min(interval, max(0, deadline - time.monotonic())))
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix='batch-', dir=output))
    results = []
    for key, file in identifiers.items():
        folder = run / key
        folder.mkdir()
        archive = folder / 'result.zip'
        with archive.open('wb') as stream:
            signed_transfer(completed[key], 'GET', destination=stream)
        try:
            with zipfile.ZipFile(archive) as zipped:
                content = folder / 'content'
                content.mkdir()
                for entry in zipped.infolist():
                    target = (content / entry.filename).resolve()
                    if not target.is_relative_to(content) or ':' in entry.filename:
                        raise MinerUError('invalid_archive', stage='unzip')
                zipped.extractall(content)
        except (zipfile.BadZipFile, OSError, RuntimeError):
            raise MinerUError('invalid_archive', stage='unzip') from None
        markdown = sorted(content.rglob('*.md'))
        if not markdown:
            raise MinerUError('invalid_archive', stage='markdown')
        results.append({'input': str(file), 'markdown': [str(p) for p in markdown],
                        'artifacts': [str(p) for p in sorted(content.rglob('*')) if p.is_file()],
                        'zip': str(archive)})
    return {'state': 'done', 'batch_id': batch, 'files': results}

def configure(args) -> None:
    if args.stdin or args.from_env:
        token = normalize_token(sys.stdin.read() if args.stdin else os.environ.get('MINERU_API_KEY', ''))
        expires = os.environ.get('MINERU_TOKEN_EXPIRES_AT')
    else:
        if not sys.stdin.isatty():
            raise MinerUError('storage')
        token = normalize_token(getpass.getpass('MinerU Token（隐藏输入，不含 Bearer）：'))
        expires = input('官网到期时间（ISO 8601 含时区；未显示则留空）：').strip() or None
    client = Client(token, parse_expiry(expires))
    result = client.check()
    path = credential_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps({'token': token, 'expires_at': expires}).encode('utf-8')
    if os.name == 'nt':
        path.write_bytes(dpapi(raw))
    else:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            os.fchmod(stream.fileno(), 0o600)
            stream.write(raw)
    print(json.dumps(result, ensure_ascii=False))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    config = sub.add_parser('configure')
    mode = config.add_mutually_exclusive_group()
    mode.add_argument('--stdin', action='store_true')
    mode.add_argument('--from-env', action='store_true')
    sub.add_parser('check')
    parse = sub.add_parser('extract')
    parse.add_argument('files', nargs='+')
    parse.add_argument('--output', required=True)
    parse.add_argument('--timeout', type=float, default=1800)
    parse.add_argument('--interval', type=float, default=5)
    parse.add_argument('--model-version', choices=('vlm', 'pipeline'), default='vlm')
    parse.add_argument('--enable-formula', action=argparse.BooleanOptionalAction, default=True)
    parse.add_argument('--enable-table', action=argparse.BooleanOptionalAction, default=True)
    parse.add_argument('--language')
    recovery = sub.add_parser('resume')
    recovery.add_argument('--batch-id', required=True)
    recovery.add_argument('--output', required=True)
    recovery.add_argument('--timeout', type=float, default=1800)
    recovery.add_argument('--interval', type=float, default=5)
    args = parser.parse_args()
    try:
        if args.action == 'configure':
            configure(args)
        else:
            token, expires = read_credentials()
            client = Client(token, expires)
            if args.action == 'check':
                result = client.check()
            elif args.action == 'resume':
                result = resume(client, args.batch_id, args.output, args.timeout, args.interval)
            else:
                result = extract(client, args.files, args.output, args.timeout, args.interval,
                                 model_version=args.model_version, enable_formula=args.enable_formula,
                                 enable_table=args.enable_table, language=args.language)
            print(json.dumps(result, ensure_ascii=False))
        return 0
    except MinerUError as exc:
        print(json.dumps({'state': exc.state, 'message': MESSAGES.get(exc.state, 'MinerU operation failed'), 'token_page': TOKEN_PAGE, 'error_code': exc.state, **exc.details}, ensure_ascii=False))
        return 1
    except (OSError, ValueError, TypeError, KeyError, AttributeError, KeyboardInterrupt, EOFError):
        state = 'extract_failed' if args.action in ('extract', 'resume') else 'storage'
        print(json.dumps({'state': state, 'error_code': state, 'message': MESSAGES.get(state, 'MinerU extraction failed')}, ensure_ascii=False))
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
