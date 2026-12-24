# Source Generated with Decompyle++
# File: extracted_src/apktool_out/assets/engine/account_creator.pyc (Python 3.11)

import os
import re
import json
import hmac
import time
import uuid
import base64
import random
import string
import hashlib
import inspect
import threading
import traceback
import unicodedata
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import requests
import urllib3
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import runtime_guard
HTTP_TIMEOUT = float(os.environ.get('CODEX_HTTP_TIMEOUT', '30'))
HTTP_RETRIES = int(os.environ.get('CODEX_HTTP_RETRIES', '2'))
HTTP_BACKOFF = float(os.environ.get('CODEX_HTTP_BACKOFF', '0.6'))
LAST_ERROR = ''
_orphan_lock = threading.Lock()
_CREATOR_GATE_LOGGED = False

def _post(session, url, **kw):
    '''POST via requests session with retries only on ReadTimeout / ConnectionError.'''
    kw.setdefault('timeout', HTTP_TIMEOUT)
    last = None
# WARNING: Decompyle incomplete


def _record_orphan(guest, region, reason):
    '''Persist phase-1 guest UID so failed phase-2 logins never orphan credentials.'''
    if not isinstance(guest, dict) or guest.get('uid'):
        return None
    if not None.environ.get('CODEX_DATA_DIR'):
        data_dir = BASE_DIR
        os.makedirs(data_dir, exist_ok = True)
        orph_path = os.path.join(data_dir, 'orphans.json')
        if not guest.get('password') or region:
            if not reason:
                entry = {
                    'uid': str(guest['uid']),
                    'password': str(''),
                    'region': str(DEFAULT_REGION),
                    'reason': str('unknown'),
                    'ts': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S') }
                _orphan_lock
                existing = []
                if os.path.exists(orph_path):
                    f = open(orph_path, 'r', encoding = 'utf-8')
                    loaded = json.load(f)
                    if isinstance(loaded, list):
                        existing = loaded
                    None(None, None)
                else:
                    with None:
                        if not None:
                            pass
            else:
                except Exception:
                    str
                    existing = []
                tmp = orph_path + '.tmp'
                f = open(tmp, 'w', encoding = 'utf-8')
                json.dump(existing, f, indent = 2, ensure_ascii = False)
                None(None, None)
        else:
            with None:
                if not str(DEFAULT_REGION):
                    pass
            str('')
            str(guest['uid'])
    os.replace(tmp, orph_path)
    if os.environ.get('CODEX_SAVE_ORPHANS', '0') == '1':
        txt_path = os.path.join(data_dir, 'accounts.txt')
        f = open(txt_path, 'a', encoding = 'utf-8')
        f.write(f'''{entry['uid']}:{entry['password']}\n''')
        None(None, None)
    else:
        with None:
            if not None:
                pass
    None(None, None)
    return None
    with None:
        if not None:
            pass


try:
    from google_play_scraper import app as play_scraper
except Exception:
    play_scraper = None

urllib3.disable_warnings()
if os.name == 'nt':
    os.system('')
GREEN = '\x1b[92m'
RED = '\x1b[91m'
YELLOW = '\x1b[93m'
CYAN = '\x1b[96m'
RESET = '\x1b[0m'
TARGET_COUNT = 4
THREADS_COUNT = 4
REGISTER_INTERVAL = float(os.environ.get('CODEX_REGISTER_INTERVAL', '0.25'))
CREATE_DEADLINE_SECONDS = float(os.environ.get('CODEX_CREATE_DEADLINE', '900'))
# WARNING: Decompyle incomplete
