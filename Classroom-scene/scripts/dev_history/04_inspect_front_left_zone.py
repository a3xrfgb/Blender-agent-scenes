import bpy
from mathutils import Vector

def wbox(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = (min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))
    mx = (max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))
    return mn, mx

print("--- ENV objects in front-left region (minX < -2.0 and maxY > 1.6) ---")
rows = []
for ob in bpy.data.objects:
    if ob.type != 'MESH': continue
    mn, mx = wbox(ob)
    if mn[0] < -2.0 and mx[1] > 1.6 and mn[2] < 1.2:
        rows.append((ob.name, mn, mx))
for name, mn, mx in sorted(rows):
    print(f"{name:32s} X[{mn[0]:.3f},{mx[0]:.3f}] Y[{mn[1]:.3f},{mx[1]:.3f}] Z[{mn[2]:.3f},{mx[2]:.3f}]")

print("--- student desks/chairs with X < -1.4 ---")
for ob in bpy.data.objects:
    if ob.name.startswith(("SM_Desk_R", "SM_Chair_R")):
        mn, mx = wbox(ob)
        if mx[0] > -2.6 and mn[0] < -1.2:
            print(f"{ob.name:20s} X[{mn[0]:.3f},{mx[0]:.3f}] Y[{mn[1]:.3f},{mx[1]:.3f}] Z[{mn[2]:.3f},{mx[2]:.3f}]")
