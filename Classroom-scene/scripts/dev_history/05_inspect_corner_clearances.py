import bpy
from mathutils import Vector

def wbox(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = (min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))
    mx = (max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))
    return mn, mx

print("--- ENV/win objects touching left wall or front wall corner zone ---")
for ob in sorted(bpy.data.objects, key=lambda o: o.name):
    if ob.type != 'MESH': continue
    if not (ob.name.startswith("ENV_") or ob.name.startswith("LGT_") or ob.name.startswith("CAM_")): continue
    mn, mx = wbox(ob)
    near_left = mn[0] < -4.0 and mx[0] > -4.7
    near_front = mx[1] > 3.0 and mn[1] < 3.6
    if (near_left or near_front) and mn[2] < 1.5:
        print(f"{ob.name:30s} X[{mn[0]:.3f},{mx[0]:.3f}] Y[{mn[1]:.3f},{mx[1]:.3f}] Z[{mn[2]:.3f},{mx[2]:.3f}]")

print("--- objects in front-left quadrant (X < -2.0, Y > 1.4) ---")
for ob in sorted(bpy.data.objects, key=lambda o: o.name):
    if ob.type != 'MESH' or ob.name.startswith("ENV_"): continue
    mn, mx = wbox(ob)
    if mx[0] > -4.6 and mn[0] < -2.0 and mx[1] > 1.4:
        print(f"{ob.name:24s} X[{mn[0]:.3f},{mx[0]:.3f}] Y[{mn[1]:.3f},{mx[1]:.3f}] Z[{mn[2]:.3f},{mx[2]:.3f}] loc={tuple(round(v,3) for v in ob.location)}")

print("--- teacher objects ---")
for n in ("SM_TeacherDesk", "SM_TeacherChair"):
    ob = bpy.data.objects.get(n)
    mn, mx = wbox(ob)
    print(n, "loc", tuple(round(v,4) for v in ob.location), "rotZ", round(ob.rotation_euler.z, 4),
          "X[%.3f,%.3f] Y[%.3f,%.3f] Z[%.3f,%.3f]" % (mn[0],mx[0],mn[1],mx[1],mn[2],mx[2]))
