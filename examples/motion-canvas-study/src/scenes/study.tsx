import {Circle, Layout, Line, Rect, Txt, makeScene2D} from '@motion-canvas/2d';
import {all, createRef, waitFor} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  view.fill('#142337');
  const dot = createRef<Circle>();
  const progress = createRef<Line>();
  const label = createRef<Txt>();
  view.add(
    <Layout>
      <Txt text="HOW MOTION GUIDES ATTENTION" x={0} y={-285} fill="#f8efe0" fontSize={52} fontFamily="Arial" />
      <Rect x={0} y={10} width={1320} height={310} radius={24} fill="#213b4d" />
      <Line ref={progress} points={[[-510, 20], [-510, 20]]} lineWidth={10} stroke="#e7aa68" />
      <Circle ref={dot} x={-510} y={20} width={76} height={76} fill="#e7aa68" />
      <Txt ref={label} text="Set a clear starting point" x={0} y={235} fill="#f8efe0" fontSize={36} fontFamily="Arial" />
    </Layout>,
  );
  yield* waitFor(0.35);
  yield* all(dot().position.x(510, 1.6), progress().points([[-510, 20], [510, 20]], 1.6));
  yield* label().opacity(0, 0.15);
  label().text('Hold the destination long enough to read');
  yield* label().opacity(1, 0.2);
  yield* waitFor(0.7);
});
