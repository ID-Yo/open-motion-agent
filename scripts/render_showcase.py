"""Render and test the standalone showcase locally; no network or npm required."""
import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'examples' / 'showcase'
IDS = ('courier', 'request', 'aura')
TIMES = (0, 1.5, 3.25, 6.5, 9.8, 10.65, 11.95)


def safe_env():
    keys = {'PATH', 'SYSTEMROOT', 'WINDIR', 'PATHEXT', 'COMSPEC', 'TEMP', 'TMP', 'HOME', 'USERPROFILE', 'LOCALAPPDATA', 'APPDATA', 'PLAYWRIGHT_BROWSERS_PATH', 'CHROME_PATH', 'LANG', 'LC_ALL'}
    return {k: v for k, v in os.environ.items() if k.upper() in keys}


def launch(p):
    candidates = []
    if os.environ.get('CHROME_PATH'):
        candidates.append({'executable_path': os.environ['CHROME_PATH']})
    candidates.append({})
    for channel in ('chrome', 'msedge'):
        candidates.append({'channel': channel})
    if shutil.which('chromium'):
        candidates.append({'executable_path': shutil.which('chromium')})
    for options in candidates:
        try:
            return p.chromium.launch(headless=True, env=safe_env(), args=['--no-sandbox'] if os.name != 'nt' and hasattr(os, 'geteuid') and os.geteuid() == 0 else [], **options)
        except Exception:
            continue
    raise RuntimeError('Install Chromium with python -m playwright install chromium or set CHROME_PATH.')


def open_scene(browser, width, height):
    context = browser.new_context(viewport={'width': width, 'height': height}, device_scale_factor=1)
    context.route('**/*', lambda route: route.abort())
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    html = (EXAMPLE / 'index.html').read_text(encoding='utf-8')
    for name in ('runtime', 'courier', 'request', 'aura'):
        html = html.replace(f'<script src="{name}.js"></script>', '<script>' + (EXAMPLE / f'{name}.js').read_text(encoding='utf-8') + '</script>')
    page.set_content(html, wait_until='load')
    page.evaluate("document.body.classList.add('render')")
    page.wait_for_function('typeof window.renderAt === "function"')
    return context, page, errors


def frame(page, t):
    page.evaluate('t => window.renderAt(t)', t)
    return page.screenshot(type='png', animations='disabled')


def verify(page, demo, dest):
    page.evaluate('id => window.selectDemo(id)', demo)
    hashes = {}
    for t in TIMES:
        data = frame(page, t)
        hashes[t] = hashlib.sha256(data).hexdigest()
        (dest / f'{demo}-{t:05.2f}.png').write_bytes(data)
    for t in reversed(TIMES):
        assert hashlib.sha256(frame(page, t)).hexdigest() == hashes[t], f'{demo}: non-deterministic at {t}'
    assert len(set(hashes.values())) == len(TIMES), f'{demo}: repeated stills'
    assert not page.evaluate("/NaN|Infinity/.test(document.getElementById('stage').innerHTML)"), f'{demo}: invalid geometry'
    return {'demo': demo, 'same_time_hashes': len(hashes), 'distinct_frames': len(set(hashes.values()))}


def raster_frame(page, t, width, height):
    # Rasterize the same SVG in Chromium without waiting for compositor screenshots.
    data = page.evaluate("""async ({t,w,h}) => {
        window.renderAt(t);
        const svg=document.getElementById('stage').cloneNode(true);
        svg.setAttribute('width',w);svg.setAttribute('height',h);
        const url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}));
        try {const img=new Image();img.src=url;await img.decode();
            const canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;
            canvas.getContext('2d').drawImage(img,0,0);
            return canvas.toDataURL('image/jpeg',.94).split(',')[1];
        } finally {URL.revokeObjectURL(url);}
    }""", {'t': t, 'w': width, 'h': height})
    return base64.b64decode(data)


def encode(page, demo, dest, fps, width, height):
    path = dest / f'{demo}.mp4'
    temp = dest / f'{demo}.partial.mp4'
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        raise RuntimeError('FFmpeg and FFprobe must be on PATH.')
    page.evaluate('id => window.selectDemo(id)', demo)
    command = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-vcodec', 'mjpeg', '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(temp)]
    try:
        with subprocess.Popen(command, stdin=subprocess.PIPE, env=safe_env()) as proc:
            try:
                for i in range(12 * fps):
                    proc.stdin.write(raster_frame(page, i / fps, width, height))
                proc.stdin.close()
                if proc.wait(timeout=120):
                    raise RuntimeError('FFmpeg encoding failed')
            except BaseException:
                if proc.poll() is None:
                    proc.kill()
                proc.wait()
                raise
        info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(temp)], env=safe_env()))
        streams = info['streams']
        assert len(streams) == 1 and streams[0]['codec_name'] == 'h264'
        v = streams[0]
        assert (v['width'], v['height']) == (width, height) and v['avg_frame_rate'] == f'{fps}/1'
        assert int(v['nb_frames']) == 12 * fps and abs(float(info['format']['duration']) - 12) < .05
        subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(temp), '-f', 'null', '-'], check=True, env=safe_env())
        temp.replace(path)
        return {'filename': path.name, 'codec': 'h264', 'width': width, 'height': height, 'fps': fps, 'frames': 12 * fps, 'duration': 12, 'audio': False, 'full_decode': True}
    finally:
        temp.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--demo', choices=(*IDS, 'all'), default='all')
    ap.add_argument('--stills-only', action='store_true')
    ap.add_argument('--output', type=Path, default=ROOT / 'output' / 'showcase')
    ap.add_argument('--width', type=int, choices=(960, 1280, 1920), default=1280)
    ap.add_argument('--fps', type=int, choices=(24, 30), default=24)
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    height = args.width * 9 // 16
    results = []
    with sync_playwright() as p:
        browser = launch(p)
        try:
            context, page, errors = open_scene(browser, args.width, height)
            for demo in IDS if args.demo == 'all' else (args.demo,):
                result = verify(page, demo, args.output)
                if not args.stills_only:
                    result.update(encode(page, demo, args.output, args.fps, args.width, height))
                assert not errors, errors
                results.append(result)
                print(json.dumps(result), flush=True)
            context.close()
        finally:
            browser.close()
    (args.output / 'qa.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
