"""Fast offline tests for the opt-in HyperFrames integration.

They verify the launcher and FFmpeg QA, NOT a HyperFrames render. A real
HyperFrames run requires npm registry access or preinstalled dependencies.
"""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

MODULE_PATH = Path(__file__).resolve().parents[1] / 'scripts' / 'hyperframes.py'
spec = importlib.util.spec_from_file_location('motion_studio_hyperframes', MODULE_PATH)
hf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hf)


def sample_project(base: Path, spec: str = '0.9.15') -> Path:
    p = base / 'example'
    p.mkdir()
    (p / 'index.html').write_text('<div data-composition-id="smoke"></div>', encoding='utf-8')
    (p / 'package.json').write_text(json.dumps({'devDependencies': {'hyperframes': spec}}), encoding='utf-8')
    (p / 'package-lock.json').write_text(json.dumps({
        'packages': {'': {'devDependencies': {'hyperframes': spec}},
                     'node_modules/hyperframes': {'version': '0.9.15'}}
    }), encoding='utf-8')
    return p


class HyperFramesLauncherTests(unittest.TestCase):
    def test_env_does_not_forward_tokens(self):
        with mock.patch.dict('os.environ', {'OPENAI_API_KEY': 'private', 'GITHUB_TOKEN': 'private', 'PATH': '/usr/bin', 'AWS_SECRET_ACCESS_KEY': 'private'}, clear=True):
            e = hf.safe_environment()
        self.assertEqual(e['PATH'], '/usr/bin')
        self.assertEqual(e['HYPERFRAMES_NO_TELEMETRY'], '1')
        self.assertNotIn('OPENAI_API_KEY', e)
        self.assertNotIn('GITHUB_TOKEN', e)
        self.assertNotIn('AWS_SECRET_ACCESS_KEY', e)

    def test_manifest_requires_lock_and_exact_pins(self):
        with tempfile.TemporaryDirectory() as temp:
            p = sample_project(Path(temp))
            self.assertEqual(hf.pinned_manifest(p), '0.9.15')
            (p / 'package.json').write_text(json.dumps({'devDependencies': {'hyperframes': '^0.9.15'}}), encoding='utf-8')
            with self.assertRaises(hf.SetupError): hf.pinned_manifest(p)
            (p / 'package-lock.json').unlink()
            with self.assertRaises(hf.SetupError): hf.pinned_manifest(p)

    def test_cli_missing_is_explicit(self):
        with tempfile.TemporaryDirectory() as temp:
            p = sample_project(Path(temp))
            with self.assertRaisesRegex(hf.SetupError, 'Run: python'): hf.cli_path(p)

    def test_output_is_isolated(self):
        with tempfile.TemporaryDirectory() as temp:
            p = sample_project(Path(temp))
            target = hf.render_output(p, 'renders/final.mp4')
            self.assertTrue(target.is_relative_to(p / 'renders'))
            for bad in ('../outside.mp4', 'renders/not-video.png', 'renders/../../other.mp4'):
                with self.subTest(bad=bad):
                    with self.assertRaises(hf.SetupError): hf.render_output(p, bad)

    def test_check_requires_json_ok_and_saves_diagnostics(self):
        with tempfile.TemporaryDirectory() as temp:
            p = sample_project(Path(temp))
            c = p / 'node_modules' / 'hyperframes' / 'bin' / 'hyperframes.mjs'
            c.parent.mkdir(parents=True)
            c.write_text('//stub', encoding='utf-8')
            with mock.patch.object(hf, 'execute', return_value=subprocess.CompletedProcess([], 0, '{"ok":true}', '')) as run:
                self.assertEqual(hf.check(p, 'node', c), 0)
                args, kwargs = run.call_args
                self.assertEqual(args[0][2:], ['check', '--json'])
                self.assertEqual(kwargs['cwd'], p)
            self.assertTrue((p / 'qa/hyperframes-check.json').exists())
            with mock.patch.object(hf, 'execute', return_value=subprocess.CompletedProcess([], 0, '{"ok":false}', '')):
                self.assertEqual(hf.check(p, 'node', c), 1)

    def test_project_cannot_escape_repo(self):
        with self.assertRaises(hf.SetupError): hf.project_path('../../../../../tmp/elsewhere')

    def test_ffmpeg_verification_on_real_h264_sample(self):
        if not all(__import__('shutil').which(cmd) for cmd in ('ffmpeg', 'ffprobe')):
            self.skipTest('FFmpeg/FFprobe unavailable')
        with tempfile.TemporaryDirectory() as temp:
            video = Path(temp) / 'smoke.mp4'
            subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'lavfi', '-i', 'color=c=#15272a:s=320x180:r=24', '-t', '1', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-y', str(video)], check=True)
            info = hf.verify_mp4(video)
            self.assertTrue(info['ok'])
            self.assertEqual(info['stream']['codec_name'], 'h264')
            self.assertAlmostEqual(info['duration'], 1.0)
            self.assertTrue((Path(temp) / 'smoke.qa.json').exists())


if __name__ == '__main__':
    unittest.main()
