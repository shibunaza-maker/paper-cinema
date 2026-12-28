"""frames/ + audio/mix.wav -> out/film.mp4 (H.264 + AAC), encoded by Blender"""
import bpy, glob, json, os
ROOT=os.path.dirname(os.path.abspath(__file__)); fr=sorted(glob.glob(os.path.join(ROOT,"frames","f*.jpg"))); n=json.load(open(os.path.join(ROOT,"meta.json"),encoding="utf-8"))["total"]; assert len(fr)==n,f"{len(fr)} of {n} frames"
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render
r.resolution_x,r.resolution_y,r.resolution_percentage=1080,1920,100; r.fps=24; sc.frame_start,sc.frame_end=1,len(fr); sc.view_settings.view_transform="Standard"
ed=sc.sequence_editor_create(); c=ed.strips if hasattr(ed,"strips") else ed.sequences
v=c.new_image("pic",fr[0],channel=1,frame_start=1,fit_method="ORIGINAL")
for f in fr[1:]: v.elements.append(os.path.basename(f))
c.new_sound("score",os.path.join(ROOT,"audio","mix.wav"),channel=2,frame_start=1)
i=r.image_settings
if hasattr(i,"media_type"): i.media_type="VIDEO"
i.file_format="FFMPEG"; f=r.ffmpeg; f.format,f.codec="MPEG4","H264"; f.constant_rate_factor="NONE"; f.video_bitrate,f.maxrate,f.minrate,f.buffersize=14000,20000,0,28000; f.ffmpeg_preset="REALTIME"; f.gopsize=24
f.audio_codec,f.audio_bitrate,f.audio_channels,f.audio_mixrate="AAC",192,"STEREO",48000
r.filepath=os.path.join(ROOT,"out",os.environ.get("FILM_OUT","film.mp4")); r.use_sequencer=True; bpy.ops.render.render(animation=True); print("COMPOSE OK")
