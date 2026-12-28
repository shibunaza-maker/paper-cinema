"""frame table for the look pass: shot options, whip blur, captions"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,paper,shots; from kit import *
import captime; caps=captime.caps
fr=[]
for f in range(round(shots.TOTAL*24)):
    i=shots.shot(f); q=shots.SHOTS[i]; d=1/96; b=(shots.whip(i,f/24+d)-shots.whip(i,f/24-d)) if q[0]<f/24-d and f/24+d<q[1] else 0; fr.append([i,round(f/24-q[0],4),round(max(abs(b)*2.2,abs(shots.whip(i,f/24))*.45),4)])
json.dump(dict(total=len(fr),caps=caps,frames=fr,shots=[dict(s=q[0],e=q[1],n=q[2],**{k:v for k,v in q[5].items() if k!='mood'}) for q in shots.SHOTS]),open(kit.ROOT+'/meta.json','w',encoding='utf-8'),ensure_ascii=False)
for c in caps: print(c)
print('FRAMES',len(fr))
