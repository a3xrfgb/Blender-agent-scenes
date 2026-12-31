import bpy, bmesh, math
from mathutils import Vector, Matrix

scene = bpy.context.scene

# ---------- Collection ----------
for name in ["00_Environment", "01_Hero_Assets", "02_Set_Dressing", "03_Lights", "04_Cameras", "05_Atmosphere"]:
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in scene.collection.children:
        try: scene.collection.children.link(c)
        except RuntimeError: pass
hero_parent = bpy.data.collections["01_Hero_Assets"]
col = bpy.data.collections.get("Hero_TeacherDesk")
if col is None:
    col = bpy.data.collections.new("Hero_TeacherDesk")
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

# ---------- Materials ----------
def mat_walnut():
    m, nt, bsdf = new_material("M_Hero_TeacherDesk_Walnut")
    vec = coord(nt)
    dark = (0.098, 0.048, 0.024); light = (0.365, 0.200, 0.094)
    mid = tuple((dark[i] + light[i]) * 0.5 for i in range(3))
    fvec = mnode(nt, vec, scale=(0.36, 22.0, 22.0))
    fn = noise(nt, fvec, scale=2.0, detail=9.0, rough=0.62, distortion=1.35)
    fr = ramp(nt, fn.outputs["Fac"], [(0.30, C(dark)), (0.50, C(mid)), (0.72, C(light))])
    bvec = mnode(nt, vec, scale=(0.18, 2.8, 2.8))
    bn = noise(nt, bvec, scale=2.0, detail=4.0, rough=0.55, distortion=0.6)
    br = ramp(nt, bn.outputs["Fac"], [(0.35, (0.66, 0.62, 0.58, 1.0)), (0.65, (1.0, 1.0, 1.0, 1.0))])
    base = mixrgb(nt, 'MULTIPLY', 1.0, fr.outputs["Color"], br.outputs["Color"])
    nt.links.new(base, bsdf.inputs["Base Color"])
    rough_out = maprange(nt, fn.outputs["Fac"], 0.30, 0.70, 0.26, 0.42)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    bsdf.inputs["Coat Weight"].default_value = 0.22
    bsdf.inputs["Coat Roughness"].default_value = 0.20
    bump(nt, bsdf, fn.outputs["Fac"], 0.10, 0.0012)
    return m

def mat_leather():
    m, nt, bsdf = new_material("M_Hero_TeacherDesk_Leather")
    vec = coord(nt)
    n = noise(nt, vec, scale=9.0, detail=5.0, rough=0.6, distortion=0.5)
    col = ramp(nt, n.outputs["Fac"], [(0.30, C((0.028, 0.060, 0.040))), (0.70, C((0.062, 0.108, 0.072)))])
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    r = maprange(nt, n.outputs["Fac"], 0.30, 0.70, 0.40, 0.58)
    nt.links.new(r, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.45
    bsdf.inputs["Coat Weight"].default_value = 0.08
    bsdf.inputs["Coat Roughness"].default_value = 0.35
    micro = noise(nt, vec, scale=85.0, detail=4.0, rough=0.62, distortion=0.2)
    bump(nt, bsdf, micro.outputs["Fac"], 0.14, 0.0008)
    return m

def mat_brass():
    m, nt, bsdf = new_material("M_Hero_Brass_Hardware")
    vec = coord(nt)
    n = noise(nt, vec, scale=28.0, detail=4.0, rough=0.55, distortion=0.4)
    col = ramp(nt, n.outputs["Fac"], [(0.30, C((0.40, 0.255, 0.080))), (0.70, C((0.72, 0.50, 0.185)))])
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    r = maprange(nt, n.outputs["Fac"], 0.30, 0.70, 0.22, 0.40)
    nt.links.new(r, bsdf.inputs["Roughness"])
    bsdf.inputs["Metallic"].default_value = 1.0
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    return m

M_WOOD = mat_walnut()
M_LEATHER = mat_leather()
M_BRASS = mat_brass()
MATS = [M_WOOD, M_LEATHER, M_BRASS]
W, L, B = 0, 1, 2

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

def tapered_box_bm(bm, x0, x1, y0, y1, z0, z1, mat_idx, bottom_scale=1.0):
    verts = box_bm(bm, x0, x1, y0, y1, z0, z1, mat_idx)
    if bottom_scale != 1.0:
        cx = (x0 + x1) * 0.5; cy = (y0 + y1) * 0.5; zm = (z0 + z1) * 0.5
        for v in verts:
            if v.co.z < zm:
                # keep bottom face flat (z0), shrink in XY only
                v.co.x = cx + (v.co.x - cx) * bottom_scale
                v.co.y = cy + (v.co.y - cy) * bottom_scale
    return verts

def tube_bm(bm, p1, p2, r, mat_idx, segs=14, smooth=True):
    p1 = Vector(p1); p2 = Vector(p2)
    d = p2 - p1
    Lg = d.length
    if Lg < 1e-6: return
    ret = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=Lg)
    verts = ret['verts']
    rot = d.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()
    M = Matrix.Translation((p1 + p2) * 0.5) @ rot
    bmesh.ops.transform(bm, matrix=M, verts=verts)
    for f in set(ff for v in verts for ff in v.link_faces):
        f.material_index = mat_idx
        if smooth: f.smooth = True

# ---------- Teacher desk (centered at origin, teacher side +Y, student side -Y) ----------
def build_desk_bmesh():
    bm = bmesh.new()
    # desktop + wrapped edge strip
    box_bm(bm, -0.76, 0.76, -0.36, 0.36, 0.715, 0.755, W)
    # leather writing pad on teacher side
    box_bm(bm, -0.36, 0.36, -0.06, 0.30, 0.755, 0.762, L)
    # slab end panels
    box_bm(bm, -0.705, -0.66, -0.30, 0.30, 0.0, 0.715, W)
    box_bm(bm,  0.66,  0.705, -0.30, 0.30, 0.0, 0.715, W)
    # front modesty panel facing students (-Y)
    box_bm(bm, -0.66, 0.66, -0.300, -0.272, 0.12, 0.715, W)
    # lower front rail
    box_bm(bm, -0.66, 0.66, -0.290, -0.268, 0.0, 0.04, W)
    # drawer pedestal (+X side)
    box_bm(bm, 0.20, 0.64, -0.272, 0.300, 0.0, 0.715, W)
    # three drawer fronts on teacher side (+Y)
    drawers = [(0.085, 0.275), (0.292, 0.482), (0.499, 0.689)]
    for z0, z1 in drawers:
        box_bm(bm, 0.216, 0.624, 0.300, 0.320, z0, z1, W)
        zc = (z0 + z1) * 0.5
        # brass bar pull
        tube_bm(bm, (0.345, 0.348, zc), (0.495, 0.348, zc), 0.0065, B, segs=14)
        tube_bm(bm, (0.362, 0.320, zc), (0.362, 0.348, zc), 0.005, B, segs=12)
        tube_bm(bm, (0.478, 0.320, zc), (0.478, 0.348, zc), 0.005, B, segs=12)
    # keyhole escutcheon on top drawer
    box_bm(bm, 0.398, 0.442, 0.320, 0.325, 0.556, 0.600, B)
    # subtle centre bead on modesty panel
    box_bm(bm, -0.575, 0.575, -0.308, -0.300, 0.165, 0.675, W)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

# ---------- Teacher chair (centered under seat, faces -Y, backrest at +Y) ----------
def build_chair_bmesh():
    bm = bmesh.new()
    # seat frame
    box_bm(bm, -0.235, 0.235, -0.225, 0.225, 0.430, 0.468, W)
    # leather seat cushion
    box_bm(bm, -0.212, 0.212, -0.202, 0.202, 0.468, 0.512, L)
    # front legs (tapered, grounded at Z=0)
    for sx in (-1, 1):
        x0 = sx * 0.205 - 0.022; x1 = sx * 0.205 + 0.022
        tapered_box_bm(bm, x0, x1, -0.19 - 0.022, -0.19 + 0.022, 0.0, 0.435, W, bottom_scale=0.72)
        r0 = sx * 0.205 - 0.022; r1 = sx * 0.205 + 0.022
        tapered_box_bm(bm, r0, r1, 0.19 - 0.022, 0.19 + 0.022, 0.0, 0.435, W, bottom_scale=0.72)
    # aprons
    box_bm(bm, -0.185, 0.185, -0.212, -0.176, 0.385, 0.432, W)
    box_bm(bm, -0.185, 0.185,  0.176,  0.212, 0.385, 0.432, W)
    box_bm(bm, -0.212, -0.176, -0.170, 0.170, 0.385, 0.432, W)
    box_bm(bm,  0.176,  0.212, -0.170, 0.170, 0.385, 0.432, W)
    # stretchers
    box_bm(bm, -0.185, 0.185, -0.204, -0.176, 0.155, 0.190, W)
    box_bm(bm, -0.185, 0.185,  0.180,  0.206, 0.210, 0.245, W)
    box_bm(bm, -0.215, -0.186, -0.170, 0.170, 0.165, 0.200, W)
    box_bm(bm,  0.186,  0.215, -0.170, 0.170, 0.165, 0.200, W)
    # back assembly (tilted 6 deg toward +Y around pivot)
    back_verts = []
    for sx in (-1, 1):
        rx0 = sx * 0.205 - 0.022; rx1 = sx * 0.205 + 0.022
        back_verts += box_bm(bm, rx0, rx1, 0.19 - 0.019, 0.19 + 0.019, 0.40, 1.00, W)
    back_verts += box_bm(bm, -0.238, 0.238, 0.19 - 0.025, 0.19 + 0.025, 0.905, 0.968, W)   # top rail
    back_verts += box_bm(bm, -0.238, 0.238, 0.19 - 0.021, 0.19 + 0.021, 0.600, 0.648, W)   # lower rail
    for sx in (-0.108, 0.0, 0.108):
        back_verts += box_bm(bm, sx - 0.034, sx + 0.034, 0.19 - 0.011, 0.19 + 0.011, 0.612, 0.955, W)  # slats
    pivot = Vector((0.0, 0.19, 0.43))
    R = Matrix.Rotation(math.radians(-6.0), 4, 'X')
    M = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
    bmesh.ops.transform(bm, matrix=M, verts=back_verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

def finish(name, bm, bevel_w, segs):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    for m in MATS: me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    bv = ob.modifiers.new("Bevel", "BEVEL")
    bv.width = bevel_w; bv.segments = segs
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

desk = finish("SM_TeacherDesk", build_desk_bmesh(), 0.006, 3)
chair = finish("SM_TeacherChair", build_chair_bmesh(), 0.005, 2)

# ---------- Placement near chalkboard ----------
desk.location = (0.55, 2.28, 0.0)
desk.rotation_euler = (0.0, 0.0, 0.0)
chair.location = (0.31, 2.86, 0.0)
chair.rotation_euler = (0.0, 0.0, math.radians(9.0))
bpy.context.view_layer.update()

# ---------- Verification ----------
def world_stats(ob):
    pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx
for ob in (desk, chair):
    mn, mx = world_stats(ob)
    print(ob.name, "verts", len(ob.data.vertices), "polys", len(ob.data.polygons),
          "scale", tuple(ob.scale), "mods", [m.type for m in ob.modifiers],
          "mats", [m.name for m in ob.data.materials],
          "world min", tuple(round(x, 4) for x in mn), "world max", tuple(round(x, 4) for x in mx))
print("collection:", col.name, "objects:", [o.name for o in col.objects])
print("wall face Y=3.25, baseboard face Y=3.228 | chair maxY:", round(world_stats(chair)[1].y, 4),
      "| row1 desk maxY approx 1.70, teacher desk minY:", round(world_stats(desk)[0].y, 4))
