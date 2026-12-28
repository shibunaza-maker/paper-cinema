// Original score (synthesised piano, bells, harmonium, tabla) + sound effects, timed to meta.json (shots + captions). No samples.
import fs from 'fs';
const ME=JSON.parse(fs.readFileSync('meta.json','utf8')),S=i=>ME.shots[i].s,CP=q=>ME.caps.find(c=>c[2].includes(q))[0];
const SR=48000,LEN=ME.total/24,N=Math.round(SR*LEN),L=new Float32Array(N),R=new Float32Array(N),SL=new Float32Array(N),SRr=new Float32Array(N);
let sd=7;const rnd=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/2**32*2-1};
const hz=m=>440*2**((m-69)/12);
const put=(i,v,p,rev)=>{if(i<0||i>=N)return;const a=v*Math.cos((p+1)*.785),b=v*Math.sin((p+1)*.785);L[i]+=a;R[i]+=b;SL[i]+=a*rev;SRr[i]+=b*rev};
function piano(t,m,d=.5,v=.5,rev=.25){const f=hz(m),s0=t*SR|0,dec=2.6*2**(-(m-60)/18),n=Math.min((d+.35)*SR,N-s0)|0,p=(m-64)/50;const H=[1,.62,.34,.24,.13,.09,.05,.03];
 const ph=H.map((_,k)=>f*(k+1)*Math.sqrt(1+.0004*(k+1)**2)*6.28318/SR);for(let i=0;i<n;i++){const x=i/SR;let y=0;for(let k=0;k<8;k++){if(f*(k+1)>9000)break;y+=H[k]*Math.exp(-x*(1+.55*k)/dec*1.6)*(Math.sin(ph[k]*i)+.45*Math.sin(ph[k]*1.0035*i+k))}
  const rel=x>d?Math.exp(-(x-d)*14):1,att=Math.min(1,x/.003);if(i<500)y+=rnd()*.35*(1-i/500);put(s0+i,y*v*.13*rel*att,p,rev)}}
function bell(t,m,v=.3,d=1.8){const f=hz(m),s0=t*SR|0;for(let i=0;i<d*SR;i++){const x=i/SR;put(s0+i,v*.16*(Math.sin(6.28318*f*x)*Math.exp(-x*2.6)+.4*Math.sin(6.28318*f*4.02*x)*Math.exp(-x*7)),.3,.6)}}
function pad(t,ms,d,v=.2,br=.5){const s0=t*SR|0,n=d*SR;for(const m of ms){const f=hz(m);for(let i=0;i<n;i++){const x=i/SR,e=Math.min(1,x/.7)*Math.min(1,(d-x)/.9);let y=0;for(let k=1;k<=6;k++)y+=Math.sin(6.28318*f*k*x+.5*k+.3*Math.sin(x*4.5+k))*(br**(k-1))/k;put(s0+i,y*v*.09*e,(m%5-2)*.2,.6)}}}
// filtered noise: fc(x), env(x)
function noise(t,d,fc,env,q=.7,pan=0,rev=.2){let lo=0,bd=0;const s0=t*SR|0;for(let i=0;i<d*SR;i++){const x=i/SR,g=2*Math.sin(Math.PI*Math.min(fc(x),7800)/SR);const hi=rnd()-lo-q*bd;bd+=g*hi;lo+=g*bd;put(s0+i,bd*env(x),pan,rev)}}
function tone(t,d,f,env,rev=.3,h2=.3,pan=0){let ph=0;const s0=t*SR|0;for(let i=0;i<d*SR;i++){const x=i/SR;ph+=6.28318*f(x)/SR;put(s0+i,(Math.sin(ph)+h2*Math.sin(2*ph))*env(x),pan,rev)}}
const E=.25; // eighth note (120 bpm)
const mel=(t,str,v=.62,oct=0,len=.9,ins=piano)=>{const a=str.trim().split(/\s+/);a.forEach((n,i)=>{if(n=='-'||n=='.')return;let k=1;while(a[i+k]=='-')k++;for(const q of n.split('+')){const m=note(q)+12*oct;ins===bell?bell(t+i*E,m,v):piano(t+i*E+(i%2?.018:0),m,k*E*len,v)}})};
const NN={c:0,d:2,e:4,f:5,g:7,a:9,b:11};function note(s){let m=NN[s[0]],i=1;while(s[i]=='#'||s[i]=='_'){m+=s[i]=='#'?1:-1;i++}return m+12*(+s.slice(i)+1)}
const CH={C:[36,[52,55,60]],G:[31,[50,53,59]],G7:[31,[53,55,59]],F:[41,[53,57,60]],Am:[33,[52,57,60]],Dm:[38,[53,57,62]],E7:[40,[52,56,62]],D7:[38,[54,57,60]],A7:[33,[55,57,61]],Fm:[41,[53,56,60]],Cm:[36,[51,55,60]],Bo:[35,[53,56,62]]};
const stride=(t,a,b=a,v=.42)=>{[[a,0],[b,1]].forEach(([c,h])=>{const[r,k]=CH[c],s=t+h*1;const rr=h&&a==b?r+7-(r>40?12:0):r;piano(s,rr,.3,v*1.1);piano(s,rr+12,.3,v*.7);k.forEach(m=>piano(s+.5,m,.16,v*.62))})};
const arp=(t,c,v=.35)=>{const[r,k]=CH[c];[r+12,...k,k[1]+12,k[2],k[1],k[0]].slice(0,8).forEach((m,i)=>piano(t+i*E,m,.8,v,.4))};
// ---- score: scenes 1-13 ----
const low=(t,m,d,v=.5)=>pad(t,[m,m+7,m+12],d,v,.6);
const hit=(t,v=1)=>{tone(t,1.6,x=>62*Math.exp(-x*1.2)+34,x=>.5*v*Math.exp(-x*3),.4,.2);noise(t,.5,x=>900*Math.exp(-x*8)+80,x=>.3*v*Math.exp(-x*9),.5)};
const whoosh=(t,v=.3)=>noise(t-.16,.36,x=>700+6500*Math.sin(Math.min(1,x/.36)*3.14),x=>v*Math.sin(x/.36*3.14)**2,.35,0,.12);
const riser=(t0,t1,v=.12)=>noise(t0,t1-t0,x=>250+4500*(x/(t1-t0))**2,x=>v*(x/(t1-t0))**2,.4);
// 1 hook: deep, intriguing
low(.0,33,5.2,.7);low(5.0,36,5.8,.6);[[.6,76],[1.5,72],[2.4,71],[3.3,69],[4.3,64]].forEach(([t,m])=>{piano(t,m,1.2,.34,.7);bell(t,m+12,.12)});
arp(S(2),'Am',.3);arp(S(2)+2,'F',.32);arp(S(3)+1.9,'C',.32);mel(S(3),'e5 - g5 - c6 - b5 -',.4,0,1.2);mel(S(4),'a5 - g5 - e5 - - -',.38,0,1.2);
// 2 brothers: ragtime; 3-4 build
{const A=[['C','C','e5 g5 a5 c6 - a5 g5 e5'],['F','C','f5 a5 c6 a5 g5 - e5 -'],['D7','G7','f#5 a5 c6 d6 b5 - g5 -'],['C','E7','c6 b5 c6 e6 - d6 b5 g#5'],['Am','D7','a5 c6 e6 c6 d6 - c6 a5'],['G7','G7','b5 d6 f6 d6 g6 - g5 -']];let t=S(5),i=0;while(t+2<=S(17)-.2){const x=A[i%6];stride(t,x[0],x[1],.4);mel(t,x[2],.5);t+=2;i++}[60,64,67,72].forEach(m=>piano(t,m,.6,.45,.5))}
// 5 lights out ... begins to move
hit(CP('LIGHTS WENT')+.35,.7);low(S(17)+.4,33,4.6,.6);for(let i=0;i<8;i++)piano(S(18)+i*.3,[57,60,64,69,60,64,69,72][i],.5,.2+.012*i,.5);riser(S(19),S(20),.13);
[48,55,60,64,67,72,76,79].forEach((m,i)=>piano(S(20)+.04*i,m,1.2,.5,.5));bell(S(20)+.1,84,.3);bell(S(20)+.35,88,.25);
{let t=S(20)+.5,i=0;const A=[['C','C','e6 g6 e6 c6 - g5 c6 e6'],['F','G7','f6 a6 f6 c6 d6 - g6 -'],['Am','F','e6 c6 a5 c6 f6 - e6 c6'],['G7','C','d6 b5 g5 b5 c6 - e6 -']];while(t+2<=S(24)){const x=A[i%4];stride(t,x[0],x[1],.38);mel(t,x[2],.46);t+=2;i++}}
// 7 gardener slapstick, sea
['c5','e_5','f5','f#5'].forEach((n,i)=>piano(S(24)+i*.25,note(n),.09,.5));for(let i=0;i<26;i++)piano(CP('IN THE FACE')-.3+i*.03,60+i,.1,.36);
{const a=S(26),b=S(28)-.05;let t=a,i=0;while(t<b){const c=(i>>4)%2?[43,50,55,59,62,65,67,71]:[41,48,53,57,60,64,65,69],k=i%16;piano(t,c[k<8?k:15-k]+(k%8>5?12:0),.35,.34,.45);t+=.125;i++}mel(a,'a5 - c6 - f6 - e6 - d6 - b5 - g6 - f6 -',.5,0,1.1)}
// 8 missing sound: music and sea both stop dead (S28..S30)
piano(CP('THE SOUND OF')+1.55,72,.8,.22,.8);
// 9 train suspense
{let t=S(30),d=.36,i=0;const e=CP('TOWARD THEM');while(t<e){const m=[36,39,42,45][i%4];piano(t,m,.14,.5);piano(t,m+12,.14,.4);if(i%2)[60,63,66,69].forEach(k=>piano(t,k+Math.floor(i/6),.08,.26));t+=d;d=Math.max(.11,d*.94);i++}while(t<S(34)-.05){piano(t,[48,51,54,57,60,63,66,69][i%8]+12,.09,.5);piano(t,[36,42][i%2],.1,.55);t+=.09;i++}}
[36,42,48,54,60,66,72,75].forEach(m=>piano(S(34),m,.6,.7,.6));hit(S(34),1);
// 10 reveal, dry
mel(S(35)+.1,'g4 . a4 . b4 . c5 . . e5 d#5 e5 c5',.42,0,.5);mel(S(36),'e4 . g4 . a4 . g4 . e4 . d4 . c4 . . .',.36,0,.5);
// 11-12 Bombay: harmonium + tabla
{const a=S(38),b=S(43)-.05;pad(a,[48,55,60],b-a,.55,.72);const s='c5 - e5 f5 g5 - a5 g5 b_5 a5 g5 f5 g5 - - - c6 - b_5 a5 b_5 a5 g5 f5 e5 f5 g5 b_5 c6 - - - e6 - d6 c6 b_5 - c6 - g5 a5 b_5 a5 c6 - - -'.split(' ');s.forEach((n,i)=>{if(n=='-'||a+i*E+.4>b)return;let k=1;while(s[i+k]=='-')k++;const m=note(n),f=hz(m),d=k*E;tone(a+i*E,d+.06,x=>f*(1+.004*Math.sin(x*34))*(1-.03*Math.exp(-x*40)),x=>.085*Math.min(1,x/.025)*Math.min(1,(d+.06-x)/.05),.45,.55);piano(a+i*E,m,d,.25)});
const dha=(t,v)=>{tone(t,.35,x=>92-26*Math.exp(-x*9)+18*x,x=>.34*v*Math.exp(-x*10),.15,.2,-.2);na(t,v)},na=(t,v)=>{tone(t,.14,x=>392,x=>.15*v*Math.exp(-x*32),.2,.8,.25);noise(t,.02,x=>4000,x=>.12*v*(1-x/.02),.8,.25)},ge=(t,v)=>tone(t,.3,x=>78+45*x,x=>.3*v*Math.exp(-x*9),.15,.2,-.2);
for(let t=a;t+1<=b;t++){dha(t,.9);na(t+.25,.55);na(t+.375,.45);ge(t+.5,.7);na(t+.625,.5);na(t+.75,.75)}}
{let t=S(43),i=0;while(t<S(44)-.1){piano(t,[36,43][i%2],.12,.5);piano(t,[60,64][i%2],.1,.3);t+=.16;i++}}
// 13 payoff
low(S(44),41,3.2,.6);riser(S(44)+1.4,S(45),.1);[36,48,55,60,64,67,72,76].forEach((m,i)=>piano(S(45)+i*.02,m,2.2,.6,.6));pad(S(45),[48,55,60,64,67],5.9,.6);mel(S(45)+.3,'e5 - g5 - c6 - - - b5 - c6 - e6 - - -',.55,0,1.3);mel(S(45)+4.2,'g5 - c6 - - -',.4,0,1.4);[84,88,91,96].forEach((m,i)=>bell(S(46)+.3+i*.3,m,.25));
// ---- effects ----
noise(.32,.06,x=>1800,x=>.5*(1-x/.06),.5);const clat=(a,b,v)=>{for(let t=a,i=0;t<b;t+=1/16,i++){const e=v*Math.min(1,(t-a)/.4,(b-t)/.25);noise(t,.022,x=>2600+(i%2)*900,x=>e*(1-x/.022),.45,.1,.12);noise(t+.02,.03,x=>420,x=>e*1.2*(1-x/.03),.5,-.1,.1)}};

clat(.5,2.1,.1);clat(S(5),S(9),.07);clat(S(13),S(16)+1.5,.1);clat(S(18),S(24),.06);clat(S(30),S(32),.06);clat(S(46),S(46)+3.2,.08);
ME.shots.forEach((s,i)=>{if(s.whip)whoosh(s.s,.26);if(s.card){whoosh(s.s,.2);tone(s.s,.25,x=>120*Math.exp(-x*6)+45,x=>.3*Math.exp(-x*12),.2)}});
noise(S(2),S(4)-S(2),x=>380+160*Math.sin(x*1.3),x=>.09*Math.min(1,x*2,(S(4)-S(2)-x)*2),.35);for(let i=0;i<8;i++)noise(S(3)+i*.26,.05,x=>900,x=>.07*(1-x/.05),.5,(i%3-1)*.4);
{const t=CP('LIGHTS WENT')+.3;noise(t,.05,x=>1400,x=>.6*(1-x/.05),.4,0,.5);for(let i=0;i<5;i++)tone(t+.35+i*.07,.5,x=>(300+50*i)*(1+.02*Math.sin(x*20)),x=>.01*Math.sin(x/.5*3.14),.5,.8,(i-2)*.3)}
const gasp=(t,v=1)=>{for(let i=0;i<7;i++){const f0=300+i*60;tone(t+i*.025,.55,x=>f0*(1+.5*x),x=>.016*v*Math.min(1,x*14,(.55-x)*4),.5,.9,(i%5-2)*.3)}noise(t,.45,x=>1800+1800*x,x=>.09*v*Math.sin(x/.45*3.14),.5)};gasp(S(19)+.45);gasp(S(22),.6);
for(let i=0;i<24;i++)noise(S(20)+.5+i*.1,.04,x=>500+250*(i%3),x=>.05*(1-x/.04),.4,(i%5-2)*.3);
const clap=(a,b,v)=>{for(let i=0;i<(b-a)*170;i++){const t=a+(rnd()+1)/2*(b-a),e=Math.min(1,(t-a)*3,(b-t)*3);noise(t,.018,x=>1300+900*Math.abs(Math.sin(i)),x=>v*e*(1-x/.018),.5,rnd()*.8,.4)}};clap(S(23),S(24)+.2,.09);clap(S(45),S(46)+1.6,.1);
{const t=S(25)+.25,d=S(26)-t;noise(t,d,x=>4200+1500*Math.sin(x*30),x=>.17*Math.min(1,x*40,(d-x)*5),.8);tone(t+.1,.5,x=>500+1500*x,x=>.07*Math.exp(-x*4),.3,.1)}
{const a=S(26),d=S(28)-a+.55;noise(a,d,x=>650+350*Math.sin(x*2.2),x=>.15*Math.min(1,x*3,(d-x)*16)*(.7+.3*Math.sin(x*2.2)),.4);for(const u of[.72,1.72,2.72])if(a+u<S(28)){noise(a+u,.8,x=>2600*Math.exp(-x*3)+500,x=>.4*Math.min(1,x*60)*Math.exp(-x*6),.7,.25,.4);tone(a+u,.2,x=>190-500*x,x=>.25*Math.exp(-x*18),.3)}
 tone(a+d-.08,.16,x=>420-2200*x,x=>.12*(1-x/.16),.2,.7)}
{let t=S(30),d=.36;const e=S(34),L0=e-t;while(t<e){const p=1-(e-t)/L0;noise(t,.16,x=>900+700*p,x=>(.08+.42*p)*Math.exp(-x*22),.5,0,.3);tone(t,.12,x=>60,x=>.35*p*Math.exp(-x*20),.1);t+=d;d=Math.max(.095,d*.94)}}
const whis=(t,d,v)=>{for(const f of[587,698,880])tone(t,d,x=>f*(1-.06*Math.exp(-x*12)-.05*Math.max(0,x-d+.2)*5),x=>v*Math.min(1,x*12,(d-x)*8),.5,.35);noise(t,d,x=>3000,x=>v*.9*Math.min(1,x*12,(d-x)*8),.6)};whis(S(31)-.6,.6,.05);whis(S(33)-.05,1.4,.085);noise(S(32),.9,x=>3500*Math.exp(-x*4)+200,x=>.7*Math.exp(-x*5),.5,0,.5);noise(S(32),S(34)-S(32),x=>140,x=>.6*Math.min(1,x*2),.4);
for(let i=0;i<11;i++){const f0=330+i*62,o=i*.05;tone(S(31)+.05+o,1.5,x=>f0*(1.5+.35*Math.sin(x*3+i))*(1+.02*Math.sin(x*38+i)),x=>.016*Math.min(1,x*8,(1.5-x)*2),.5,.9,(i%5-2)*.35)}
{const t=S(34)+.75;tone(t,.75,x=>500+2300*Math.sin(x/.75*3.14),x=>.05*Math.min(1,x*20,(.75-x)*12)*(.6+.4*Math.sin(x*140)),.2,.6);for(let i=0;i<15;i++)noise(t+i*.05,.03,x=>2400,x=>.17*(x/.03),.4)}
for(const u of[.6,.85])noise(S(35)+u,.2,x=>5500-20000*x,x=>.42*Math.sin(x/.2*3.14),.5,u>.7?.3:-.3);
{const t=S(41);for(const f of[2637,3951,5274])tone(t+.08,1.1,x=>f*(1+.002*Math.sin(x*60)),x=>.05*Math.exp(-x*4)*(1+.5*Math.sin(x*50)),.4,.2,.2)}
whis(S(43)+.15,1.0,.07);{let t=S(43);while(t<S(44)-.05){noise(t,.14,x=>1200,x=>.25*Math.exp(-x*22),.5,0,.3);t+=.16}}
noise(S(44)-.05,.4,x=>3000+2500*Math.sin(x*40),x=>.13*Math.sin(x/.4*3.14),.4,.2,.1);noise(S(46)-.5,.7,x=>300+5200*x*x,x=>.14*(x/.7)**2,.5);
// ---- reverb + master ----
for(const[X,O,off]of[[SL,L,0],[SRr,R,23]]){const w=new Float32Array(N);for(const[d,g]of[[1557,.8],[1617,.79],[1491,.81],[1422,.82],[1277,.83],[1356,.82]]){const b=new Float32Array(d+off);let j=0,l=0;for(let i=0;i<N;i++){const y=b[j];l=y*.72+l*.28;b[j]=X[i]+l*g;w[i]+=y;j=(j+1)%b.length}}for(const d of[225,556]){const b=new Float32Array(d+off);let j=0;for(let i=0;i<N;i++){const y=b[j],x=w[i];b[j]=x+y*.5;w[i]=y-x*.5;j=(j+1)%b.length}}for(let i=0;i<N;i++)O[i]+=w[i]*.075}
let sum=0,pk=0;for(let i=0;i<N;i++)sum+=L[i]**2+R[i]**2;const rms=Math.sqrt(sum/2/N),g=10**(-17/20)/rms;const out=Buffer.alloc(44+N*4);out.write('RIFF',0);out.writeUInt32LE(36+N*4,4);out.write('WAVEfmt ',8);out.writeUInt32LE(16,16);out.writeUInt16LE(1,20);out.writeUInt16LE(2,22);out.writeUInt32LE(SR,24);out.writeUInt32LE(SR*4,28);out.writeUInt16LE(4,32);out.writeUInt16LE(16,34);out.write('data',36);out.writeUInt32LE(N*4,40);
let env=1;const la=240;for(let i=0;i<N;i++){const f=Math.min(1,i/2000,(N-i)/(SR*.5));const k=Math.min(N-1,i+la),p=Math.max(Math.abs(L[k]),Math.abs(R[k]))*g,t=p>.8?.8/p:1;env=t<env?env+(t-env)*.03:env+(t-env)*.00012;const s=x=>{const y=x*g*env*f;return Math.max(-.93,Math.min(.93,Math.abs(y)>.8?Math.sign(y)*(.8+.13*Math.tanh((Math.abs(y)-.8)/.13)):y))};const a=s(L[i]),b=s(R[i]);pk=Math.max(pk,Math.abs(a),Math.abs(b));out.writeInt16LE(a*32767|0,44+i*4);out.writeInt16LE(b*32767|0,46+i*4)}
fs.writeFileSync('audio/score.wav',out);let line='';for(let s=0;s<LEN-2;s+=4){let e=0;for(let i=s*SR;i<(s+2)*SR;i++)e+=(out.readInt16LE(44+i*4)/32768)**2;line+=`${s}:${(10*Math.log10(e/SR/2+1e-9)).toFixed(0)} `}console.log('peak',pk.toFixed(2),'| dB every 4s',line);
