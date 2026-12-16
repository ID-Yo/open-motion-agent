import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {transformSync} from 'esbuild';

function loadTypeScript(path) {
  const source = readFileSync(new URL(path, import.meta.url), 'utf8');
  const code = transformSync(source, {loader: 'ts', format: 'esm'}).code;
  return import('data:text/javascript,' + encodeURIComponent(code));
}

test('Line Art walking poses can be sampled out of order', async () => {
  const {gait} = await loadTypeScript('../../../studio/toolkit/line-art/upstream/lib/gait.ts');
  const walk = gait({kind: 'walk'});
  const at = seconds => walk.pose(seconds / walk.period);
  const pose = at(0.25);
  assert.notDeepEqual(at(0.75), pose);
  assert.deepEqual(at(0.25), pose);
  assert.deepEqual(at(0.25 + walk.period), pose);
});

test('seeded Sakuga geometry is stable and seekable', async () => {
  const {burstPoints} = await loadTypeScript('../sakuga.ts');
  const target = burstPoints(12345, 1.5);
  assert.ok(target);
  assert.notEqual(burstPoints(12345, 1.25), target);
  assert.equal(burstPoints(12345, 1.5), target);
  assert.notEqual(burstPoints(12345, 1.5), burstPoints(54321, 1.5));
  assert.equal(burstPoints(12345, 0), '');
});
