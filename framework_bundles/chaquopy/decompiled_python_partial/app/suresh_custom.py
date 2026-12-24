# Source Generated with Decompyle++
# File: extracted_src/framework_bundles/chaquopy/app/suresh_custom.pyc (Python 3.11)

'''Profile customization layer for the recovered engine.

Applied at runtime after mobile_bridge.init_engine():

- Guest accounts are created with the profile name "Mani272".
  The very first ID that gets registered takes the exact name; any further
  guest ID keeps the same "Mani272" prefix plus superscript digits so the
  game server still accepts it as a unique nickname (the client caps the
  name at 12 characters).
- New guest passwords use the SURESH_PASS_ prefix.
'''
import random
NAME_PART = 'Mani272'
SUPERSCRIPT_DIGITS = '⁰¹²³⁴⁵⁶⁷⁸⁹'
PASSWORD_PREFIX = 'SURESH_PASS_'
NAME_LIMIT = 12
_calls = 0

def _sup(n):
    first = random.choice(SUPERSCRIPT_DIGITS[1:])
    rest = ''.join(random.choices(SUPERSCRIPT_DIGITS, k = max(0, n - 1)))
    return first + rest


def make_suresh_name(*args, **kwargs):
    '''Return the profile nickname used for a freshly registered guest ID.'''
    global _calls
    _calls += 1
    if _calls == 1:
        return NAME_PART
    tail = None - len(NAME_PART)
    return NAME_PART + _sup(tail)[:NAME_LIMIT]


def apply(mb):
    '''Install nickname + password prefix hooks on the loaded engine.'''
    pass
# WARNING: Decompyle incomplete

