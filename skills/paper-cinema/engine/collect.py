import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,paper; from kit import *; import scenes,shots
sc=lambda n,t:kit.ROOT+'/tex/blank.png'
os.makedirs(kit.ROOT+'/tex',exist_ok=True); im=bpy.data.images.new('blank',8,8); im.filepath_raw=kit.ROOT+'/tex/blank.png'; im.file_format='PNG'; im.save()
for n in 'streetx bron hallF trainx bombayx factory garden baby blanket sea train'.split(): kit.C=reset(); paper._pm.clear(); (getattr(shots,n,None) or getattr(scenes,n))(lambda *a,**k:None,sc)
json.dump(paper.SPECS,open(kit.ROOT+'/specs.json','w'),indent=0); print('SPECS',len(paper.SPECS))
