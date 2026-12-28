"""Flat ink-outlined paper characters for real 3D sets. Same calls as kit.Puppet, so the scene choreography works unchanged."""
import kit, json, hashlib, os
from kit import *
ALL=[]; SPECS={}
def key(sp): return hashlib.md5(json.dumps(sp,sort_keys=True).encode()).hexdigest()[:10]
_pm={}
def pmat(path,em=.1):
    if path in _pm:
        try: _pm[path].name; return _pm[path]
        except ReferenceError: pass
    m=bpy.data.materials.new('paper'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.15
    if os.path.exists(path):
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path,check_existing=True); t.extension='CLIP'; l.new(t.outputs[0],b.inputs['Base Color']); g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5; l.new(t.outputs[1],g.inputs[0]); l.new(g.outputs[0],b.inputs['Alpha']); l.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    m.surface_render_method='DITHERED'; _pm[path]=m; return m
FC=['dot','wide','pupil','happy','lid','smile','flat','o','laugh','sad','grit','brow','blush','shoe','x1','x2']
def quad(p,w,ht,m,loc,cell=None):
    def f(b):
        u=b.loops.layers.uv.new('UVMap'); v=[b.verts.new((x*w/2,0,y*ht/2)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; q=b.faces.new(v)
        for l,(a,c) in zip(q.loops,((0,0),(1,0),(1,1),(0,1))):
            l[u].uv=(a,c) if cell is None else ((cell%4+.02+.96*a)/4,(3-cell//4+.02+.96*c)/4)
    o=obj(bm_me(('q',w,ht,cell),f),m,loc,p,False); return o
T=lambda n:kit.ROOT+'/tex/p/'+n+'.png'
class Paper:
    def __init__(s,sp,scale=1.):
        s.sp=dict(sp); s.sp.pop('skin',None) if False else None; s.k=scale; s.id=key(s.sp); SPECS[s.id]=s.sp; ALL.append(s); s.vis=None; s.args=None
        ink=mat('#0b0908',.6,bump=0); R=s.root=empty(); s.tilt=empty(R); B=s.body=empty(s.tilt)
        s.bf=quad(B,1,1.25,pmat(T(s.id+'_b')),(0,0,.625)); s.bb=quad(B,1,1.25,pmat(T(s.id+'_bb')),(0,0,.625)); H=s.head=empty(B,(0,0,1.22)); e=lambda n:quad(H,1.3,1.3,pmat(T(s.id+n)),(0,-.03,.26))
        s.hf=e('_h'); s.hb=e('_k'); s.hn=e('_hn') if sp.get('hat') else s.hf; s.hbn=e('_kn') if sp.get('hat') else s.hb
        F=s.face=empty(H,(0,-.045,.26)); fa=pmat(T('face'),.12); q=lambda n,w,x,y,d=0.,hh=None:quad(F,w,hh or w,fa,(x,-d,y),FC.index(n))
        s.eyes={n:[q(n,w,x*.115,.03,.002*i) for x in(-1,1)] for n,w,i in(('dot',.13,0),('wide',.21,0),('happy',.17,0),('lid',.19,0))}; s.pup=[q('pupil',.13,x*.115,.03,.006) for x in(-1,1)]; s.br=[q('brow',.15,x*.115,.15,.004) for x in(-1,1)]
        my=-.165 if sp.get('mou') else -.12; s.mth={n:q(n,w,0,my,.002) for n,w in(('smile',.18),('flat',.14),('o',.17),('laugh',.24),('sad',.16),('grit',.22))}
        s.mou=quad(F,.34,.17,pmat(T(s.id+'_m')),(0,-.008,-.065)) if sp.get('mou') else None; s.gla=quad(F,.52,.52,fa,(0,-.012,.03),14) if sp.get('glasses') else None; s.blu=[q('blush',.12,x*.2,-.06,.001) for x in(-1,1)] if sp.get('kid') or sp.get('bun') else []
        s.arms=[tube(ink,.021,4) for _ in 'LR']; s.legs=[tube(ink,.024,4) for _ in 'LR']; s.hands=[sph(None,ink,(0,0,0),.043*scale) for _ in 'LR']; s.shoe=[sph(None,ink,(0,0,0),(.07*scale,.05*scale,.036*scale)) for _ in 'LR']; s.ext=[a[0] for a in s.arms+s.legs]+s.hands+s.shoe
        for a in s.arms+s.legs: a[0].data.bevel_depth=.021*scale
        s.set(0,0,0)
    def show(s,v):
        s.on=v
    def set(s,x,y,z,yaw=0.,p=None,spin=None): s.on=True; s.args=(x,y,z,yaw,p or {},spin)
    def flush(s,cam):
        if not s.on:
            if s.vis!=False: s.vis=False; [setattr(o,'hide_render',True) for o in list(s.root.children_recursive)+s.ext]
            return
        if s.vis!=True: s.vis=True; [setattr(o,'hide_render',False) for o in s.ext]
        x,y,z,yaw,p,spin=s.args; k=s.k; bob=p.get('bob',0); d=V((cam.x-x,cam.y-y)); face=math.atan2(d.x,-d.y); rel=(yaw-face+pi)%(2*pi)-pi; back=abs(rel)>1.9; sx=sin(rel)
        R=s.root; R.location=(x,y,z); R.rotation_euler=(0,0,face); R.scale=(k,)*3
        flat=p.get('side',0)*.8+abs(p.get('lean',0))*.8*sx+p.get('pt',0); s.tilt.location=(0,0,0); a=flat; piv=V((0,0,.5))
        if spin: a+=spin[1]; piv=V((0,0,.8))
        TM=Matrix.Translation(piv)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-piv); s.tilt.matrix_local=TM; s.body.location=(0,0,bob)
        W=Matrix.LocRotScale(V((x,y,z)),Quaternion((0,0,1),face),V((k,k,k)))@TM@Matrix.Translation((0,0,bob)); M=Matrix.LocRotScale(V((x,y,z)),Quaternion((0,0,1),yaw),V((k,k,k))); s.M=W
        if s.sp.get('flipx'): sx=-sx
        s.body.scale=(1+.0*sx,1,1+.02*sin(bob*60)); s.head.rotation_euler=(0,p.get('tilt',0)*1.3+p.get('nod',0)*sx,0)
        nh=p.get('nohat',False); show=lambda o,v:setattr(o,'hide_render',not v)
        show(s.bf,not back); show(s.bb,back); vis=(s.hbn if nh else s.hb) if back else (s.hn if nh else s.hf)
        for o in{s.hf,s.hb,s.hn,s.hbn}: show(o,o is vis)
        lk=p.get('look',(0,0)); up=p.get('up',0); brow=p.get('brow',0); e=p.get('eyes') or('happy' if p.get('blink') else 'wide' if up>.35 else 'lid' if brow>.5 else 'dot'); tx=clamp(sx*.12+(p.get('turn',0))*.12,-.11,.11); s.face.location=(tx,-.045,.26+.03*lk[1]-p.get('nod',0)*.1*cos(rel))
        for n,q in s.eyes.items(): [show(o,n==e and not back) for o in q]
        for i,o in enumerate(s.pup): show(o,e=='wide' and not back); o.location=((-1,1)[i]*.115+.028*clamp(lk[0]+sx*.8,-1,1),-.006,.03+.022*lk[1])
        for i,o in enumerate(s.br): show(o,not back); o.location.z=.135+.045*min(up,1.3)-.015*brow; o.rotation_euler=(0,(1 if i==0 else -1)*(.4*brow-.18*up),0)
        m=p.get('mouth','smile'); [show(o,n==m and not back) for n,o in s.mth.items()]
        if s.mou: show(s.mou,not back)
        if s.gla: show(s.gla,not back)
        [show(o,not back) for o in s.blu]
        sk=s.sp.get('skirt'); L=p.get('legs',((0,0),(0,0))); sit=L[0][0]>1.2
        for i,(sw,be) in enumerate(L):
            w=(-1,1)[i]*.1; hem=.12 if sk else .42; f=.5 if sk else .42; lift=max(0,-be)*.1*(1 if abs(sx)>.4 else 1.6); dx=sin(sw)*f*sx*(.55 if sk else 1); foot=V((w*.9+dx,.01,.03+lift+(1-cos(sw))*.12)); hp=V((w,.02,hem+.1)); kn=(hp+foot)/2+V((.05*sx*(1 if sw>0 else .4),0,.02)); PT=[W@q for q in(hp,hp*.6+kn*.4,kn*.6+foot*.4,foot)]; o,u=s.legs[i]; u(PT); s.shoe[i].location=W@(foot+V((.035*(sx if abs(sx)>.3 else (-1,1)[i]*.5),-.02,0))); s.shoe[i].rotation_euler=(0,a,face); [show(q,not sit) for q in(o,s.shoe[i])]
        for i,ky in enumerate(('armL','armR')):
            sd=1 if i==0 else -1; q=p.get(ky,('k',.05*sd,.2,.16)); wx=sd if cos(rel)>=0 else -sd; wx=wx if abs(cos(rel))>.25 else sd*(1 if sx<0 else -1)*1.0; S=V((wx*.2,-.05,1.05)); L1=.33
            if q[0]=='k':
                _,sw,be,sp=q[:4]; s2=q[4] if len(q)>4 else sp*.7; f=lambda n,r:V((wx*sin(r)+sin(n)*cos(r)*sx,0,-cos(n)*cos(r)))*L1; E=S+f(sw,sp); hd=E+f(sw+be,s2)
            else:
                t=V(q[1]); t=t if q[0]=='w' else M@V((t[0],-t[1],t[2])); hd=W.inverted()@t; hd.y=min(hd.y,-.05); dd=hd-S; D=dd.length
                if D>.98: hd=S+dd*(.98/D)
                h2=V((wx*.5,0,-1)); E=(S+hd)/2+h2.normalized()*math.sqrt(max(.33**2-(D/2)**2,.0012))
            E.y=min(E.y,-.06); hd.y=min(hd.y,-.07); PT=[W@S,W@(S*.35+E*.65),W@(E*.7+hd*.3),W@hd]; o,u=s.arms[i]; u(PT); s.hands[i].location=W@hd; s.__dict__['hand'+'LR'[i]]=W@hd
def flush(cam):
    for q in ALL: q.flush(cam)
def phat(p,t,c,b):
    sp=dict(hatonly=t,hatc=c,band=b); i=key(sp); SPECS[i]=sp; quad(p,1.3,1.3,pmat(T(i+'_h')),(0,0,-.1))
kit.Puppet=Paper; kit.hat=phat
