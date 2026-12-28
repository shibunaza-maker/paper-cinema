import json,os,wave,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(R+'/timing.json',encoding='utf-8')); TOTAL=J['total']; TM={l['id']:l for l in J['lines']}
CH={'s1a':['TODAY IS','y:DECEMBER 28TH.'],'s1b':['A DAY WIDELY CELEBRATED','y:AS THE BIRTHDAY OF CINEMA.'],'s1c':['ON THIS VERY DAY,','y:IN 1895,','SOMETHING EXTRAORDINARY','HAPPENED','INSIDE A SMALL HALL','y:IN PARIS.'],
's2a':['BEHIND THIS','INCREDIBLE MOMENT','WERE TWO BROTHERS…'],'s2b':['AUGUSTE LUMIÈRE,','AND LOUIS LUMIÈRE.'],'s2c':['y:THE LUMIÈRE BROTHERS!'],'s3':['INSIDE THE SALON INDIEN','OF THE GRAND CAFÉ','IN PARIS,','THEY PRESENTED','y:TEN SILENT SHORT FILMS,','EACH LASTING','AROUND FIFTY SECONDS.'],
's4a':['THESE FILMS WERE CAPTURED','y:ON 35 MM FILM,','AND PROJECTED USING','A REMARKABLE','y:HAND-CRANKED MACHINE','CALLED…'],'s4b':['y:THE CINÉMATOGRAPHE!'],'s5a':['r:THE LIGHTS WENT OUT.'],'s5b':['AN IMAGE OF A FACTORY','APPEARED ON THE SCREEN.'],'s5c':['AND SUDDENLY…'],'s5d':['THE PEOPLE IN THE PICTURE','y:BEGAN TO MOVE!'],
's6a':['WORKERS WERE WALKING OUT','OF THE LUMIÈRE FACTORY.'],'s6b':['FOR AN AUDIENCE ACCUSTOMED','TO STILL PHOTOGRAPHS,','IT MUST HAVE FELT','y:LIKE MAGIC.'],'s7':['THEN CAME A GARDENER,','GETTING SPRAYED','y:IN THE FACE WITH WATER,','FOLLOWED BY PEOPLE','JUMPING INTO THE SEA','FROM A WOODEN PIER.'],
's8a':['EVEN THE OCEAN WAVES','WERE MOVING ON THE SCREEN!'],'s8b':['BUT THERE WAS','r:SOMETHING MISSING…'],'s8c':['y:THE SOUND OF THOSE WAVES.'],'s9a':["YOU'VE PROBABLY HEARD",'THE STORY OF','TERRIFIED SPECTATORS','r:RUNNING AWAY','AS A TRAIN RUSHED','TOWARD THEM ON THE SCREEN.'],'s9b':["BUT HERE'S THE TRUTH…"],
's10a':["THE TRAIN WASN'T EVEN",'r:AMONG THOSE TEN FILMS!'],'s10b':["AND THERE'S NO",'RELIABLE EVIDENCE','THAT AUDIENCES','ACTUALLY FLED IN TERROR.'],'s11':['JUST OVER SIX MONTHS LATER,','y:ON JULY 7TH, 1896,','THIS EXTRAORDINARY','INVENTION','y:REACHED INDIA,',"AT WATSON'S HOTEL",'IN BOMBAY!'],
's12a':['ADMISSION COST','g:JUST ONE RUPEE.'],'s12b':['AND AMONG THE SIX FILMS','SHOWN WAS…'],'s12c':['y:ARRIVAL OF A TRAIN!'],'s13a':["THAT DAY'S NEWSPAPER",'ADVERTISEMENT CALLED IT…'],'s13b':['g:“THE MARVEL OF THE CENTURY!”']}
def syl(x):   # rough spoken length: vowels groups + digits read out
    import re
    x=re.sub(r'^\w:','',x).replace('28TH','twenty eighth').replace('1895','eighteen ninety five').replace('1896','eighteen ninety six').replace('7TH','seventh').replace('35 MM','thirty five millimeter').lower()
    return len(re.findall(r'[aeiouyéè]+',x))-.35*len(re.findall(r'[^aeiou\W]e\b',x))+(.9 if re.search(r'[,.…!]$',x) else 0)
if os.path.exists(R+'/audio/voice.wav'):
    w=wave.open(R+'/audio/voice.wav'); v=np.abs(np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)); env=v[:len(v)//240*240].reshape(-1,240).mean(1)/32768; w.close()
else: env=np.ones(int(TOTAL*100)+100)   # no recording yet: split captions by estimated word length only
caps=[]; C={}
for l in J['lines']:
    c=CH[l['id']]; k=[syl(x) for x in c]; tot=sum(k); t=l['s']; cut=[l['s']]
    for x in k[:-1]:
        t+=x/tot*(l['e']-l['s']); a,b=max(int((t-.3)*100),int(cut[-1]*100)+20),int((t+.3)*100); g=np.convolve(env[a:b],np.ones(5)/5,'same')*(1+1.6*np.abs(np.arange(a,b)/100-t)); cut.append((a+int(np.argmin(g)))/100+.02)
    C[l['id']]=[round(q-.05,3) for q in cut]; cut.append(l['e']+.1)
    for x,a,b in zip(c,cut,cut[1:]): q=x.split(':',1); caps.append([round(a-.03,3),round(b-.03,3),q[-1],q[0] if len(q)>1 else 'w'])
