"""blender -b --factory-startup -P film.py -- frames <from> <to> [scale%] [list]  | -- screen [names]"""
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; import paper,sets,scenes,shots
A=sys.argv[sys.argv.index('--')+1:]; FPS=24
def SC(n,t): return f'{ROOT}/screen/{n}_{round(t*30):04}.jpg'
def setup(w,h_,pc=100,samples=24,rt=True):
    C=reset(); kit.C=C; paper.ALL.clear(); paper._pm.clear(); r=C.render; r.engine='BLENDER_EEVEE'; e=C.eevee; e.taa_render_samples=samples; e.shadow_pool_size='1024'; e.use_raytracing=rt; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h_,pc; r.image_settings.file_format='JPEG'; r.image_settings.quality=94
    C.view_settings.view_transform='AgX'; C.view_settings.look='AgX - Medium High Contrast'; return C
def shoot(C,path): C.render.filepath=path; bpy.ops.render.render(write_still=True)
if A[0]=='frames':
    a,b=int(A[1]),int(A[2]); pc=int(A[3]) if len(A)>3 else 100; out=ROOT+('/raw/' if pc==100 else '/out/test/'); want=[int(x) for x in A[4].split(',')] if len(A)>4 else [f for f in range(a,b) if not os.path.exists(f'{out}f{f:05}.jpg')]
    cur=None
    for f in want:
        i=shots.shot(f); s0,s1,n,inner,cam,o=shots.SHOTS[i]; t=f/FPS-s0; k=clamp(t/(s1-s0))
        if n!=cur:
            C=setup(1080,1920,pc); at=camera(); fn=getattr(shots,n,None) or getattr(scenes,n); upd=fn(lambda *a,**k:None,SC); cur=n; print('SET',n,time.strftime('%X'),flush=True)
        sets.MOOD['f']=o.get('mood')
        if n in('streetx','bombayx'): upd(inner(t),k if o.get('coin') else None)
        else: upd(inner(t))
        q=list(cam(t,k)); q+=[0]*(8-len(q)); fo=q[8] if len(q)>8 else None; T=f/FPS; j=lambda s:.5*sin(T*2.1+s)+.3*sin(T*3.7+s*2.3)+.2*sin(T*6.1+s*.7); d=V(q[3:6])-V(q[:3]); w=shots.whip(i,f/FPS); sk=o.get('shake',0)*.05; p0=V((sin(f*2.9)*sk,0,sin(f*4.1)*sk)); d2=Quaternion((0,0,1),w+.006*j(1))@d; D=d.length; p=V(q[:3])+p0+V((.02*j(4),.012*j(7),.015*j(9))); l=p+d2+V((0,0,.008*D*j(2)))
        at(*p,*l,q[6],.075 if o.get('bw') else .045,q[7]+.006*j(3),focus=fo,fst=1.6); paper.flush(p); shoot(C,f'{out}f{f:05}.jpg')
    print('DONE',len(want),time.strftime('%X'),flush=True)
if A[0]=='screen':
    import itertools; need={k:set() for k in('factory','train','garden','baby','blanket','sea')}
    for f in range(int(shots.TOTAL*FPS)+1):
        i=shots.shot(f); s0,s1,n,inner,cam,o=shots.SHOTS[i]; t=inner(f/FPS-s0)
        if n=='trainx':
            u=t if t<4.35 else 4.35 if t<5.45 else 4.35*(1-eio((t-5.45)/1.3)) if t<6.75 else None
            if u is not None: need['train'].add(round(min(u*1.06,2.95)*30))
        if n in('hallF','hallS') and t[0] is not None: need['factory' if n=='hallF' else 'sea'].add(round(t[0]*30))
    for k in('factory','sea'): need[k].add(0)
    need['factory'].add(72); need['train'].add(0)
    for n,x in dict(factory=96,garden=135,baby=27,blanket=60,sea=46,train=69).items(): need[n].add(x)
    CAMS=dict(factory=(.2,-10.2,1.9,0,0,2.05),garden=(.2,-6.6,1.7,-.1,0,1.4),baby=(.1,-5.9,1.75,0,0,1.35),blanket=(.2,-9,2.1,.3,0,1.65),sea=(.45,-8.8,2.1,.15,0,1.75),train=(1.35,-6.2,2,-.1,8,2))
    for n in(A[1].split(',') if len(A)>1 else need):
        C=setup(960,720,100,16,False); at=camera(); upd=getattr(scenes,n)(lambda *a,**k:None,SC)
        for f in sorted(x for x in need[n] if not os.path.exists(f'{ROOT}/screen/{n}_{x:04}.jpg')): upd(f/30); q=CAMS[n]; at(*q,40 if n=='train' else 38,kit.FS); paper.flush(V(q[:3])); shoot(C,f'{ROOT}/screen/{n}_{f:04}.jpg')
        print('SCREEN',n,len(need[n]),flush=True)
