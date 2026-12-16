// Frame-seekable GSAP composition: no timers, randomness, or network requests.
(() => {
  'use strict';
  const tl = gsap.timeline({paused: true});
  tl.fromTo('#card', {x: -580, opacity: 0}, {x: 0, opacity: 1, duration: 1.2, ease: 'power3.out'}, 0.2);
  tl.fromTo('#aura', {attr: {r: 0}, opacity: 0.7}, {attr: {r: 390}, opacity: 0.05, duration: 2.6, ease: 'power2.out'}, 0.7);
  tl.fromTo('#subtitle', {y: 35, opacity: 0}, {y: 0, opacity: 1, duration: 0.7, ease: 'power2.out'}, 1.7);
  tl.to('#progress', {attr: {width: 1040}, duration: 4, ease: 'none'}, 0);
  tl.totalTime(4, true); tl.totalTime(0, true);
  window.__timelines['motion-smoke'] = tl;
  window.renderAt = seconds => tl.totalTime(Math.max(0, Math.min(4, seconds)), false);
  window.renderAt(0);
})();
