"""
21_render_stage_previews.py -- QA previews for the back-wall Einstein quote frame and the
re-textured photosynthesis chalkboard, plus a refresh of every feature-camera preview.

Renders (scene's current engine — Cycles since stage 9 — PNG RGB; CAM_Main stays the
active camera, render settings restored, all temporary cameras removed):
  renders/previews/feature_cameras/CAM_<name>.png  640 x 360  for every saved camera in
                                                   04_Cameras/CAMS_Feature (currently 26,
                                                   incl. CAM_BackWallQuote, CAM_Blackboard /
                                                   CAM_BlackboardDetail, CAM_TeacherDesk /
                                                   CAM_TeacherDeskDetail / CAM_TeacherDeskProps /
                                                   CAM_TeacherDeskBooksPencil,
                                                   CAM_ClassroomDetails and the seven hardware
                                                   item cameras CAM_WallOutlets, CAM_ACUnit,
                                                   CAM_LightSwitch, CAM_BaseboardTrim,
                                                   CAM_FireExtinguisher, CAM_CoatHooks,
                                                   CAM_PowerStrip)
  renders/previews/backwall_quote/   (1280 x 720)
      quote_backwall.png        from the saved CAM_BackWallQuote
      quote_detail.png          close oblique temp camera: quote text, name line, frame
      quote_wide_context.png    wide temp camera from the room: back wall + bookcase left
  renders/previews/blackboard/       (1280 x 720)
      blackboard_chalkboard.png from the saved CAM_Blackboard (full chalkboard)
      blackboard_tray_detail.png from the saved CAM_BlackboardDetail (tray close-up)
      blackboard_main_view.png  from the saved CAM_Main (Stage-12 16 mm corner-wide whole-room
                                framing with the chalkboard in view)
      blackboard_diagram_closeup.png  temp camera close-up: title + plant diagram

Contact sheets are assembled separately with PIL (see docs/CLASSROOM_QA.md).

Usage:
    blender --background --python scripts/21_render_stage_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREV = os.path.join(ROOT, "renders", "previews")
scene = bpy.context.scene

required = ["SM_Poster_EinsteinQuote", "ENV_Chalkboard_Slate",
            "CAM_BackWallQuote", "CAM_Blackboard", "CAM_BlackboardDetail", "CAM_Main"]
missing = [n for n in required if bpy.data.objects.get(n) is None]
if missing:
    raise RuntimeError("Run 10_feature_cameras.py, 19_backwall_quote.py and 20_blackboard_texture.py first; missing "
                       + ", ".join(missing))
for d in ("feature_cameras", "backwall_quote", "blackboard"):
    os.makedirs(os.path.join(PREV, d), exist_ok=True)

# ---------------------------------------------------------------- views
FEATURE_NAMES = sorted(o.name for o in bpy.data.collections["CAMS_Feature"].objects)

EXTRA_VIEWS = [
    dict(dir="backwall_quote", name="quote_backwall", cam="CAM_BackWallQuote",
         note="framed Albert Einstein quote poster centred on the back wall (saved CAM_BackWallQuote)"),
    dict(dir="backwall_quote", name="quote_detail", loc=(0.34, -1.80, 2.02), target=(0.0, -3.24, 2.04),
         lens=50.0, fstop=5.6, note="close oblique view: quote text, name line and oak frame"),
    dict(dir="backwall_quote", name="quote_wide_context", loc=(2.35, -1.15, 1.62), target=(-0.55, -3.25, 1.58),
         lens=24.0, fstop=6.3, note="wide context: back wall, centred poster, bookcase at left, desks"),
    dict(dir="blackboard", name="blackboard_chalkboard", cam="CAM_Blackboard",
         note="full chalkboard with the photosynthesis chalk-art texture (saved CAM_Blackboard)"),
    dict(dir="blackboard", name="blackboard_tray_detail", cam="CAM_BlackboardDetail",
         note="chalk tray close-up showing the textured slate behind the chalk (saved CAM_BlackboardDetail)"),
    dict(dir="blackboard", name="blackboard_main_view", cam="CAM_Main",
         note="delivery framing from CAM_Main (Stage-12 16 mm corner-wide view of the whole room with the chalkboard)"),
    dict(dir="blackboard", name="blackboard_diagram_closeup", loc=(0.50, 1.25, 1.78), target=(-0.65, 3.23, 1.80),
         lens=34.0, fstop=5.6, note="temp close-up: PHOTOSYNTHESIS title, plant diagram and leaf labels"),
]

old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
temp = []


def render_to(cam_ob, path, rx, ry):
    scene.camera = cam_ob
    scene.render.resolution_x = rx
    scene.render.resolution_y = ry
    scene.render.resolution_percentage = 100
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"

    # 1) one preview per saved feature camera at 640 x 360 (every camera in CAMS_Feature)
    for name in FEATURE_NAMES:
        cam_ob = bpy.data.objects[name]
        out_path = os.path.join(PREV, "feature_cameras", name + ".png")
        render_to(cam_ob, out_path, 640, 360)
        print("FEATURE PREVIEW %-22s -> %s (%d bytes)" % (name, os.path.relpath(out_path, ROOT), os.path.getsize(out_path)))

    # 2) stage-specific previews at 1280 x 720
    for v in EXTRA_VIEWS:
        if "cam" in v:
            ob = bpy.data.objects[v["cam"]]
            if ob is None:
                raise RuntimeError("Saved camera missing: " + v["cam"])
        else:
            cd = bpy.data.cameras.new("TMP_StageCam_" + v["name"])
            cd.lens = v["lens"]
            cd.sensor_width = 36.0
            cd.sensor_fit = "AUTO"
            cd.clip_start = 0.04
            cd.clip_end = 100.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = v["fstop"]
            ob = bpy.data.objects.new("TMP_StageCam_" + v["name"], cd)
            scene.collection.objects.link(ob)
            temp.append((ob, cd))
            ob.location = Vector(v["loc"])
            ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        out_path = os.path.join(PREV, v["dir"], v["name"] + ".png")
        render_to(ob, out_path, 1280, 720)
        print("STAGE PREVIEW   %-28s -> %s (%d bytes) | %s"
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

print("STAGE PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
