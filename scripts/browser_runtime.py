"""Local browser configuration for browser-based example renderers."""
import os
from pathlib import Path


def render_environment():
    """Pass only local runtime paths to Chromium and FFmpeg, never credentials."""
    allowed = {'SYSTEMROOT', 'WINDIR', 'PATH', 'PATHEXT', 'COMSPEC', 'TEMP', 'TMP',
               'USERPROFILE', 'LOCALAPPDATA', 'APPDATA', 'PROGRAMFILES',
               'PROGRAMFILES(X86)', 'PROGRAMDATA', 'HOMEDRIVE', 'HOMEPATH',
               'PLAYWRIGHT_BROWSERS_PATH', 'CHROME_PATH'}
    return {key: value for key, value in os.environ.items() if key.upper() in allowed}


def chromium_launch(p, *, args=()):
    """Local Chrome/Edge fallback is useful on Windows and Linux."""
    attempts = [dict(headless=True)]
    for channel in ('msedge', 'chrome'):
        attempts.append(dict(headless=True, channel=channel))
    if os.environ.get('CHROME_PATH'):
        attempts.insert(0, dict(headless=True, executable_path=os.environ['CHROME_PATH']))
    elif Path('/usr/bin/chromium').exists():
        attempts.append(dict(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox']))
    errs = []
    for kwargs in attempts:
        try:
            launch_args = [*kwargs.pop('args', []), *args]
            return p.chromium.launch(**kwargs, args=launch_args, env=render_environment())
        except Exception as exc:
            errs.append(f'{kwargs}: {str(exc).splitlines()[0]}')
    raise RuntimeError('Could not start Chromium. Run: python -m playwright install chromium. Attempts: ' + '; '.join(errs))
