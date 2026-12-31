"""
15_render_door_solar_previews.py — QA preview renders for the new corner doors and the
hanging solar system.

Renders six 1280 x 720 PNGs into renders/previews/doors_solar/ with temporary cameras that
are removed afterwards (CAM_Main stays active, render settings restored):
  door_view.png             — from the classroom toward the corner double doors, basketball,
                              wastebasket and right wall
  door_closeup_lites.png    — close view of the glazed leaves, muntins, lever handles and the
                              bright hallway window seen through the glass
  corner_basketball.png     — low angle on the basketball, wastebasket and lower door panels
  solar_system_full.png     — whole hanging mobile from below (Sun to Neptune + boom + canister)
  solar_system_inner.png    — close-up Sun, Mercury, Venus, Earth, Moon, Mars
  solar_system_outer.png    — close-up Jupiter, Saturn with rings, Uranus, Neptune

Usage (live Blender or background):
    blender --background --python scripts/15_render_door_solar_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "doors_solar")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

required = ["ENV_Door_Frame", "ENV_Door_Leaf_L", "ENV_Door_Leaf_R", "ENV_Door_Exterior",
            "SM_DoorCorner_Basketball", "SM_Solar_Frame", "SM_Solar_Sun", "SM_Solar_Neptune"]
missing = [n for n in required if bpy.data.objects.get(n) is None]
if missing:
    raise RuntimeError("Run 13_doors_and_corner_ball.py and 14_hanging_solar_system.py first; missing " + ", ".join(missing))

VIEWS = [
    dict(name="door_view", loc=(1.35, -0.80, 1.32), target=(4.05, 2.12, 1.38), lens=29.0, fstop=6.3,
         note="double doors + corner basketball/wastebasket + right wall"),
    dict(name="door_closeup_lites", loc=(2.95, 1.52, 1.50), target=(4.33, 2.18, 1.34), lens=33.0, fstop=5.6,
         note="glazed leaves, muntins, levers and hallway window"),
    dict(name="corner_basketball", loc=(2.05, 0.95, 1.15), target=(3.86, 2.64, 0.56), lens=30.0, fstop=6.3,
         note="basketball, wastebasket and lower door panels"),
    dict(name="solar_system_full", loc=(0.92, -2.65, 1.40), target=(0.96, -0.62, 2.30), lens=24.0, fstop=7.1,
         note="whole mobile from below"),
    dict(name="solar_system_inner", loc=(0.14, -1.72, 2.02), target=(0.14, -0.62, 2.32), lens=27.0, fstop=5.6,
         note="Sun, Mercury, Venus, Earth, Moon, Mars"),
    dict(name="solar_system_outer", loc=(1.62, -2.15, 1.86), target=(1.62, -0.64, 2.26), lens=27.0, fstop=6.3,
         note="Jupiter, Saturn + rings, Uranus, Neptune"),
]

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
        cd = bpy.data.cameras.new("TMP_DoorSolarCam_" + v["name"])
        cd.lens = v["lens"]
        cd.sensor_width = 36.0
        cd.sensor_fit = "AUTO"
        cd.clip_start = 0.04
        cd.clip_end = 100.0
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = v["fstop"]
        ob = bpy.data.objects.new("TMP_DoorSolarCam_" + v["name"], cd)
        scene.collection.objects.link(ob)
        temp.append((ob, cd))
        ob.location = Vector(v["loc"])
        ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
        cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("DOOR/SOLAR PREVIEW %-22s -> %s (%d bytes) | %s"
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

print("DOOR/SOLAR PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
