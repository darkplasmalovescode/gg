# Source Generated with Decompyle++
# File: extracted_src/framework_bundles/chaquopy/app/android_engine.pyc (Python 3.11)

'''Android facade for the bundled Python 3.11 bytecode engine.

The Android UI keeps its existing small API. This module adapts that API to
the new ``mobile_bridge`` action protocol, so the terminal/web engine is not
started and the admin-gated Android flow remains unchanged.
'''
from __future__ import annotations
import json
import importlib.machinery as importlib
import importlib.util as importlib
import os
import re
import sys
import threading
from pathlib import Path
from typing import Any
_configured_engine_dir = os.environ.get('SURESH_ENGINE_DIR', '').strip()
_ENGINE_DIR = Path(_configured_engine_dir).expanduser() if _configured_engine_dir else Path(__file__).resolve().parent
if not _ENGINE_DIR.is_dir():
    _ENGINE_DIR = Path(__file__).resolve().parent
if str(_ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(_ENGINE_DIR))

def _writable_root():
    configured = os.environ.get('LUCKYHUB_ROOT', '').strip()
    candidates = [
        Path(configured)] if configured else []
    if not configured:
        
        try:
            jclass = jclass
            import java
            app = jclass('android.app.ActivityThread').currentApplication()
            candidates.insert(0, Path(str(app.getFilesDir().getAbsolutePath())))
        except Exception:
            pass

        candidates.extend((Path.cwd(), Path(os.environ.get('TMPDIR', '.'))))
        checked = set()
        for candidate in candidates:
            candidate = candidate.resolve()
            if candidate in checked:
                continue
            checked.add(candidate)
            candidate.mkdir(parents = True, exist_ok = True)
            probe = candidate / '.guild-glory-write-check'
            probe.write_text('ok', encoding = 'utf-8')
            probe.unlink(missing_ok = True)
            
            return None, candidate
            except Exception:
                continue
            raise OSError('No writable private app directory is available')

ROOT = _writable_root()
os.environ['LUCKYHUB_ROOT'] = str(ROOT)
os.environ['CODEX_DATA_DIR'] = str(ROOT)
os.environ['SURESH_DATA_DIR'] = str(ROOT)
os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
_CALL_LOCK = threading.RLock()
_LAST_ERROR = ''
_LAST_GUILD = ''
_LAST_REGION = 'IND'
_INITIALIZED = False

def _load_engine_pyc(name = None):
    '''Load a bundled engine module even when the host hides loose .pyc files.'''
    existing = sys.modules.get(name)
# WARNING: Decompyle incomplete


def _import_engine_bridge():
    '''Prefer normal Chaquopy imports, then fall back to direct pyc loading.'''
    
    try:
        import mobile_bridge as bridge
        return bridge
    except (ImportError, ModuleNotFoundError):
        for name in ('mobile_bridge', 'main', 'account_creator', 'cookies_pool', 'region_data'):
            sys.modules.pop(name, None)
            _load_engine_pyc('cookies_pool')
            _load_engine_pyc('region_data')
            _load_engine_pyc('account_creator')
            _load_engine_pyc('main')
            return 



try:
    _bridge = _import_engine_bridge()
    import suresh_custom as _custom
    _bridge.init_engine(str(ROOT))
    _custom.apply(_bridge)
    _INITIALIZED = True
except Exception:
    exc = None
    _LAST_ERROR = f'''Python engine load failed: {type(exc).__name__}: {exc}'''
    exc = None
    del exc
except:
    exc = None
    del exc

_ANSI_RE = re.compile('\\x1b\\[[0-9;]*[A-Za-z]')
_CREDENTIAL_RE = re.compile('(\\b\\d{6,}:)([^\\s|]+)')
_DONE_STATES = {
    'ok',
    'done',
    'error',
    'failed',
    'stopped',
    'success',
    'complete',
    'finished',
    'cancelled',
    'completed'}

def _redact(value = None):
    text = _ANSI_RE.sub('', str(value))
    return _CREDENTIAL_RE.sub('\\1••••', text)


def _set_error(message = None):
    global _LAST_ERROR
    if not message:
        _LAST_ERROR = str('').strip()
        if not _LAST_ERROR:
            return None
        
        try:
            _bridge.LOGS.add(_LAST_ERROR, 'error')
            return None
        except Exception:
            return None



def _clear_error():
    global _LAST_ERROR
    _LAST_ERROR = ''


def _call(action = None, payload = None, *, record_error):
    if not _INITIALIZED:
        if not _LAST_ERROR:
            return {
                'ok': False,
                'error': 'Python engine is not initialized' }
        
        try:
            _CALL_LOCK
            if not payload:
                raw = _bridge.handle_call(action, json.dumps({ }, ensure_ascii = False))
                
                try:
                    None(None, None)
                with None:
                    if not _LAST_ERROR:
                        
                        try:
                            
                            try:
                                False
                                if isinstance(raw, bytes):
                                    raw = raw.decode('utf-8', 'replace')
                                result = raw if isinstance(raw, dict) else json.loads(str(raw))
                                if not isinstance(result, dict):
                                    raise TypeError('engine returned a non-object response')
                                if record_error and result.get('ok') and result.get('error'):
                                    _set_error(result['error'])
                                return result
                            except Exception:
                                exc = None
                                _set_error(f'''{action} failed: {type(exc).__name__}: {exc}''')
                                del exc
                                return None
                                None = 
                                del exc






def _normalize_region(region = None):
    if not region:
        value = str('IND').strip().upper()
        aliases = {
            'IN': 'IND',
            'INDIA': 'IND',
            'BANGLADESH': 'BD',
            'UNITED STATES': 'US' }
        value = aliases.get(value, value)
        
        try:
            allowed = _bridge.REGIONS()
        except Exception:
            str
            allowed = {
                'BD',
                'BR',
                'ID',
                'ME',
                'NA',
                'PK',
                'SG',
                'TH',
                'US',
                'VN',
                'IND',
                'SAC'}

    return value if value in allowed else 'IND'


def _state():
    response = _call('get_state')
    data = response.get('data')
    return data if isinstance(data, dict) else { }


def _teams(data = None):
    rows = data.get('teams')
    return rows() if isinstance(rows, list) else []


def _jobs_busy(data = None):
    jobs = data.get('jobs')
    if not isinstance(jobs, list):
        return False
# WARNING: Decompyle incomplete


def _number(*values):
    pass
# WARNING: Decompyle incomplete


def _account_rows():
