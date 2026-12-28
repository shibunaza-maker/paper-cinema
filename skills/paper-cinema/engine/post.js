// raw/ (Blender frames) + film look + Malayalam captions -> frames/
import * as THREE from '/lib/three.module.js';const FPS=24,ME=await(await fetch('/meta.json')).json(),TOTAL=ME.total/FPS;
const W=1080,H=1920,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},backOut=x=>{x=clamp(x);return 1+2.9*(x-1)**3+1.9*(x-1)**2};
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);R.outputColorSpace=THREE.LinearSRGBColorSpace;
const tex=new THREE.Texture();tex.colorSpace=THREE.SRGBColorSpace;tex.generateMipmaps=true;tex.minFilter=THREE.LinearMipmapLinearFilter;
const U={};for(const k of 't bw gr vg fl ir wh bk bl gate scr ex ct wb sat'.split(' '))U[k]={value:0};U.m={value:tex};U.ic={value:new THREE.Vector2(.5,.56)};
const Q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,uniforms:U,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D m;uniform float t,bw,gr,vg,fl,ir,wh,bk,bl,gate,scr,ex,ct,wb,sat;uniform vec2 ic;varying vec2 u;
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){float fr=floor(t*18.);vec2 p=u;p+=gate*vec2((hs(vec2(fr,1.))-.5)*.0022,(hs(vec2(fr,2.))-.5)*.002);
vec3 c=texture2D(m,p).rgb;if(wb>0.001){c=vec3(0.);for(int i=0;i<28;i++){float q=(float(i)+hs(u*777.))/28.-.5;c+=texture2D(m,vec2(clamp(p.x+q*wb,0.,1.),p.y)).rgb;}c/=28.;}vec3 b=vec3(0.);for(int i=0;i<8;i++){float a=float(i)*.785;vec2 o=vec2(cos(a),sin(a)*.5625);b+=max(textureLod(m,p+o*.022,4.).rgb-.75,0.)+max(textureLod(m,p+o*.06,5.5).rgb-.75,0.);}
c+=min(b/16.,vec3(3.))*bl;
float l=dot(c,vec3(.3,.59,.11));c=mix(c,l*vec3(1.05,.985,.87),bw);
c=pow(max(c,0.),vec3(1./2.2));c=c*ex;c=min(c,vec3(1.));c=mix(c,c*c*(3.-2.*c),ct);
{float y=dot(c,vec3(.3,.59,.11));c=mix(vec3(y),c,sat);c+=(1.-bw)*vec3(-.012,.0,.016)*(1.-y);}c*=1.-fl*(hs(vec2(fr,3.))*.09);
float d=length((u-.5)*vec2(.95,1.15));c*=1.-vg*smoothstep(.32,.85,d);
c+=(hs(u*vec2(541.,963.)+fract(t*7.13)*17.)-.5)*gr*(1.-.4*l);
if(scr>0.){for(int i=0;i<3;i++){float s=hs(vec2(floor(t*5.)+float(i)*7.,9.));float x=hs(vec2(s,4.));if(s>.45)c+=scr*.16*smoothstep(.0012,.0,abs(u.x-x-.004*sin(u.y*5.+s*9.)));}
for(int i=0;i<5;i++){vec2 q=vec2(hs(vec2(fr,float(i)+11.)),hs(vec2(fr,float(i)+31.)));float r=length((u-q)*vec2(.5625,1.)+.0015*sin(u.yx*900.));if(hs(vec2(fr,float(i)+51.))>.5)c*=1.-scr*.75*smoothstep(.0045,.002,r);}}
if(gate>0.){vec2 q=abs(u-.5)*vec2(1080.,1920.)-vec2(1080.,1920.)*.5+vec2(70.);float r=length(max(q,0.))-48.+min(max(q.x,q.y),0.);c*=1.-gate*smoothstep(-6.,7.,r);}
float q=length((u-ic)*vec2(.5625,1.));c*=smoothstep(ir+.006,ir-.006,q);
c=mix(c,vec3(1.,.97,.9),wh);c*=1.-bk;gl_FragColor=vec4(c,1.);}`}));
Q.frustumCulled=false;const pq=new THREE.Scene();pq.add(Q);const pc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const out=document.createElement('canvas');out.width=W;out.height=H;const C=out.getContext('2d');
const E=s=>Math.max(0,s),INK='#0b0908',COL={w:'#ffffff',y:'#ffd23c',r:'#ff4b40',g:'#5fe08a'};
function cap(T){for(const[a,b,s,c]of ME.caps){if(T<a||T>=b)continue;const e=backOut((T-a)/.13),FN='"Arial Black","Segoe UI Black"';C.save();C.font=`900 100px ${FN}`;const z=Math.min(66,90000/C.measureText(s).width);C.translate(W/2,1405);C.scale(.8+.2*e,.8+.2*e);C.font=`900 ${z}px ${FN}`;C.textAlign='center';C.lineJoin='round';C.shadowColor='rgba(0,0,0,.6)';C.shadowBlur=16;C.shadowOffsetY=5;C.strokeStyle=INK;C.lineWidth=z*.3;C.strokeText(s,0,0);C.shadowColor='transparent';C.fillStyle=COL[c];C.fillText(s,0,0);C.restore();return}}
function endcard(t){const T=(s,y,z,f,c,t0,ls=0)=>{const k=ss(t0,t0+.45,t);if(k<=0)return;C.save();C.globalAlpha=k;C.translate(W/2,y+(1-k)*26);C.font=`${f.replace('#',z+'px')}`;C.letterSpacing=ls+'px';const w=C.measureText(s).width;if(w>940)C.scale(940/w,940/w);C.textAlign='center';C.lineJoin='round';C.shadowColor='rgba(0,0,0,.8)';C.shadowBlur=24;C.strokeStyle='rgba(12,7,5,.9)';C.lineWidth=z*.16;C.strokeText(s,0,0);C.shadowBlur=0;C.fillStyle=c;C.fillText(s,0,0);C.restore()};
 const k=ss(0,.5,t);C.save();const g=C.createLinearGradient(0,0,0,H);g.addColorStop(0,`rgba(8,4,3,${.86*k})`);g.addColorStop(.42,`rgba(8,4,3,${.3*k})`);g.addColorStop(.62,`rgba(8,4,3,${.3*k})`);g.addColorStop(1,`rgba(8,4,3,${.9*k})`);C.fillStyle=g;C.fillRect(0,0,W,H);C.restore();
 T('DECEMBER 28, 1895',300,62,'900 # "Arial Black"','#ffd23c',.15,2);T('The Birth of Cinema',432,104,'bold # Georgia','#fff6e2',.45);T('AUGUSTE & LOUIS LUMIÈRE',1370,62,'900 # "Arial Black"','#ffd23c',1.0,1);T('Two brothers who brought',1465,56,'italic bold # Georgia','#fff6e2',1.35);T('photographs to life.',1540,56,'italic bold # Georgia','#fff6e2',1.35)}
const q=new URLSearchParams(location.search),dir=q.get('raw')||'raw';
const load=async n=>createImageBitmap(await(await fetch(`/${dir}/f${String(n).padStart(5,'0')}.jpg`)).blob(),{imageOrientation:'flipY'});
const HALL={hallF:1.42,hallS:1.42,trainx:1.42,bro:1.18,bron:1.12,news:1.2,bombayx:.98,streetx:1.1,title:1.15,strip:1.05};
function frame(n,im){const T=n/FPS,[i,t,wb]=ME.frames[n],s=ME.shots[i],D=s.e-s.s,set=o=>{for(const k in o)U[k].value=o[k]};
 set({t:T,bw:0,gr:.05,vg:.62,fl:.05,ir:3,wh:0,bk:0,gate:0,scr:0,bl:.3,ex:HALL[s.n]||1.1,ct:.5,wb,sat:.92});
 if(s.bw){const f=ss(0,.12,t);set({bw:1,gate:1,scr:1,fl:1,vg:.65,gr:.09,bl:.12,ex:1,ct:.8,sat:1})}
 if(i==0)set({bk:1-ss(0,.25,t)});
 if(s.dim)set({ex:lerp(1.42,.4,ss(.18,.42,t)),sat:lerp(.92,.6,ss(.18,.42,t))});if(s.on)set({ex:lerp(.5,1.42,ss(0,.35,t))});
 if(s.freeze){const r=t>.75;set({bw:.6*Math.min(1,t*8),wh:t<.2?.55*(1-t/.2):0,scr:r?2.2:0,fl:r?3:.05})}
 if(s.final)set({ex:1.1,bk:ss(D-.45,D-.03,t)});
 tex.image=im;tex.needsUpdate=true;R.render(pq,pc);C.globalAlpha=1;C.drawImage(R.domElement,0,0);
 if(s.card&&t<.075){const g=C.createRadialGradient(W/2,H/2,200,W/2,H/2,1250);g.addColorStop(0,s.card);g.addColorStop(1,s.card=='#c4161c'?'#6a0a0e':'#8d8a86');C.fillStyle=g;C.fillRect(0,0,W,H)}
 if(s.final)endcard(t);cap(T)}
await document.fonts.ready;
let list=[];if(q.get('stills'))list=q.get('stills').split(',').map(Number);else for(let i=+q.get('from')||0;i<(+q.get('to')||ME.total);i++)list.push(i);
for(let i=0;i<list.length;i++){const im=await load(list[i]);frame(list[i],im);im.close();tex.dispose();const b=await new Promise(r=>out.toBlob(r,'image/jpeg',.93));await fetch('/f'+String(list[i]).padStart(5,'0')+'.jpg',{method:'POST',body:b})}
fetch('/done',{method:'POST',body:''});
