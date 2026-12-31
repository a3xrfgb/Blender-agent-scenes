"""
27_render_lookdev_previews.py -- Stage-9 Mode D lookdev previews rendered with CYCLES
(GPU/OptiX when available, 96 samples + OpenImageDenoise, AgX Medium High Contrast).

Renders seven 1280 x 720 PNGs into renders/previews/lookdev_cycles/ (scene camera,
resolution, sample count and output settings are restored afterwards; CAM_Main stays active):
  lookdev_main_cam.png               from the saved CAM_Main (Stage-12 16 mm back-right corner
                                     wide view of the whole classroom in golden-hour light)
  lookdev_golden_hour_wide.png       temp 24 mm camera (3.55, 2.55, 1.58) -> (-3.2, -0.8, 1.20):
                                     whole-room golden-hour rake, sun patches, dust specks
  lookdev_windows_sky.png            temp 28 mm camera (2.2, -2.3, 1.55) -> (-4.25, 0.3, 1.55):
                                     four left-wall windows, HDRI sky, sun patches on floor/desks
  lookdev_sun_shafts_desks.png       temp 24 mm camera (2.90, 2.10, 1.55) -> (-2.6, -1.2, 1.15):
                                     sun shafts across the desk grid, solar mobile, back-wall quote
  lookdev_dust_motes_backlit.png     temp 45 mm camera (-0.5, 0.75, 1.32) -> (-4.25, 0.15, 2.05):
                                     backlit dust motes + haze glow against two windows / HDRI sun
  lookdev_glass_window_closeup.png   temp 40 mm camera (-2.55, 0.755, 1.50) -> (-4.55, 0.755, 1.85):
                                     Cycles architectural glass, mullions, HDRI sun disc, dust motes
  lookdev_teacher_desk_props.png     from the saved CAM_TeacherDeskProps (warm sunlit desk props
                                     showing the polished PBR materials)

Contact sheet (_lookdev_cycles_contact_sheet.png, 2 x 4) is assembled separately with PIL.

Usage:
    blender --background --python scripts/27_render_lookdev_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "lookdev_cycles")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

required = ["SM_Volumetric_Domain", "SM_DustMotes", "LGT_Key_Sun", "CAM_Main", "CAM_TeacherDeskProps",
            "ENV_Win01_Glass", "TEX_HDRI_QwantaniAfternoon"]
missing = [n for n in required if bpy.data.objects.get(n) is None and bpy.data.images.get(n) is None]
if missing:
    raise RuntimeError("Run 26_lookdev_cycles_mode_d.py first; missing " + ", ".join(missing))
if scene.render.engine != "CYCLES":
    raise RuntimeError("Scene render engine is %s; run 26_lookdev_cycles_mode_d.py first" % scene.render.engine)

VIEWS = [
    dict(name="lookdev_main_cam", cam="CAM_Main",
         note="saved CAM_Main (Stage-12 16 mm corner wide): whole classroom — windows, teacher desk, desks, chalkboard, solar mobile"),
    dict(name="lookdev_golden_hour_wide", loc=(3.55, 2.55, 1.58), target=(-3.2, -0.8, 1.20), lens=24.0, fstop=5.6,
         note="whole-room golden-hour rake: HDRI sky + warm sun patches across desks and oak floor"),
    dict(name="lookdev_windows_sky", loc=(2.2, -2.3, 1.55), target=(-4.25, 0.3, 1.55), lens=28.0, fstop=5.6,
         note="four left-wall windows with HDRI sky, sunlight patches, desks and teacher desk"),
    dict(name="lookdev_sun_shafts_desks", loc=(2.90, 2.10, 1.55), target=(-2.6, -1.2, 1.15), lens=24.0, fstop=5.6,
         note="golden-hour sun shafts across the desk grid, solar mobile and back-wall Einstein poster"),
    dict(name="lookdev_dust_motes_backlit", loc=(-0.5, 0.75, 1.32), target=(-4.25, 0.15, 2.05), lens=45.0, fstop=5.6,
         note="backlit dust motes and bounded haze glow against two windows with the HDRI sun disc"),
    dict(name="lookdev_glass_window_closeup", loc=(-2.55, 0.755, 1.50), target=(-4.55, 0.755, 1.85), lens=40.0, fstop=5.6,
         note="Cycles glass with transparent-shadow light path, oak mullions, HDRI sky/sun and dust motes"),
    dict(name="lookdev_teacher_desk_props", cam="CAM_TeacherDeskProps",
         note="saved CAM_TeacherDeskProps: sun-warmed teacher-desk props and polished PBR materials"),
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
            cd = bpy.data.cameras.new("TMP_LookdevCam_" + v["name"])
            cd.lens = v["lens"]
            cd.sensor_width = 36.0
            cd.sensor_fit = "AUTO"
            cd.clip_start = 0.05
            cd.clip_end = 100.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = v["fstop"]
            ob = bpy.data.objects.new("TMP_LookdevCam_" + v["name"], cd)
            scene.collection.objects.link(ob)
            temp.append((ob, cd))
            ob.location = Vector(v["loc"])
            ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("LOOKDEV PREVIEW %-30s -> %s (%d bytes) | %s"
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

print("LOOKDEV PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| engine:", scene.render.engine, "| samples:", scene.cycles.samples,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
