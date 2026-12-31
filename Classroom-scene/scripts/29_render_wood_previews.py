"""
29_render_wood_previews.py -- Stage-10 wood PBR previews rendered with CYCLES (GPU/OptiX
when available, 96 samples + OpenImageDenoise, AgX Medium High Contrast).

Renders nine 1280 x 720 PNGs into renders/previews/wood_pbr/ (scene camera, resolution,
sample count and output settings are restored afterwards; CAM_Main stays active):
  wood_main_cam.png             from the saved CAM_Main (Stage-12 16 mm corner-wide view:
                                whole classroom with oak floor, teak desks, frames and windows)
  wood_floor_desks.png          temp 28 mm camera (2.6, -2.2, 1.35) -> (-1.2, 0.8, 0.55):
                                worn oak plank floor + teak student desks and chairs
  wood_windows_beams.png        temp 24 mm camera (2.3, 0.2, 1.55) -> (-4.25, 0.1, 1.9):
                                oak window joinery, dark ceiling beams, bookcase, wall shelf
  wood_teacher_desk.png         temp 24 mm camera (0.35, 0.35, 1.62) -> (-3.15, 2.45, 0.95):
                                walnut teacher desk/chair, oak window joinery, teak desks
  wood_door_corner.png          temp 24 mm camera (-1.8, 1.9, 1.5) -> (4.25, 2.15, 1.25):
                                oak veneer doors/frame, walnut bookcase, dark frames/baseboards
  wood_bookcase_shelves.png     temp 24 mm camera (0.9, 0.4, 1.5) -> (-3.3, -3.0, 1.15):
                                walnut bookcase, Einstein frame, oak windows, teak chair backs
  wood_poster_frame_atoms.png   temp 45 mm camera (1.55, 2.45, 1.85) -> (2.59, 3.23, 1.84):
                                dark wood Atoms poster frame + oak casing / front wall
  wood_apple_pencils.png        temp 45 mm camera (-2.15, 1.85, 0.98) -> (-2.90, 2.14, 0.80):
                                wooden apple (teak), loose pencil (oak), sticky notes and mug on
                                the walnut teacher desk top
  wood_frame_worldmap.png       from the saved CAM_WorldMap (36 mm): world map in its dark
                                wood frame between the oak wall shelves and corner doors

Contact sheet (_wood_pbr_contact_sheet.png, 3 x 3) is assembled separately with PIL.

Usage:
    blender --background --python scripts/29_render_wood_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "wood_pbr")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)


def _enable_gpu_if_available():
    """Enable OptiX/CUDA in this process when available (a fresh background process has no
    Cycles compute device selected otherwise); falls back to CPU."""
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
print("WOOD PREVIEW RENDER DEVICE:", scene.render.engine, _gpu_note,
      "| samples", getattr(scene.cycles, "samples", "-"))

required = ["TEX_Wood_Floor_Color", "TEX_Wood_DarkWood_Color", "TEX_Wood_OakVeneer_Color",
            "TEX_Wood_Teak_Color", "TEX_Wood_Walnut_Color", "CAM_Main", "CAM_WorldMap"]
missing = [n for n in required if bpy.data.objects.get(n) is None and bpy.data.images.get(n) is None]
if missing:
    raise RuntimeError("Run 28_wood_pbr_textures.py first; missing " + ", ".join(missing))
if scene.render.engine != "CYCLES":
    raise RuntimeError("Scene render engine is %s; run 26_lookdev_cycles_mode_d.py first" % scene.render.engine)

VIEWS = [
    dict(name="wood_main_cam", cam="CAM_Main",
         note="saved CAM_Main (Stage-12 16 mm corner wide): whole room — oak floor, teak desks, window joinery, frames"),
    dict(name="wood_floor_desks", loc=(2.6, -2.2, 1.35), target=(-1.2, 0.8, 0.55), lens=28.0, fstop=6.3,
         note="oak plank floor + teak student desks/chairs + window joinery"),
    dict(name="wood_windows_beams", loc=(2.3, 0.2, 1.55), target=(-4.25, 0.1, 1.90), lens=24.0, fstop=6.3,
         note="oak veneer window joinery, dark wood ceiling beams, walnut bookcase, oak wall shelf"),
    dict(name="wood_teacher_desk", loc=(0.35, 0.35, 1.62), target=(-3.15, 2.45, 0.95), lens=24.0, fstop=6.3,
         note="walnut teacher desk/chair, oak window joinery, teak student desks"),
    dict(name="wood_door_corner", loc=(-1.8, 1.9, 1.5), target=(4.25, 2.15, 1.25), lens=24.0, fstop=6.3,
         note="oak veneer doors/frame, walnut bookcase, dark baseboards/frames, oak floor"),
    dict(name="wood_bookcase_shelves", loc=(0.9, 0.4, 1.5), target=(-3.3, -3.0, 1.15), lens=24.0, fstop=6.3,
         note="walnut bookcase, Einstein frame, oak windows, teak chair backs"),
    dict(name="wood_poster_frame_atoms", loc=(1.55, 2.45, 1.85), target=(2.59, 3.23, 1.84), lens=45.0, fstop=5.6,
         note="dark wood Atoms poster frame close-up on the front wall"),
    dict(name="wood_apple_pencils", loc=(-2.15, 1.85, 0.98), target=(-2.90, 2.14, 0.80), lens=45.0, fstop=4.0,
         note="wooden apple (teak), loose pencil (oak), sticky notes and mug on the walnut desk top"),
    dict(name="wood_frame_worldmap", cam="CAM_WorldMap",
         note="saved CAM_WorldMap (36 mm): world map in its dark wood frame"),
]
for v in VIEWS:
    if "cam" in v and bpy.data.objects.get(v["cam"]) is None:
        raise RuntimeError("Saved camera missing: " + v["cam"])

old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
old_samples = scene.cycles.samples
temp = []
try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.cycles.samples = 96
    for v in VIEWS:
        if "cam" in v:
            ob = bpy.data.objects[v["cam"]]
        else:
            cd = bpy.data.cameras.new("TMP_WoodCam_" + v["name"])
            cd.lens = v["lens"]
            cd.sensor_width = 36.0
            cd.sensor_fit = "AUTO"
            cd.clip_start = 0.03
            cd.clip_end = 100.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = v["fstop"]
            ob = bpy.data.objects.new("TMP_WoodCam_" + v["name"], cd)
            scene.collection.objects.link(ob)
            temp.append((ob, cd))
            ob.location = Vector(v["loc"])
            ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("WOOD PREVIEW %-28s -> %s (%d bytes) | %s"
              % (v["name"], os.path.relpath(out_path, ROOT), os.path.getsize(out_path), v["note"]))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct
    scene.cycles.samples = old_samples
    for ob, cd in temp:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.cameras.remove(cd)

print("WOOD PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| engine:", scene.render.engine, "| samples:", scene.cycles.samples,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
