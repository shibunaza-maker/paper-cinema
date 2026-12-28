"""python -I make_voice.py <model dir>  -> audio/voice.wav (24 kHz) + timing.json. Voice: Kokoro-82M am_michael (Apache 2.0)"""
import sys,json,wave,os,numpy as np
from kokoro_onnx import Kokoro
R=os.path.dirname(os.path.abspath(__file__)); M=sys.argv[1]
v=np.fromfile(M+'/am_michael.bin',np.float32).reshape(-1,1,256); np.savez(M+'/voices.npz',am_michael=v)
k=Kokoro(M+'/model.onnx',M+'/voices.npz'); SPD=float(sys.argv[2]) if len(sys.argv)>2 else 1.; FIX=json.load(open(R+'/say.json',encoding='utf-8')); T=[]; out=[np.zeros(int(24000*.25),np.float32)]; n=len(out[0])
for id,txt,gap,SPD in json.load(open(R+'/script.json',encoding='utf-8')):
    ph=k.tokenizer.phonemize(txt,'en-us')
    for x,y in FIX: ph=ph.replace(x,y)
    a,sr=k.create(ph,voice='am_michael',speed=SPD,lang='en-us',is_phonemes=True); a=np.asarray(a,np.float32).ravel()
    e=np.abs(a)>.012; i=np.flatnonzero(e); a=a[max(0,i[0]-300):i[-1]+1500]; f=np.linspace(1,0,1200)
    a=a.copy(); a[-1200:]*=f; T.append(dict(id=id,text=txt,s=n/sr,e=(n+len(a))/sr)); g=np.zeros(int(gap*sr),np.float32); out+=[a,g]; n+=len(a)+len(g)
    print(f"{T[-1]['s']:6.2f} {T[-1]['e']-T[-1]['s']:5.2f} {id:10} {ph}")
x=np.concatenate(out); x*=.89/np.abs(x).max(); w=wave.open(R+'/audio/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
json.dump(dict(total=n/24000,lines=T),open(R+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False); print('TOTAL',n/24000)
