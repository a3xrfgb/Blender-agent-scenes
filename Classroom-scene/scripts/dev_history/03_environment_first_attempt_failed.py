import bpy, bmesh, math
from mathutils import Vector, Matrix

scene = bpy.context.scene

# ---------- Phase 1: Mode A new-scene init ----------
for n, t in (("Cube", "MESH"), ("Light", "LIGHT"), ("Camera", "CAMERA")):
    o = bpy.data.objects.get(n)
    if o and o.type == t:
        bpy.data.objects.remove(o, do_unlink=True)
c0 = bpy.data.collections.get("Collection")
if c0 and len(c0.all_objects) == 0:
    bpy.data.collections.remove(c0)

us = scene.unit_settings
us.system = 'METRIC'; us.scale_length = 1.0; us.length_unit = 'METERS'
for lk in ('AgX - Medium High Contrast', 'AgX - High Contrast', 'Medium High Contrast'):
    try:
        scene.view_settings.look = lk
        print("look set:", scene.view_settings.look)
        break
    except Exception:
        pass

MASTER = ["00_Environment", "01_Hero_Assets", "02_Set_Dressing", "03_Lights", "04_Cameras", "05_Atmosphere"]
masters = {}
for name in MASTER:
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if scene.collection not in c.users_collection:
        try: scene.collection.children.link(c)
        except RuntimeError: pass
    masters[name] = c
env = masters["00_Environment"]

def subcol(name):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if env not in c.users_collection:
        try: env.children.link(c)
        except RuntimeError: pass
    return c

COL_FLOOR = subcol("ENV_Floor")
COL_WALLS = subcol("ENV_Walls")
COL_WIN   = subcol("ENV_Windows")
COL_CEIL  = subcol("ENV_Ceiling")
COL_BOARD = subcol("ENV_Chalkboard")

# ---------- Mesh helpers ----------
def add_box(name, size, loc, mat, col, bevel=0.0, seg=2, smooth=False):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    sx, sy, sz = size
    for v in bm.verts:
        v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    bm.to_mesh(mesh); bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    col.objects.link(obj)
    if mat is not None:
        mesh.materials.append(mat)
    if bevel > 0.0:
        md = obj.modifiers.new("Bevel", "BEVEL")
        md.width = bevel; md.segments = seg
        md.limit_method = 'ANGLE'; md.angle_limit = math.radians(40.0)
        try: md.harden_normals = True
        except Exception: pass
    if smooth:
        for p in mesh.polygons: p.use_smooth = True
    return obj

def add_bounds(name, x0, x1, y0, y1, z0, z1, mat, col, bevel=0.0, seg=2):
    return add_box(name, (abs(x1-x0), abs(y1-y0), abs(z1-z0)),
                   ((x0+x1)*0.5, (y0+y1)*0.5, (z0+z1)*0.5), mat, col, bevel, seg)

def add_cyl_x(name, radius, length, loc, mat, col, segs=18):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                          radius1=radius, radius2=radius, depth=length)
    bmesh.ops.transform(bm, matrix=Matrix.Rotation(math.radians(90.0), 4, 'Y'), verts=bm.verts)
    bm.to_mesh(mesh); bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    col.objects.link(obj)
    mesh.materials.append(mat)
    for p in mesh.polygons: p.use_smooth = True
    return obj

# ---------- Material helpers ----------
def new_material(name):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m, nt, bsdf

def C(c3): return (c3[0], c3[1], c3[2], 1.0)

def coord(nt):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    return tc.outputs["Object"]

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
    cr = r.color_ramp
    els = cr.elements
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
def mat_oak_floor():
    m, nt, bsdf = new_material("M_ENV_OakFloor_Worn")
    vec = coord(nt)
    # planks: brick texture rotated 90 deg so boards run along Y
    rotv = mnode(nt, vec, rot=(0.0, 0.0, math.radians(90.0)))
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.offset = 0.5; brick.offset_frequency = 2
    brick.squash = 1.0; brick.squash_frequency = 2
    bi = brick.inputs
    bi["Color1"].default_value = C((0.405, 0.228, 0.102))
    bi["Color2"].default_value = C((0.282, 0.152, 0.066))
    bi["Mortar"].default_value = C((0.060, 0.034, 0.016))
    bi["Scale"].default_value = 1.0
    bi["Mortar Size"].default_value = 0.0035
    bi["Mortar Smooth"].default_value = 0.35
    bi["Bias"].default_value = 0.0
    bi["Brick Width"].default_value = 1.32
    bi["Row Height"].default_value = 0.14
    nt.links.new(rotv, bi["Vector"])
    # wood grain stretched along Y
    gvec = mnode(nt, vec, scale=(15.0, 0.42, 6.0))
    gn = noise(nt, gvec, scale=2.4, detail=9.0, rough=0.62, distortion=1.1)
    gr = ramp(nt, gn.outputs["Fac"], [
        (0.32, C((0.38, 0.26, 0.17))),
        (0.52, C((0.68, 0.55, 0.42))),
        (0.72, C((0.97, 0.87, 0.73)))])
    base = mixrgb(nt, 'MULTIPLY', 0.88, brick.outputs["Color"], gr.outputs["Color"])
    # large-scale wear path
    wn = noise(nt, vec, scale=0.85, detail=5.0, rough=0.58, distortion=1.3)
    wear_fac = maprange(nt, wn.outputs["Fac"], 0.42, 0.75, 0.0, 0.30)
    base2 = mixrgb(nt, 'MIX', wear_fac, base, C((0.47, 0.335, 0.215)))
    nt.links.new(base2, bsdf.inputs["Base Color"])
    # roughness variation
    rvec = mnode(nt, vec, scale=(9.0, 1.2, 9.0))
    rn = noise(nt, rvec, scale=2.0, detail=6.0, rough=0.60, distortion=0.4)
    rough = maprange(nt, rn.outputs["Fac"], 0.32, 0.70, 0.23, 0.52)
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    bsdf.inputs["IOR"].default_value = 1.5
    # bump: plank seams + grain
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    nt.links.new(brick.outputs["Fac"], inv.inputs[1])
    hm = nt.nodes.new("ShaderNodeMath"); hm.operation = 'MULTIPLY'
    nt.links.new(inv.outputs[0], hm.inputs[0])
    nt.links.new(gn.outputs["Fac"], hm.inputs[1])
    bump(nt, bsdf, hm.outputs[0], 0.24, 0.003)
    return m

def mat_wood(name, dark, light, axis='X', rough=0.48, strength=0.18, spec=0.5, coat=0.0):
    m, nt, bsdf = new_material(name)
    vec = coord(nt)
    if axis == 'X':
        fs = (0.32, 18.0, 18.0); bs = (0.16, 2.4, 2.4)
    elif axis == 'Y':
        fs = (18.0, 0.32, 18.0); bs = (2.4, 0.16, 2.4)
    else:
        fs = (18.0, 18.0, 0.32); bs = (2.4, 2.4, 0.16)
    mid = tuple((dark[i] + light[i]) * 0.5 for i in range(3))
    fvec = mnode(nt, vec, scale=fs)
    fn = noise(nt, fvec, scale=2.0, detail=9.0, rough=0.62, distortion=1.3)
    fr = ramp(nt, fn.outputs["Fac"], [(0.30, C(dark)), (0.50, C(mid)), (0.72, C(light))])
    bvec = mnode(nt, vec, scale=bs)
    bn = noise(nt, bvec, scale=2.0, detail=4.0, rough=0.55, distortion=0.6)
    br = ramp(nt, bn.outputs["Fac"], [(0.35, (0.66, 0.62, 0.58, 1.0)), (0.65, (1.0, 1.0, 1.0, 1.0))])
    base = mixrgb(nt, 'MULTIPLY', 1.0, fr.outputs["Color"], br.outputs["Color"])
    nt.links.new(base, bsdf.inputs["Base Color"])
    rough_out = maprange(nt, fn.outputs["Fac"], 0.30, 0.70, rough - 0.09, rough + 0.10)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = spec
    bsdf.inputs["Coat Weight"].default_value = coat
    bsdf.inputs["Coat Roughness"].default_value = 0.25
    bump(nt, bsdf, fn.outputs["Fac"], strength, 0.0015)
    return m

def mat_plaster(name, dark, light, rough=0.86, strength=0.12, nscale=1.4):
    m, nt, bsdf = new_material(name)
    vec = coord(nt)
    n = noise(nt, vec, scale=nscale, detail=5.0, rough=0.55, distortion=0.25)
    cr = ramp(nt, n.outputs["Fac"], [(0.32, C(dark)), (0.68, C(light))])
    nt.links.new(cr.outputs["Color"], bsdf.inputs["Base Color"])
    micro = noise(nt, vec, scale=70.0, detail=5.0, rough=0.68, distortion=0.2)
    rough_out = maprange(nt, n.outputs["Fac"], 0.30, 0.70, rough - 0.06, rough + 0.05)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.35
    bump(nt, bsdf, micro.outputs["Fac"], strength, 0.0012)
    return m

def mat_slate():
    m, nt, bsdf = new_material("M_ENV_Slate_Chalkboard")
    vec = coord(nt)
    svec = mnode(nt, vec, scale=(0.9, 1.0, 4.5))
    sm = noise(nt, svec, scale=1.5, detail=6.0, rough=0.62, distortion=0.9)
    dust = maprange(nt, sm.outputs["Fac"], 0.42, 0.78, 0.0, 0.30)
    base = mixrgb(nt, 'MIX', dust, C((0.034, 0.044, 0.050)), C((0.16, 0.175, 0.17)))
    nt.links.new(base, bsdf.inputs["Base Color"])
    rough_out = maprange(nt, sm.outputs["Fac"], 0.42, 0.78, 0.62, 0.82)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.35
    micro = noise(nt, vec, scale=120.0, detail=4.0, rough=0.6, distortion=0.0)
    bump(nt, bsdf, micro.outputs["Fac"], 0.10, 0.0008)
    return m

def mat_simple(name, base, rough, spec=0.5, metallic=0.0):
    m, nt, bsdf = new_material(name)
    bsdf.inputs["Base Color"].default_value = C(base)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Specular IOR Level"].default_value = spec
    bsdf.inputs["Metallic"].default_value = metallic
    return m

def mat_glass():
    m, nt, bsdf = new_material("M_ENV_Glass_Window")
    bsdf.inputs["Base Color"].default_value = C((0.82, 0.92, 0.97))
    bsdf.inputs["Roughness"].default_value = 0.035
    bsdf.inputs["IOR"].default_value = 1.45
    bsdf.inputs["Alpha"].default_value = 0.12
    bsdf.inputs["Specular IOR Level"].default_value = 0.8
    try: m.surface_render_method = 'BLENDED'
    except Exception as e: print("glass render method:", e)
    try: m.use_transparency_overlap = False
    except Exception: pass
    try: m.use_transparent_shadow = True
    except Exception: pass
    m.use_backface_culling = False
    return m

M_FLOOR = mat_oak_floor()
M_WALL  = mat_plaster("M_ENV_Plaster_Wall", (0.545, 0.515, 0.465), (0.685, 0.655, 0.60), rough=0.86, strength=0.13, nscale=1.4)
M_CEIL  = mat_plaster("M_ENV_Plaster_Ceiling", (0.66, 0.64, 0.60), (0.75, 0.73, 0.695), rough=0.90, strength=0.10, nscale=1.8)

OAK_WIN_D = (0.155, 0.072, 0.030); OAK_WIN_L = (0.43, 0.235, 0.095)
BEAM_D = (0.058, 0.030, 0.015); BEAM_L = (0.215, 0.115, 0.052)
M_WIN_Z = mat_wood("M_ENV_OakWindow_Z", OAK_WIN_D, OAK_WIN_L, 'Z', rough=0.42, strength=0.17, spec=0.5, coat=0.08)
M_WIN_Y = mat_wood("M_ENV_OakWindow_Y", OAK_WIN_D, OAK_WIN_L, 'Y', rough=0.42, strength=0.17, spec=0.5, coat=0.08)
M_WIN_X = mat_wood("M_ENV_OakWindow_X", OAK_WIN_D, OAK_WIN_L, 'X', rough=0.42, strength=0.17, spec=0.5, coat=0.08)
M_BEAM_X = mat_wood("M_ENV_OakBeam_X", BEAM_D, BEAM_L, 'X', rough=0.50, strength=0.20, spec=0.42, coat=0.0)
M_BEAM_Y = mat_wood("M_ENV_OakBeam_Y", BEAM_D, BEAM_L, 'Y', rough=0.50, strength=0.20, spec=0.42, coat=0.0)
M_BEAM_Z = mat_wood("M_ENV_OakBeam_Z", BEAM_D, BEAM_L, 'Z', rough=0.50, strength=0.20, spec=0.42, coat=0.0)
M_SLATE = mat_slate()
M_GLASS = mat_glass()
M_FELT  = mat_simple("M_ENV_Felt_Eraser", (0.055, 0.058, 0.062), 0.96, 0.2)
M_CHALK_W = mat_simple("M_ENV_Chalk_White", (0.82, 0.82, 0.78), 0.9, 0.35)
M_CHALK_Y = mat_simple("M_ENV_Chalk_Yellow", (0.76, 0.60, 0.16), 0.9, 0.35)

# ---------- Dimensions ----------
W, D, H = 8.5, 6.5, 3.2
X_L, X_R = -4.25, 4.25
Y_B, Y_F = -3.25, 3.25
TL, TX, TY = 0.40, 0.25, 0.25
X_LO, X_RO = -4.65, 4.50
Y_BO, Y_FO = -3.50, 3.50

# ---------- Floor (Z=0 top) ----------
add_bounds("ENV_Floor_Oak", X_LO, X_RO, Y_BO, Y_FO, -0.06, 0.0, M_FLOOR, COL_FLOOR)

# ---------- Walls ----------
add_bounds("ENV_Wall_Right", X_R, X_R + TX, Y_BO, Y_FO, 0.0, H, M_WALL, COL_WALLS)
add_bounds("ENV_Wall_Front", X_LO, X_RO, Y_F, Y_F + TY, 0.0, H, M_WALL, COL_WALLS)
add_bounds("ENV_Wall_Back", X_LO, X_RO, Y_BO, Y_B, 0.0, H, M_WALL, COL_WALLS)

WIN_W, SILL, WIN_TOP = 1.15, 0.85, 2.95
WIN_C = [-2.265, -0.755, 0.755, 2.265]
PIERS = [(-3.50, -2.84), (-1.69, -1.33), (-0.18, 0.18), (1.33, 1.69), (2.84, 3.50)]
for i, (py0, py1) in enumerate(PIERS):
    add_bounds(f"ENV_Wall_Left_Pier_{i+1:02d}", X_LO, X_L, py0, py1, 0.0, H, M_WALL, COL_WALLS)
for i, yc in enumerate(WIN_C):
    y0, y1 = yc - WIN_W*0.5, yc + WIN_W*0.5
    add_bounds(f"ENV_Wall_Left_Sill_{i+1:02d}", X_LO, X_L, y0, y1, 0.0, SILL, M_WALL, COL_WALLS)
    add_bounds(f"ENV_Wall_Left_Lintel_{i+1:02d}", X_LO, X_L, y0, y1, WIN_TOP, H, M_WALL, COL_WALLS)

# Baseboards (dark oak)
BB_H, BB_T = 0.13, 0.022
add_bounds("ENV_Baseboard_Back", X_L, X_R, Y_B, Y_B + BB_T, 0.0, BB_H, M_BEAM_X, COL_WALLS, bevel=0.004)
add_bounds("ENV_Baseboard_Front", X_L, X_R, Y_F - BB_T, Y_F, 0.0, BB_H, M_BEAM_X, COL_WALLS, bevel=0.004)
add_bounds("ENV_Baseboard_Right", X_R - BB_T, X_R, Y_B + BB_T, Y_F - BB_T, 0.0, BB_H, M_BEAM_Y, COL_WALLS, bevel=0.004)
for i, (py0, py1) in enumerate(PIERS):
    ya = max(py0, Y_B + BB_T); yb = min(py1, Y_F - BB_T)
    add_bounds(f"ENV_Baseboard_Left_{i+1:02d}", X_L, X_L + BB_T, ya, yb, 0.0, BB_H, M_BEAM_Y, COL_WALLS, bevel=0.004)

# ---------- Windows (recessed, wooden mullions/frames) ----------
XF = -4.56
X_F0, X_F1 = -4.6025, -4.5175
X_LINING = -4.5175
XM0, XM1 = -4.595, -4.525
FW = 0.07
for i, yc in enumerate(WIN_C):
    tag = f"ENV_Win{i+1:02d}"
    y0, y1 = yc - WIN_W*0.5, yc + WIN_W*0.5
    # wooden reveal lining
    add_bounds(tag + "_JambL", X_LINING, X_L, y0, y0 + 0.024, SILL, WIN_TOP, M_WIN_Z, COL_WIN, bevel=0.003)
    add_bounds(tag + "_JambR", X_LINING, X_L, y1 - 0.024, y1, SILL, WIN_TOP, M_WIN_Z, COL_WIN, bevel=0.003)
    add_bounds(tag + "_HeadLining", X_LINING, X_L, y0 + 0.024, y1 - 0.024, WIN_TOP - 0.024, WIN_TOP, M_WIN_Y, COL_WIN, bevel=0.003)
    add_bounds(tag + "_SillLining", X_LINING, X_L, y0 + 0.024, y1 - 0.024, SILL, SILL + 0.024, M_WIN_Y, COL_WIN, bevel=0.003)
    # projecting interior sill nose
    add_bounds(tag + "_SillNose", X_L, X_L + 0.075, y0 - 0.06, y1 + 0.06, SILL - 0.012, SILL + 0.024, M_WIN_Y, COL_WIN, bevel=0.006)
    # interior architrave casing
    CW = 0.075
    add_bounds(tag + "_Casing_L", X_L, X_L + 0.018, y0 - CW, y0, SILL + 0.024, WIN_TOP, M_WIN_Z, COL_WIN, bevel=0.005)
    add_bounds(tag + "_Casing_R", X_L, X_L + 0.018, y1, y1 + CW, SILL + 0.024, WIN_TOP, M_WIN_Z, COL_WIN, bevel=0.005)
    add_bounds(tag + "_Casing_Head", X_L, X_L + 0.018, y0 - CW, y1 + CW, WIN_TOP, WIN_TOP + CW, M_WIN_Y, COL_WIN, bevel=0.005)
    # sash frame
    iy0, iy1 = y0 + 0.024, y1 - 0.024
    iz0, iz1 = SILL + 0.024, WIN_TOP - 0.024
    add_bounds(tag + "_Frame_L", X_F0, X_F1, iy0, iy0 + FW, iz0, iz1, M_WIN_Z, COL_WIN, bevel=0.004)
    add_bounds(tag + "_Frame_R", X_F0, X_F1, iy1 - FW, iy1, iz0, iz1, M_WIN_Z, COL_WIN, bevel=0.004)
    add_bounds(tag + "_Frame_Bottom", X_F0, X_F1, iy0 + FW, iy1 - FW, iz0, iz0 + FW, M_WIN_Y, COL_WIN, bevel=0.004)
    add_bounds(tag + "_Frame_Top", X_F0, X_F1, iy0 + FW, iy1 - FW, iz1 - FW, iz1, M_WIN_Y, COL_WIN, bevel=0.004)
    cy0, cy1 = iy0 + FW, iy1 - FW
    cz0, cz1 = iz0 + FW, iz1 - FW
    # center vertical mullion
    add_bounds(tag + "_Mullion_V", XM0, XM1, yc - 0.026, yc + 0.026, cz0, cz1, M_WIN_Z, COL_WIN, bevel=0.004)
    # two horizontal transoms split around the mullion (3 rows x 2 cols)
    hrow = (cz1 - cz0) / 3.0
    for j in (1, 2):
        zt = cz0 + hrow * j
        add_bounds(tag + f"_Transom_{j}L", XM0, XM1, cy0, yc - 0.026, zt - 0.024, zt + 0.024, M_WIN_Y, COL_WIN, bevel=0.004)
        add_bounds(tag + f"_Transom_{j}R", XM0, XM1, yc + 0.026, cy1, zt - 0.024, zt + 0.024, M_WIN_Y, COL_WIN, bevel=0.004)
    # glazing
    g = add_bounds(tag + "_Glass", XF - 0.002, XF + 0.002, cy0 - 0.01, cy1 + 0.01, cz0 - 0.01, cz1 + 0.01, M_GLASS, COL_WIN)
    g.visible_shadow = False

# ---------- Ceiling + beams ----------
add_bounds("ENV_Ceiling_Slab", X_LO, X_RO, Y_BO, Y_FO, H, H + 0.12, M_CEIL, COL_CEIL)
for i, yb in enumerate((-2.6, -1.3, 0.0, 1.3, 2.6)):
    add_bounds(f"ENV_Beam_{i+1:02d}", X_L - 0.01, X_R + 0.01, yb - 0.09, yb + 0.09, 2.96, 3.21, M_BEAM_X, COL_CEIL, bevel=0.012)

# ---------- Chalkboard + wooden chalk tray ----------
BD_W, BD_H = 3.6, 1.5
BZ0, BZ1 = 1.02, 2.52
FWID, FDEP = 0.085, 0.085
FY0 = Y_F - FDEP
# slate
add_bounds("ENV_Chalkboard_Slate", -BD_W*0.5, BD_W*0.5, Y_F - 0.028, Y_F, BZ0, BZ1, M_SLATE, COL_BOARD)
# wooden frame
for nm, xa, xb in (("L", -BD_W*0.5 - FWID, -BD_W*0.5), ("R", BD_W*0.5, BD_W*0.5 + FWID)):
    add_bounds("ENV_Chalkboard_Frame_" + nm, xa, xb, FY0, Y_F, BZ0 - FWID, BZ1 + FWID, M_BEAM_Z, COL_BOARD, bevel=0.008)
for nm, za, zb in (("Bottom", BZ0 - FWID, BZ0), ("Top", BZ1, BZ1 + FWID)):
    add_bounds("ENV_Chalkboard_Frame_" + nm, -BD_W*0.5, BD_W*0.5, FY0, Y_F, za, zb, M_BEAM_X, COL_BOARD, bevel=0.008)
# chalk tray
TZ = BZ0 - FWID
add_bounds("ENV_ChalkTray_Board", -1.90, 1.90, 3.07, Y_F, TZ - 0.04, TZ, M_BEAM_X, COL_BOARD, bevel=0.006)
add_bounds("ENV_ChalkTray_Lip", -1.90, 1.90, 3.07, 3.094, TZ, TZ + 0.043, M_BEAM_X, COL_BOARD, bevel=0.005)
# chalk sticks resting on the tray
CZ = TZ + 0.0065
add_cyl_x("ENV_Chalk_Stick_01", 0.0065, 0.082, (0.46, 3.165, CZ), M_CHALK_W, COL_BOARD)
add_cyl_x("ENV_Chalk_Stick_02", 0.0065, 0.074, (0.585, 3.176, CZ), M_CHALK_W, COL_BOARD)
add_cyl_x("ENV_Chalk_Stick_03", 0.0065, 0.056, (-0.42, 3.152, CZ), M_CHALK_Y, COL_BOARD)
# felt eraser
add_bounds("ENV_Eraser_Felt", -0.83, -0.69, 3.128, 3.19, TZ, TZ + 0.015, M_FELT, COL_BOARD, bevel=0.003)
add_bounds("ENV_Eraser_Back", -0.83, -0.69, 3.128, 3.19, TZ + 0.015, TZ + 0.050, M_WIN_X, COL_BOARD, bevel=0.006)

# ---------- Summary ----------
print("BUILD OK | objects:", len([o for o in bpy.data.objects]), "| meshes:", len([o for o in bpy.data.objects if o.type=='MESH']))
for c in (COL_FLOOR, COL_WALLS, COL_WIN, COL_CEIL, COL_BOARD):
    print(" ", c.name, len(c.objects))
print("look:", scene.view_settings.look, "| view_transform:", scene.view_settings.view_transform)
