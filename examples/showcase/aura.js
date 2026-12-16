'use strict';
// Native SVG projection of a real 3D torus mesh, not Three.js/WebGL.
function auraMesh(t){
 const major=150,minor=43,nu=36,nv=12,rx=L(.98,.30,S(U(t,0,12))),ry=.32+.67*Math.sin(t*.44),rz=-.28+.10*Math.sin(t*.6),scale=L(.60,1.02,E(U(t,0,2.5))),cx=865,cy=355;
 const rot=([x,y,z])=>{let a=y*Math.cos(rx)-z*Math.sin(rx),b=y*Math.sin(rx)+z*Math.cos(rx);let c=x*Math.cos(ry)+b*Math.sin(ry),d=-x*Math.sin(ry)+b*Math.cos(ry);return [c*Math.cos(rz)-a*Math.sin(rz),c*Math.sin(rz)+a*Math.cos(rz),d];};
 const point=(u,v)=>rot([(major+minor*Math.cos(v))*Math.cos(u),(major+minor*Math.cos(v))*Math.sin(u),minor*Math.sin(v)]);
 const project=([x,y,z])=>{const p=scale*800/(800-z);return [cx+x*p,cy+y*p];};
 const mesh=[];for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const u=i*TAU/nu,v=j*TAU/nv,du=TAU/nu,dv=TAU/nv,verts=[point(u,v),point(u+du,v),point(u+du,v+dv),point(u,v+dv)];const a=u+du/2,b=v+dv/2,n=rot([Math.cos(b)*Math.cos(a),Math.cos(b)*Math.sin(a),Math.sin(b)]),light=C(n[0]*-.40+n[1]*-.56+n[2]*.72,0,1),rim=(1-Math.abs(n[2]))**2,spec=light**8,base=[25,78,92],hot=[138,247,235],rgb=base.map((x,k)=>Math.round(C(L(x,hot[k],.14+.72*light)+spec*65+rim*20,0,255)));mesh.push({z:verts.reduce((s,p)=>s+p[2],0)/4,d:verts.map(p=>P(...project(p))).join(' '),color:'rgb('+rgb.join(',')+')'});}
 return mesh.sort((a,b)=>a.z-b.z).map(a=>'<polygon points="'+a.d+'" fill="'+a.color+'" stroke="'+a.color+'" stroke-width=".65"/>').join('');
}
window.scenes.aura=function(t){
 const show=E(U(t,.1,1.5)),tag=E(U(t,8.5,9.4));let h='<defs><radialGradient id="glow" cx="68%" cy="48%" r="56%"><stop stop-color="#174652"/><stop offset=".55" stop-color="#0c2534"/><stop offset="1" stop-color="#101423"/></radialGradient><radialGradient id="halo"><stop stop-color="#6ae1d6" stop-opacity=".15"/><stop offset="1" stop-color="#6ae1d6" stop-opacity="0"/></radialGradient></defs><rect width="1280" height="720" fill="url(#glow)"/><circle cx="865" cy="355" r="290" fill="url(#halo)"/><g fill="none" stroke="#577e89" opacity=".35"><circle cx="865" cy="355" r="245"/><circle cx="865" cy="355" r="280" stroke-dasharray="2 12"/><path d="M560 355H1170M865 60V650" stroke-dasharray="3 11"/></g>';
 for(let i=0;i<12;i++){const a=i*TAU/12;h+='<path d="M'+P(865+253*Math.cos(a),355+253*Math.sin(a))+'L'+P(865+267*Math.cos(a),355+267*Math.sin(a))+'" stroke="#6aa5a8" opacity=".7" stroke-width="2"/>';}
 const p=t*.7;h+='<ellipse cx="865" cy="557" rx="160" ry="23" fill="#071823" opacity=".7"/><g>'+auraMesh(t)+'</g><circle cx="'+F(865+245*Math.cos(p))+'" cy="'+F(355+245*Math.sin(p))+'" r="5" fill="#b6fff0"/>';
 h+=svgText(64,76,'OBJECT STUDY / 03',15,'#78c3bb','letter-spacing="3" font-weight="bold"')+'<g opacity="'+F(show)+'" transform="translate(0 '+F(16*(1-show))+')">'+svgText(55,275,'AURA.',112,'#effaf4','font-weight="bold" letter-spacing="-7"')+svgText(65,325,'A new angle on light.',29,'#b5d6d5')+'<path d="M66 361H390" stroke="#577e89"/>'+svgText(66,405,'A form built to move.',20,'#d1e4e1')+svgText(66,440,'Procedural geometry. Local rendering.',16,'#9ab3bf')+'</g>';
 h+='<g opacity="'+F(tag)+'" transform="translate(0 '+F(10*(1-tag))+')"><rect x="64" y="510" width="248" height="52" rx="26" fill="#b6fff0"/>'+svgText(188,542,'DESIGN CONCEPT',15,'#123743','text-anchor="middle" font-weight="bold" letter-spacing="1.5"')+'</g>';
 return h+footer('03','PRODUCT / 3D PROJECTION',t,'#a6bec5','#3c6170','#7be7d6');
};
