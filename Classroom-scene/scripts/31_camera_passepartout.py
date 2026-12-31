"""
31_camera_passepartout.py -- Stage 13: enable the viewport passepartout on every camera
and set its opacity to 1.0 (fully opaque mask outside the camera frame).

At the user's request ("for all cameras enable passpartout and set it to 1") this sets, on
every camera datablock in the file (CAM_Main + the 26 cameras in CAMS_Feature = 27 camera
datablocks):
    cam_data.show_passepartout = True
    cam_data.passepartout_alpha = 1.0
These are viewport-only display properties: they change how each camera frame is masked in
the 3D viewport when looking through a camera, and do NOT affect Cycles/EEVEE renders,
lighting, materials, geometry or any render setting. The active scene camera stays
CAM_Main. Idempotent; safe to re-run.

Usage: run after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24, 26, 28 and 30
(or via run_all.py, where 31 runs after 30 and before 32/34).
"""
import bpy

scene = bpy.context.scene
cams = [o for o in bpy.data.objects if o.type == 'CAMERA']
changed = 0
for o in cams:
    d = o.data
    before = (bool(d.show_passepartout), round(float(d.passepartout_alpha), 3))
    d.show_passepartout = True
    d.passepartout_alpha = 1.0
    after = (bool(d.show_passepartout), round(float(d.passepartout_alpha), 3))
    if before != after:
        changed += 1
# also cover any camera datablock not tied to an object (none expected in this scene)
orphans = 0
for d in bpy.data.cameras:
    if d.users == 0:
        d.show_passepartout = True
        d.passepartout_alpha = 1.0
        orphans += 1

states = {}
for o in cams:
    key = (bool(o.data.show_passepartout), round(float(o.data.passepartout_alpha), 3))
    states.setdefault(key, []).append(o.name)
print("PASSEPARTOUT: %d camera objects, %d camera datablocks; updated %d objects (+%d orphan datablocks)"
      % (len(cams), len(bpy.data.cameras), changed, orphans))
for key, names in sorted(states.items()):
    print("  show_passepartout=%s passepartout_alpha=%.1f : %d cameras %s"
          % (key[0], key[1], len(names), "(" + ", ".join(sorted(names)[:4]) + (" ..." if len(names) > 4 else "") + ")"))
print("PASSEPARTOUT active scene camera:", scene.camera.name if scene.camera else None,
      "| collection split: CAM_Main direct =",
      sorted(o.name for o in cams if "04_Cameras" in [c.name for c in o.users_collection]),
      "| CAMS_Feature count =", sum(1 for o in cams if "CAMS_Feature" in [c.name for c in o.users_collection]))
print("PASSEPARTOUT done: all %d cameras enabled with alpha 1.0 -> %s"
      % (len(cams), all(bool(o.data.show_passepartout) and abs(o.data.passepartout_alpha - 1.0) < 1e-6 for o in cams)))
