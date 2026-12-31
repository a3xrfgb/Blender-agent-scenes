"""
13_doors_and_corner_ball.py — real double doors with glazed lites by the front-right corner,
plus the basketball sitting in that corner.

What is built
-------------
00_Environment/ENV_Doors (new dedicated sub-collection):
  ENV_Door_Cutter      hidden Boolean cutter (keep it hidden; it is the doorway aperture)
  ENV_Door_Frame       oak casing + cap, jamb/head liners, centre astragal, brass threshold
  ENV_Door_Leaf_L      left oak door leaf: stiles/rails, raised lower panel, 2 x 3-lite
  ENV_Door_Leaf_R      right oak door leaf            glazed window, glass, lever + hinges + kickplate
  ENV_Door_Exterior    hallway box behind the doors (far wall, side walls, floor, ceiling and
                       a bright oak-framed daylight window at the end of the hall)
The right wall (ENV_Wall_Right) and its baseboard (ENV_Baseboard_Right) each receive a
non-destructive Boolean DIFFERENCE modifier ("Doors_Opening") using ENV_Door_Cutter, so the
doorway is a real opening through the 0.25 m wall (Y 1.45-2.85, Z 0-2.42) rather than a decal.
The existing 0.13 m baseboard is cut at the casing edges; the casing covers the cut ends.

02_Set_Dressing/SD_DoorCorner (new dedicated sub-collection):
  SM_DoorCorner_Basketball  orange pebbled basketball (dia. 0.24 m) with three graphite seam
                            rings, resting on the floor at (3.50, 2.82) beside the wastebasket
                            and the new doors.

Door placement
--------------
Right wall, room face X = 4.25 (room is toward -X): double doors centred on Y = 2.15,
rough opening Y 1.45-2.85 x Z 0-2.42, clear opening Y 1.50-2.80 (1.30 m) x Z 0.018-2.37;
each leaf 0.642 m wide x 2.34 m tall x 46 mm thick, closed, meeting at Y = 2.15 under an oak
astragal. Room-side faces: casing X = 4.222, leaf X = 4.322, glass X = 4.344-4.350.

Materials: existing M_ENV_OakWindow_Z (oak, vertical grain), M_ENV_Glass_Window (alpha 0.12
glazing), M_Hero_Brass_Hardware (levers, hinges, kickplates, threshold), M_ENV_Plaster_Wall,
M_ENV_Plaster_Ceiling, M_ENV_OakFloor_Worn (hallway), plus new M_Door_Basketball and
M_Door_Hallway_Daylight (the bright window at the end of the hall). No light objects added.

Idempotent: clears only ENV_Door_*/SM_DoorCorner_* objects, their collections, their orphan
meshes, the two new materials when unused, and the Doors_Opening Boolean modifiers before
rebuilding. All coordinates are world metres; every object keeps rotation (0,0,0) and scale
(1,1,1) with geometry baked.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- dimensions (metres)
# right wall: X 4.25 (room face) .. 4.50 (outside face)
CY = 2.15
OPEN_Y0, OPEN_Y1 = CY - 0.70, CY + 0.70      # 1.45 .. 2.85 rough opening
OPEN_Z1 = 2.42
WALL_IN, WALL_OUT = 4.25, 4.50
JAMB = 0.05
CLEAR_Y0, CLEAR_Y1 = OPEN_Y0 + JAMB, OPEN_Y1 - JAMB      # 1.50 .. 2.80
HEAD_Z0 = 2.37
CASING_FACE = 4.222
CASING_T = 0.028
CASING_SIDE_W = 0.10
CASING_HDR_H = 0.10
LEAF_X0, LEAF_X1 = 4.322, 4.368
LEAF_Z0, LEAF_Z1 = 0.020, 2.360
LEAF_T = LEAF_X1 - LEAF_X0
STILE = 0.095
MID_GAP = 0.012
BALL_R = 0.12
BALL_POS = (3.50, 2.82, BALL_R)

# ---------------------------------------------------------------- collections
def child_col(parent, name):
    if parent is None:
        raise RuntimeError("Parent collection missing while creating " + name)
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in parent.children:
        parent.children.link(c)
    return c


env_parent = bpy.data.collections.get("00_Environment")
sd_parent = bpy.data.collections.get("02_Set_Dressing")
col_door = child_col(env_parent, "ENV_Doors")
col_ball = child_col(sd_parent, "SD_DoorCorner")

# ---------------------------------------------------------------- idempotent cleanup
for c in (col_door, col_ball):
    for o in list(c.objects):
        bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith("ENV_Door") or o.name.startswith("SM_DoorCorner_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and (me.name.startswith("ENV_Door") or me.name.startswith("SM_DoorCorner_")):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.users == 0 and m.name in ("M_Door_Basketball", "M_Door_Hallway_Daylight"):
        bpy.data.materials.remove(m)

for nm in ("ENV_Wall_Right", "ENV_Baseboard_Right"):
    ob = bpy.data.objects.get(nm)
    if ob is not None:
        for mod in list(ob.modifiers):
            if mod.name == "Doors_Opening":
                ob.modifiers.remove(mod)

wall = bpy.data.objects.get("ENV_Wall_Right")
base = bpy.data.objects.get("ENV_Baseboard_Right")
if wall is None or base is None:
    raise RuntimeError("ENV_Wall_Right / ENV_Baseboard_Right missing; run 01_environment.py first")

# ---------------------------------------------------------------- materials
OAK = bpy.data.materials.get("M_ENV_OakWindow_Z")
GLASS = bpy.data.materials.get("M_ENV_Glass_Window")
BRASS = bpy.data.materials.get("M_Hero_Brass_Hardware")
PLASTER = bpy.data.materials.get("M_ENV_Plaster_Wall")
CEILING = bpy.data.materials.get("M_ENV_Plaster_Ceiling")
FLOOR = bpy.data.materials.get("M_ENV_OakFloor_Worn")
GRAPHITE = bpy.data.materials.get("M_SD_Graphite")
for nm, mat in (("M_ENV_OakWindow_Z", OAK), ("M_ENV_Glass_Window", GLASS), ("M_Hero_Brass_Hardware", BRASS),
                ("M_ENV_Plaster_Wall", PLASTER), ("M_ENV_Plaster_Ceiling", CEILING),
                ("M_ENV_OakFloor_Worn", FLOOR), ("M_SD_Graphite", GRAPHITE)):
    if mat is None:
        raise RuntimeError("Required existing material missing: " + nm)


def make_basketball_material():
    m = bpy.data.materials.new("M_Door_Basketball")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (420, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (100, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-720, 20)
    noise = nt.nodes.new("ShaderNodeTexNoise"); noise.location = (-500, 60)
    noise.label = "Pebbled leather"
    noise.inputs["Scale"].default_value = 190.0
    noise.inputs["Detail"].default_value = 2.0
    noise.inputs["Roughness"].default_value = 0.55
    bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-200, -60)
    bump.inputs["Strength"].default_value = 0.28
    bump.inputs["Distance"].default_value = 0.0012
    nt.links.new(coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs[0], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    bsdf.inputs["Base Color"].default_value = (0.52, 0.155, 0.032, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.72
    bsdf.inputs["Specular IOR Level"].default_value = 0.32
    bsdf.inputs["Metallic"].default_value = 0.0
    m.diffuse_color = (0.52, 0.155, 0.032, 1.0)
    m.roughness = 0.72
    return m


def make_daylight_material():
    m = bpy.data.materials.new("M_Door_Hallway_Daylight")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (320, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (0, 0)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    bsdf.inputs["Base Color"].default_value = (0.58, 0.72, 0.90, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.45
    bsdf.inputs["Specular IOR Level"].default_value = 0.20
    bsdf.inputs["Emission Color"].default_value = (0.72, 0.84, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 1.35
    m.diffuse_color = (0.58, 0.72, 0.90, 1.0)
    return m


BALL_MAT = make_basketball_material()
DAYLIGHT = make_daylight_material()


# ---------------------------------------------------------------- bmesh builder
class MB:
    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []

    def slot(self, mat):
        if mat not in self.mats:
            self.mats.append(mat)
        return self.mats.index(mat)

    def _new_faces(self, before):
        return [f for f in self.bm.faces if f not in before]

    def box(self, x0, x1, y0, y1, z0, z1, mat, smooth=False):
        before = set(self.bm.faces)
        mx = Matrix.Translation(((x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5)) @ \
            Matrix.Diagonal((abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), 1.0))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=mx)
        fs = self._new_faces(before)
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs

    def cylinder(self, p1, p2, r, mat, segs=18, smooth=True, caps=True, r2=None):
        p1, p2 = Vector(p1), Vector(p2)
        d = p2 - p1
        L = d.length
        q = Vector((0, 0, 1)).rotation_difference(d.normalized())
        mx = Matrix.Translation((p1 + p2) * 0.5) @ q.to_matrix().to_4x4()
        before = set(self.bm.faces)
        kw = dict(cap_ends=caps, cap_tris=False, segments=segs, radius1=r,
                  radius2=r if r2 is None else r2, depth=L, matrix=mx)
        try:
            bmesh.ops.create_cone(self.bm, **kw)
        except TypeError:
            kw.pop("radius1"); kw.pop("radius2")
            kw["diameter1"] = 2 * r; kw["diameter2"] = 2 * (r if r2 is None else r2)
            bmesh.ops.create_cone(self.bm, **kw)
        fs = self._new_faces(before)
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs

    def sphere(self, center, radius, mat, u=20, v=12, smooth=True):
        before = set(self.bm.faces)
        center = Vector(center)
        kw = dict(u_segments=u, v_segments=v, radius=radius, matrix=Matrix.Translation(center))
        try:
            bmesh.ops.create_uvsphere(self.bm, **kw)
        except TypeError:
            kw.pop("radius"); kw["diameter"] = radius * 2
            bmesh.ops.create_uvsphere(self.bm, **kw)
        fs = self._new_faces(before)
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs

    def torus(self, center, R, r, mat, rot_xy=None, major=40, minor=8):
        bm = self.bm
        center = Vector(center)
        if rot_xy is None:
            rot_xy = Matrix.Identity(4)
        grid = []
        for i in range(major):
            u = 2.0 * math.pi * i / major
            row = []
            for j in range(minor):
                v = 2.0 * math.pi * j / minor
                rr = R + r * math.cos(v)
                p = Vector((rr * math.cos(u), rr * math.sin(u), r * math.sin(v)))
                row.append(bm.verts.new(center + (rot_xy @ p)))
            grid.append(row)
        fs = []
        mi = self.slot(mat)
        for i in range(major):
            i2 = (i + 1) % major
            for j in range(minor):
                j2 = (j + 1) % minor
                f = bm.faces.new((grid[i][j], grid[i2][j], grid[i2][j2], grid[i][j2]))
                f.material_index = mi
                f.smooth = True
                fs.append(f)
        return fs


def finish(name, mb, col, bevel=None, wn=False, angle=35.0):
    bm = mb.bm
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name + "_mesh")
    bm.to_mesh(me)
    bm.free()
    for m in mb.mats:
        me.materials.append(m)
    me.update()
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    ob.location = (0.0, 0.0, 0.0)
    ob.rotation_euler = (0.0, 0.0, 0.0)
    ob.scale = (1.0, 1.0, 1.0)
    if bevel:
        b = ob.modifiers.new("Bevel", "BEVEL")
        b.width = bevel
        b.segments = 2
        b.limit_method = "ANGLE"
        b.angle_limit = math.radians(angle)
        b.use_clamp_overlap = True
        try:
            b.harden_normals = True
        except Exception:
            pass
    if wn:
        w = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        w.keep_sharp = True
        w.weight = 50
        try:
            w.mode = "FACE_AREA"
        except Exception:
            pass
    return ob


# ---------------------------------------------------------------- 1) doorway cutter + Boolean opening
cutter_mb = MB()
cutter_mb.box(4.20, 4.56, OPEN_Y0, OPEN_Y1, -0.02, OPEN_Z1, OAK)
cutter = finish("ENV_Door_Cutter", cutter_mb, col_door, bevel=None, wn=False)
cutter.hide_render = True
try:
    cutter.hide_set(True)
except Exception:
    pass
cutter.display_type = "WIRE"
cutter["helper"] = "Boolean DIFFERENCE cutter for ENV_Wall_Right and ENV_Baseboard_Right"

for target in (wall, base):
    mod = target.modifiers.new("Doors_Opening", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.object = cutter
    try:
        mod.solver = "EXACT"
    except Exception:
        pass
    mod.use_self = False

bpy.context.view_layer.update()
deps = bpy.context.evaluated_depsgraph_get()


def local_ray_misses_hole(obj, world_point, world_dir):
    ev = obj.evaluated_get(deps)
    inv = ev.matrix_world.inverted()
    o = inv @ Vector(world_point)
    d = (inv.to_3x3() @ Vector(world_dir)).normalized()
    hit, loc, nrm, idx = ev.ray_cast(o, d, distance=5.0)
    return (not hit), (ev.matrix_world @ loc if hit else None)


wall_miss, wall_hit = local_ray_misses_hole(wall, (3.0, CY, 0.60), (1, 0, 0))
base_miss, base_hit = local_ray_misses_hole(base, (3.0, CY, 0.06), (1, 0, 0))
print("DOORWAY RAY TEST (through opening centre): wall pass=%s hit=%s | baseboard pass=%s hit=%s"
      % (wall_miss, wall_hit, base_miss, base_hit))
if not wall_miss or not base_miss:
    raise RuntimeError("Doorway Boolean did not cut the wall/baseboard opening")
# outside the opening the wall must still block
wall_block, _ = local_ray_misses_hole(wall, (3.0, 1.20, 1.20), (1, 0, 0))
if wall_block:
    raise RuntimeError("Boolean cutter removed too much wall")
print("DOORWAY RAY TEST (solid wall beside opening): blocked=%s" % (not wall_block))

# ---------------------------------------------------------------- 2) door frame, casing, liners, astragal, threshold
fm = MB()
# side casings and header casing, proud of the wall on the room side
fm.box(CASING_FACE, WALL_IN, OPEN_Y0 - CASING_SIDE_W, OPEN_Y0, 0.0, OPEN_Z1, OAK)
fm.box(CASING_FACE, WALL_IN, OPEN_Y1, OPEN_Y1 + CASING_SIDE_W, 0.0, OPEN_Z1, OAK)
fm.box(CASING_FACE, WALL_IN, OPEN_Y0 - CASING_SIDE_W, OPEN_Y1 + CASING_SIDE_W, OPEN_Z1, OPEN_Z1 + CASING_HDR_H, OAK)
# crown cap over the header casing
fm.box(CASING_FACE - 0.019, WALL_IN, OPEN_Y0 - CASING_SIDE_W - 0.025, OPEN_Y1 + CASING_SIDE_W + 0.025,
       OPEN_Z1 + CASING_HDR_H, OPEN_Z1 + CASING_HDR_H + 0.030, OAK)
# jamb liners (inside the wall thickness) and head liner
fm.box(WALL_IN, WALL_OUT, OPEN_Y0, CLEAR_Y0, 0.0, OPEN_Z1, OAK)
fm.box(WALL_IN, WALL_OUT, CLEAR_Y1, OPEN_Y1, 0.0, OPEN_Z1, OAK)
fm.box(WALL_IN, WALL_OUT, OPEN_Y0, OPEN_Y1, HEAD_Z0, OPEN_Z1, OAK)
# applied stop strips on the room side of the jambs + head
for y0, y1 in ((CLEAR_Y0, CLEAR_Y0 + 0.016), (CLEAR_Y1 - 0.016, CLEAR_Y1)):
    fm.box(4.292, LEAF_X0, y0, y1, 0.020, HEAD_Z0, OAK)
fm.box(4.292, LEAF_X0, CLEAR_Y0, CLEAR_Y1, HEAD_Z0 - 0.016, HEAD_Z0, OAK)
# centre astragal covering the meeting gap
fm.box(4.298, LEAF_X0, CY - 0.009, CY + 0.009, LEAF_Z0, LEAF_Z1, OAK)
# brass threshold/saddle
fm.box(WALL_IN, WALL_OUT, CLEAR_Y0, CLEAR_Y1, 0.0, 0.018, BRASS)
# pivot/floor stops
for yc in (CLEAR_Y0 + 0.055, CLEAR_Y1 - 0.055):
    fm.cylinder((LEAF_X0 + 0.012, yc, 0.018), (LEAF_X0 + 0.012, yc, 0.030), 0.014, BRASS, segs=16)
frame = finish("ENV_Door_Frame", fm, col_door, bevel=0.0014, wn=True, angle=35.0)

# ---------------------------------------------------------------- 3) two glazed door leaves
def build_leaf(name, side, y0, y1):
    mb = MB()
    xl, xr = y0 + STILE, y1 - STILE
    # stiles
    mb.box(LEAF_X0, LEAF_X1, y0, y0 + STILE, LEAF_Z0, LEAF_Z1, OAK)
    mb.box(LEAF_X0, LEAF_X1, y1 - STILE, y1, LEAF_Z0, LEAF_Z1, OAK)
    # rails: bottom, lock, top
    mb.box(LEAF_X0, LEAF_X1, xl, xr, LEAF_Z0, 0.260, OAK)
    mb.box(LEAF_X0, LEAF_X1, xl, xr, 0.940, 1.070, OAK)
    mb.box(LEAF_X0, LEAF_X1, xl, xr, LEAF_Z1 - 0.105, LEAF_Z1, OAK)
    # recessed lower panel + raised field
    mb.box(4.336, 4.354, xl, xr, 0.260, 0.940, OAK)
    mb.box(4.319, 4.339, xl + 0.045, xr - 0.045, 0.305, 0.895, OAK)
    # glazing: one sheet set under the frame/muntins (2 x 3 lites)
    gz0, gz1 = 1.070, LEAF_Z1 - 0.105
    mb.box(4.344, 4.350, xl - 0.006, xr + 0.006, gz0 - 0.006, gz1 + 0.006, GLASS)
    ymid = (xl + xr) * 0.5
    mb.box(4.330, 4.362, ymid - 0.011, ymid + 0.011, gz0, gz1, OAK)
    for k in (1, 2):
        zc = gz0 + (gz1 - gz0) * k / 3.0
        mb.box(4.330, 4.362, xl, xr, zc - 0.011, zc + 0.011, OAK)
    # lever handle on the meeting stile, pointing away from the centre
    yh = (y1 - 0.050) if side == "L" else (y0 + 0.050)
    dirn = -1.0 if side == "L" else 1.0
    zh = 1.005
    mb.cylinder((4.298, yh, zh), (4.322, yh, zh), 0.027, BRASS, segs=22)          # rose
    mb.cylinder((4.286, yh, zh), (4.298, yh, zh), 0.011, BRASS, segs=14)          # neck
    mb.cylinder((4.286, yh, zh), (4.286, yh + dirn * 0.145, zh), 0.0105, BRASS, segs=14)  # lever
    mb.sphere((4.286, yh + dirn * 0.145, zh), 0.0118, BRASS, u=14, v=8)           # lever tip
    # three hinges on the outer edge
    y_hinge = y0 + 0.003 if side == "L" else y1 - 0.003
    for zc in (0.36, 1.19, 2.03):
        mb.cylinder((4.310, y_hinge, zc - 0.055), (4.310, y_hinge, zc + 0.055), 0.0105, BRASS, segs=14)
        mb.cylinder((4.318, y_hinge, zc - 0.060), (4.318, y_hinge, zc + 0.060), 0.0075, BRASS, segs=12)
    # brass kick plate on the bottom rail
    mb.box(4.318, 4.323, xl + 0.003, xr - 0.003, 0.052, 0.200, BRASS)
    ob = finish(name, mb, col_door, bevel=0.0012, wn=True, angle=35.0)
    ob["side"] = "left" if side == "L" else "right"
    return ob


left_w = (CLEAR_Y1 - CLEAR_Y0 - MID_GAP) * 0.5      # 0.644
leaf_l_y0 = CLEAR_Y0 + 0.002
leaf_l_y1 = leaf_l_y0 + left_w                      # 1.502 .. 2.146? recompute precisely below
leaf_r_y1 = CLEAR_Y1 - 0.002
leaf_r_y0 = leaf_r_y1 - left_w
# guarantee exact 0.012 m meeting gap centred on CY
leaf_l_y1 = CY - MID_GAP * 0.5
leaf_r_y0 = CY + MID_GAP * 0.5
leaf_l_y0 = leaf_l_y1 - left_w
leaf_r_y1 = leaf_r_y0 + left_w
leaf_l = build_leaf("ENV_Door_Leaf_L", "L", leaf_l_y0, leaf_l_y1)
leaf_r = build_leaf("ENV_Door_Leaf_R", "R", leaf_r_y0, leaf_r_y1)

# ---------------------------------------------------------------- 4) exterior hallway / daylight backdrop
em = MB()
# far wall, side walls, ceiling, floor (outside the room, X 4.50 .. 5.65)
em.box(5.55, 5.65, 0.90, 3.40, 0.0, 3.00, PLASTER)
em.box(4.50, 5.65, 0.90, 0.98, 0.0, 3.00, PLASTER)
em.box(4.50, 5.65, 3.32, 3.40, 0.0, 3.00, PLASTER)
em.box(4.50, 5.60, 0.90, 3.40, 2.92, 3.02, CEILING)
em.box(4.50, 5.60, 0.90, 3.40, -0.06, 0.0, FLOOR)
# bright oak-framed daylight window on the far wall (seen through the door lites)
em.box(5.540, 5.548, 1.72, 2.86, 1.20, 2.36, DAYLIGHT)
em.box(5.530, 5.552, 1.68, 1.72, 1.16, 2.40, OAK)
em.box(5.530, 5.552, 2.86, 2.90, 1.16, 2.40, OAK)
em.box(5.530, 5.552, 1.68, 2.90, 1.16, 1.20, OAK)
em.box(5.530, 5.552, 1.68, 2.90, 2.36, 2.40, OAK)
em.box(5.532, 5.552, 2.275, 2.305, 1.20, 2.36, OAK)
em.box(5.532, 5.552, 1.72, 2.86, 1.765, 1.795, OAK)
exterior = finish("ENV_Door_Exterior", em, col_door, bevel=None, wn=False)

# ---------------------------------------------------------------- 5) basketball in the corner
bm_mb = MB()
cx, cy, cz = BALL_POS
bm_mb.sphere((cx, cy, cz), BALL_R * 0.992, BALL_MAT, u=28, v=16, smooth=True)
# seam rings: outer radius 0.1158 + 0.0042 = 0.1200 = BALL_R, so they touch Z=0 and stand 3.2 mm proud of the orb
bm_mb.torus((cx, cy, cz), BALL_R * 0.965, 0.0042, GRAPHITE, rot_xy=Matrix.Identity(4), major=40, minor=8)
bm_mb.torus((cx, cy, cz), BALL_R * 0.965, 0.0042, GRAPHITE,
            rot_xy=Matrix.Rotation(math.radians(90), 4, "X"), major=40, minor=8)
bm_mb.torus((cx, cy, cz), BALL_R * 0.965, 0.0042, GRAPHITE,
            rot_xy=Matrix.Rotation(math.radians(90), 4, "Y"), major=40, minor=8)
ball = finish("SM_DoorCorner_Basketball", bm_mb, col_ball, bevel=None, wn=False)
ball["radius_m"] = BALL_R
ball["diameter_m"] = 2.0 * BALL_R

bpy.context.view_layer.update()

# ---------------------------------------------------------------- report + checks
def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


print("ENV_Doors (child of 00_Environment):")
for o in sorted(col_door.objects, key=lambda x: x.name):
    mn, mx = wbbox(o)
    print("  %-20s %-7s X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f | verts %d polys %d | mats %s | mods %s%s"
          % (o.name, o.type, mn.x, mx.x, mn.y, mx.y, mn.z, mx.z, len(o.data.vertices), len(o.data.polygons),
             [m.name for m in o.data.materials], [m.type for m in o.modifiers],
             " | HIDDEN cutter" if o.hide_render else ""))
print("Door leaves: L %.3f..%.3f | R %.3f..%.3f | meeting gap %.3f..%.3f | leaf size %.3f x %.3f x %.3f m"
      % (leaf_l_y0, leaf_l_y1, leaf_r_y0, leaf_r_y1, leaf_l_y1, leaf_r_y0, leaf_l_y1 - leaf_l_y0, LEAF_Z1 - LEAF_Z0, LEAF_T))
print("Wall Boolean modifiers: ENV_Wall_Right=%s ENV_Baseboard_Right=%s"
      % ([(m.name, m.type) for m in wall.modifiers], [(m.name, m.type) for m in base.modifiers]))
print("Clutter check - basketball:", ball.name, "world centre", tuple(round(v, 3) for v in BALL_POS),
      "bbox", [tuple(round(x, 3) for x in wbbox(ball)[0]), tuple(round(x, 3) for x in wbbox(ball)[1])])

if cutter.hide_render is not True:
    raise RuntimeError("Door cutter must stay hidden from render")
for o in (frame, leaf_l, leaf_r, exterior, ball):
    if tuple(round(v, 6) for v in o.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in o.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + o.name)
bmn, bmx = wbbox(ball)
if abs(bmn.z) > 1e-3:
    raise RuntimeError("Basketball is not resting on the floor (Z min %.4f)" % bmn.z)
if bmn.x < 3.08 and bmx.x > 2.76 and bmn.y < 3.10 and bmx.y > 2.78:
    raise RuntimeError("Basketball intersects the wastebasket")
if bmx.x > 4.222:
    raise RuntimeError("Basketball intrudes into the door casing")
print("TOTAL OBJECTS / MATERIALS:", len(bpy.data.objects), "/", len(bpy.data.materials))
