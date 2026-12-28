"""All shots. Each build(at, screen) returns upd(t). Same timing as the approved film."""
from sets import *
import json
# ---------------- colour scenes ----------------
def title(at,SC):
    world('#41301f',.05); g,cr,ln=projector(); g.rotation_euler=(0,0,-pi/2); plane(None,20,20,mat('#5a3620',.35,tex=('plank','#2c180c',1)),(0,0,0),(0,0,0)); box(None,14,.2,8,mat('#3a1418',.8,tex=('damask','#4d1e22',2)),0,4,4)
    light('AREA','#ff9a40',45,(1.8,-2.2,2.8),(0,0,1.3),1.2); light('AREA','#6f8cff',30,(-2.4,.8,2.6),(0,0,1.4),1); K=beam((0,-.46,1.34),(0,-9,1.34),.06,2.6,'#ffdfa6',.5); lp=light('POINT','#ffe2a8',30,(0,-.75,1.34),size=.8); d=Dots(200,.006,glow('#ffe2b0',3))
    def upd(t):
        on=0 if t<.35 else ((.7 if sin(t*70)>0 else .1) if t<.7 else 1); K(.2*on); setglow(ln,.3+30*on); lp.data.energy=22*on; cr.rotation_euler=(0,t*9,0); at(.55*(1-ss(0,3.8,t)),-lerp(4.6,1.35,(t/4)**2),1.62-.28*ss(0,3.8,t),0,0,1.34,38,-.05,focus=lerp(4.2,1.,(t/4)**2),fst=2.)
        def f(i): z=.7+h(i)*4.5; a=h(i+99)*6.28+t*.15; r=.3*z*math.sqrt(h(i+44)); return (cos(a)*r,-z,1.34+sin(a)*r+.05*sin(t+i),.6+h(i+3)) if on else None
        d.upd(f)
    return upd
def street(at,SC):
    world('#8f9ce0',.5,'#0e1638','#c07a90',.55); light('SUN','#9db0ff',.9,(-6,-9,12),size=2)
    plane(None,60,40,mat('#7f87ab',.4,tex=('cobble','#3b3f60',3.2)),(0,-5,0),(0,0,0)); box(None,40,3.2,.16,mat('#e6ebfa',.7,bump=.4,bs=6),0,-1.2,.05,.05)
    st=mat('#d8c7b0',.75,tex=('brick','#b5a48c',(1.1,1.1,1.6),(pi/2,0,0))); s2=mat('#efe3cd',.6); rf=mat('#4b5578',.5); win=glow('#ffb84d',3.2); dk=mat('#2b2030',.4); sn=mat('#f4f7ff',.6,bump=.5,bs=7); red=mat('#7a2029',.35,bump=.04)
    box(None,11,3,8.2,st,0,2,4.1); box(None,11,2.6,2,rf,0,2.2,9.1)
    for z in(3.55,6,8.15): box(None,11.3,3.4,.22,s2,0,1.95,z)
    for z in(4.75,7.05):
        for i in range(-2,3):
            x=i*2; box(None,1.05,.12,1.78,s2,x,.48,z); box(None,.8,.1,1.5,win if (i*3+int(z))%4 else dk,x,.45,z,0); box(None,.05,.06,1.5,s2,x,.38,z); box(None,.8,.06,.05,s2,x,.38,z+.2); box(None,1.3,.4,.06,dk,x,.28,z-.95); [cyl(None,.014,.014,.35,dk,x-.6+k*.2,.12,z-.75,seg=8) for k in range(7)]; box(None,1.3,.04,.04,dk,x,.12,z-.57); box(None,1.2,.36,.07,sn,x,.28,z-.89,.03)
    for i in range(-2,3): box(None,.9,.9,1.1,s2,i*2,1.1,9); box(None,.6,.1,.75,win,i*2,.63,9,0); box(None,1.08,1.08,.13,sn,i*2,1.1,9.6,.05)
    box(None,10.4,.2,3.2,red,0,.42,1.7)
    for x in(-3.6,-2.05,2.05,3.6): box(None,1.3,.1,2,win,x,.3,1.75,0); box(None,.06,.1,2,red,x,.25,1.75); box(None,1.3,.1,.06,red,x,.25,2.1); box(None,1.45,.16,.5,red,x,.3,.5)
    D=[]
    for k in(-1,1): g=empty(None,(k*.75,.28,0)); box(g,.74,.07,2.5,red,-k*.37,0,1.3); box(g,.5,.08,1.5,win,-k*.37,0,1.6,0); sph(g,brass(),(-k*.66,-.07,1.2),.04); D.append(g)
    box(None,1.5,.05,2.5,glow('#ffd070',5),0,.33,1.3,0); box(None,5.6,.16,.8,dk,0,-.35,3.02); text(None,'GRAND  CAFÉ',.55,mat('#f0bf55',.25,.7,bump=0),(0,-.45,3.02),.03)
    for x in(-3.8,3.8): box(None,2.6,1.2,.06,mat('#f1e6d0',.7,tex=('stripe','#a8323a',(1.3,0,0))),x,-.25,2.95,.02,(.45,0,0))
    pb=empty(None,(1.5,-1.5,.95)); pb.rotation_euler=(-.1,0,-.2); box(pb,.96,.05,1.42,wood(),0,.03,0); box(pb,.86,.02,1.3,mat('#f0dfb4',.8),0,-.01,0); r2=mat('#8d2b27',.5,bump=0)
    for s,z,q in(('CINÉMATOGRAPHE',.47,.1),('LUMIÈRE',.3,.15),('1 FRANC',-.32,.13),('28 Décembre 1895',-.52,.075)): text(pb,s,q,r2,(0,-.025,z),.004,w=.78)
    box(pb,.5,.01,.34,mat('#2a2320'),0,-.025,-.01); sph(pb,glow('#fff3cf',1.5),(.1,-.03,-.01),(.13,.01,.13))
    for x in(-3.1,3.1):
        k=mat('#20243c',.35,.4); cyl(None,.09,.06,3.3,k,x,-2.9,1.65); cyl(None,.2,.16,.3,k,x,-2.9,.15); sph(None,glow('#ffdf9a',14),(x,-2.9,3.5),.2); cyl(None,.2,.03,.16,k,x,-2.9,3.75); light('POINT','#ffb55e',130,(x*.95,-3.3,3.4),size=1.5)
    light('AREA','#ffc070',160,(0,-1.6,3.2),(0,-1.6,0),2)
    # tower far away
    tw=mat('#3a3f78',1,bump=0); [cyl(None,a,b,c,tw,1.0,26,z,seg=4) for a,b,c,z in((2.6,1.1,8,8),(1.1,.4,8,16),(.4,.05,7,23))]
    sp=[dict(coat='#27335c',pants='#1d2233',hat='top',mou=2,tie='#bb3333',skin=SK[0]),dict(coat='#8c2f46',skirt='#6d2338',hat='bonnet',hatc='#d9b56a',band='#fff3dc',bun=1,skin=SK[2]),dict(coat='#5b4632',pants='#33302e',hat='bowler',mou=1,tie='#335577',skin=SK[1]),dict(coat='#2d5a55',skirt='#23433f',hat='bonnet',hatc='#7a3342',band='#f0d58a',bun=1,hair='#8a4a22',skin=SK[0]),dict(coat='#3a3f55',pants='#23252f',hat='cap',hatc='#54402c',kid=1,skin=SK[2])]; P=[Puppet(q,.72 if i==4 else 1) for i,q in enumerate(sp)]; fl=Dots(700,.022,glow('#ffffff',1.1))
    def upd(t):
        a=eio(t/3.2); b=ss(3.6,6,t); at(lerp(-1.6,0,a),-(lerp(12.5,9.6,a)-6.8*b*b),lerp(9.2,2.,a)-.25*b,lerp(.4,0,a),0,lerp(8.6,2.05,a)-.35*b,40,.05); o=ss(3,3.9,t); D[0].rotation_euler=(0,0,o*1.6); D[1].rotation_euler=(0,0,-o*1.6)
        for i,p in enumerate(P):
            sd=(-1,-1,1,1,1)[i]; u=t-(.2,0,.7,.35,1.4)[i]; x=sd*(5,5.7,5.2,6,5.6)[i]-sd*u*1.55; z=2+(0,.25,-.1,.2,.5)[i]; tn=0
            if sd*x<.55: k=.55-sd*x; x=sd*max(.12,.55-k*.35); z-=k*1.05; tn=clamp(k*3)
            if z<-.2: p.show(False); continue
            p.set(x,-z,.12,lerp(-sd*pi/2,-sd*pi,tn),{**walk(u*8.5+i,.42),'look':(0,.3)})
        fl.upd(lambda i:((h(i)-.5)*12+.35*sin(t*.8+i),-(-1+h(i+600)*11),(h(i+300)*12-t*(.8+.6*h(i+7)))%12,.5+h(i+5)))
    return upd
def _brothers():
    world('#ffd9b0',.25); light('SUN','#ffd6a0',.8,(-3,-6,6),size=2); light('AREA','#ffb060',130,(2.6,-2.2,3.6),(0,0,1.2),1.6); light('AREA','#ffc98a',90,(-3,-2.5,3.2),(-.4,0,1.2),1.6); salon()
    for x in(-2.7,0,2.7): arch(x,3.28,1.2,1.7,3.1)
    for x in(-1.35,1.35): cyl(None,.05,.03,.3,brass(),x,3.15,3.0); sph(None,glow('#ffdf9a',12),(x,3.05,3.25),.13); light('POINT','#ffb866',25,(x,2.8,3.3),size=1)
    potted(-2.0,2.2); potted(2.1,2.2); g,cr,ln=projector(); g.location=(.12,0,0); g.scale=(.92,)*3; K=beam((.54,0,1.235),(7,-1.4,1.5),.06,1.5,'#ffe6b4',.32); d=Dots(130,.006,glow('#ffe6bb',4)); setglow(ln,25)
    A=Puppet(dict(coat='#25232b',vest='#302d36',mou=2,mouc='#6b4a38',hair='#d2d4da',swept=1,glasses=1,cravat=1)); B=Puppet(dict(coat='#1f2027',vest='#2b2a31',mou=1,mouc='#5b4034',hair='#c6c9d1',curly=1,cravat=1))
    def act(t):
        w=t*7.5; q=.92*.18; cr.rotation_euler=(0,w,0); hx=.12+sin(w)*q; hz=.92*1.3+cos(w)*q; bx=-.62
        B.set(bx,-.22,0,.95,{'armL':('w',(hx,-.27,hz)),'armR':('k',-.1,.3,.16),'lean':-.0,'tilt':.05*sin(w*.5),'turn':-.35,'mouth':'laugh' if t>3 else 'smile','look':(.6,-.1),'blink':(t%2.3)<.12,'bob':.008*sin(w),'legs':((.12,0),(-.12,0))})
        v=ss(3.1,3.6,t); A.set(.98,.5,0,-.45,{'armR':('k',lerp(.3,.2,v),lerp(1.2,.3,v),lerp(.15,2.5+.25*sin(t*9),v)),'armL':('k',-.1,.3,.16),'mouth':'laugh' if v>.5 else 'smile','tilt':.05*sin(t*1.7),'blink':((t+1.1)%2.7)<.12,'up':v,'look':(-.3,0)})
        K(.3+.04*sin(t*40)); d.upd(lambda i:(.55+6.4*h(i),-1.4*h(i)+cos(h(i+9)*6.3+t*.2)*(.05+1.45*h(i))*h(i+3),1.24+.26*h(i)+sin(h(i+9)*6.3+t*.2)*(.05+1.45*h(i))*h(i+3)))
    return A,B,act
def brothers(at,SC):
    A,B,act=_brothers()
    def upd(t): k=ss(0,6,t); act(t); at(lerp(-1.3,.8,k),-lerp(7.4,6.3,k),1.65,.1,0,1.42,38,.065,focus=lerp(7.2,6.2,k),fst=1.4)
    upd.tags=lambda:{'ലൂയിസ്':tuple(V(B.root.location)+V((0,0,1.98))),'അഗസ്തെ':tuple(V(A.root.location)+V((0,0,1.98)))}
    return upd
def finaleA(at,SC):
    A,B,act=_brothers()
    def upd(t): act(3.2+t*.6); A.show(False); k=ss(0,3.3,t); at(lerp(3.6,2.3,k),-lerp(2.6,1.25,k),lerp(1.75,1.5,k),.05,0,1.36,38,.055,focus=lerp(3.6,2.1,k),fst=2.)
    return upd
def strip(at,SC):
    world('#3a2a4a',.15); N=30; Rr=1.75; fw=1.12; hh=1.12; turn=N*fw/(2*pi*Rr); M=600; r=empty()
    def f(b):
        u=b.loops.layers.uv.new('UVMap'); rows=[]
        for i in range(M+1): q=i/M; a=q*turn*2*pi; z=3.2-q*turn*1.42; rows.append((b.verts.new((sin(a)*Rr,-cos(a)*Rr,z+hh/2)),b.verts.new((sin(a)*Rr,-cos(a)*Rr,z-hh/2)),q*N/10))
        for a,c in zip(rows,rows[1:]):
            fc=b.faces.new((a[1],c[1],c[0],a[0]))
            for l,t in zip(fc.loops,((a[2],0),(c[2],0),(c[2],1),(a[2],1))): l[u].uv=t
    m=imgmat(ROOT+'/tex/strip.png',1.); n=m.node_tree.nodes; l=m.node_tree.links; gm=n.new('ShaderNodeNewGeometry'); mr=n.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1.05; mr.inputs[4].default_value=.16; l.new(gm.outputs['Backfacing'],mr.inputs[0]); l.new(mr.outputs[0],n['Emission'].inputs[1]); gl=n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.22; gl.inputs[0].default_value=(.5,.5,.5,1); ad=n.new('ShaderNodeAddShader'); o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0]; l.new(n['Emission'].outputs[0],ad.inputs[0]); l.new(gl.outputs[0],ad.inputs[1]); l.new(ad.outputs[0],o.inputs[0]); s=obj(bm_me(None,f),m,(0,0,0),r)
    cyl(None,.05,.05,9,glow('#ffc870',14),0,0,1); light('POINT','#ffb860',120,(0,0,1.6),size=2); light('AREA','#8fa8ff',120,(-5,-5,5),(0,0,1),2); light('AREA','#ffd9a0',90,(5,-6,3),(0,0,1),1.5); d=Dots(260,.012,glow('#ffd9a0',3))
    def upd(t):
        a=eio(t/3.4); r.rotation_euler=(0,0,-t*1.15-1.2+.6*sin(t*.8)); r.location=(0,0,lerp(-.2,.9,t/6)); at(lerp(.6,0,a),-lerp(3.9,8.4,a),lerp(2.3,2.1,a),0,0,lerp(2.1,1.5,a),40,.05,roll=lerp(-.12,.05,t/6)); d.upd(lambda i:(cos(h(i)*6.3+t*.2)*(2+3*h(i+5)),sin(h(i)*6.3+t*.2)*(2+3*h(i+5)),-3+h(i+9)*9+.2*sin(t+i)))
    return upd
def intro(at,SC):
    P,S,sm,sit=hall(False,SC('factory',0)); K=beam((0,-7.5,4.3),(0,SCR['y'],SCR['z']),.05,2.0,'#ffe9c4',.07)
    def upd(t): setimg(sm,SC('factory',t)); k=eio(t/2.2); d=SCR['h']/2/math.tan(math.radians(19)); setglow(sm,1.); K(.07*(1-k)); at(0,-lerp(7.4,d-SCR['y'],k),lerp(2.7,SCR['z'],k),0,SCR['y'],lerp(2.4,SCR['z'],k)); [sit(i,t) for i in range(15)]
    return upd
def trainhall(at,SC):
    P,S,sm,sit=hall(False,SC('train',0)); Y=SCR['y']; g,anim,pf=loco(None,True); g.scale=(.92,)*3; K=beam((0,-7.5,4.3),(0,Y,SCR['z']),.05,2.0,'#ffe9c4',.07)
    # hide everything of the engine behind the screen
    ms={m for o in list(g.children_recursive)+pf for sl in o.material_slots for m in [sl.material]}; rep={}
    for m in ms:
        c=m.copy(); rep[m]=c; n=c.node_tree.nodes; l=c.node_tree.links; o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0]; s=o.inputs[0].links[0].from_socket; ge=n.new('ShaderNodeNewGeometry'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Position'],sx.inputs[0]); gt=n.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=Y-.02; l.new(sx.outputs[1],gt.inputs[0]); mx=n.new('ShaderNodeMixShader'); t=n.new('ShaderNodeBsdfTransparent'); l.new(gt.outputs[0],mx.inputs[0]); l.new(s,mx.inputs[1]); l.new(t.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
    for o in list(g.children_recursive)+pf:
        for sl in o.material_slots: sl.material=rep.get(sl.material,sl.material)
    EN=list(g.children_recursive)+pf; tm=mat('#f3ead6',.8); torn=[box(None,.3+.4*h(i),.01,.2+.3*h(i+4),tm,0,0,-20,0) for i in range(26)]; hl=light('AREA','#fff2c0',0,(0,3,1.4),(0,-8,1),1.2)
    red=glow('#e0301f',1.3); X=[box(None,1,.03,.16,red,0,Y-.06,-20,.02,(0,a,0)) for a in(.62,-.62)]; st={'img':None,'v':None}
    def upd(t):
        u=t if t<4.35 else 4.35 if t<5.45 else 4.35*(1-eio((t-5.45)/1.3)) if t<6.75 else 0; ap=clamp((u-2.7)/1.65); z=lerp(-7,.7,ap**.85); out=ap>0
        if out!=st['v']: st['v']=out; [setattr(o,'hide_render',not out) for o in EN]
        if out: g.location=(0,-z,-.15); anim(u*1.4); hl.location=(0,-z-.5,1.3); 
        hl.data.energy=120*ap if out else 0; sh=.05*ap if out and t<4.35 else 0; at(sin(t*61)*sh,-lerp(8.2,8.9,ap),lerp(2.9,2.5,ap)+sin(t*47)*sh,0,3,lerp(2.35,2.1,ap),40,.055)
        for i,p in enumerate(P):
            x,y0=S[i]; r=u-2.35-.22*h(i)
            if r<=0: sit(i,t,t>6.8); continue
            sd=1 if x>=0 else -1; q=max(0,r-.3); v=2.2+1.1*h(i+4); tr=clamp(r/.3); yaw=lerp(pi*sd,sd*.35,tr)
            p.set(x+sd*q*(.75+.75*h(i+8)),y0-.45*tr-q*v,lerp(-.2,0,clamp(r/.25))+.35*max(0,sin(clamp(r/.35)*pi)),yaw,{**walk(u*17+i,.7,False),'armL':('k',.2,.2,2.45+.3*sin(u*22+i)),'armR':('k',.2,.2,2.45+.3*sin(u*20+i)),'mouth':'o','up':1.4,'nohat':i%4==0,'lean':-.1})
        for i,m in enumerate(torn):
            q=u-2.72
            if q>0: a=h(i)*6.28; m.location=(cos(a)*(1.1+q*2.6*h(i+3)),Y-.1-q*(3+4*h(i+7)),SCR['z']+sin(a)*(1+q*2)-2.5*q*q+q); m.rotation_euler=(q*7*h(i),q*5*h(i+2),q*6)
            else: m.location=(0,0,-20)
        if t>6.75:
            if st['img']!='c': st['img']='c'; setimg(sm,ROOT+'/tex/card.png')
            z2=eio((t-6.8)/1.4); at(0,-lerp(8.2,6.3,z2),lerp(2.9,2.75,z2),0,3,2.35,40,.055)
            for o,t0,a in zip(X,(7.7,7.95),(.62,-.62)): e=max(.001,back((t-t0)/.35)) if t>t0 else 0; o.location=(0,Y-.06,1.76) if e else (0,0,-20); o.scale=(1.95*max(e,.001),1,1)
        else: st['img']='f'; setimg(sm,SC('train',min(u*1.06,2.95))); setglow(sm,.8)
        K(.07)
    return upd
def bombay(at,SC):
    world('#ffe6bd',.55,'#e06a34','#ffe3a6',.6); light('SUN','#ffc981',3.6,(-7,-8,8),size=1.2); plane(None,60,40,mat('#d9a066',.9,bump=.5,bs=4),(0,-5,0),(0,0,0)); sph(None,glow('#fff0b8',3.5),(5.2,16,13.2),2.6)
    ir=mat('#8a3f2e',.4,.2,bump=.05); wl=mat('#f3dcb0',.8,tex=('brick','#d9bd88',(.8,.8,1.6),(pi/2,0,0))); win=mat('#2f6a6c',.35,bump=.05); rl=mat('#38605c',.4,.3); box(None,9.6,3,10,wl,0,2.6,5); box(None,10.4,4.4,.3,ir,0,2,10.1)
    for f in range(4):
        z=f*2.5; box(None,10.2,1.5,.16,ir,0,.5,z+2.45)
        for i in range(7):
            x=-4.8+i*1.6; cyl(None,.09,.07,2.4,ir,x,-.15,z+1.25)
            if i<6:
                q=torus(None,.72,.05,ir,(x+.8,-.15,z+1.65),(pi/2,0,0),.5)
                if f or i not in(2,3):
                    box(None,.95,.08,1.75,mat('#fff3d6',.6),x+.8,1.1,z+1.1); [box(None,.38,.1,1.6,win,x+.8+k*.2,1.05,z+1.1) for k in(-1,1)]; [box(None,.32,.02,.025,mat('#245254',.4),x+.8+k*.2,.99,z+.5+j*.15,.004) for k in(-1,1) for j in range(9)]
        if f: box(None,9.8,.06,.06,rl,0,-.2,z+.78); [cyl(None,.014,.014,.7,rl,-4.8+k*.223,-.2,z+.42,seg=8) for k in range(44)]
    box(None,2.6,.1,2.2,glow('#ffe2a0',3.2),0,1.04,1.1,0); box(None,5.2,.1,.72,mat('#3b1d1a',.4),0,-.32,2.78); text(None,'WATSON’S HOTEL',.48,mat('#f3c45e',.25,.7,bump=0),(0,-.4,2.78),.03,w=4.7)
    pb=empty(None,(-1.95,-1.3,1.02)); pb.rotation_euler=(-.08,0,.2); box(pb,1.08,.05,1.52,wood(),0,.03,0); box(pb,.96,.02,1.4,mat('#f6e7be',.8),0,-.01,0); a=mat('#1f4d4f',.5,bump=0); b=mat('#b3402e',.5,bump=0)
    for s,z,q,m in(('THE',.56,.09,a),('CINEMATOGRAPHE',.42,.1,a),('Living',.24,.1,b),('Photographic',.12,.1,b),('Pictures',0,.1,b),('7 JULY 1896',-.42,.1,b),('ONE RUPEE',-.56,.1,a)): text(pb,s,q,m,(0,-.025,z),.004,w=.84)
    box(pb,.5,.01,.24,a,0,-.025,-.2); palm(-4.2,-1.6,1.5); palm(4.3,-.9,1.75); palm(6.2,1.5,2.); light('AREA','#ffd9a0',120,(0,-3.5,3.4),(0,-1.5,.8),3)
    k=('#a86c43','#8f5a38','#c08552'); sp=[dict(coat='#f5efe0',plain=1,skirt='#fffaf0',dhoti=1,hat='turban',hatc='#c8372f',band='#ffd76a',mou=2,hair='#14100e',skin=k[0]),dict(coat='#c2334d',sari='#f0a52e',skirt='#f0a52e',veil='#f0a52e',plain=1,bun=1,hair='#14100e',skin=k[2]),dict(coat='#3e6f8f',pants='#f2ead8',plain=1,hat='turban',hatc='#f3c54a',band='#c8372f',beard=1,mou=1,hair='#14100e',skin=k[1]),dict(coat='#efe4cc',pants='#efe4cc',hat='straw',hatc='#f0dfb0',band='#2d4a6a',mou=1,tie='#2d4a6a',hair='#8a5a30',skin='#eebf9a'),dict(coat='#2f7d5b',sari='#d9477a',skirt='#d9477a',veil='#d9477a',plain=1,bun=1,hair='#14100e',skin=k[0]),dict(coat='#e8a23a',pants='#f5efe0',plain=1,kid=1,hair='#14100e',skin=k[1])]; P=[Puppet(q,.72 if i==5 else 1) for i,q in enumerate(sp)]; E=[(-.78,2.4),(-.12,1.5),(.72,2.3),(1.5,1.7),(-1.25,1.2),(.12,3.1)]; cf=[Dots(60,.035,mat(c,.5,bump=0)) for c in('#e2483d','#ffd24a','#ff8a2a','#fff6dc','#2f9a8a')]
    def upd(t):
        a=eio(t/3); b=ss(4.6,8,t); at(lerp(2.2,0,a),-(lerp(16.5,13.6,a)-1.2*b),lerp(10.5,2.1,a),lerp(.8,0,a),0,lerp(10.2,2.3,a)-.2*b,40,.045)
        for i,p in enumerate(P):
            sd=1 if i%2 else -1; u=(t-.6-.2*i)/2.6; ex,ez=E[i]; c=clamp(u); x=lerp(sd*6,ex,c); am=t>5+.08*i; w=ss(1,1.15,u)
            if u<1: q=walk(t*9+i,.42)
            elif am: q={'armL':('k',.15,.15,2.5+.25*sin(t*13+i)),'armR':('k',.15,.15,2.5+.25*sin(t*12+i)),'mouth':'laugh','up':1,'bob':abs(sin(t*9+i))*.08,'side':.05*sin(t*9+i)}
            else: q={'mouth':'o' if t>4 else 'smile','up':1 if t>4 else 0,'armL':('k',.35,1.3,.1) if i%2==0 else ('k',.05,.2,.16),'blink':((t+i*.6)%2.5)<.1,'look':(0,.3)}
            p.set(x,-ez,0,lerp(-sd*pi/2,(-.25 if ex>0 else .25),w),q)
        for j,d in enumerate(cf):
            def f(i,j=j):
                k=i*5+j; u=t-5.2
                if u<0: return None
                a=h(k)*6.3; v=2.2+3.2*h(k+3); return (cos(a)*v*.5*u,-(1.2+sin(a)*v*.35*u),max(.04,2.3+(4.5+2.6*h(k+8))*u*.8-2.3*u*u))
            d.upd(f)
    return upd
SEQ=('factory','garden','baby','blanket','sea'); TM=(2.4,4.4,.7,1.9,1.35)
def finaleB(at,SC):
    P,S,sm,sit=hall(True,SC('factory',2.4)); K=beam((0,-9,4.9),(0,SCR['y'],SCR['z']),.05,2.05,'#ffe9c4',.1); n=sm.node_tree.nodes; l=sm.node_tree.links; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; src=n['Emission'].inputs[0].links[0].from_socket; l.new(src,mx.inputs[6]); mx.inputs[7].default_value=(1,.97,.88,1); l.new(mx.outputs[2],n['Emission'].inputs[0])
    def upd(t): i=int(t/.62)%5; setimg(sm,SC(SEQ[i],TM[i]+(t%.62)*.9)); mx.inputs[0].default_value=ss(3.6,4.1,t); setglow(sm,1.2+2.5*ss(3.6,4.1,t)); k=ss(0,4.7,t); at(0,-lerp(3.6,9.2,k),lerp(2.7,3.3,k),0,6,lerp(2.55,2.6,k),40,.05); [sit(j,t) for j in range(15)]
    return upd
# ---------------- black & white films ----------------
def bwsky(a,b,k=.7): world('#ffffff',k,a,b,.5)
def factory(at,SC):
    bwsky(G(.8),G(.95)); light('SUN','#ffffff',3.2,(-5,-8,9)); plane(None,50,40,mat(G(.72),.8,tex=('cobble',G(.35),2.6)),(0,-5,0),(0,0,0)); w=mat(G(.68),.9,tex=('brick',G(.42),(1.2,1.2,2.2),(pi/2,0,0))); lt=mat(G(.9),.7)
    box(None,5,.6,6.4,w,-3.95,0,3.2); box(None,5,.6,6.4,w,3.95,0,3.2); box(None,3,.6,3.4,w,0,0,4.7); box(None,14,.9,.25,mat(G(.4)),0,0,6.45); [box(None,.28,.75,3.1,lt,x,0,1.5) for x in(-1.5,1.5)]; box(None,3.4,.8,.26,lt,0,0,3.1); box(None,3.1,.1,.55,mat(G(.12),.4),0,-.36,3.65); text(None,'USINE LUMIÈRE',.34,lt,(0,-.43,3.65),.02,w=2.85)
    for x in(-2.6,-4.6,2.6,4.6): box(None,1.1,.1,1.6,mat(G(.16),.2),x,-.3,3.6); box(None,1.3,.3,.12,lt,x,-.36,2.75); box(None,.06,.12,1.6,lt,x,-.34,3.6); box(None,1.1,.12,.06,lt,x,-.34,3.6)
    box(None,12,.2,6,mat(G(.2)),0,7,3); D=[]
    for k in(-1,1): g=empty(None,(k*1.35,-.32,0)); box(g,1.33,.1,2.92,mat(G(.5),.7,tex=('wood',G(.25),(9,9,1.5))),-k*.665,0,1.47); [box(g,1.3,.14,.12,mat(G(.2)),-k*.665,0,z) for z in(.5,2.4)]; D.append(g)
    P=[]
    for i in range(20): P.append(Puppet(dict(skirt=G(.2+.4*h(i)),coat=G(.5+.4*h(i+4)),hat='bonnet' if h(i+8)>.25 else '',bun=1,hatc=G(.75*h(i+2)+.1),band=G(.9*h(i+5)),skin=SK[i%3],hair=G(.12),apron=G(.93) if h(i+3)>.6 else None) if i%5<3 else dict(coat=G(.15+.35*h(i)),pants=G(.12+.3*h(i+1)),hat=('cap','bowler','straw')[i%3],hatc=G(.85) if i%3==2 else G(.15+.2*h(i)),mou=1+i%2,hair=G(.1),skin=SK[i%3],tie=G(.1)),.92+.12*h(i+20)))
    # dog
    dg=empty(); a,b=mat(G(.9),.7,bump=.4,bs=30),mat(G(.15),.7,bump=.4,bs=30); sph(dg,a,(0,0,.43),(.34,.15,.15)); sph(dg,b,(-.1,-.02,.5),(.16,.15,.1)); sph(dg,a,(.38,0,.64),(.16,.13,.13)); sph(dg,a,(.51,0,.6),(.09,.07,.06)); sph(dg,b,(.6,0,.63),.03); [sph(dg,b,(.33,y*.13,.63),(.06,.03,.12)) for y in(-1,1)]; [sph(dg,b,(.47,y*.08,.7),.022) for y in(-1,1)]; lg=[]; [lg.append((sph(dg,a,(0,0,0),(.045,.045,.17)),x,y,p)) for x,y,p in((-.22,-.08,0),(-.22,.08,3.1),(.22,-.08,2),(.22,.08,5))]; tl=sph(dg,b,(-.36,0,.6),(.03,.03,.14))
    def upd(t):
        at(.2-.02*t,-(10.4-.12*t),1.9,0,0,2.05,38,FS); o=eio((t+.6)/1.6); D[0].rotation_euler=(0,0,o*1.75); D[1].rotation_euler=(0,0,-o*1.75)
        for i,p in enumerate(P):
            t0=i*.3-1.4; u=t-t0; sd=1 if i%2 else -1; v=1.25+.4*h(i); pa=u*v
            if u<0: p.show(False); continue
            def pos(pa): ou=clamp((pa-2.2)/5); return lerp((h(i+30)-.5)*1.5,sd*(2.2+2.2*h(i+3)),ou*ou*(3-2*ou))+sd*max(0,pa-7)*.5,-2.4+pa*(.92-.1*ou)
            x,z=pos(pa); x2,z2=pos(pa+.1)
            if z>8: p.show(False); continue
            p.set(x,-z,0,math.atan2(x2-x,z2-z),{**walk(u*6.5*v/1.3+i,.45),'mouth':'laugh' if i%4==0 else 'smile','blink':((t+h(i)*3)%2.4)<.12,'turn':.25*sin(t+i)})
        u=max(0,t-1.2); vis=t>1.2; dg.location=(0,0,-30); dg.rotation_euler=(0,0,-.88); 
        for o,x,y,p in lg: s=sin(u*13+p)*.5; o.location=(x-sin(s)*.17,y,.34-.17*cos(s)); o.rotation_euler=(0,s,0)
        tl.rotation_euler=(.6*sin(u*20),-.5,0)
    return upd
def garden(at,SC):
    bwsky(G(.75),G(.97)); light('SUN','#ffffff',3.3,(5,-6,9)); plane(None,50,40,mat(G(.52),.95,bump=.9,bs=14),(0,0,0),(0,0,0)); q=plane(None,2.6,26,mat(G(.86),.9,bump=.5,bs=12),(1.1,0,.012),(0,0,-.12))
    for i in range(11): tree(-9+i*1.9,6.5+h(i)*3,1.4+.7*h(i+3),G(.24+.2*h(i)))
    hd=mat(G(.32),.8,bump=1,bs=12); [sph(None,hd,(-5+i*.42,3.6-.2*h(i+1),.5),(.5+.15*h(i),.45,.68)) for i in range(26)]; lf=mat(G(.3),.6,bump=.6); fw=mat(G(.97),.5)
    for i in range(17):
        x=-2.9+(i%6)*.34; y=-(.2+(i//6)*.45); [sph(None,lf,(x+.1*cos(k*1.6),y+.1*sin(k*1.6),.2+.12*k),(.15,.15,.12)) for k in range(4)]
        if i%2: [sph(None,fw,(x+.055*cos(k*1.257),y-.03,.76+.055*sin(k*1.257)),(.045,.03,.045)) for k in range(5)]; sph(None,mat(G(.3)),(x,y-.055,.76),.03)
    box(None,3.4,2,3.4,mat(G(.84)),4.9,6,1.7); cyl(None,2.9,.02,1.5,mat(G(.35)),4.9,6,4.1,(0,0,pi/4),4); box(None,.7,.1,1.1,mat(G(.2),.2),4.2,4.97,2.1)
    man=Puppet(dict(coat=G(.88),pants=G(.38),hat='straw',hatc=G(.93),band=G(.12),mou=2,hair=G(.14),apron=G(.5),plain=1,skin=SK[1])); boy=Puppet(dict(kid=1,coat=G(.26),pants=G(.58),hat='cap',hatc=G(.18),hair=G(.18),skin=SK[0]),.72)
    fh=empty(); hat(fh,'straw',G(.93),G(.12)); ho,hs=tube(mat(G(.12),.35,bump=0),.035,9); nz=cyl(None,.045,.03,.2,brass(),0,0,-9); W=Dots(700,.018,mat(G(1),.1,bump=0)); mx0=-.45; ST,RL=1.9,4.0
    def upd(t):
        cl=ss(2.2,3.6,t)*(1-ss(5.2,6.2,t)); at(.55-.55*cl,-lerp(9.0,5.7,cl),1.7,.15-.5*cl,0,1.35+.05*cl,38,FS); u=max(0,t-5.5); run=u>0; bk=t>6.65; mx=mx0; y=0; yaw=-.75
        if not run:
            if t<ST+.35: n=V((mx0-.5,-.42,1.02)); dr=V((-.8,-.35,.25)); p={'mouth':'smile','look':(-.4,-.5),'bob':sin(t*3)*.006,'nod':-.08}
            elif t<RL: k=ss(ST+.3,ST+1.1,t); n=V((mx0-.5,-.42,1.02)).lerp(V((mx0-.23,-.55,1.36)),k); dr=V((-.8,-.35,.25)).lerp(V((.35,.6,.12)),k); p={'mouth':'o' if k>.6 else 'flat','up':k,'nod':-.12*k,'tilt':.12*sin(t*3)*k,'brow':.4,'look':(0,-.6)}
            else: k=sin(t*38)*.02; n=V((mx0-.27+k,-.6,1.32)); dr=V((.35,.6,.12)); p={'mouth':'o','blink':1,'nohat':1,'up':1,'lean':.24,'nod':.2,'tilt':k*3,'armL':('k',.3,.5,1.9+k*8),'legs':((.3,-.1),(-.25,-.1))}
            p['armR']=('w',tuple(n))
            if 'armL' not in p: p['armL']=('w',tuple(n+V((.12,-.02,-.1))))
            man.set(mx,0,0,yaw,p)
        else:
            mx=3.6-(t-6.85)*4.3 if bk else mx0+u*u*2.4; y=-1.0 if bk else -.1; man.set(mx,y,0,-pi/2+.3 if bk else pi/2-.3,{**walk(u*13,.75,False),'armL':('k',1.5+.2*sin(u*20),.2,.2),'armR':('k',1.5-.2*sin(u*20),.2,.2),'mouth':'laugh' if 0 else 'flat','brow':1,'nohat':1,'lean':-.2})
        bx=lerp(2.9,1.0,eio(t/ST)) if t<ST else 1.0 if t<5.2 else 2.5-(t-6.75)*4.3 if bk else 1+(t-5.2)**2*2.2; on=ST-.15<=t<RL
        if t<ST-.15: b={**walk(t*7,.4),'mouth':'smile','lean':-.12}; by=-pi/2+.4
        elif t<5.2: by=-.55; b={'legs':((0,0),(.45*(1-ss(ST-.15,ST+.1,t))+.3,-.3)),'armL':('l',(.05,.3,1.25)),'mouth':'smile','up':1,'look':(-.7,.3)} if on else {'mouth':'laugh','blink':1,'bob':abs(sin(t*12))*.06,'nod':.15+.1*sin(t*16),'armL':('l',(.1,.25,.8)),'armR':('l',(-.1,.25,.8)),'tilt':.08*sin(t*16)}
        else: by=-pi/2+.3 if bk else pi/2-.3; b={**walk(t*17,.8,False),'mouth':'laugh','lean':-.18,'armL':('k',.2,.2,2.3+.3*sin(t*17)),'armR':('k',.2,.2,2.3-.3*sin(t*17))}
        boy.set(bx,-(1.3 if bk else .55),0,by,b)
        v=t-RL-.12
        if v>0: z=max(.02,2+3.6*v-4.9*v*v); a=min(v,1.35); fh.location=(mx0+.15+a*.9,-(.1+a*.6),z); fh.rotation_euler=(v*8,v*3,0) if z>.03 else (0,0,1)
        else: fh.location=(0,0,-30)
        gr=[V((1.05,-.6,.04)),V((2,-.9,.04)),V((3.4,-.2,.04)),V((6,.6,.04)),V((8,.6,.04))]
        if not run: d=dr.normalized(); hs([n+d*.02,n-d*.2+V((0,0,-.05)),V((mx0+.05,-.6,.5)),V((.2,-.6,.05))]+gr); nz.location=n+d*.1; nz.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        else: hs([V((-1.2,-.3,.04)),V((-.9,-.5,.04)),V((-.4,-.6,.04)),V((.3,-.4,.04))]+gr); nz.location=(-1.28,-.27,.04); nz.rotation_euler=(0,pi/2,2.6)
        def f(i):
            L=.75; k=math.floor((t-i/700*L)/L); b0=k*L+i/700*L; a=t-b0; r=(h(i+k*13)-.5,h(i*1.7+k)-.5,h(i*2.3+k)-.5)
            if -2<b0<ST: return (mx0-.68-a*(2.4+r[0]*.7),-(.5+a*(.5+r[2]*.9)),1.08+a*(1.7+r[1]*.6)-4.9*a*a,.5+h(i))
            if RL<b0<5.35:
                f0=V((mx0-.2,-.42,1.5))
                if a<.1: q=V((mx0-.24,-.52,1.33)).lerp(f0,a*10); return (q.x+r[0]*.05,q.y,q.z+r[1]*.05,.8)
                q=a-.1; return (f0.x+r[0]*3.4*q,f0.y-abs(r[2])*2.6*q,f0.z+(1.9+r[1]*3)*q-4.9*q*q,.6+h(i))
        W.upd(f)
    return upd
def baby(at,SC):
    bwsky(G(.7),G(.95),.6); light('SUN','#ffffff',3.2,(-4,-7,8)); plane(None,40,30,mat(G(.5),.95,bump=.9,bs=14),(0,0,0),(0,0,0)); [tree(-7+i*1.8,4+h(i)*2,1.35+.5*h(i),G(.26+.2*h(i+7))) for i in range(9)]; box(None,14,.3,4.2,mat(G(.76),.9,tex=('brick',G(.5),(1,1,2),(pi/2,0,0))),0,7.5,1)
    cl=mat(G(.96),.8,bump=.05); box(None,2.7,1.1,.06,cl,0,-.35,.86,.02)
    for ax in(0,1):
        n=26 if ax==0 else 11
        for i in range(n): L=2.62 if ax==0 else 1.02; q=(i+.5)/n-.5; [cyl(None,.095 if ax==0 else .09,.045,.55,cl,q*L if ax==0 else s*1.31,(-.35-.51) if ax==0 else -.35+q*L,.6,seg=12) for s in((1,) if ax==0 else(-1,1))]
    dk=mat(G(.16),.15,bump=0); w=mat(G(.92),.2,bump=0); lathed=lambda k,pr,m,x,y,z=.89:obj(lathe(k,pr),m,(x,y,z)); lathed('pot',[(.02,0),(.12,0),(.17,.08),(.16,.17),(.09,.24),(.02,.25)],w,-1.0,-.45); sph(None,w,(-1.0,-.45,1.16),.03); torus(None,.07,.014,w,(-1.19,-.45,1.02),(pi/2,0,0)); cup=[(.02,0),(.05,0),(.075,.05),(.08,.1),(.07,.1),(.02,.02)]; lathed('cup',cup,w,.72,-.55); lathed('sau',[(.02,0),(.1,.004),(.13,.02),(.02,.01)],w,.72,-.55,.885); lathed('bowl',[(.02,0),(.08,0),(.16,.08),(.17,.1),(.15,.09),(.02,.03)],w,.06,-.62); sph(None,mat(G(.75)),(.06,-.62,.955),(.13,.13,.03)); lathed('bot',[(.02,0),(.07,0),(.07,.28),(.03,.38),(.03,.5),(.02,.5)],dk,1.18,-.3)
    f=Puppet(dict(coat=G(.62),pants=G(.3),mou=2,hair=G(.12),tie=G(.08),skin=SK[0])); m=Puppet(dict(coat=G(.9),skirt=G(.8),bun=1,hair=G(.16),plain=1,skin=SK[2])); b=Puppet(dict(kid=1,coat=G(.97),plain=1,hair=G(.72),skin=SK[2]),.62); sp=empty(); si=mat(G(.8),.2,.9,bump=0); sph(sp,si,(.17,0,.01),(.045,.03,.014)); c=cyl(sp,.009,.009,.18,si,.05,0,0,(0,pi/2,0)); tc=obj(lathe('cup',cup),w)
    def upd(t):
        at(.1,-lerp(6.7,5.9,ss(0,4,t)),1.75,0,0,1.35,38,FS); c=(t%1.9)/1.9; go=eio(c/.4) if c<.4 else 1 if c<.6 else 1-eio((c-.6)/.4); op=.28<c<.55; H=V((-.4,-.62,1.02)).lerp(V((-.2,-.38,1.3)),go)
        f.set(-.74,.05,-.05,.75,{'armL':('w',tuple(H)),'armR':('l',(-.12,.36,.98)),'lean':-.05,'mouth':'o' if op else 'smile','up':go,'blink':(t%2.1)<.1,'look':(.5,-.3),'turn':.2}); sp.location=H+V((.03,-.02,.02)); sp.rotation_euler=(0,-.1,.3)
        b.set(.05,.02,.42,-.35,{'armL':('l',(.2,.28,.82+.12*abs(sin(t*9)))),'armR':('l',(-.2,.28,.82+.12*abs(cos(t*9)))),'mouth':'o' if op else ('smile' if sin(t*22)>0 else 'flat') if c>=.55 else 'laugh','look':(-.5,0),'tilt':sin(t*4)*.08})
        k=ss(1.6,2.1,t)*(1-ss(2.9,3.3,t)); T=V((.5,-.5,1.04)).lerp(V((.62,-.36,1.3)),k); m.set(.86,.05,-.05,-.75,{'armR':('w',tuple(T)),'armL':('l',(.12,.36,.98)),'mouth':'smile','tilt':.06*sin(t*2),'blink':((t+1)%2.3)<.1,'look':(-.5,-.2),'turn':-.2}); tc.location=T+V((-.03,-.03,.03)); tc.rotation_euler=(0,-.5*k,0)
    return upd
def blanket(at,SC):
    bwsky(G(.72),G(.95)); light('SUN','#ffffff',3.3,(-4,-6,10)); plane(None,50,40,mat(G(.66),.95,bump=.8,bs=10),(0,0,0),(0,0,0)); box(None,18,.3,2.4,mat(G(.8),.9,tex=('brick',G(.5),(1,1,2),(pi/2,0,0))),0,6,1.2); box(None,18,.5,.2,mat(G(.45)),0,6,2.4); [tree(-8+i*2,8+h(i)*2,1.9+.6*h(i),G(.26+.2*h(i))) for i in range(9)]
    g=Grid(1.9,1.5,30,24,mat(G(.93),.9,tex=('stripe',G(.4),(3.3,0,0))),(.35,-.2,0)); sm=g.o.modifiers.new('s','SOLIDIFY'); sm.thickness=.03; Pm=[((-.78,-.62,1)),((1.48,-.62,-1)),((-.85,1.05,1)),((1.55,1.05,-1))]; M=[Puppet(dict(coat=G((.22,.4,.32,.16)[i]),pants=G((.75,.3,.8,.7)[i]),hat=('cap','bowler','cap','cap')[i],hatc=G(.14),mou=1+i%2,hair=G(.12),skin=SK[i%3],tie=G(.08))) for i in range(4)]; J=Puppet(dict(coat=G(.95),pants=G(.88),mou=2,hair=G(.1),plain=1,skin=SK[1])); HT=(1.45,2.45,3.3); by=.75
    def upd(t):
        at(.2,-lerp(9.6,8.7,t/4),2.1,.3,0,1.65,38,FS); dent=0; r=0
        if t<.8: u=t/.8; x,z=lerp(-3.6,-1.45,u),0; p={**walk(t*17,.8),'mouth':'smile','lean':-.15}; yaw=pi/2-.4
        elif t<1.45: u=(t-.8)/.65; x=lerp(-1.45,.35,u); z=lerp(0,by,u)+4.7*u*(1-u); r=u*pi*.5; yaw=pi/2-.4; p={'armL':('k',2.6,.2,.3),'armR':('k',2.3,.2,.3),'legs':((.4,-.8),(-.2,-.7)),'mouth':'o','up':1}
        else: k=0 if t<2.45 else 1 if t<3.3 else 2; dur,HH=(1,.85,.8)[k],(1.65,1.35,1.1)[k]; u=clamp((t-HT[k])/dur); q=.12; v=clamp((u-q)/(1-q)); x=.35; z=by+(-.35*sin(u/q*pi) if u<q else HH*4*v*(1-v)); dent=sin(u/q*pi) if u<q else (u-.96)*4 if u>.96 else 0; r=pi*.5+(v*pi*2 if k<2 else v*pi*1.5); yaw=pi/2-.4; p={'armL':('k',0,.4,1.6+sin(t*14)*.6),'armR':('k',0,.3,1.7-sin(t*14)*.6),'legs':((.6+.4*sin(t*11),-.8),(-.4-.4*sin(t*11),-.8)),'mouth':'laugh' if k else 'o','up':1}
        J.set(x,-.25,z+(.0 if t<1.45 else -.42),yaw,p,((0,1,0),r) if r else None)
        w=math.exp(-((t-1.45)%1)*4)*sin(t*26)*.05 if t>1.6 else 0; q=(1-(g.X/.95)**2)*(1-(g.Y/.75)**2); g.upd(by+.22-q*(.14+.42*dent)+q*w)
        for i,(m,(a,b,s)) in enumerate(zip(M,Pm)): e=dent; hx=.35-s*.93; hy=-.2-(b-.2)*.8; m.set(a,-b,0,s*(pi/2-.35 if b>0 else pi/2+.1),{'armL':('w',(hx,hy-.1*s,.98-.1*e)),'armR':('w',(hx,hy+.1*s,.98-.1*e)),'lean':.07+.1*e,'mouth':'laugh' if t>1.4 else 'smile','look':(0,1 if t>1.4 else 0),'nod':.2 if t>1.5 else 0,'bob':-.04*e,'legs':((.2,-.1),(-.25,0)),'turn':-s*.25})
    return upd
def sea(at,SC):
    bwsky(G(.6),G(.97),.6); light('SUN','#ffffff',3.6,(6,3,8)); light('AREA','#ffffff',300,(-2,-9,6),(0,0,1.5),5)
    m=mat(G(.2),.12,bump=0); n=m.node_tree.nodes; l=m.node_tree.links; a=n.new('ShaderNodeAttribute'); a.attribute_name='foam'; r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.035,.035,.035,1); r.color_ramp.elements[1].color=(.92,.92,.92,1); l.new(a.outputs['Fac'],r.inputs[0]); b=n['Principled BSDF']; l.new(r.outputs[0],b.inputs['Base Color']); l.new(a.outputs['Fac'],b.inputs['Roughness']); tx=n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=3.2; tx.inputs['Detail'].default_value=6; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.7,1.9,1); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],tx.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.09; l.new(tx.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); g=Grid(44,40,230,220,m,(0,6,0)); W,Yy=g.X,-(g.Y+6)
    wd=mat(G(.66),.8,tex=('plank',G(.4),1)); box(None,6.2,1,.13,wd,-3.75,0,1.45); dk=mat(G(.24),.8); [cyl(None,.08,.07,3,dk,-1.0-i*1.5,y,.1) for i in range(4) for y in(-.38,.38)]; lt=mat(G(.78)); [box(None,.05,.05,.85,lt,-1.4-i*1.5,.45,1.9) for i in range(4)]; box(None,6,.05,.05,lt,-4,.45,2.3); [cyl(None,4+3*h(i),.02,2+2*h(i+2),mat(G(.72),1),-14+i*7,24,.2,seg=9) for i in range(5)]
    P=[Puppet(dict(coat=G((.16,.85,.5,.3)[i]),pants=G((.16,.85,.5,.3)[i]),plain=1,mou=i%2,hair=G(.1+.08*i),skin=SK[i%3],kid=i==2,**({'sleeve':SK[0]} if i%2 else {})),.75 if i==2 else 1) for i in range(4)]; wv=lambda x,z,t:.07*np.sin(x*1.1+t*2.1+z*.4)+.09*np.sin(z*2.3+t*2.9+x*.5)+.045*np.sin(x*3.7-t*3.3+z*2.9); LX=1.15; D0=(-.55,.5,1.55,2.6); d=Dots(420,.028,mat(G(1),.2,bump=0))
    def upd(t):
        mp.inputs['Location'].default_value=(t*.25,-t*.5,t*.2); at(.45,-(9.3-.15*t),2.1,.15,0,1.75,38,FS); r=np.maximum(0,np.sin(Yy*1.15-t*1.9+np.sin(W*.5)*.7))**10; y=wv(W,Yy,t); br=np.clip(.35+.65*np.sin(W*2.3+Yy+np.sin(W*5.1)+np.sin(W*11+Yy*7)*.4),0,1); g.upd(y+.2*r,np.clip(.85*r*br+np.clip(y-.13,0,1)*2,0,1))
        for i,p in enumerate(P):
            u=t-D0[i]; k=p.k
            if 1.4<u<2: p.show(False); continue
            if u>=2: p.set(LX+.3+(i-1.5)*.6+.25*(u-2),-(.7+.3*i),-1.12*k+float(wv(LX,0,t))+.12*sin(t*3),-.3,{'armL':('k',0,.2,2.6+.3*sin(t*9)),'armR':('k',0,.2,1.9),'mouth':'laugh','up':1}); continue
            if u<.55: p.set(lerp(-4.2,-.85,(u+.9)/1.45),0,1.54,pi/2-.35,{**walk(u*15+i,.7),'lean':-.12})
            else: v=(u-.55)/.85; p.set(lerp(-.85,LX,v),0,1.54+1.75*v-3.5*v*v,pi/2-.35,{'armL':('k',2.9,.1,.1),'armR':('k',2.9,.1,.1),'legs':((-.05,-.1),(.05,-.1)),'mouth':'o','up':1},((0,1,0),ss(0,1,v)*2.4))
        def f(i):
            u=t-(D0[i%4]+1.35); a,b,c=h(i)-.5,h(i+500),h(i+900)-.5
            if u<0 or u>1.1: return None
            z=u*(2+3.4*b)-4.9*u*u; return None if z<-.1 else (LX+a*2.3*u+a*.3,-(.1+c*2.2*u),z,.6+h(i+7))
        d.upd(f)
    return upd
def train(at,SC):
    bwsky(G(.78),G(.97)); light('SUN','#ffffff',3.3,(6,-5,10)); plane(None,60,90,mat(G(.6),.95,bump=.9,bs=16),(0,20,-.02),(0,0,0)); sl=mat(G(.28),.9); [box(None,2.5,.26,.08,sl,0,-4+i*.75,.02) for i in range(60)]; [box(None,.08,60,.13,mat(G(.8),.25,.9,bump=0),x,24,.1) for x in(-.75,.75)]; box(None,3.6,60,.7,mat(G(.8),.85,tex=('cobble',G(.5),2)),3.4,22,.1); box(None,2.6,14,3,mat(G(.76),.9,tex=('brick',G(.5),(1,1,2),(pi/2,0,pi/2))),5.6,14,1.9); box(None,4.4,14.6,.16,mat(G(.28)),5,14,3.6); [cyl(None,.07,.07,3,mat(G(.25)),3.4,8+i*3,2) for i in range(5)]; [tree(-4.5-h(i)*3,3+i*5,1.6+.6*h(i),G(.26+.2*h(i))) for i in range(8)]
    g,anim,pf=loco(None,True); cars=[]
    for i in range(3): c=empty(); box(c,2.1,4.6,1.9,mat(G(.4),.5),0,0,1.9); box(c,2.3,4.8,.14,mat(G(.2)),0,0,2.95); [box(c,2.14,.7,.7,mat(G(.85),.3),0,-1.7+k*1.13,2.2) for k in range(4)]; cars.append(c)
    P=[Puppet(dict(skirt=G(.3+.1*i),coat=G(.8),hat='bonnet',hatc=G(.85),band=G(.3),bun=1,skin=SK[i%3],hair=G(.12)) if i%2 else dict(coat=G(.18+.08*i),pants=G(.28),hat=('top','','bowler','','cap')[i],hatc=G(.1),mou=2,skin=SK[i%3],hair=G(.12))) for i in range(5)]
    def upd(t):
        at(1.35,-6.2,2.0,-.1,8,2.0,40,FS); z=lerp(-46,3.4,clamp(t/3.4)**1.35); g.location=(0,-z,0); anim(t); [setattr(c,'location',(0,-(z-7.9-i*5),0)) for i,c in enumerate(cars)]
        for i,p in enumerate(P): p.set(2.35+.55*(i%2),1.5+i*2.1,.45,-pi/2+1.0,{'armR':('k',.3,.3,2.3+.3*sin(t*6)) if i%2==0 else ('k',.1,.2,.16),'mouth':'smile'})
    return upd
