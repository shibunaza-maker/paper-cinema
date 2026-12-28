"""Props shared by the scenes."""
from kit import *
import kit
def wood(a='#8a532b',b='#54301a',s=(3,3,22)): return mat(a,.45,tex=('wood',b,s))
def brass(): return mat('#d9a441',.28,.85,bump=.03)
def projector(p=None):
    """lens along +x, crank on the camera side (-y)"""
    g=empty(p); w=wood('#8a532b','#54301a',(3,3,16)); b=brass(); k=mat('#26211f',.4)
    box(g,.46,.3,.5,w,0,0,1.32); box(g,.5,.34,.04,b,0,0,1.58,.01); box(g,.5,.34,.04,b,0,0,1.06,.01); box(g,.26,.2,.24,w,0,0,1.72); box(g,.28,.22,.03,b,0,0,1.85,.008)
    X=(0,pi/2,0); cyl(g,.085,.075,.18,b,.31,0,1.34,X); cyl(g,.095,.095,.05,b,.41,0,1.34,X); g['x']=1
    lens=glow('#fff3cf',9); cyl(g,.07,.07,.02,lens,.437,0,1.34,X); 
    box(g,.4,.32,.56,k,-.62,0,1.36); cyl(g,.07,.07,.26,k,-.62,0,1.76); cyl(g,.09,.12,.06,k,-.62,0,1.92); box(g,.18,.12,.1,k,-.32,0,1.34); v=glow('#ffb347',5)
    for i in range(3): box(g,.12,.01,.03,v,-.62,-.166,1.29+i*.08,0)
    cr=empty(g,(0,-.17,1.3)); cyl(cr,.05,.05,.04,b,0,0,0,(pi/2,0,0)); box(cr,.035,.02,.2,b,0,-.03,.09,.006); cyl(cr,.028,.028,.12,w,0,-.09,.18,(pi/2,0,0))
    box(g,1.25,.46,.06,wood('#5d3820','#3c2212'),-.25,0,1.0)
    for x in(-.75,.28):
        for y in(-.18,.18): cyl(g,.025,.035,1,w,x,y,.5)
    return g,cr,lens
def loco(p=None,grey=False):
    """front at y=0, body extends to +y (away from camera)"""
    g=empty(p); f=lambda c,v,**k:mat(G(v) if grey else c,**k); k=f('#24262b',.16,rough=.3,metal=.5,bump=.05); d=f('#15151a',.08,rough=.35); w=f('#d8cfae',.75,rough=.3,metal=.6,bump=0); r=f('#a3271f',.33,rough=.4); X=(pi/2,0,0); Y=(0,pi/2,0)
    cyl(g,.78,.78,3.6,k,0,2.1,2.05,X,48); cyl(g,.8,.8,.14,d,0,.3,2.05,X,48); cyl(g,.62,.66,.08,k,0,.2,2.05,X,48); cyl(g,.09,.09,.1,w,0,.13,2.05,X); box(g,.8,.04,.05,w,0,.13,2.05)
    for i in range(14): a=i/14*2*pi; sph(g,w,(cos(a)*.72,.22,2.05+sin(a)*.72),.035)
    for y in(1.1,2.2,3.3): torus(g,.79,.025,w,(0,y,2.05),X)
    obj(lathe('chim',[(.2,2.75),(.22,3.1),(.27,3.6),(.35,3.68),(.35,3.78),(.27,3.8),(.24,3.5)]),d,(0,.75,0),g); cyl(g,.3,.26,.4,k,0,2,2.95); sph(g,w,(0,2,3.15),.27); cyl(g,.12,.16,.3,w,0,3,2.95)
    box(g,2.3,.2,.34,r,0,.02,1.0)
    for x in(-.78,.78): cyl(g,.09,.09,.34,k,x,-.2,1,X); cyl(g,.22,.22,.06,w,x,-.38,1,X)
    box(g,2,4.6,.14,k,0,2.4,1.15); box(g,1.9,1.3,1.9,r if not grey else k,0,4.4,2.4); box(g,2.15,1.6,.12,d,0,4.4,3.4); cb=glow('#ffd58a',2.2); lp=glow('#fff2c0',22)
    for x in(-.6,.6): box(g,.4,.02,.45,cb,x,3.74,2.95)
    for x in(-.55,.55): cyl(g,.17,.17,.22,w,x,0,1.42,X); cyl(g,.14,.14,.03,lp,x,-.125,1.42,X)
    wh=[]
    for x in(-.86,.86):
        for y in(1,2.3,3.6):
            o=empty(g,(x,y,.62)); torus(o,.55,.07,w,(0,0,0),Y); [box(o,.05,.06,1.05,r,0,0,0,.01,(i*pi/4,0,0)) for i in range(4)]; wh.append(o)
    pm=bpy.data.materials.new('puff'); pm.use_nodes=True; q=pm.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(.85,.82,.76,1); q.inputs['Roughness'].default_value=1; q.inputs['Emission Color'].default_value=(.8,.75,.68,1); q.inputs['Emission Strength'].default_value=.12
    pf=[sph(p,pm,(0,0,-50),.1) for _ in range(20)]
    def anim(t):
        for o in wh: o.rotation_euler=(t*7,0,0)
        for i,o in enumerate(pf):
            u=((t*.9+i/20)%1+1)%1; o.location=(g.location.x+sin(i*5)*.35*u,g.location.y+.75+u*4,3.85+u*1.9); s=(.12+u*.62)*min(1,(1-u)*2.4); o.scale=(s,s,s)
    return g,anim,pf
def tree(x,y,s=1,c='#4d7a3a'):
    g=empty(None,(x,y,0)); g.scale=(s,)*3; cyl(g,.15,.09,1.5,wood('#6b4a30','#3c2717',(6,6,2)) if c[1:3]!=c[3:5] else mat(G(.22)),0,0,.75); m=mat(c,.8,bump=.9,bs=9)
    for i in range(8): a=i*2.4; r=.5+.25*h(i+x); sph(g,m,(cos(a)*.5,sin(a)*.5,1.9+h(i*3)*.9),(r,r,r*.92))
def chair(x,y,c='#6b3324'):
    g=empty(None,(x,y,0)); m=wood(c,'#371610'); box(g,.52,.45,.07,m,0,0,.45); box(g,.52,.05,.1,m,0,-.22,1.0); box(g,.44,.04,.07,m,0,-.22,.78)
    for X in(-.23,.23): box(g,.05,.05,1.05,m,X,-.22,.52); box(g,.05,.05,.45,m,X,.2,.22)
def palm(x,y,s=1,z=0):
    g=empty(None,(x,y,z)); g.scale=(s,)*3; t=wood('#9a7850','#5e4427',(8,8,8)); [cyl(g,.13-.004*i,.1-.004*i,.52,t,sin(i*.12)*.5,0,.25+i*.5) for i in range(9)]; m=mat('#3f8a45',.5,bump=.1)
    def f(b):
        rows=[]
        for i in range(13):
            u=i/12; w=.26*sin(pi*min(1,u*.86+.1)); rows.append([b.verts.new((k*w,2.1*u,.45*u-1.25*u*u-.1*abs(k))) for k in(-1,-.5,0,.5,1)])
        for a,c in zip(rows,rows[1:]): [b.faces.new((a[j],a[j+1],c[j+1],c[j])) for j in range(4)]
    me=bm_me('palmleaf',f); L=[]
    for i in range(12): o=obj(me,m,(sin(.96)*.5+.03,0,4.5),g); o.rotation_euler=(.35*(i%2)-.05,0,i*2*pi/12); L.append(o)
    return g
def potted(x,y): cyl(None,.24,.32,.5,mat('#a5552c',.7),x,y,.25); cyl(None,.35,.35,.07,mat('#a5552c',.7),x,y,.5); palm(x,y,.42,.3)
def arch(x,y,z,w,ht):
    def f(q,ey):
        def g(b):
            pts=[]; B=lambda a,c,d,e:[tuple((1-t)**3*a[i]+3*(1-t)**2*t*c[i]+3*(1-t)*t*t*d[i]+t**3*e[i] for i in(0,1)) for t in [k/14 for k in range(15)]]
            pts=[(-w/2,0)]+B((-w/2,ht*.6),(-w*.62,ht*.85),(-w*.1,ht*.86),(0,ht))+B((0,ht),(w*.1,ht*.86),(w*.62,ht*.85),(w/2,ht*.6))[1:]+[(w/2,0)]
            v=[b.verts.new((a*q,0,c*q)) for a,c in pts]; fc=b.faces.new(v); r=bmesh.ops.extrude_face_region(b,geom=[fc]); bmesh.ops.translate(b,vec=(0,ey,0),verts=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
        return bm_me(None,g)
    obj(f(1.1,-.1),brass(),(x,y,z),None,False); obj(f(1,-.02),mat('#1d5254',.6,tex=('damask','#2a6d6c',4)),(x,y-.11,z+.02),None,False)
def salon(yw=3.4):
    box(None,30,.2,9,mat('#7a2630',.8,tex=('damask','#93373d',(1.9,1.9,1.9))),0,yw,4.5); box(None,30,.3,.95,wood('#6b3a20','#3a1c0e',(1,1,9)),0,yw-.1,.47); box(None,30,.4,.12,brass(),0,yw-.15,1)
    plane(None,34,24,mat('#9a5f36',.35,tex=('plank','#6a3a1e',1)),(0,0,0),(0,0,0))
MOOD={}
SCR=dict(z=2.75,y=6.,h=3.3)
def hall(modern=False,img=None):
    y=SCR['y']; world('#5b74c4' if modern else '#ffcf9c',.12 if modern else .22)
    if modern:
        box(None,16,.2,9,mat('#101a38',.8),0,y+.4,4); plane(None,24,30,mat('#161c38',.7),(0,0,0),(0,0,0)); g=glow('#7fa2ff',6)
        for k in(-1,1):
            for i in range(6): box(None,.12,1.2,5,mat('#1b2858',.7),k*4.6,y-1-i*2.2,2.5); sph(None,g,(k*4.5,y-1-i*2.2,.35),.05)
    else:
        salon(y+.4); c=mat('#a32a30',.75,bump=.1)
        for k in(-1,1):
            obj(lathe('curt',[(.42,0),(.4,1),(.36,3),(.42,6)],96,.2,18),c,(k*3.15,y+.1,0)); potted(k*3.0,y-1.0)
        obj(lathe('val',[(.38,-3.9),(.42,0),(.38,3.9)],96,.12,18),c,(0,y+.05,5.4)).rotation_euler=(0,pi/2,0); box(None,7.8,.5,.1,brass(),0,y-.1,4.95)
    w=SCR['h']*4/3; box(None,w+.3,.08,SCR['h']+.3,mat('#05070d') if modern else brass(),0,y+.1,SCR['z']); sm=imgmat(img,1.,bw=True); plane(None,w,SCR['h'],sm,(0,y,SCR['z']))
    light('AREA','#fff1d6',55 if modern else 45,(0,y-.3,SCR['z']),(0,0,1),3.2)
    if not modern: light('AREA','#ffbe7a',160,(0,-1,6.2),(0,2,0),5)
    else: light('AREA','#7f97ff',260,(0,-3,6),(0,1,0),6)
    old=lambda i:dict(coat=('#7b3048','#2d5a55','#5a4a7a')[i%7%3],skirt='#444444',hat='bonnet',hatc=('#d9b56a','#6f3b4e','#e6dcc6')[i%4%3],band='#f0e2c0',bun=1,hair=('#3a2418','#7a4522')[i%2],skin=SK[i%3]) if i%3==1 else dict(coat=('#27335c','#5b4632','#3a5a45','#4a2c33')[i%4],pants='#23232c',hat=('top','','bowler','','')[i%5],hatc='#1c1a20',mou=1+i%2,tie='#aa3333',hair=('#2a1c14','#5b3b22','#8b8580')[i%3],skin=SK[i%3])
    new=lambda i:dict(coat=('#d2573f','#3f8fc4','#e0b03f','#5aa06a','#b05aa0','#e8e2d6','#3b4a7a')[i%7],pants='#222a44',plain=1,hair=('#1c1412','#2b1a12','#120e0e','#6b6460')[i%4],longhair=i%3==1,skin=('#a86c43','#c98d5e','#8a5535','#e0a97f')[i%4],kid=i%6==5)
    bw=mat('#101a38',.8) if modern else mat('#7a2630',.8,tex=('damask','#93373d',(1.9,1.9,1.9))); box(None,30,.2,9,bw,0,-11,4.5); [box(None,.2,26,9,bw,q*6.4,-2,4.5) for q in(-1,1)]
    if not modern:
        box(None,2.6,.2,3.4,wood('#6b3a20','#3a1c0e',(9,9,1.2)),0,-10.8,1.7); box(None,30,.3,.95,wood('#6b3a20','#3a1c0e',(1,1,9)),0,-10.85,.47)
        for q in(-3,3): sph(None,glow('#ffdf9a',9),(q,-10.6,3.0),.16); light('POINT','#ffb866',90,(q,-10,3.1),size=1)
        light('AREA','#ffbe7a',120,(0,2,6),(0,-6,1),4)
    P=[];S=[]
    for r in range(3):
        for c in range(5):
            i=r*5+c; x=(c-2)*.98+(.25 if r%2 else -.1); yy=2.4-r*1.75; S.append((x,yy)); P.append(Puppet(new(i*5+r) if modern else old(i*4+r)))
            if modern: box(None,.74,.16,.95,mat('#b52a3a',.8,bump=.3,bs=60),x,yy-.32,.72,.07); box(None,.74,.5,.16,mat('#b52a3a',.8,bump=.3,bs=60),x,yy,.42,.05)
            else: chair(x,yy)
    def sit(i,t,calm=False):
        x,y=S[i]; P[i].set(x,y+.02,-.2,pi,{'legs':((1.45,-1.45),(1.45,-1.45)),'tilt':.05*sin(t*(5 if calm else 1.3)+i*2),'bob':(.02 if calm else .008)*abs(sin(t*2+i)),'armL':('k',.6,.7,.1),'armR':('k',.6,.7,.1),**(MOOD['f'](i,t) if MOOD.get('f') else {})})
    return P,S,sm,sit
