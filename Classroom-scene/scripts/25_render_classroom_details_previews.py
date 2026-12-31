"""
25_render_classroom_details_previews.py -- QA previews for the Classroom_Details stage.

Renders seven 1280 x 720 PNGs into renders/previews/classroom_details/ (scene's current
engine — Cycles since stage 9 — PNG RGB; CAM_Main stays active, render settings restored).
Every view is rendered directly from a saved camera in 04_Cameras/CAMS_Feature (no
temporary cameras):
  details_corner_overview.png           from CAM_ClassroomDetails  (back-right corner overview)
  details_ac_unit.png                   from CAM_ACUnit           (AC cabinet, louvers, LED, plinth)
  details_coat_hooks.png                from CAM_CoatHooks        (oak cubby rail + five double hooks)
  details_light_switch.png              from CAM_LightSwitch      (switch plate by the corner doors)
  details_fire_extinguisher.png         from CAM_FireExtinguisher (wet-chemical sign label, gauge, bracket)
  details_teacher_outlet_powerstrip.png from CAM_PowerStrip       (teacher-area outlet + cable + surge strip)
  details_baseboards_outlet.png         from CAM_BaseboardTrim    (left-wall baseboard trim infill + outlet)

Contact sheet is assembled separately with PIL.

Usage:
    blender --background --python scripts/25_render_classroom_details_previews.py
"""
import os
import bpy

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "classroom_details")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

VIEWS = [
    dict(name="details_corner_overview", cam="CAM_ClassroomDetails",
         note="back-right corner: AC unit, coat-hook rail and back/right wall outlets"),
    dict(name="details_ac_unit", cam="CAM_ACUnit",
         note="low-wall AC cabinet: plinth on floor, louver grilles, control LED and status label"),
    dict(name="details_coat_hooks", cam="CAM_CoatHooks",
         note="oak cubby rail with five steel double hooks on the back wall right section"),
    dict(name="details_light_switch", cam="CAM_LightSwitch",
         note="light switch plate between the world map and the corner door casing"),
    dict(name="details_fire_extinguisher", cam="CAM_FireExtinguisher",
         note="red wet-chemical extinguisher with textured sign label, gauge, dual handles, hose and steel wall bracket"),
    dict(name="details_teacher_outlet_powerstrip", cam="CAM_PowerStrip",
         note="teacher-area outlet, plug, curved cable and surge strip at the floor by the desk edge"),
    dict(name="details_baseboards_outlet", cam="CAM_BaseboardTrim",
         note="left wall: baseboard trim infill under the window with the outlet above it"),
]

missing = [v["cam"] for v in VIEWS if bpy.data.objects.get(v["cam"]) is None]
if missing:
    raise RuntimeError("Run 10_feature_cameras.py and 24_classroom_details.py first; missing " + ", ".join(missing))

old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    for v in VIEWS:
        ob = bpy.data.objects[v["cam"]]
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("DETAIL PREVIEW %-34s <- %-22s -> %s (%d bytes) | %s"
              % (v["name"], v["cam"], os.path.relpath(out_path, ROOT), os.path.getsize(out_path), v["note"]))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct

print("DETAIL PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
