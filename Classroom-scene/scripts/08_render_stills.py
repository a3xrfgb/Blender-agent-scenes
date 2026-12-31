"""
Classroom Scene — 08: render the delivery stills to renders/.

Outputs (1920 x 1080, PNG):
  renders/main_camera_1920x1080.png        — CAM_Main active, scene render settings
                                              (CYCLES + GPU/OptiX since stage 9: HDRI world,
                                               golden-hour key sun, volumetric haze, dust motes,
                                               16 mm back-right-corner wide CAM_Main since
                                               stage 12 — whole classroom in view)
  renders/teacher_desk_corner_1920x1080.png — temporary 24 mm preview camera looking at the
                                              teacher desk/chair and the framed science
                                              posters on the wall above it

Before rendering, the script enables the Cycles GPU device in this process when one is
available (OPTIX -> CUDA -> CPU fallback), so a clean background rebuild with
--factory-startup uses the same OptiX/OIDN settings as the interactive session. The preview
camera, the active camera and render output settings are restored before returning, so the
scene is left unchanged. Run only after the build scripts that populate the scene
(01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24, 26, 28 and 30) have been applied.

Usage:
    blender --background --python scripts/run_all.py -- --render
    blender --background --python scripts/08_render_stills.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scene = bpy.context.scene
os.makedirs(os.path.join(ROOT, "renders"), exist_ok=True)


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
            return "%s:%s" % (backend, ",".join(d.name for d in gpus))
    try:
        prefs.compute_device_type = "NONE"
        for d in prefs.devices:
            d.use = (d.type == "CPU")
    except Exception:
        pass
    scene.cycles.device = "CPU"
    return "CPU"


_gpu_note = _enable_gpu_if_available()
print("STILLS RENDER DEVICE:", scene.render.engine, _gpu_note, "| samples", getattr(scene.cycles, "samples", "-"),
      "| denoiser", getattr(scene.cycles, "denoiser", "-"))

old_fp = scene.render.filepath
old_cam = scene.camera
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
try:
    # ---------- 1) Main camera still ----------
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.camera = bpy.data.objects.get("CAM_Main") or old_cam
    main_path = os.path.join(ROOT, "renders", "main_camera_1920x1080.png")
    scene.render.filepath = main_path
    bpy.ops.render.render(write_still=True)
    print("MAIN RENDER:", os.path.exists(main_path), os.path.getsize(main_path))

    # ---------- 2) Teacher desk corner preview (temporary camera) ----------
    cam_data = bpy.data.cameras.new("TMP_PreviewCam")
    cam_data.lens = 24.0
    cam_data.sensor_width = 36.0
    cam_data.clip_start = 0.05
    cam_data.clip_end = 100.0
    cam_obj = bpy.data.objects.new("TMP_PreviewCam", cam_data)
    scene.collection.objects.link(cam_obj)
    loc = Vector((0.35, 0.35, 1.62))
    tgt = Vector((-3.15, 2.45, 0.95))
    cam_obj.location = loc
    cam_obj.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam_obj
    prev_path = os.path.join(ROOT, "renders", "teacher_desk_corner_1920x1080.png")
    scene.render.filepath = prev_path
    bpy.ops.render.render(write_still=True)
    print("TEACHER PREVIEW:", os.path.exists(prev_path), os.path.getsize(prev_path))

    scene.camera = old_cam
    bpy.data.objects.remove(cam_obj, do_unlink=True)
    bpy.data.cameras.remove(cam_data)
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode

print("RENDERS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
