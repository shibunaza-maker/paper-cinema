// Serves the page, receives rendered frames. usage: node server.mjs <mode-query> e.g. "stills=1,30&dir=out/test" | "from=0&to=2220&dir=frames"
import http from 'http';import fs from 'fs';import path from 'path';import {spawn} from 'child_process';import os from 'os';
const q0=process.argv[2]||'',q=process.argv[2]||'stills=30&dir=out/test',R=path.resolve('.');const dir=new URLSearchParams(q).get('dir')||'out/test';fs.mkdirSync(dir,{recursive:true});
const T={'.js':'text/javascript','.jpg':'image/jpeg','.png':'image/png','.json':'application/json','.html':'text/html'};let n=0,t0=Date.now(),ch;
const s=http.createServer((q,r)=>{const u=new URL(q.url,'http://x');
 if(q.method=='POST'){const b=[];q.on('data',d=>b.push(d));q.on('end',()=>{const d=Buffer.concat(b);
  if(u.pathname=='/log')console.log(d.toString());
  else if(u.pathname=='/done'){console.log('done',n,'frames',((Date.now()-t0)/1000).toFixed(0)+'s');r.end();ch.kill();setTimeout(()=>process.exit(0),500);return}
  else{fs.writeFileSync(path.join(dir,path.basename(u.pathname)),d);if(++n%200==0)console.log(n,((Date.now()-t0)/1000).toFixed(0)+'s')}
  r.end()});return}
 const f=path.join(R,u.pathname=='/'?(new URLSearchParams(q0).get('page')||'post.html'):u.pathname);if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.statusCode=404;return r.end()}
 r.setHeader('content-type',T[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1',()=>{
 const url=`http://127.0.0.1:${s.address().port}/?${q}`;
 ch=spawn(process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--no-first-run','--disable-background-timer-throttling','--user-data-dir='+fs.mkdtempSync(path.join(os.tmpdir(),'lum-')),url],{stdio:'ignore'})});
