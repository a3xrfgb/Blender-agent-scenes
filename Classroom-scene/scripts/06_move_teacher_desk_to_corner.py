import bpy
from mathutils import Vector

desk = bpy.data.objects["SM_TeacherDesk"]
chair = bpy.data.objects["SM_TeacherChair"]

# Reposition: far front-left corner, clear of wall, baseboard, window sill nose, casing, student row 1 and chalk tray
desk.location.x = -3.34
desk.location.y = 2.28
desk.location.z = 0.0
chair.location.x = -3.58
chair.location.y = 2.86
chair.location.z = 0.0
# keep existing yaw on chair (9 deg) so it stays slightly angled; desk stays square
bpy.context.view_layer.update()

def wbox(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    return ((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)),
            (max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))

def exact_wbox(ob):
    pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return ((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)),
            (max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))

tgts = {"SM_TeacherDesk": desk, "SM_TeacherChair": chair}
for n, ob in tgts.items():
    mn, mx = exact_wbox(ob)
    print(n, "loc", tuple(round(v,3) for v in ob.location), "rotZ_deg", round(ob.rotation_euler.z*57.2958,2),
          "scale", tuple(round(v,3) for v in ob.scale),
          "X[%.4f,%.4f] Y[%.4f,%.4f] Z[%.4f,%.4f]" % (mn[0],mx[0],mn[1],mx[1],mn[2],mx[2]),
          "mods", [m.type for m in ob.modifiers])

# Pairwise AABB separation check against every other mesh in the scene
def gap(a, b):
    # returns max separation along any axis (positive = separated, negative = overlap depth)
    return max(b[0][i] - a[1][i] for i in range(3)) if False else max(max(a[0][i] - b[1][i], b[0][i] - a[1][i]) for i in range(3))

others = [(o.name, wbox(o)) for o in bpy.data.objects if o.type == 'MESH' and o.name not in tgts]
for n, ob in tgts.items():
    a = wbox(ob)
    overlaps = []
    nearest = []
    for on, b in others:
        g = gap(a, b)
        # vertical overlap required for a true intersection
        zov = min(a[1][2], b[1][2]) - max(a[0][2], b[0][2])
        if zov > 0:
            nearest.append((g, on, zov))
            if g <= 0.0:
                overlaps.append((on, round(g,4), round(zov,4)))
    nearest.sort()
    print(n, "intersecting meshes (AABB, shared Z):", overlaps if overlaps else "NONE")
    print(n, "nearest 4:", [(round(g,4), on) for g, on, z in nearest[:4]])

# Key clearances
dmn, dmx = exact_wbox(desk); cmn, cmx = exact_wbox(chair)
print("clearance desk-left to sill nose X=-4.175:", round(dmn[0] - (-4.175), 4),
      "| to baseboard face X=-4.228:", round(dmn[0] - (-4.228), 4))
print("clearance desk maxZ to sill nose bottom Z=0.838:", round(0.838 - dmx[2], 4))
print("clearance chair-back to front baseboard face Y=3.228:", round(3.228 - cmx[1], 4),
      "| to front wall Y=3.25:", round(3.25 - cmx[1], 4))
print("clearance desk-right to student R1C1 desk X=-2.270:", round((-2.270) - dmx[0], 4))
print("clearance desk-right to chalkboard frame edge X=-1.885:", round((-1.885) - dmx[0], 4))
print("minZ desk/chair:", round(dmn[2],5), round(cmn[2],5))
print("collection:", [o.name for o in bpy.data.collections["Hero_TeacherDesk"].objects])
