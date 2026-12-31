"""
12_render_poster_previews.py — QA preview renders for FrontWall_ScienceArt.

Renders four 1280x720 PNG previews into renders/previews/posters/ using temporary cameras
(created, used and removed; CAM_Main stays the active scene camera and the scene is left
unchanged):
  posters_left_wall.png        — landscape pair behind the teacher desk (PeriodicTable + Planets)
  posters_right_wall.png       — portrait pair opposite the chalkboard (AtomModel + VolcanoDiagram)
  posters_closeup_periodic.png — oblique close-up of the wooden frame / print / wall junction
  posters_frontwall_wide.png   — whole front wall with both poster pairs and the chalkboard

Usage (live Blender session or background):
    blender --background --python scripts/12_render_poster_previews.py
    (or exec the file through run_all's run_script pattern after 11_science_posters.py)
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "posters")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

# QA guard: this script only renders; the posters must already be built.
required = ["SM_Poster_PeriodicTable", "SM_Poster_Planets", "SM_Poster_AtomModel", "SM_Poster_VolcanoDiagram"]
missing = [n for n in required if bpy.data.objects.get(n) is None]
if missing:
    raise RuntimeError("Run 11_science_posters.py first; missing " + ", ".join(missing))

VIEWS = [
    dict(name="posters_left_wall", loc=(-2.35, -0.55, 1.86), target=(-3.0675, 3.25, 2.045),
         lens=52.0, note="landscape pair behind teacher desk"),
    dict(name="posters_right_wall", loc=(3.15, -0.45, 1.70), target=(3.0675, 3.25, 1.865),
         lens=58.0, note="portrait pair opposite the chalkboard"),
    dict(name="posters_closeup_periodic", loc=(-2.72, 2.12, 2.26), target=(-3.30, 3.245, 2.23),
         lens=58.0, note="oblique close-up: wood frame, print, wall junction"),
    dict(name="posters_frontwall_wide", loc=(0.05, -3.00, 1.60), target=(0.0, 3.25, 1.88),
         lens=21.0, note="whole front wall: both poster pairs + chalkboard"),
]

# save render state
old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
temp_objs = []

try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100

    for v in VIEWS:
        cd = bpy.data.cameras.new("TMP_PosterPreviewCam_" + v["name"])
        cd.lens = v["lens"]
        cd.sensor_width = 36.0
        cd.sensor_fit = "AUTO"
        cd.clip_start = 0.05
        cd.clip_end = 100.0
        cd.dof.use_dof = False
        ob = bpy.data.objects.new("TMP_PosterPreviewCam_" + v["name"], cd)
        scene.collection.objects.link(ob)
        temp_objs.append((ob, cd))
        ob.location = Vector(v["loc"])
        ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("POSTER PREVIEW %-28s -> %s (%d bytes) | %s"
              % (v["name"], os.path.relpath(out_path, ROOT), os.path.getsize(out_path), v["note"]))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct
    for ob, cd in temp_objs:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.cameras.remove(cd)

print("POSTER PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
