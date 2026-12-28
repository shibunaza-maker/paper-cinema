"""Shot list, timed to the narration (seconds). Each: start, end, scene, inner(t) -> scene time, cam(t,k) -> x,y,z, lookx,y,z, fov[, roll, focus]"""
import json,os,captime
from kit import *
import kit,scenes,sets,paper
R=kit.ROOT; TOTAL=captime.TOTAL; FPS=24; Q=captime.C
s=lambda i,n=0:Q[i][n]-.02
L3=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
def mv(a,b,ease=lambda k:k): return lambda t,k:L3(a,b,ease(k))
out=lambda k:1-(1-k)**3
def linear(a,v=1.): return lambda t:a+v*t
def freeze(a,v): return lambda t:4.4+.0*t
def trainx(at,SC):
    u=scenes.trainhall(at,SC); g,cr,ln=sets.projector(); g.location=(0,-8.6,.9); g.rotation_euler=(0,0,pi/2); box(None,1.6,1.8,.95,sets.wood('#4a2a18','#26140a'),0,-8.6,.44); setglow(ln,14)
    return u
def streetx(at,SC):
    u=scenes.street(at,SC); g=empty(); b=mat('#d9a441',.25,.9,bump=.05); cyl(g,.17,.17,.03,b,0,0,0,(pi/2,0,0),48); torus(g,.155,.012,b,(0,-.018,0),(pi/2,0,0)); torus(g,.155,.012,b,(0,.018,0),(pi/2,0,0)); text(g,'1',.2,b,(0,-.02,.03),.01); text(g,'FRANC',.055,b,(0,-.02,-.085),.008)
    m=Paper_(dict(coat='#4a3a5c',hat='top',hatc='#1b1920',band='#7a2a35',mou=2,tie='#c8a050',hair='#4a3020'))
    def upd(t,q=None):
        u(t)
        if q is None: g.location=(0,0,-30); m.show(False); return
        z=.6+3.1*q-2.1*q*q; g.location=(.72,-3.0,.55+z*.62); g.rotation_euler=(q*13,0,.25); hz=min(1.35,.62+.55*z); m.set(.28,-2.5,.12,.35,{'armL':('w',(.72,-2.95,max(.95,min(1.3,.5+z*.5)))),'mouth':'o' if q<.75 else 'smile','up':1 if q<.8 else 0,'look':(.5,.9-abs(q-.6))})
    return upd
Paper_=paper.Paper
def bro(at,SC): A,B,act=scenes._brothers(); return act
def bron(at,SC):
    A,B,act=scenes._brothers()
    def upd(t):
        act(t); q=3; A.set(.62,-.3,0,-.15,{'mouth':'smile','brow':0,'eyes':'lid' if t%3>1.1 else 'dot','armL':('k',.1,1.2,.5),'tilt':.06*sin(t*2)}); B.set(-.45,-.35,0,.15,{'mouth':'laugh','up':0,'eyes':'happy','armR':('k',.2,.2,2.4+.25*sin(t*9)),'armL':('k',.0,.2,.2),'tilt':.06*sin(t*3)})
    return upd
def hallx(film):
    def b(at,SC):
        P,S,sm,sit=sets.hall(False,SC(film,0)); K=beam((0,-8.1,2.3),(0,sets.SCR['y'],sets.SCR['z']),.05,2.0,'#ffe9c4',.1); g,cr,ln=sets.projector(); g.location=(0,-8.6,.9); g.rotation_euler=(0,0,pi/2); box(None,1.6,1.8,.95,sets.wood('#4a2a18','#26140a'),0,-8.6,.44); setglow(ln,14)
        def upd(q):
            ft,t=q if isinstance(q,tuple) else (q,q)
            if ft is None: setglow(sm,.02); K(0); setglow(ln,.2)
            else: setimg(sm,SC(film,ft)); setglow(sm,.82); K(.1); setglow(ln,14)
            [sit(i,t) for i in range(15)]
        return upd
    return b
hallF=hallx('factory'); hallS=hallx('sea')
def bombayx(at,SC):
    u=scenes.bombay(at,SC); g=empty(); b=mat('#cfd0d2',.25,.9,bump=.05); cyl(g,.17,.17,.03,b,0,0,0,(pi/2,0,0),48); torus(g,.155,.012,b,(0,-.018,0),(pi/2,0,0)); text(g,'1',.2,b,(0,-.02,.03),.01); text(g,'RUPEE',.052,b,(0,-.02,-.085),.008)
    m=Paper_(dict(coat='#f5efe0',plain=1,skirt='#fffaf0',dhoti=1,hat='turban',hatc='#d98a2b',band='#c8372f',mou=2,hair='#14100e'))
    def upd(t,q=None):
        u(t)
        if q is None: g.location=(0,0,-30); m.show(False); return
        z=.6+3.1*q-2.3*q*q; g.location=(.72,-5.0,.55+z*.62); g.rotation_euler=(q*13,0,.25); hz=min(1.35,.62+.55*z); m.set(.28,-4.5,0,.35,{'armL':('w',(.72,-4.95,max(.95,min(1.3,.5+z*.5)))),'mouth':'o' if q<.7 else 'laugh','up':1 if q<.7 else 0,'look':(.5,.9-abs(q-.6))})
    return upd
def news(at,SC):
    world('#c9b79a',.12); plane(None,6,6,sets.wood('#6b4226','#3a2213',(1.2,9,1)),(0,0,0),(0,0,0)); pp=plane(None,1.5,2.1,paper.pmat(R+'/tex/news.png',.03),(0,0,.012),(0,0,-.09)); box(None,1.5,2.1,.012,mat('#d9cba6',.9),.03,-.03,.004,0,(0,0,-.05)); light('AREA','#ffd9a0',38,(-1.6,1.2,2.0),(0,0,0),.7); light('AREA','#8fa8ff',12,(2,-1.5,2),(0,0,0),1)
    cyl(None,.13,.11,.16,mat('#e8e2d2',.25,coat=.5,bump=0),.95,.55,.08); cyl(None,.115,.115,.01,mat('#5a2c12',.1,bump=0),.95,.55,.158); torus(None,.06,.014,mat('#e8e2d2',.25,bump=0),(1.09,.55,.09),(pi/2,0,0)); [cyl(None,.055,.055,.008,mat('#cfd0d2',.25,.9,bump=.05),-.95+.1*i,-.62+.05*i,.014+.008*i) for i in range(3)]
    return lambda t:None
W=lambda i:TM[i]
def calm(i,t): return {'mouth':'smile','blink':(t+i*.7)%2.6<.12}
def awe(i,t): return {'mouth':'o' if i%3 else 'laugh','up':1,'look':(.2*sin(i),.3),'tilt':.05*sin(t*2+i)}
def curious(i,t): return {'mouth':'flat' if i%2 else 'o','up':.2+.3*(i%2),'blink':(t+i*.7)%2.2<.12,'look':(.6*sin(t*1.4+i),.2)}
def happy(i,t): c=.28+.12*sin(t*15+i); return {'mouth':'laugh','eyes':'happy' if i%2 else 'dot','armL':('l',(c*.5,.35,1.0)),'armR':('l',(-c*.5,.35,1.0)),'bob':.03*abs(sin(t*7+i)),'tilt':.08*sin(t*5+i)}
def listen(i,t): return {'mouth':'flat' if i%3 else 'sad','brow':.4,'eyes':'lid' if i%3==0 else 'dot','tilt':.22*(-1)**i,'armL':('l',(.33,.05,1.5)) if i%2 else ('k',.6,.7,.1),'look':(.5*(-1)**i,.1)}
def shrug(i,t): e=ss(.3,.8,t%9); return {'mouth':'flat' if i%2 else 'smile','eyes':'lid' if i%2 else 'dot','brow':.3,'armL':('k',.2,.5,.5+.5*e,1.5*e),'armR':('k',.2,.5,.5+.5*e,1.5*e),'tilt':.12*(-1)**i*e}
C=lambda i,n=0:s(i,n)
FACE=mv((.45,4.5,1.7,-.1,2.4,1.36,46,.04,2.1),(.0,4.1,1.6,-.1,2.4,1.38,44,-.02,1.7))
def terror(i,t): return {'mouth':'grit' if i%3==0 else 'o','up':1.4,'eyes':'wide','armL':('k',.2,.2,2.4+.3*sin(t*21+i)),'armR':('k',.2,.2,2.4+.3*sin(t*19+i)),'tilt':.12*sin(t*17+i),'bob':.03*abs(sin(t*15+i)),'look':(.5*sin(t*9+i),.2)}
_=[
 # 1 hook
 ('s1a',0,'title',linear(.1),lambda t,k:L3((-.6,-3.3,1.9,0,0,1.4,40,.06,3.0),(.1,-1.75,1.42,0,0,1.36,38,0,1.45),eio(k)),{}),
 ('s1b',0,'strip',linear(.1,1.25),lambda t,k:(lerp(.7,0,out(k)),-lerp(3.4,8.0,out(k)),2.2,0,0,lerp(2.1,1.5,k),42,lerp(-.16,.04,k)),{'card':'#f4f1ea'}),
 ('s1c',0,'streetx',linear(.9,.9),lambda t,k:L3((-2.4,-13.5,9.8,.6,0,8.3,44),(0,-9.6,2.1,0,0,2.5,42),eio(k)),{}),
 ('s1c',2,'streetx',linear(3.1,1.3),mv((.9,-7.2,1.35,0,0,1.9,48,.03),(.1,-4.2,1.55,0,0,1.75,48,0)),{'whip':1}),
 ('s1c',4,'hallF',lambda t:(0,t),lambda t,k:L3((-.8,-6.0,3.4,0,4,2.0,50,.04),(0,-4.2,2.5,0,4,2.2,48,0),out(k)),{'mood':calm}),
 # 2 brothers
 ('s2a',0,'bro',linear(1.2),mv((-2.0,-6.0,1.8,.1,0,1.35,42,-.03),(-.4,-4.9,1.55,.12,0,1.4,40)),{}),
 ('s2b',0,'bron',linear(.3),mv((1.2,-2.7,1.5,.6,-.3,1.42,38,.03,2.4),(.95,-2.35,1.46,.6,-.3,1.42,36,0,2.0)),{'whip':1}),
 ('s2b',1,'bron',linear(1.2),mv((-1.0,-2.7,1.5,-.45,-.35,1.42,38,-.03,2.4),(-.75,-2.35,1.46,-.45,-.35,1.42,36,0,2.0)),{'whip':-1}),
 ('s2c',0,'bron',linear(3.2),mv((.1,-3.2,1.4,.08,-.3,1.4,46),(.08,-4.0,1.5,.08,-.3,1.45,44),out),{}),
 # 3 salon, ten films
 ('s3',0,'streetx',linear(3.0,.6),mv((-1.7,-6.8,1.0,.2,0,2.6,48,-.07),(-.5,-8.0,1.4,.0,0,2.3,46,0)),{}),
 ('s3',3,'hallF',lambda t:(0,t),mv((2.6,-4.9,1.9,-.3,4,2.0,50,.05),(1.3,-4.4,2.2,-.1,4,2.2,48,0)),{'whip':1,'mood':curious}),
 ('s3',4,'strip',linear(1.6,1.),mv((1.0,-6.8,2.4,0,0,1.8,42,.08),(-.4,-8.2,2.0,0,0,1.5,42,-.03)),{'card':'#c4161c'}),
 ('s3',5,'strip',linear(3.9,.8),mv((1.4,-4.0,2.4,.2,-1.7,2.15,44,.1,2.5),(-.9,-3.8,2.1,-.1,-1.7,2.1,44,.04,2.3)),{'whip':1}),
 # 4 machine
 ('s4a',0,'strip',linear(.6,.75),mv((-1.3,-4.4,2.1,-.1,-1.7,1.95,42,-.1,2.8),(.7,-3.9,2.0,.1,-1.7,1.9,42,.05,2.2)),{}),
 ('s4a',2,'bro',linear(1.),mv((-2.6,-3.6,1.9,1.0,-.3,1.35,46,-.04),(-1.9,-3.9,1.8,1.3,-.3,1.4,46,.0)),{'whip':1}),
 ('s4a',4,'bro',linear(2.),mv((-.2,-3.0,1.45,-.42,0,1.36,42,.03,2.7),(-.35,-2.5,1.4,-.42,0,1.36,42,-.02,2.2)),{'whip':-1}),
 ('s4b',0,'bro',linear(.4),lambda t,k:L3((1.7,-1.0,1.42,.1,0,1.26,40,.05,1.7),(1.15,-.62,1.3,.1,0,1.25,40,0,1.0),out(k)),{'card':'#f4f1ea'}),
 # 5 first film
 ('s5a',0,'hallF',lambda t:(None,t),mv((-1.2,5.2,2.4,0,.6,1.2,52,.03),(-.4,4.9,2.2,0,.6,1.25,50,0)),{'mood':curious,'dim':1}),
 ('s5b',0,'hallF',lambda t:(1.9,t),lambda t,k:L3((0,-6.2,2.6,0,6,2.4,46),(0,-1.6,2.6,0,6,2.7,40),eio(k)),{'on':1,'mood':curious}),
 ('s5c',0,'hallF',lambda t:(1.9,t),FACE,{'mood':lambda i,t:awe(i,t) if t>.45 else curious(i,t)}),
 ('s5d',0,'hallF',lambda t:(1.9+t,t),lambda t,k:L3((0,-1.0,2.6,0,6,2.72,42),(0,1.9,2.72,0,6,2.75,36),eio(k)),{'mood':awe}),
 # 6 factory
 ('s6a',0,'factory',linear(3.9),mv((.6,-8.4,1.7,0,-1.5,1.75,38),(.0,-7.2,1.7,0,-1.5,1.75,38)),{'bw':1}),
 ('s6b',0,'hallF',lambda t:(3.0+t*.3,t),mv((1.6,4.3,1.65,.88,2.4,1.36,48,-.03,2.2),(1.1,4.1,1.6,.86,2.4,1.38,46,.02,1.8)),{'mood':awe}),
 ('s6b',2,'hallF',lambda t:(3.6,t),mv((1.2,5.3,2.4,0,.6,1.2,52,-.04),(.2,4.8,2.2,0,.6,1.25,50,.02)),{'whip':1,'mood':happy}),
 # 7 gardener, sea
 ('s7',0,'garden',linear(2.4),mv((.3,-6.2,1.65,-.1,0,1.4,40),(-.1,-5.6,1.6,-.1,0,1.4,40)),{'bw':1}),
 ('s7',1,'garden',linear(3.75),mv((-.1,-4.9,1.55,-.25,0,1.42,40),(-.2,-4.5,1.55,-.1,0,1.45,42)),{'bw':1}),
 ('s7',3,'sea',linear(.15,1.05),mv((.8,-7.6,1.9,.25,0,1.75,40),(.4,-6.8,1.8,.25,0,1.6,40)),{'bw':1}),
 # 8 waves
 ('s8a',0,'sea',linear(2.9),mv((2.2,-7.0,1.0,1.5,0,.95,46),(1.7,-6.0,.95,1.45,0,.9,46)),{'bw':1}),
 ('s8b',0,'hallS',lambda t:(1.0+t%2.6,t),mv((.45,4.6,1.7,-.1,2.4,1.36,46,.03,2.2),(-.05,4.1,1.6,-.1,2.4,1.38,44,-.02,1.7)),{'mute':1,'mood':listen}),
 ('s8c',0,'hallS',lambda t:(.6+t%2.6,t),mv((.0,-3.4,2.3,0,6,2.5,46),(0,-1.6,2.5,0,6,2.65,42)),{'mute':1,'mood':listen}),
 # 9 the legend
 ('s9a',0,'trainx',linear(.9,1.3),mv((.5,-4.2,2.2,0,3,1.95,46),(.1,-2.8,2.0,0,3,2.0,44)),{'card':'#c4161c'}),
 ('s9a',2,'hallF',lambda t:(3.,t),mv((.4,4.9,1.8,.1,2.0,1.35,50,.07),(.05,4.3,1.65,-.05,2.2,1.38,48,-.04)),{'whip':1,'mood':terror,'shake':1}),
 ('s9a',3,'trainx',linear(2.95,1.1),mv((.5,-5.6,1.5,0,3,1.9,56,-.05),(-.2,-6.4,1.6,0,3,1.9,56,.04)),{'whip':-1,'shake':1}),
 ('s9a',4,'trainx',lambda t:min(4.34,3.45+t*.45),mv((-.7,-1.9,1.5,.1,3,2.0,52,.05),(-.3,-3.9,1.8,.1,3,1.9,54,-.03),out),{'whip':1}),
 ('s9b',0,'trainx',lambda t:4.36 if t<.75 else 5.45+1.29*clamp((t-.75)/.75),lambda t,k:(6.2*sin(-.75+.8*k),1.6-7.8*cos(-.75+.8*k),2.0,0,1.2,1.9,48,.03),{'freeze':1}),
 # 10 truth
 ('s10a',0,'trainx',linear(7.1,1.),mv((-.4,-4.4,2.1,0,5,2.35,44,.03),(.05,-3.0,2.4,0,5,2.45,42)),{}),
 ('s10b',0,'hallF',lambda t:(3.2,t),mv((-1.6,4.4,1.7,-.95,2.3,1.36,48,-.03,2.2),(-1.15,4.1,1.6,-.95,2.3,1.38,46,.02,1.8)),{'mood':shrug}),
 ('s10b',2,'hallF',lambda t:(3.2,t+2),mv((-1.0,5.3,2.5,0,.6,1.2,52,.04),(.3,4.9,2.3,0,.6,1.25,50,-.02)),{'whip':1,'mood':lambda i,t:happy(i,t) if i%4==0 else shrug(i,t)}),
 # 11 Bombay
 ('s11',0,'bombayx',linear(.3,1.1),lambda t,k:L3((3.6,-15.5,9.9,1.0,0,9.1,46,.05),(.8,-11,4.2,.2,0,3.6,44,0),eio(k)),{}),
 ('s11',2,'bombayx',linear(3.1),mv((1.4,-8.3,1.4,.1,-1.5,1.7,46,.03),(-.2,-7.6,1.5,0,-1.5,1.7,46,0)),{'whip':1}),
 ('s11',5,'bombayx',linear(3.6),mv((-1.7,-6.6,2.3,.1,-.3,2.75,46,-.07),(-.4,-7.2,2.0,0,-.3,2.5,46,-.02)),{'whip':-1}),
 # 12 one rupee, the train film
 ('s12a',0,'bombayx',linear(3.9,.6),mv((.35,-7.6,1.45,.6,-4.5,1.4,40,0,2.9),(.52,-7.0,1.4,.62,-4.5,1.38,38,0,2.4)),{'coin':1}),
 ('s12b',0,'bombayx',linear(4.0,.45),mv((-1.2,-4.8,1.35,-1.55,-1.3,1.12,40,.03,3.4),(-1.5,-4.1,1.2,-1.6,-1.3,1.12,38,0,2.7)),{'whip':1}),
 ('s12c',0,'train',linear(1.6,1.05),mv((1.2,-6.0,1.7,-.1,8,1.9,42),(1.3,-6.6,2.0,-.1,8,2.0,42)),{'bw':1}),
 # 13 payoff
 ('s13a',0,'news',linear(0),lambda t,k:L3((.5,-1.7,2.5,.05,-.1,0,42,.1,2.9),(-.05,-.75,1.45,-.02,.1,0,40,.02,1.65),eio(k)),{}),
 ('s13b',0,'bombayx',linear(5.35),mv((-.2,-5.4,1.3,.1,-2,1.6,48,-.04),(.1,-7.8,1.7,0,-1,2.2,48,.0),out),{'card':'#f4f1ea'})]
END0=captime.TM['s13b']['e']+.35
SHOTS=[]
for i,(id,n,sc,inn,cam,o) in enumerate(_):
    a=0 if i==0 else C(id,n); b=C(_[i+1][0],_[i+1][1]) if i+1<len(_) else END0; SHOTS.append((a,b,sc,inn,cam,o))
SHOTS.append((END0,TOTAL,'bro',linear(3.4,.8),lambda t,k:L3((-1.2,-5.4,1.6,.12,0,1.25,42),(-.2,-6.8,1.7,.12,0,1.3,42),out(k)),{'final':1}))
def shot(f):
    t=f/FPS
    for i,q in enumerate(SHOTS):
        if q[0]-1e-6<=t<q[1]-1e-6: return i
    return len(SHOTS)-1
def whip(i,t):
    """extra yaw (rad) and blur: settle in from a whip cut, and lead out into the next one"""
    a,b,o=SHOTS[i][0],SHOTS[i][1],SHOTS[i][5]; w=0
    if o.get('whip') and t-a<.17: w+=o['whip']*.55*(1-(t-a)/.17)**2
    n=SHOTS[i+1][5].get('whip',0) if i+1<len(SHOTS) else 0
    if n and b-t<.13: w-=n*.5*(1-(b-t)/.13)**2
    return w
