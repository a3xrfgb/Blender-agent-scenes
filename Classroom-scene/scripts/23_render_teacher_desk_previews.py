"""
23_render_teacher_desk_previews.py -- QA previews for the TeacherDesk_Props set dressing.

Renders six 1280 x 720 PNGs into renders/previews/teacher_desk_props/ (scene's current
engine — Cycles since stage 9 — PNG RGB; CAM_Main stays active, render settings restored,
temporary cameras removed):
  desk_props_overview.png        rendered from the saved CAM_TeacherDeskProps (34 mm)
  desk_props_books.png           close temp view of the three scattered textbooks
  desk_props_notebook_writing.png  close temp view: spiral notebook, loose pen/pencil, sticky notes
  desk_props_sunglasses.png      close temp view: folded sunglasses on the blotter
  desk_props_pen_cup_mug.png     close temp view: pen cup + inserts, mug, wooden apple figurine
  desk_props_desk_wide.png       rendered from the saved CAM_TeacherDesk (32 mm, with props)

Contact sheet is assembled separately with PIL (see docs/CLASSROOM_QA.md).

Usage:
    blender --background --python scripts/23_render_teacher_desk_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "teacher_desk_props")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

required = ["SM_TeacherDesk", "SM_TeacherBook_01", "SM_TeacherBook_02", "SM_TeacherBook_03",
            "SM_Notebook_01", "SM_PenCup", "SM_Pen_Loose", "SM_Pencil_Loose",
            "SM_Sunglasses_Frame", "SM_Sunglasses_Lens", "SM_CoffeeMug", "SM_StickyNotes",
            "SM_DeskFigurine", "CAM_TeacherDeskProps", "CAM_TeacherDesk"]
missing = [n for n in required if bpy.data.objects.get(n) is None]
if missing:
    raise RuntimeError("Run 10_feature_cameras.py and 22_teacher_desk_props.py first; missing " + ", ".join(missing))

VIEWS = [
    dict(name="desk_props_overview", cam="CAM_TeacherDeskProps",
         note="teacher desk with all new props (saved CAM_TeacherDeskProps)"),
    dict(name="desk_props_books", loc=(-3.25, 1.48, 1.34), target=(-3.87, 2.17, 0.79), lens=36.0, fstop=5.6,
         note="scattered textbooks 01-03, all three covers visible"),
    dict(name="desk_props_notebook_writing", loc=(-2.85, 1.42, 1.30), target=(-3.28, 2.06, 0.775), lens=34.0, fstop=5.6,
         note="spiral notebook, loose pen, loose pencil and sticky-note pad"),
    dict(name="desk_props_sunglasses", loc=(-2.70, 2.02, 1.22), target=(-3.12, 2.49, 0.775), lens=42.0, fstop=5.6,
         note="folded sunglasses on the blotter beside the blotter pencil"),
    dict(name="desk_props_pen_cup_mug", loc=(-2.18, 1.66, 1.36), target=(-2.77, 2.22, 0.80), lens=34.0, fstop=5.6,
         note="pen cup with leaning pens/pencil, coffee mug, wooden apple figurine"),
    dict(name="desk_props_desk_wide", cam="CAM_TeacherDesk",
         note="teacher desk with props from the saved CAM_TeacherDesk"),
]
for v in VIEWS:
    if "cam" in v and bpy.data.objects.get(v["cam"]) is None:
        raise RuntimeError("Saved camera missing: " + v["cam"] + " (run 10_feature_cameras.py)")


ATMOSPHERE_OBJECTS = {"SM_DustMotes", "SM_Volumetric_Domain"}


def inside_any_mesh(p):
    for o in bpy.data.objects:
        if o.type != "MESH" or o.name in ATMOSPHERE_OBJECTS:
            continue
        mn = Vector((min((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for i in range(3)))
        mx = Vector((max((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for i in range(3)))
        if all(mn[i] + 1e-4 < p[i] < mx[i] - 1e-4 for i in range(3)):
            return o.name
    return None


old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
temp = []
try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    for v in VIEWS:
        if "cam" in v:
            ob = bpy.data.objects[v["cam"]]
        else:
            hit = inside_any_mesh(Vector(v["loc"]))
            if hit:
                raise RuntimeError("Preview camera %s starts inside %s" % (v["name"], hit))
            cd = bpy.data.cameras.new("TMP_DeskCam_" + v["name"])
            cd.lens = v["lens"]
            cd.sensor_width = 36.0
            cd.sensor_fit = "AUTO"
            cd.clip_start = 0.04
            cd.clip_end = 100.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = v["fstop"]
            ob = bpy.data.objects.new("TMP_DeskCam_" + v["name"], cd)
            scene.collection.objects.link(ob)
            temp.append((ob, cd))
            ob.location = Vector(v["loc"])
            ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("DESK PREVIEW %-28s -> %s (%d bytes) | %s"
              % (v["name"], os.path.relpath(out_path, ROOT), os.path.getsize(out_path), v["note"]))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct
    for ob, cd in temp:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.cameras.remove(cd)

print("DESK PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
