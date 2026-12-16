// Seekable adaptation of Sakuga's burst. Original core.js uses an interactive
// clock and Math.random. The source and MIT notice remain in studio/toolkit.
export function burstPoints(seed: number, seconds: number): string {
  let state = seed;
  const random = () => {
    state = (state * 16807) % 2147483647;
    return (state - 1) / 2147483646;
  };
  const phase = Math.max(0, Math.min(1, (seconds - 1.1) / 0.8));
  if (phase === 0 || phase === 1) return '';
  const radius = 15 + 73 * (1 - (1 - phase) ** 3);
  const vertices: string[] = [];
  for (let index = 0; index < 24; index++) {
    const angle = index * Math.PI / 12;
    const distance = radius * (index % 2 ? 0.35 + random() * 0.15 : 0.75 + random() * 0.4);
    vertices.push((480 + Math.cos(angle) * distance).toFixed(2) + ',' + (325 + Math.sin(angle) * distance).toFixed(2));
  }
  return vertices.join(' ');
}
