"""python-in-blender contact sheet: -- out.jpg cols w h files..."""
import bpy,sys,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; out,c,w,h=A[0],int(A[1]),int(A[2]),int(A[3]); F=A[4:]; r=-(-len(F)//c); S=np.zeros((r*h,c*w,4),np.float32); S[...,3]=1
for i,f in enumerate(F):
    im=bpy.data.images.load(f); im.scale(w,h); a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); y=(r-1-i//c)*h; S[y:y+h,(i%c)*w:(i%c+1)*w]=a.reshape(h,w,4)
o=bpy.data.images.new('o',c*w,r*h); o.pixels.foreach_set(S.ravel()); o.filepath_raw=out; o.file_format='JPEG'; o.save()
