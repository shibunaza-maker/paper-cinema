"""score + narration -> audio/mix.wav (48 kHz stereo). blender -b -P mix.py"""
import wave,os,numpy as np
R=os.path.dirname(os.path.abspath(__file__))+'/audio/'
def rd(p): w=wave.open(p); d=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; return d.reshape(-1,w.getnchannels()),w.getframerate()
m,_=rd(R+'score.wav'); v,sr=rd(R+'voice.wav'); v=v[:,0]; n=len(m); t=np.arange(n)/48000
F=np.fft.rfft(v); f=np.fft.rfftfreq(len(v),1/sr); g=(f>70)*(1+.35*np.exp(-((f-170)/90)**2)+.3*np.exp(-((f-4200)/1600)**2)); F2=np.zeros(len(v)+1,complex); F2[:len(F)]=F*g; v=np.fft.irfft(F2,2*len(v))*2; v=np.pad(v,(0,max(0,n-len(v))))[:n]   # exact 2x resample
H=480; e=np.sqrt(np.convolve(v**2,np.ones(H)/H,'same')); c=np.minimum(1,(np.maximum(e,1e-5)/.11)**-.35); c=np.where(e>.11,c,1); v=v*np.convolve(c,np.ones(H)/H,'same'); v=np.tanh(v/np.abs(v).max()*1.9)*.82
on=(np.convolve(np.abs(v),np.ones(4800)/4800,'same')>.008).astype(float); k=np.ones(14400)/14400; d=np.clip(np.convolve(on,k,'same')*1.3,0,1); duck=1-.76*d
wet=np.zeros(n); [wet.__iadd__(np.roll(v,int(s*48000))*q) for s,q in((.031,.07),(.047,.05),(.071,.035))]
x=m*duck[:,None]*.72+(v+wet)[:,None]; pk=np.abs(x).max(); x=np.tanh(x/.95*1.05)*.92/np.tanh(max(1,pk)/.95*1.05) if pk>.92 else x
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); s=on>0; print('MIX voice',round(r(v[s]),1),'music under voice',round(r((.72*m*duck[:,None])[s]),1),'music alone',round(r((.72*m*duck[:,None])[~s]),1),'peak',round(np.abs(x).max(),2),'len',n/48000)
ME=__import__('json').load(open(R+'../meta.json',encoding='utf-8'))['shots']; q=(t>ME[28]['s']+.4)&(t<ME[29]['s']+.8); print('MIX score in the silence',round(r(m[q]),1),'clipped',int((np.abs(x)>.99).sum()))
w=wave.open(R+'mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
