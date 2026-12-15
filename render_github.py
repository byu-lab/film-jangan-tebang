#!/usr/bin/env python3
"""Render chunk film Jangan Tebang Dulu di GitHub Actions.
Env: FRAME_AWAL, FRAME_AKHIR, OUTPUT_DIR, SAMPLES."""
import bpy, os
base = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=os.path.join(base, 'film.blend'))
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = 100
sc.cycles.samples = int(os.environ.get('SAMPLES', '16'))
sc.cycles.use_denoising = True
sc.render.use_persistent_data = True
awal = int(os.environ.get('FRAME_AWAL', '1'))
akhir = int(os.environ.get('FRAME_AKHIR', str(sc.frame_end)))
out = os.path.join(base, os.environ.get('OUTPUT_DIR', 'frames'))
os.makedirs(out, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
for f in range(awal, akhir + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(out, f'frame-{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    print('FRAME', f, flush=True)
