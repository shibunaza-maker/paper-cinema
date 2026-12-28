"""Puppet, material and set kit for the Lumiere film (Blender 5.x). x right, y away from camera, z up. Metres."""
import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion
ROOT=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); pi=math.pi; sin,cos=math.sin,math.cos
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t
def ss(a,b,x): x=clamp((x-a)/(b-a)); return x*x*(3-2*x)
def eio(x): x=clamp(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x): x=clamp(x); return 1+2.9*(x-1)**3+1.9*(x-1)**2
def h(n): s=sin(n*127.1+311.7)*43758.5453; return s-math.floor(s)
def hexc(c):
    if not isinstance(c,str): return tuple(c)[:3] if len(tuple(c))>=3 else (c,)*3
    c=c.lstrip('#'); c=''.join(x*2 for x in c) if len(c)==3 else c; f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return tuple(f(int(c[i:i+2],16)/255) for i in (0,2,4))
def G(v): k=max(0,min(255,round(v*255))); return '#%02x%02x%02x'%(k,k,k)
C=None
def reset():
    global C
    bpy.ops.wm.read_factory_settings(use_empty=True); C=bpy.context.scene; _m.clear(); _g.clear(); return C
# ---------- materials ----------
_m={}
def mat(c,rough=.55,metal=0,bump=.12,bs=28,coat=0,tex=None):
    k=(str(c),rough,metal,bump,bs,coat,tex and str(tex))
    if k in _m: return _m[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    col=(*hexc(c),1); b.inputs['Base Color'].default_value=col; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if coat: b.inputs['Coat Weight'].default_value=coat
    tc=n.new('ShaderNodeTexCoord'); hgt=None
    def add(t,**i):
        x=n.new(t)
        for q,v in i.items(): x.inputs[q.replace('_',' ')].default_value=v
        return x
    if tex:
        kind,c2,sc=tex[:3]; c2=(*hexc(c2),1); mp=n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=sc if isinstance(sc,tuple) else (sc,)*3
        if len(tex)>3: mp.inputs['Rotation'].default_value=tex[3]
        if kind=='brick':
            x=n.new('ShaderNodeTexBrick'); x.inputs['Color1'].default_value=col; x.inputs['Color2'].default_value=tuple(q*.72 for q in col[:3])+(1,); x.inputs['Mortar'].default_value=c2; x.inputs['Scale'].default_value=1; x.inputs['Mortar Size'].default_value=.025; l.new(mp.outputs[0],x.inputs['Vector']); l.new(x.outputs['Color'],b.inputs['Base Color']); inv=n.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; l.new(x.outputs['Fac'],inv.inputs[1]); hgt=inv.outputs[0]
        elif kind=='cobble':
            x=n.new('ShaderNodeTexVoronoi'); x.feature='DISTANCE_TO_EDGE'; x.inputs['Randomness'].default_value=.55; l.new(mp.outputs[0],x.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=c2; r.color_ramp.elements[1].color=col; r.color_ramp.elements[1].position=.12; l.new(x.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); hr=n.new('ShaderNodeMapRange'); hr.inputs[2].default_value=.25; l.new(x.outputs[0],hr.inputs[0]); hgt=hr.outputs[0]
        elif kind=='wood':
            x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=1; x.inputs['Detail'].default_value=5; x.inputs['Distortion'].default_value=1.2; l.new(mp.outputs[0],x.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; r.color_ramp.elements[0].color=c2; r.color_ramp.elements[1].color=col; l.new(x.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); hgt=x.outputs[0]
        elif kind=='plank':
            x=n.new('ShaderNodeTexBrick'); x.offset=.37; x.inputs['Scale'].default_value=1; x.inputs['Brick Width'].default_value=2.2; x.inputs['Row Height'].default_value=.2; x.inputs['Mortar Size'].default_value=.008; x.inputs['Color1'].default_value=col; x.inputs['Color2'].default_value=c2; x.inputs['Mortar'].default_value=(*[q*.15 for q in c2[:3]],1); l.new(mp.outputs[0],x.inputs['Vector']); l.new(x.outputs['Color'],b.inputs['Base Color']); inv=n.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; l.new(x.outputs['Fac'],inv.inputs[1]); hgt=inv.outputs[0]
        elif kind=='damask':
            x=n.new('ShaderNodeTexVoronoi'); x.feature='F1'; x.inputs['Randomness'].default_value=0; l.new(mp.outputs[0],x.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp; e.interpolation='CONSTANT'; e.elements[0].color=(*hexc('#d9a441'),1); e.elements[1].position=.1; e.elements[1].color=col
            for p,q in((.33,c2),(.4,col)): z=e.elements.new(p); z.color=q
            l.new(x.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
        elif kind=='stripe':
            x=n.new('ShaderNodeTexWave'); x.wave_profile='SIN'; x.inputs['Scale'].default_value=1; l.new(mp.outputs[0],x.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; r.color_ramp.elements[1].position=.5; r.color_ramp.elements[0].color=col; r.color_ramp.elements[1].color=c2; l.new(x.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump if not hgt else .55; bp.inputs['Distance'].default_value=.02
        if not hgt: x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=bs; x.inputs['Detail'].default_value=3; l.new(tc.outputs['Object'],x.inputs['Vector']); hgt=x.outputs[0]
        l.new(hgt,bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if bump:  # age and grime: large soft stains + fine wear in colour and gloss
        bc=b.inputs['Base Color']; src=bc.links[0].from_socket if bc.is_linked else None; N1=n.new('ShaderNodeTexNoise'); N1.inputs['Scale'].default_value=1.7; N1.inputs['Detail'].default_value=9; N1.inputs['Roughness'].default_value=.68; l.new(tc.outputs['Object'],N1.inputs['Vector']); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.72; mr.inputs[3].default_value=.5; mr.inputs[4].default_value=1.08; mr.clamp=True; l.new(N1.outputs[0],mr.inputs[0]); hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.82
        if src: l.new(src,hs.inputs['Color'])
        else: hs.inputs['Color'].default_value=col
        l.new(mr.outputs[0],hs.inputs['Value']); l.new(hs.outputs[0],bc); r2=n.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.3; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=min(1,rough+.18); r2.inputs[4].default_value=max(.05,rough-.14); l.new(N1.outputs[0],r2.inputs[0]); l.new(r2.outputs[0],b.inputs['Roughness'])
    _m[k]=m; return m
def glow(c,k=1):
    m=bpy.data.materials.new('g'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); o=n.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value=(*hexc(c),1); e.inputs[1].default_value=k; m.node_tree.links.new(e.outputs[0],o.inputs[0]); m['e']=1; return m
def setglow(m,k): m.node_tree.nodes['Emission'].inputs[1].default_value=k
def imgmat(path,k=1.,bw=False,lit=False):
    m=bpy.data.materials.new('i'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); t=n.new('ShaderNodeTexImage'); t.name='T'; t.image=bpy.data.images.load(path,check_existing=False); s=t.outputs[0]
    if bw: g=n.new('ShaderNodeRGBToBW'); l.new(s,g.inputs[0]); mx=n.new('ShaderNodeCombineColor'); [l.new(g.outputs[0],mx.inputs[i]) for i in range(3)]; s=mx.outputs[0]
    e=n.new('ShaderNodeEmission'); e.name='Emission'; e.inputs[1].default_value=k; l.new(s,e.inputs[0]); o=n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0],o.inputs[0]); return m
def setimg(m,path): i=m.node_tree.nodes['T'].image; i.filepath=path; i.reload()
# ---------- geometry ----------
_g={}
def obj(me,m=None,loc=(0,0,0),p=None,smooth=True):
    o=bpy.data.objects.new('o',me); C.collection.objects.link(o)
    if m is not None:
        if not me.materials: me.materials.append(None)
        o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m
    if smooth and len(me.polygons): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if p: o.parent=p
    o.location=loc; return o
def empty(p=None,loc=(0,0,0)):
    o=bpy.data.objects.new('e',None); C.collection.objects.link(o); o.parent=p; o.location=loc; return o
def bm_me(key,fn):
    if key and key in _g: return _g[key]
    b=bmesh.new(); fn(b); me=bpy.data.meshes.new('me'); b.to_mesh(me); b.free()
    if key: _g[key]=me
    return me
def sph(p,m,loc,s,rot=None):
    o=obj(bm_me('sph',lambda b:bmesh.ops.create_uvsphere(b,u_segments=32,v_segments=18,radius=1)),m,loc,p); o.scale=s if isinstance(s,(tuple,list)) else (s,)*3
    if rot: o.rotation_euler=rot
    return o
def box(p,w,d,ht,m,x=0,y=0,z=0,bev=.015,rot=None):
    me=bm_me(None,lambda b:(bmesh.ops.create_cube(b,size=1),bmesh.ops.scale(b,vec=(w,d,ht),verts=b.verts))); o=obj(me,m,(x,y,z),p,False)
    bv=min(bev,.3*min(w,d,ht))
    if bv>.002: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=2; q.limit_method='NONE'
    if rot: o.rotation_euler=rot
    return o
def cyl(p,r1,r2,ht,m,x=0,y=0,z=0,rot=None,seg=32):
    me=bm_me(('c',r1,r2,ht,seg),lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=ht)); o=obj(me,m,(x,y,z),p); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=.7
    if rot: o.rotation_euler=rot
    return o
def lathe(key,prof,seg=40,rip=0,nr=14):
    def f(b):
        rows=[[b.verts.new((r*(1+rip*sin(nr*a)*(k/len(prof)))*cos(a),r*(1+rip*sin(nr*a)*(k/len(prof)))*sin(a),z)) for a in [2*pi*i/seg for i in range(seg)]] for k,(r,z) in enumerate(prof)]
        for a,c in zip(rows,rows[1:]):
            for i in range(seg): b.faces.new((a[i],a[(i+1)%seg],c[(i+1)%seg],c[i]))
        for r,fl in((rows[0],1),(rows[-1],0)):
            if prof[0 if fl else -1][0]>.004: b.faces.new(r[::-1] if fl else r)
        bmesh.ops.recalc_face_normals(b,faces=b.faces)
    return bm_me(key,f)
def plane(p,w,ht,m,loc,rot=(pi/2,0,0)):
    def f(b):
        u=b.loops.layers.uv.new('UVMap'); v=[b.verts.new((x*w/2,y*ht/2,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; q=b.faces.new(v)
        for l,t in zip(q.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=t
    o=obj(bm_me(None,f),m,loc,p,False); o.rotation_euler=rot; return o
def torus(p,R,r,m,loc,rot=None,arc=1.,seg=40):
    def f(b):
        n=int(seg*arc)+(arc<1); rows=[[b.verts.new(((R+r*cos(t))*cos(a),(R+r*cos(t))*sin(a),r*sin(t))) for t in [2*pi*j/10 for j in range(10)]] for a in [2*pi*arc*i/seg/ (1 if arc==1 else 1)*(1 if arc==1 else seg/ max(1,n-1)) for i in range(n)]]
        for i in range(n if arc==1 else n-1):
            for j in range(10): b.faces.new((rows[i][j],rows[(i+1)%n][j],rows[(i+1)%n][(j+1)%10],rows[i][(j+1)%10]))
        bmesh.ops.recalc_face_normals(b,faces=b.faces)
    o=obj(bm_me(('t',R,r,arc,seg),f),m,loc,p)
    if rot: o.rotation_euler=rot
    return o
def text(p,s,size,m,loc,ext=.02,font='georgiab.ttf',rot=(pi/2,0,0),w=None):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.bevel_depth=.004; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load(os.environ.get('FONT_DIR','C:/Windows/Fonts')+'/'+font,check_existing=True); o=bpy.data.objects.new('t',c); C.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=p
    if w:
        bpy.context.view_layer.update()
        if o.dimensions.x>w: o.scale=(w/o.dimensions.x,)*3
    return o
def tube(m,r,n):
    c=bpy.data.curves.new('h','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(n-1); s.use_endpoint_u=True; s.order_u=4; c.resolution_u=10; o=bpy.data.objects.new('h',c); C.collection.objects.link(o); c.materials.append(m)
    def upd(pts):
        for q,a in zip(s.points,pts): q.co=(*a,1)
    o['x']=1; return o,upd
class Dots:
    """n little balls in one mesh; upd(fn) with fn(i)->(x,y,z[,scale]) or None"""
    def __init__(s,n,r,m):
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=1,radius=r); s.v=np.array([v.co[:] for v in b.verts]); F=np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); k=len(s.v); s.n=n; s.me=bpy.data.meshes.new('d'); s.me.from_pydata(np.tile(s.v,(n,1)).tolist(),[],(F[None]+np.arange(n)[:,None,None]*k).reshape(-1,3).tolist()); s.o=obj(s.me,m)
    def upd(s,fn):
        P=np.zeros((s.n,1,3)); K=np.zeros((s.n,1,1))
        for i in range(s.n):
            q=fn(i)
            if q: P[i,0]=q[:3]; K[i]=q[3] if len(q)>3 else 1
            else: P[i,0]=(0,60,-50)
        s.me.vertices.foreach_set('co',(s.v[None]*K+P).ravel()); s.me.update()
class Grid:
    def __init__(s,w,d,nx,ny,m,loc=(0,0,0)):
        x,y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-d/2,d/2,ny)); s.X,s.Y=x.ravel(),y.ravel(); I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
        s.me=bpy.data.meshes.new('grid'); s.me.from_pydata(np.stack([s.X,s.Y,s.X*0],-1).tolist(),[],F.tolist()); s.at=s.me.attributes.new('foam','FLOAT','POINT'); s.o=obj(s.me,m,loc)
    def upd(s,Z,foam=None):
        s.me.vertices.foreach_set('co',np.stack([s.X,s.Y,Z],-1).ravel())
        if foam is not None: s.me.attributes['foam'].data.foreach_set('value',foam.astype(np.float32))
        s.me.update()
# ---------- light, camera, world ----------
def light(kind,c,k,loc,to=(0,0,1),size=1.,spot=None):
    d=bpy.data.lights.new('l',kind); hc=hexc(c); mc=max(hc); d.color=[q*.55+mc*.45 for q in hc]; d.energy=k; o=bpy.data.objects.new('l',d); C.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='SUN': d.angle=size*.06
    elif kind=='AREA': d.size=size
    else: d.shadow_soft_size=size*.12
    if spot: d.spot_size=spot; d.spot_blend=.6
    return o
def world(amb,k,top=None,bot=None,mid=.5):
    w=bpy.data.worlds.new('w'); C.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; b=n['Background']; b.inputs[0].default_value=(*hexc(amb),1); b.inputs[1].default_value=k
    if top:
        t=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*hexc(bot),1); r.color_ramp.elements[1].color=(*hexc(top),1); r.color_ramp.elements[0].position=mid-.2; l.new(t.outputs['Window'],s.inputs[0]); l.new(s.outputs[1],r.inputs[0]); b2=n.new('ShaderNodeBackground'); l.new(r.outputs[0],b2.inputs[0]); mx=n.new('ShaderNodeMixShader'); lp=n.new('ShaderNodeLightPath'); l.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); l.new(b.outputs[0],mx.inputs[1]); l.new(b2.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],n['World Output'].inputs[0])
FS=.075
def camera():
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); C.collection.objects.link(o); C.camera=o; d.sensor_fit='VERTICAL'; d.clip_start=.05; d.clip_end=200
    def at(x,y,z,a,b,c,f=38,k=0.,roll=0,focus=None,fst=2.8):
        o.location=(x,y,z); q=(V((a,b,c))-V((x,y,z))).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Quaternion((0,0,1),roll); d.angle_y=math.radians(f); d.shift_y=-k; d.dof.use_dof=focus is not None
        if focus is not None: d.dof.focus_distance=focus; d.dof.aperture_fstop=fst
    o['c']=1; return at
def beam(p0,p1,r0,r1,c,k):
    a,b=V(p0),V(p1); L=(b-a).length; me=lathe(None,[(lerp(r0,r1,i/12),L*i/12) for i in range(13)],56); m=bpy.data.materials.new('beam'); m.use_nodes=True; m.surface_render_method='BLENDED'; m.use_backface_culling=False; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sx.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[2].default_value=L; mr.inputs[3].default_value=1; mr.inputs[4].default_value=.22; l.new(sx.outputs[2],mr.inputs[0]); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=n.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; l.new(lw.outputs['Facing'],iv.inputs[1]); pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.7; l.new(iv.outputs[0],pw.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(pw.outputs[0],mu.inputs[0]); l.new(mr.outputs[0],mu.inputs[1]); st=n.new('ShaderNodeMath'); st.name='K'; st.operation='MULTIPLY'; st.inputs[1].default_value=k; l.new(mu.outputs[0],st.inputs[0]); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*hexc(c),1); l.new(st.outputs[0],e.inputs[1]); t=n.new('ShaderNodeBsdfTransparent'); ad=n.new('ShaderNodeAddShader'); l.new(e.outputs[0],ad.inputs[0]); l.new(t.outputs[0],ad.inputs[1]); o2=n.new('ShaderNodeOutputMaterial'); l.new(ad.outputs[0],o2.inputs[0])
    for f in list(me.polygons): pass
    o=obj(me,m,a); o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); o.visible_shadow=False; o['k']=1; return lambda x: setattr(st.inputs[1],'default_value',x)
# ---------- PUPPET: local +x = its left, -y = forward, z up ----------
SK=['#e8b48c','#d99a6c','#f0c4a0']
def between(o,a,b,r):
    d=b-a; L=max(d.length,1e-4); o.matrix_local=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r,L,1))
def capsule(): return bm_me('cap',lambda b:bmesh.ops.create_cone(b,cap_ends=False,segments=20,radius1=1,radius2=1,depth=1,matrix=Matrix.Translation((0,0,.5))))
class Puppet:
    def __init__(s,sp,scale=1.):
        s.sp=sp; g=lambda k,d=None:sp.get(k,d); s.k=scale; s.root=empty(); s.root.scale=(scale,)*3; R=s.root; cl=lambda c:mat(c,.62,bump=.16,bs=22)
        skin=mat(g('skin',SK[0]),.5,bump=.06,bs=14); coat=cl(g('coat','#3b4256')); pants=cl(g('pants','#2b2b33')); shoe=mat('#1c1411',.35); ink=mat('#120c0a',.35,bump=0); wh=mat('#fbf6ea',.35,bump=0); hair=mat(g('hair','#3a2418'),.6,bump=.5,bs=60)
        s.body=empty(R); B=s.body; sk=g('skirt'); wd=.92 if sk else 1
        o=obj(lathe('tor',[(.02,.66),(.165,.67),(.2,.74),(.205,.88),(.215,1.02),(.2,1.12),(.13,1.19),(.06,1.215)]),coat,(0,0,0),B); o.scale=(wd,.76*wd,1)
        s.legs=None
        if sk:
            dh=g('dhoti'); q=obj(lathe('sk'+str(dh),[(.15,.86),(.17,.74),(.2 if dh else .25,.45),(.23 if dh else .32,.2),(.25 if dh else .36,.06),(.23 if dh else .33,.05)],72,.07,16),cl(sk),(0,0,0),R); q.scale=(1,.85,1); s.skirt=q
        s.leg=[[obj(capsule(),pants,(0,0,0),R),obj(capsule(),pants,(0,0,0),R),sph(R,pants,(0,0,0),.074),sph(R,shoe,(0,0,0),(.075,.125,.06))] for _ in 'LR']
        sl=cl(g('sleeve',g('coat','#3b4256')))
        s.arm=[[obj(capsule(),sl,(0,0,0),R),obj(capsule(),sl,(0,0,0),R),sph(R,sl,(0,0,0),.058),sph(R,skin,(0,0,0),.068),sph(R,sl,(0,0,0),.066)] for _ in 'LR']
        if not g('plain'):
            sph(B,mat(g('shirt','#f3ead8'),.6),(0,-.115,1.08),(.075,.055,.12)); 
            for i in range(3): sph(B,ink,(0,-.158-.004*i,.93-i*.085),.014)
            if g('tie'):
                t=mat(g('tie'),.4); [sph(B,t,(x*.05,-.165,1.155),(.045,.02,.032)) for x in(-1,1)]; sph(B,t,(0,-.175,1.155),.02)
        if g('apron'): q=obj(lathe('ap',[(.02,.4),(.2,.41),(.215,.7),(.19,1.05),(.02,1.06)]),cl(g('apron')),(0,-.03,0),R); q.scale=(.8,.85,1)
        if g('sari'): q=torus(B,.2,.075,cl(g('sari')),(0,0,.97),(0,.75,0)); q.scale=(1.08,.85,1.5)
        s.head=empty(B,(0,0,1.2)); H=s.head; kid=g('kid'); r=.26 if kid else .235; z=r+.01; s.r=r
        cyl(B,.065,.06,.1,skin,0,0,1.21)
        sph(H,skin,(0,0,z),(r*.96,r*.94,r)); sph(H,skin,(0,-r*.97,z-.02),(.034,.045,.036))
        sph(H,hair,(0,.05,z+.035),(r*1.0,r*.97,r*1.0))
        if not g('back'): sph(H,hair,(.05,-r*.55,z+r*.72),(r*.6,r*.42,r*.26),(.5,.25,0))
        [sph(H,skin,(x*r*.95,-.01,z-.02),(.03,.045,.055)) for x in(-1,1)]
        s.eye=[]; s.brow=[]
        for x in(-1,1):
            e=empty(H,(x*.088,-r*.84,z+.035)); sph(e,wh,(0,0,0),(.052,.034,.06)); pu=sph(e,ink,(0,-.03,0),(.026,.012,.03)); sph(pu,glow('#ffffff',1),(-.35,-.8,.4),.28); s.eye.append((e,pu)); s.brow.append(sph(H,hair,(x*.09,-r*.86,z+.125),(.05,.018,.014)))
        if kid or g('bun'): [sph(H,mat('#e08a72',.6,bump=0),(x*.14,-r*.73,z-.055),(.035,.012,.027),(0,0,x*.5)) for x in(-1,1)]
        lip=mat('#7a2a22',.4,bump=0); mz=z-.115; s.mz=mz; my=-r*.83
        s.mouth={'smile':torus(H,.055,.0095,ink,(0,my-.012,mz+.045),(pi/2+.25,0,pi+0),.5),'flat':sph(H,ink,(0,my-.012,mz),(.04,.012,.008)),'o':sph(H,lip,(0,my-.004,mz-.012),(.042,.02,.055)),'laugh':sph(H,lip,(0,my+.0,mz-.005),(.078,.03,.05)),'sad':torus(H,.045,.0095,ink,(0,my-.012,mz-.04),(pi/2-.25,0,0),.5)}
        s.mouth['smile'].rotation_euler=(-pi/2+.25,0,0); s.teeth=sph(s.mouth['laugh'],wh,(0,-.55,.55),(.75,.5,.3))
        if g('mou'):
            for x in(-1,1): sph(H,hair,(x*.052,-r*.9,z-.072),(.064,.03,.024),(0,x*(.22 if g('mou')==1 else -.25),x*.3))
        if g('beard'): sph(H,hair,(0,-.035,z-.135),(r*.88,r*.84,r*.66))
        if g('bun'): sph(H,hair,(0,.16,z+.17),.1)
        if g('longhair'): sph(H,hair,(0,.09,z-.12),(r*.95,r*.6,r*1.1))
        if g('veil'): v=cl(g('veil')); sph(H,v,(0,.075,z+.035),(r*1.12,r*1.03,r*1.13)); sph(B,v,(0,.16,1.05),(.24,.1,.32))
        s.hat=empty(H,(0,.0,z+r*.5)); s.hat.rotation_euler=(-.1,0,0); t=g('hat')
        if t: hat(s.hat,t,g('hatc','#1f1c22'),g('band','#6b2b2b'))
        s.set(0,0,0)
    def show(s,v):
        if getattr(s,'vis',None)!=v:
            s.vis=v
            for o in s.root.children_recursive: o.hide_render=not v
            if v: s.mstate=None
    def set(s,x,y,z,yaw=0.,p=None,spin=None):
        p=p or {}; s.show(True); bob=p.get('bob',0); k=s.k; R=s.root; R.location=(x,y,z)
        q=Quaternion((0,0,1),yaw)
        if spin: ax,an=spin; c=V((0,0,.8*k)); Q=Quaternion(ax,an); R.rotation_mode='QUATERNION'; R.rotation_quaternion=Q@q; R.location=V((x,y,z))+c-Q@c
        else: R.rotation_mode='QUATERNION'; R.rotation_quaternion=q
        M=R.matrix_basis.copy() if spin else Matrix.LocRotScale(R.location,q,V((k,k,k))); s.M=M
        lean=p.get('lean',0); side=p.get('side',0); B=s.body; B.location=(0,0,bob); piv=V((0,0,.7)); T=Matrix.Translation(piv)@Matrix.Rotation(side,4,'Y')@Matrix.Rotation(lean,4,'X')@Matrix.Translation(-piv); B.matrix_local=Matrix.Translation((0,0,bob))@T; BM=B.matrix_local
        s.head.rotation_euler=(-p.get('nod',0),p.get('tilt',0),p.get('turn',0))
        lk=p.get('look',(0,0)); bl=.12 if p.get('blink') else 1
        for i,(e,pu) in enumerate(s.eye): e.scale=(1,1,bl*(1+.18*p.get('up',0))); pu.location=(lk[0]*.02,-.03,lk[1]*.022); b=s.brow[i]; b.location.z=s.r+.01+.125+.03*p.get('up',0); b.rotation_euler=(0,(1 if i else -1)*(-.45*p.get('brow',0)+.12*p.get('up',0)),0)
        m=p.get('mouth','smile')
        if m!=getattr(s,'mstate',None):
            for a,o in s.mouth.items():
                o.hide_render=a!=m
            s.teeth.hide_render=m!='laugh'; s.mstate=m
        s.hat.hide_render=True; nh=p.get('nohat',False)
        if nh!=getattr(s,'nh',False): s.nh=nh; [setattr(o,'hide_render',nh) for o in s.hat.children_recursive]
        L=p.get('legs',((0,0),(0,0)))
        for i,(sw,be) in enumerate(L):
            if s.sp.get('skirt'): sw*=.55; be*=.5
            w=(.085 if i==0 else -.085); a=V((w,0,.7+bob)); f=lambda n,l,o:o+V((w*.12,-sin(n)*l,-cos(n)*l)); kn=f(sw,.33,a); an=f(sw+be,.33,kn); u,l,j,ft=s.leg[i]; between(u,a,kn,.078); between(l,kn,an,.068); j.location=kn; ft.location=an+V((0,-.045,.0)); ft.rotation_euler=(-(sw+be)*.8,0,0)
        for i,key in enumerate(('armL','armR')):
            sd=1 if i==0 else -1; S=BM@V((sd*.2*(.92 if s.sp.get('skirt') else 1),0,1.11)); a=p.get(key,('k',.05*sd,.2,.16)); L1=.285
            if a[0]=='k':
                _,sw,be,sp=a[:4]; s2=a[4] if len(a)>4 else sp*.7; f=lambda n,q:V((sd*sin(q),-sin(n)*cos(q),-cos(n)*cos(q)))*L1; e=S+f(sw,sp); hd=e+f(sw+be,s2)
            else:
                t=V(a[1]); t=(M.inverted()@t) if a[0]=='w' else V((t[0],-t[1],t[2])); d=t-S; D=min(max(d.length,.08),2*L1-.002); d.normalize(); hd=S+d*D; hint=V(a[2]) if len(a)>2 else V((sd*.7,.15,-1)); hint=hint-d*hint.dot(d); hint.normalize(); e=S+d*D/2+hint*math.sqrt(max(L1*L1-D*D/4,0))
            u,l,j,hn,sh=s.arm[i]; between(u,S,e,.066); between(l,e,hd,.056); j.location=e; j.scale=(.063,)*3; hn.location=hd; sh.location=S; s.__dict__['hand'+'LR'[i]]=M@hd
        if s.sp.get('skirt'): s.skirt.location=(0,0,bob); s.skirt.rotation_euler=(0,.05*p.get('sway',0),0)
def hat(p,t,c,b):
    c=mat(c,.6,bump=.2,bs=40); b=mat(b,.45)
    L=lambda k,pr,m,z=0:obj(lathe(k,pr),m,(0,0,z),p)
    if t=='top': L('ht',[(.02,0),(.33,0),(.335,.015),(.2,.03),(.195,.2),(.215,.36),(.2,.37),(.02,.372)],c); L('hb',[(.2,.035),(.206,.04),(.204,.1),(.19,.1)],b)
    if t=='bowler': L('bw',[(.02,0),(.31,.02),(.32,.035),(.235,.03),(.23,.1),(.2,.19),(.12,.25),(.02,.27)],c); L('bb',[(.234,.035),(.24,.04),(.238,.085),(.22,.085)],b)
    if t=='straw': L('st',[(.02,0),(.38,0),(.385,.018),(.23,.025),(.225,.15),(.21,.165),(.02,.167)],c); L('sb',[(.23,.03),(.236,.034),(.234,.09),(.22,.09)],b)
    if t=='cap': o=L('cp',[(.02,-.02),(.245,-.02),(.29,.05),(.26,.12),(.12,.165),(.02,.17)],c); sph(p,c,(0,-.23,-.005),(.17,.13,.02),(-.15,0,0)); sph(p,c,(0,0,.17),.025)
    if t=='bonnet': o=L('bn',[(.02,0),(.36,.0),(.385,.02),(.36,.035),(.22,.05),(.2,.14),(.13,.18),(.02,.185)],c); [sph(p,b,(.15+.05*cos(i*2.1),-.13+.04*sin(i*2.1),.1+.02*i),.055) for i in range(3)]; sph(p,b,(-.12,-.06,.2),(.05,.03,.17),(.2,-.5,0))
    if t=='turban': [sph(p,c,(.01*(-1)**i,.01,.0+i*.042),(.278-.028*i,.275-.028*i,.07),(.1*(-1)**i,.14*(-1)**i,0)) for i in range(4)]; sph(p,b,(0,-.265,.09),(.035,.02,.045))
def walk(ph,a=.5,arms=True):
    s,c=sin(ph),cos(ph); d={'legs':((s*a,-max(0,c)*a*1.5),(-s*a,-max(0,-c)*a*1.5)),'bob':abs(c)*.035-.03,'sway':s,'side':.03*s}
    if arms: d.update(armL=('k',-s*a*.8,.35,.14),armR=('k',s*a*.8,.35,.14))
    return d
