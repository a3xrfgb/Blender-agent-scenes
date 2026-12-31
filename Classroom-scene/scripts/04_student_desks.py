import bpy, bmesh, math, random
from mathutils import Vector, Matrix

scene = bpy.context.scene

# ---------- Collections ----------
for name in ["00_Environment", "01_Hero_Assets", "02_Set_Dressing", "03_Lights", "04_Cameras", "05_Atmosphere"]:
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in scene.collection.children:
        try: scene.collection.children.link(c)
        except RuntimeError: pass
hero_parent = bpy.data.collections["01_Hero_Assets"]
col = bpy.data.collections.get("Hero_StudentDesks")
if col is None:
    col = bpy.data.collections.new("Hero_StudentDesks")
if col.name not in hero_parent.children:
    hero_parent.children.link(col)

# ---------- Material helpers ----------
def new_material(name):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m, nt, bsdf

def C(c3): return (c3[0], c3[1], c3[2], 1.0)
def coord(nt): return nt.nodes.new("ShaderNodeTexCoord").outputs["Object"]

def mnode(nt, vec, scale=(1,1,1), rot=(0,0,0), loc=(0,0,0)):
    n = nt.nodes.new("ShaderNodeMapping")
    n.inputs["Location"].default_value = loc
    n.inputs["Rotation"].default_value = rot
    n.inputs["Scale"].default_value = scale
    nt.links.new(vec, n.inputs["Vector"])
    return n.outputs["Vector"]

def noise(nt, vec, scale, detail=5.0, rough=0.55, distortion=0.0):
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    n.inputs["Roughness"].default_value = rough
    n.inputs["Distortion"].default_value = distortion
    nt.links.new(vec, n.inputs["Vector"])
    return n

def ramp(nt, fac, stops):
    r = nt.nodes.new("ShaderNodeValToRGB")
    els = r.color_ramp.elements
    els[0].position = stops[0][0]; els[0].color = stops[0][1]
    els[1].position = stops[-1][0]; els[1].color = stops[-1][1]
    for pos, colr in stops[1:-1]:
        e = els.new(pos); e.color = colr
    nt.links.new(fac, r.inputs["Fac"])
    return r

def mixrgb(nt, blend, fac, c1, c2):
    mx = nt.nodes.new("ShaderNodeMixRGB")
    mx.blend_type = blend
    if isinstance(fac, (int, float)): mx.inputs["Fac"].default_value = fac
    else: nt.links.new(fac, mx.inputs["Fac"])
    if isinstance(c1, tuple): mx.inputs["Color1"].default_value = c1
    else: nt.links.new(c1, mx.inputs["Color1"])
    if isinstance(c2, tuple): mx.inputs["Color2"].default_value = c2
    else: nt.links.new(c2, mx.inputs["Color2"])
    return mx.outputs["Color"]

def maprange(nt, val, fmin, fmax, tmin, tmax):
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.clamp = True
    mr.inputs["From Min"].default_value = fmin
    mr.inputs["From Max"].default_value = fmax
    mr.inputs["To Min"].default_value = tmin
    mr.inputs["To Max"].default_value = tmax
    if isinstance(val, (int, float)): mr.inputs["Value"].default_value = val
    else: nt.links.new(val, mr.inputs["Value"])
    return mr.outputs["Result"]

def bump(nt, bsdf, height, strength, distance):
    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = strength
    b.inputs["Distance"].default_value = distance
    nt.links.new(height, b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])

# ---------- Hero materials ----------
def mat_wood(name, dark, light, axis='X', rough=0.36, strength=0.12, spec=0.5, coat=0.16):
    m, nt, bsdf = new_material(name)
    vec = coord(nt)
    if axis == 'X': fs = (0.32, 20.0, 20.0); bs = (0.16, 2.6, 2.6)
    elif axis == 'Y': fs = (20.0, 0.32, 20.0); bs = (2.6, 0.16, 2.6)
    else: fs = (20.0, 20.0, 0.32); bs = (2.6, 2.6, 0.16)
    mid = tuple((dark[i] + light[i]) * 0.5 for i in range(3))
    fvec = mnode(nt, vec, scale=fs)
    fn = noise(nt, fvec, scale=2.0, detail=9.0, rough=0.62, distortion=1.2)
    fr = ramp(nt, fn.outputs["Fac"], [(0.30, C(dark)), (0.50, C(mid)), (0.72, C(light))])
    bvec = mnode(nt, vec, scale=bs)
    bn = noise(nt, bvec, scale=2.0, detail=4.0, rough=0.55, distortion=0.6)
    br = ramp(nt, bn.outputs["Fac"], [(0.35, (0.68, 0.64, 0.60, 1.0)), (0.65, (1.0, 1.0, 1.0, 1.0))])
    base = mixrgb(nt, 'MULTIPLY', 1.0, fr.outputs["Color"], br.outputs["Color"])
    nt.links.new(base, bsdf.inputs["Base Color"])
    rough_out = maprange(nt, fn.outputs["Fac"], 0.30, 0.70, rough - 0.08, rough + 0.10)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = spec
    bsdf.inputs["Coat Weight"].default_value = coat
    bsdf.inputs["Coat Roughness"].default_value = 0.22
    bump(nt, bsdf, fn.outputs["Fac"], strength, 0.0012)
    return m

def mat_steel():
    m, nt, bsdf = new_material("M_Hero_Steel_Painted")
    vec = coord(nt)
    n = noise(nt, vec, scale=16.0, detail=4.0, rough=0.55, distortion=0.3)
    col = ramp(nt, n.outputs["Fac"], [(0.30, C((0.050, 0.064, 0.074))), (0.70, C((0.112, 0.132, 0.144)))])
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    r = maprange(nt, n.outputs["Fac"], 0.30, 0.70, 0.34, 0.50)
    nt.links.new(r, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 0.55
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    bsdf.inputs["Coat Weight"].default_value = 0.12
    bsdf.inputs["Coat Roughness"].default_value = 0.30
    micro = noise(nt, vec, scale=140.0, detail=3.0, rough=0.5, distortion=0.0)
    bump(nt, bsdf, micro.outputs["Fac"], 0.05, 0.0005)
    return m

def mat_rubber():
    m, nt, bsdf = new_material("M_Hero_Rubber_Foot")
    vec = coord(nt)
    n = noise(nt, vec, scale=55.0, detail=3.0, rough=0.6, distortion=0.0)
    col = ramp(nt, n.outputs["Fac"], [(0.30, C((0.014, 0.014, 0.016))), (0.70, C((0.036, 0.036, 0.038)))])
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.88
    bsdf.inputs["Specular IOR Level"].default_value = 0.25
    return m

M_WOOD = mat_wood("M_Hero_Desk_Wood_Oak", (0.175, 0.086, 0.032), (0.560, 0.345, 0.150), 'X', rough=0.34, strength=0.10, spec=0.5, coat=0.20)
M_STEEL = mat_steel()
M_RUBBER = mat_rubber()
MATS = [M_WOOD, M_STEEL, M_RUBBER]
IDX_WOOD, IDX_STEEL, IDX_RUBBER = 0, 1, 2

# ---------- Bmesh primitives ----------
def box_bm(bm, x0, x1, y0, y1, z0, z1, mat_idx):
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret['verts']
    sx = x1 - x0; sy = y1 - y0; sz = z1 - z0
    cx = (x0 + x1) * 0.5; cy = (y0 + y1) * 0.5; cz = (z0 + z1) * 0.5
    for v in verts:
        v.co.x = cx + v.co.x * sx
        v.co.y = cy + v.co.y * sy
        v.co.z = cz + v.co.z * sz
    for f in set(ff for v in verts for ff in v.link_faces):
        f.material_index = mat_idx
    return verts

def tube_bm(bm, p1, p2, r, mat_idx, segs=14, smooth=True):
    p1 = Vector(p1); p2 = Vector(p2)
    d = p2 - p1
    L = d.length
    if L < 1e-6: return
    ret = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=L)
    verts = ret['verts']
    rot = d.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()
    M = Matrix.Translation((p1 + p2) * 0.5) @ rot
    bmesh.ops.transform(bm, matrix=M, verts=verts)
    for f in set(ff for v in verts for ff in v.link_faces):
        f.material_index = mat_idx
        if smooth: f.smooth = True

def sphere_bm(bm, center, r, mat_idx, segs=12, rings=8):
    try:
        ret = bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=r)
    except TypeError:
        ret = bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, diameter=r)
    verts = ret['verts']
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(center)), verts=verts)
    for f in set(ff for v in verts for ff in v.link_faces):
        f.material_index = mat_idx; f.smooth = True

# ---------- Desk geometry (centered at origin, front faces +Y, base Z=0) ----------
def build_desk_bmesh():
    bm = bmesh.new()
    W2, D2 = 0.32, 0.23
    Z_TOP0, Z_TOP1 = 0.72, 0.76
    # wooden desktop
    box_bm(bm, -W2, W2, -D2, D2, Z_TOP0, Z_TOP1, IDX_WOOD)
    # steel book cubby under the top (open toward student side -Y)
    cx0, cx1 = -0.261, 0.261
    ix0, ix1 = -0.249, 0.249
    cy0, cy1 = -0.17, 0.22
    cb0, cb1 = 0.60, 0.612
    box_bm(bm, ix0, ix1, cy0, cy1, cb0, cb1, IDX_STEEL)          # bottom
    box_bm(bm, cx0, ix0, cy0, cy1, cb1, Z_TOP0, IDX_STEEL)        # left side
    box_bm(bm, ix1, cx1, cy0, cy1, cb1, Z_TOP0, IDX_STEEL)        # right side
    box_bm(bm, ix0, ix1, 0.208, cy1, cb1, Z_TOP0, IDX_STEEL)      # back panel (+Y)
    # tubular steel frame
    LX, LY = 0.275, 0.185
    R_LEG, R_RAIL, R_STR = 0.014, 0.014, 0.011
    for sx in (-1, 1):
        for sy in (-1, 1):
            x = sx * LX; y = sy * LY
            tube_bm(bm, (x, y, 0.016), (x, y, Z_TOP0), R_LEG, IDX_STEEL, segs=16)
            sphere_bm(bm, (x, y, 0.698), R_LEG * 1.03, IDX_STEEL)
            sphere_bm(bm, (x, y, 0.16), R_STR * 1.06, IDX_STEEL)
            tube_bm(bm, (x, y, 0.0), (x, y, 0.02), 0.017, IDX_RUBBER, segs=18)   # rubber foot cap
        tube_bm(bm, (sx * LX, -LY, 0.698), (sx * LX, LY, 0.698), R_RAIL, IDX_STEEL, segs=16)
    for sy in (-1, 1):
        tube_bm(bm, (-LX, sy * LY, 0.16), (LX, sy * LY, 0.16), R_STR, IDX_STEEL, segs=14)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

# ---------- Chair geometry (centered under seat, faces +Y, base Z=0) ----------
REAR_Y_BOT, REAR_Y_TOP = -0.172, -0.243
REAR_Z_BOT, REAR_Z_TOP = 0.016, 0.82
def rear_y(z):
    return REAR_Y_BOT + (z - REAR_Z_BOT) * ((REAR_Y_TOP - REAR_Y_BOT) / (REAR_Z_TOP - REAR_Z_BOT))

def build_chair_bmesh():
    bm = bmesh.new()
    # wooden seat
    box_bm(bm, -0.195, 0.195, -0.185, 0.185, 0.43, 0.462, IDX_WOOD)
    # wooden backrest, tilted back 7 degrees
    verts = box_bm(bm, -0.185, 0.185, -0.237, -0.213, 0.675, 0.865, IDX_WOOD)
    pivot = Vector((0.0, -0.225, 0.77))
    R = Matrix.Rotation(math.radians(7.0), 4, 'X')
    M = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
    bmesh.ops.transform(bm, matrix=M, verts=verts)
    # tubular steel frame
    X, YF, ZR = 0.17, 0.155, 0.418
    R_LEG, R_STR = 0.012, 0.010
    for sx in (-1, 1):
        x = sx * X
        yrear = rear_y(ZR)
        yr_low = rear_y(0.17)
        tube_bm(bm, (x, YF, 0.016), (x, YF, ZR), R_LEG, IDX_STEEL, segs=14)                    # front leg
        tube_bm(bm, (x, REAR_Y_BOT, REAR_Z_BOT), (x, REAR_Y_TOP, REAR_Z_TOP), R_LEG, IDX_STEEL, segs=14)  # rear upright
        tube_bm(bm, (x, YF, ZR), (x, yrear, ZR), R_LEG, IDX_STEEL, segs=14)                    # seat side rail
        sphere_bm(bm, (x, YF, ZR), R_LEG * 1.04, IDX_STEEL)
        sphere_bm(bm, (x, yrear, ZR), R_LEG * 1.04, IDX_STEEL)
        sphere_bm(bm, (x, YF, 0.17), R_LEG * 1.04, IDX_STEEL)
        sphere_bm(bm, (x, yr_low, 0.17), R_LEG * 1.04, IDX_STEEL)
        tube_bm(bm, (x, YF, 0.0), (x, YF, 0.02), 0.0155, IDX_RUBBER, segs=16)                  # foot caps
        tube_bm(bm, (x, REAR_Y_BOT, 0.0), (x, REAR_Y_BOT, 0.02), 0.0155, IDX_RUBBER, segs=16)
    tube_bm(bm, (-X, YF, 0.17), (X, YF, 0.17), R_STR, IDX_STEEL, segs=14)
    tube_bm(bm, (-X, rear_y(0.17), 0.17), (X, rear_y(0.17), 0.17), R_STR, IDX_STEEL, segs=14)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

def finish_hero(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    for m in MATS: me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    bv = ob.modifiers.new("Bevel", "BEVEL")
    bv.width = 0.004; bv.segments = 2
    bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(40.0)
    try: bv.use_clamp_overlap = True
    except Exception: pass
    try: bv.harden_normals = True
    except Exception: pass
    wn = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    wn.weight = 50
    try: wn.keep_sharp = True
    except Exception: pass
    return ob

hero_desk = finish_hero("SM_Desk_Hero", build_desk_bmesh())
hero_chair = finish_hero("SM_Chair_Hero", build_chair_bmesh())

# ---------- Instance grid: 4 rows x 4 columns ----------
COLS = [-1.95, -0.65, 0.65, 1.95]        # X positions (left -> right)
ROWS = [1.40, 0.15, -1.10, -2.35]        # Y positions (front near chalkboard -> back)
rng = random.Random(4207)
placed = []
for ri, ry in enumerate(ROWS):
    for ci, cx in enumerate(COLS):
        r, c = ri + 1, ci + 1
        if r == 1 and c == 1:
            # hero sits unrotated at row 1, column 1
            hero_desk.location = (cx, ry, 0.0)
            hero_desk.rotation_euler = (0.0, 0.0, 0.0)
            hero_chair.location = (cx, ry - 0.50, 0.0)
            hero_chair.rotation_euler = (0.0, 0.0, 0.0)
            placed.append((r, c, hero_desk.name, hero_chair.name))
            continue
        # jitter values drawn in a fixed order for reproducibility
        ddx = rng.uniform(-0.032, 0.032); ddy = rng.uniform(-0.032, 0.032); dyaw = rng.uniform(-1.7, 1.7)
        cdx = rng.uniform(-0.026, 0.026); cdy = rng.uniform(-0.075, 0.015); cyaw = rng.uniform(-3.8, 3.8)
        d = bpy.data.objects.new(f"SM_Desk_R{r}C{c}", hero_desk.data)
        col.objects.link(d)
        d.location = (cx + ddx, ry + ddy, 0.0)
        d.rotation_euler = (0.0, 0.0, math.radians(dyaw))
        ch = bpy.data.objects.new(f"SM_Chair_R{r}C{c}", hero_chair.data)
        col.objects.link(ch)
        ch.location = (cx + cdx, ry - 0.50 + cdy, 0.0)
        ch.rotation_euler = (0.0, 0.0, math.radians(cyaw))
        placed.append((r, c, d.name, ch.name))

# ---------- Verification ----------
def minz(ob):
    return min((ob.matrix_world @ v.co).z for v in ob.data.vertices)
def maxz(ob):
    return max((ob.matrix_world @ v.co).z for v in ob.data.vertices)
for tag, ob in (("desk", hero_desk), ("chair", hero_chair)):
    vs = [v.co for v in ob.data.vertices]
    print(tag, ob.name, "verts", len(vs), "polys", len(ob.data.polygons),
          "minZ", round(min(v.z for v in vs), 5), "maxZ", round(max(v.z for v in vs), 4),
          "X", round(min(v.x for v in vs), 3), round(max(v.x for v in vs), 3),
          "Y", round(min(v.y for v in vs), 3), round(max(v.y for v in vs), 3),
          "scale", tuple(ob.scale), "mats", [m.name for m in ob.data.materials],
          "mods", [m.type for m in ob.modifiers])
print("collection:", col.name, "objects:", len(col.objects), "unique meshes:", len(set(o.data.name for o in col.objects)))
print("placements:", len(placed))
print("desk draw example:", placed[5], "loc", tuple(round(x,3) for x in bpy.data.objects[placed[5][2]].location), "rotZdeg", round(math.degrees(bpy.data.objects[placed[5][2]].rotation_euler.z), 2))
