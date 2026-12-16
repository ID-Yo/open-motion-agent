'use strict';
window.scenes={};
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const L=(a,b,t)=>a+(b-a)*t;
const S=x=>{x=C(x);return x*x*(3-2*x);};
const E=x=>1-(1-C(x))**3;
const U=(t,a,b)=>C((t-a)/(b-a));
const F=x=>Number(x.toFixed(3));
const TAU=Math.PI*2;
const P=(x,y)=>F(x)+' '+F(y);
const svgText=(x,y,text,size,fill,extra='')=>'<text x="'+x+'" y="'+y+'" font-family="Arial, sans-serif" font-size="'+size+'" fill="'+fill+'" '+extra+'>'+text+'</text>';
function rng(seed){let v=seed>>>0;return ()=>{v=(Math.imul(v,1664525)+1013904223)>>>0;return v/4294967296;};}
function footer(n,label,t,ink,rule,accent){return '<path d="M64 661H1216" stroke="'+rule+'" stroke-width="1"/><path d="M64 661H'+F(64+1152*t/12)+'" stroke="'+accent+'" stroke-width="3"/>'+svgText(64,692,n+' / '+label,14,ink,'letter-spacing="1.6" font-weight="bold"')+svgText(1216,692,'OPEN MOTION AGENT  /  SHOWCASE',14,ink,'text-anchor="end" letter-spacing="1.6"');}
