import bpy, os, time
import os
HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else "."
P = os.path.join(HERE, "viaduto_anim.blend")
OUT = os.environ.get("OUT_DIR", "/tmp/frames_anim")
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=P)
sc=bpy.context.scene
sc.render.engine="CYCLES"; sc.cycles.device="CPU"
sc.cycles.samples=2; sc.cycles.use_denoising=False
sc.cycles.max_bounces=2
sc.cycles.use_fast_gi=True; sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=0.25
sc.render.resolution_x=360; sc.render.resolution_y=640; sc.render.resolution_percentage=100
sc.render.image_settings.file_format="JPEG"; sc.render.image_settings.quality=92
sc.render.use_persistent_data=True
sc.render.filepath=OUT + "/f"
sc.frame_start=1; sc.frame_end=5345
t0=time.time()
for f in range(1,5346):
    out=f"{OUT}/f{f:05d}.jpg"
    if os.path.exists(out): continue
    sc.frame_set(f); sc.render.filepath=out[:out.rfind('.')]
    bpy.ops.render.render(write_still=True)
    if f % 100 == 0:
        dt=time.time()-t0
        print(f"frame {f}/5345 · {dt/60:.1f} min · {dt/f:.2f}s/frame", flush=True)
print("ANIM RENDER DONE", flush=True)
