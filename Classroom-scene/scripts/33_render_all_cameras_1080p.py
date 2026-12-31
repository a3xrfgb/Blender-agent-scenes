"""
33_render_all_cameras_1080p.py -- Stage 14: render every current camera at 1920 x 1080 with
the final Cycles settings (maximum samples = 50, adaptive sampling, OpenImageDenoise, AgX
Medium High Contrast exposure 0.8, film opaque, PNG RGB 8-bit).

Writes 27 1920 x 1080 PNGs into renders/cameras_1080p/ — one per camera object:
  CAM_Main.png  +  the 26 cameras of 04_Cameras/CAMS_Feature (CAM_ACUnit.png,
  CAM_BackWallQuote.png, ..., CAM_WorldMap.png; alphabetical).
Each still is rendered with scene.camera set to that camera at the saved final render
settings from script 32 (1920x1080 @ 100 %, scene.cycles.samples = 50 as the maximum sample
count, adaptive threshold 0.015 / min 16, OIDN denoise). The script enables OptiX/CUDA in
this process when available (CUDA -> CPU fallback), sets/restores the render scene camera,
filepath and image settings, and leaves CAM_Main as the active scene camera.

Usage: run on the saved scene (after 32 / scene14) or via run_all.py -- --all / --render:
    blender --background --python scripts/33_render_all_cameras_1080p.py
    blender --background --python scripts/run_all.py -- --all
"""
import os
import bpy

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "cameras_1080p")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

RES_X, RES_Y = 1920, 1080
MAX_SAMPLES = 50


def _enable_gpu_if_available():
    if scene.render.engine != "CYCLES":
        return "not-cycles"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except Exception:
        return "no-cycles-prefs"
    for backend in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
        except Exception:
            continue
        gpus = [d for d in prefs.devices if d.type == backend]
        if gpus:
            for d in prefs.devices:
                d.use = (d.type == backend)
            scene.cycles.device = "GPU"
            return "%s:%s" % (backend, ",".join(g.name for g in gpus))
    try:
        prefs.compute_device_type = "NONE"
        for d in prefs.devices:
            d.use = (d.type == "CPU")
    except Exception:
        pass
    scene.cycles.device = "CPU"
    return "CPU"


if scene.render.engine != "CYCLES":
    raise RuntimeError("Scene render engine is %s; run 26_lookdev_cycles_mode_d.py first" % scene.render.engine)
_gpu_note = _enable_gpu_if_available()
print("CAMERA RENDERS DEVICE:", scene.render.engine, _gpu_note, "| saved samples", scene.cycles.samples,
      "| target samples", MAX_SAMPLES, "| resolution", scene.render.resolution_x, "x", scene.render.resolution_y,
      "@", scene.render.resolution_percentage, "%")

main_cam = bpy.data.objects.get("CAM_Main")
feat = bpy.data.collections.get("CAMS_Feature")
if main_cam is None or feat is None:
    raise RuntimeError("CAM_Main / CAMS_Feature missing; run 02 and 10 (or 30) first")
cams = [main_cam] + sorted((o for o in feat.objects if o.type == "CAMERA"), key=lambda o: o.name)
if len(cams) != 27:
    raise RuntimeError("Expected 27 cameras (CAM_Main + 26 feature), found %d" % len(cams))

old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
old_samples = scene.cycles.samples
written = []
try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = RES_X
    scene.render.resolution_y = RES_Y
    scene.render.resolution_percentage = 100
    scene.cycles.samples = MAX_SAMPLES          # maximum samples for final Cycles renders
    for cam in cams:
        scene.camera = cam
        out_path = os.path.join(OUT_DIR, cam.name + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        size = os.path.getsize(out_path)
        written.append((cam.name, cam.data.lens, size))
        print("CAMERA 1080p %-28s lens %5.1f mm -> %s (%d bytes)" % (cam.name, cam.data.lens, os.path.relpath(out_path, ROOT), size))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct
    scene.cycles.samples = old_samples

print("CAMERA RENDERS DONE: %d files in %s at %dx%d, max samples %d, denoise %s | active camera restored: %s"
      % (len(written), os.path.relpath(OUT_DIR, ROOT), RES_X, RES_Y, MAX_SAMPLES,
         scene.cycles.use_denoising, scene.camera.name if scene.camera else None))
