import rough from 'roughjs';
import * as THREE from 'three';
import {el, limb, pen, place, shoe} from '../../studio/toolkit/line-art/upstream/lib/ink.ts';
import {gait} from '../../studio/toolkit/line-art/upstream/lib/gait.ts';
import {burstPoints} from './sakuga.ts';

const svg = document.querySelector<SVGSVGElement>('#scene')!;
const roughGroup = document.querySelector<SVGGElement>('#rough')!;
const threeGroup = document.querySelector<SVGGElement>('#three')!;
const characterGroup = document.querySelector<SVGGElement>('#character')!;
const effectsGroup = document.querySelector<SVGGElement>('#effects')!;
const sketch = rough.svg(svg).rectangle(65, 170, 260, 245, {
  seed: 2401, roughness: 1.1, stroke: '#16475b', strokeWidth: 2, fill: '#e8b367', fillStyle: 'hachure',
});
roughGroup.append(sketch);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
camera.position.z = 5;
camera.updateMatrixWorld();
const mesh = new THREE.Mesh(new THREE.BoxGeometry(1.7, 1.7, 1.7), new THREE.MeshBasicMaterial({color: '#2b7884', wireframe: true}));
scene.add(mesh);
const wire = el('path', {fill: 'none', stroke: '#2b7884', 'stroke-width': 2}, threeGroup);
const edges = new THREE.EdgesGeometry(mesh.geometry);

const figure = el('g', {}, characterGroup);
const leftLeg = limb(figure, 6);
const rightLeg = limb(figure, 6);
const body = limb(figure, 13);
const leftShoe = el('path', {fill: '#182943'}, figure);
const rightShoe = el('path', {fill: '#182943'}, figure);
const head = el('circle', {cx: 40, cy: 26, r: 10, fill: '#f6d5a9', stroke: '#182943', 'stroke-width': 1.3}, figure);
const arm = pen(figure, 2);
const burst = el('polygon', {fill: '#df694a', stroke: '#182943', 'stroke-width': 2}, effectsGroup);
const walk = gait({kind: 'walk'});

export function renderAt(seconds: number): void {
  const t = Math.max(0, Math.min(3, seconds));
  const pose = walk.pose(t / walk.period);
  place(figure, 170 + t * 35, 365, 1, 1.4);
  leftLeg.draw([pose.hip, pose.feet[0].knee, pose.feet[0].ankle]);
  rightLeg.draw([pose.hip, pose.feet[1].knee, pose.feet[1].ankle]);
  body.draw([[40, 27], pose.hip]);
  shoe(leftShoe, pose.feet[0].ankle, pose.feet[0].pitch);
  shoe(rightShoe, pose.feet[1].ankle, pose.feet[1].pitch);
  head.setAttribute('cy', String(25 + pose.bob));
  arm.setAttribute('d', 'M37 47 Q29 ' + (59 + pose.bob) + ' 33 72');
  burst.setAttribute('points', burstPoints(12345, t));
  burst.setAttribute('opacity', String(Math.max(0, 1 - (t - 1.1) / 0.8)));

  mesh.rotation.x = 0.3 + t * 0.25;
  mesh.rotation.y = 0.4 + t * 0.55;
  mesh.updateMatrixWorld(true);
  const position = edges.getAttribute('position');
  const points: string[] = [];
  for (let index = 0; index < position.count; index += 2) {
    const a = new THREE.Vector3().fromBufferAttribute(position, index).applyMatrix4(mesh.matrixWorld).project(camera);
    const b = new THREE.Vector3().fromBufferAttribute(position, index + 1).applyMatrix4(mesh.matrixWorld).project(camera);
    points.push('M' + (735 + a.x * 105).toFixed(2) + ' ' + (306 - a.y * 105).toFixed(2) + 'L' + (735 + b.x * 105).toFixed(2) + ' ' + (306 - b.y * 105).toFixed(2));
  }
  wire.setAttribute('d', points.join(''));
}

(window as Window & {renderAt: (t: number) => void}).renderAt = renderAt;
renderAt(0);
