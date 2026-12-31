import bpy, math
from mathutils import Vector

scene = bpy.context.scene

# ---------- Node helpers ----------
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

# ---------- Retuned materials ----------
def mat_oak_floor():
    m, nt, bsdf = new_material("M_ENV_OakFloor_Worn")
    vec = coord(nt)
    rotv = mnode(nt, vec, rot=(0.0, 0.0, math.radians(90.0)))
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.offset = 0.5; brick.offset_frequency = 2
    brick.squash = 1.0; brick.squash_frequency = 2
    bi = brick.inputs
    bi["Color1"].default_value = C((0.345, 0.185, 0.078))
    bi["Color2"].default_value = C((0.225, 0.115, 0.048))
    bi["Mortar"].default_value = C((0.038, 0.021, 0.010))
    bi["Scale"].default_value = 1.0
    bi["Mortar Size"].default_value = 0.005
    bi["Mortar Smooth"].default_value = 0.25
    bi["Bias"].default_value = 0.0
    bi["Brick Width"].default_value = 1.32
    bi["Row Height"].default_value = 0.14
    nt.links.new(rotv, bi["Vector"])
    gvec = mnode(nt, vec, scale=(15.0, 0.42, 6.0))
    gn = noise(nt, gvec, scale=2.4, detail=9.0, rough=0.62, distortion=1.1)
    gr = ramp(nt, gn.outputs["Fac"], [
        (0.32, C((0.36, 0.25, 0.16))),
        (0.52, C((0.66, 0.53, 0.40))),
        (0.72, C((0.95, 0.85, 0.71)))])
    base = mixrgb(nt, 'MULTIPLY', 0.85, brick.outputs["Color"], gr.outputs["Color"])
    wn = noise(nt, vec, scale=0.85, detail=5.0, rough=0.58, distortion=1.3)
    wear_fac = maprange(nt, wn.outputs["Fac"], 0.46, 0.78, 0.0, 0.24)
    base2 = mixrgb(nt, 'MIX', wear_fac, base, C((0.40, 0.285, 0.185)))
    nt.links.new(base2, bsdf.inputs["Base Color"])
    rvec = mnode(nt, vec, scale=(9.0, 1.2, 9.0))
    rn = noise(nt, rvec, scale=2.0, detail=6.0, rough=0.60, distortion=0.4)
    rough = maprange(nt, rn.outputs["Fac"], 0.32, 0.70, 0.26, 0.56)
    nt.links.new(rough, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    bsdf.inputs["IOR"].default_value = 1.5
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    nt.links.new(brick.outputs["Fac"], inv.inputs[1])
    hm = nt.nodes.new("ShaderNodeMath"); hm.operation = 'MULTIPLY'
    nt.links.new(inv.outputs[0], hm.inputs[0])
    nt.links.new(gn.outputs["Fac"], hm.inputs[1])
    bump(nt, bsdf, hm.outputs[0], 0.30, 0.0035)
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
    bsdf.inputs["Specular IOR Level"].default_value = 0.32
    bump(nt, bsdf, micro.outputs["Fac"], strength, 0.0012)
    return m

def mat_slate():
    m, nt, bsdf = new_material("M_ENV_Slate_Chalkboard")
    vec = coord(nt)
    svec = mnode(nt, vec, scale=(0.9, 1.0, 4.5))
    sm = noise(nt, svec, scale=1.5, detail=6.0, rough=0.62, distortion=0.9)
    dust = maprange(nt, sm.outputs["Fac"], 0.50, 0.82, 0.0, 0.22)
    base = mixrgb(nt, 'MIX', dust, C((0.022, 0.024, 0.026)), C((0.115, 0.122, 0.120)))
    nt.links.new(base, bsdf.inputs["Base Color"])
    rough_out = maprange(nt, sm.outputs["Fac"], 0.42, 0.78, 0.55, 0.78)
    nt.links.new(rough_out, bsdf.inputs["Roughness"])
    bsdf.inputs["Specular IOR Level"].default_value = 0.32
    micro = noise(nt, vec, scale=120.0, detail=4.0, rough=0.6, distortion=0.0)
    bump(nt, bsdf, micro.outputs["Fac"], 0.10, 0.0008)
    return m

mat_oak_floor()
mat_plaster("M_ENV_Plaster_Wall", (0.455, 0.435, 0.385), (0.60, 0.575, 0.515), rough=0.86, strength=0.14, nscale=1.4)
mat_plaster("M_ENV_Plaster_Ceiling", (0.56, 0.545, 0.51), (0.67, 0.655, 0.615), rough=0.90, strength=0.10, nscale=1.8)
mat_slate()

# ---------- World: vertical sky gradient ----------
world = scene.world
wt = world.node_tree
for n in list(wt.nodes): wt.nodes.remove(n)
wout = wt.nodes.new("ShaderNodeOutputWorld")
wbg = wt.nodes.new("ShaderNodeBackground")
wtc = wt.nodes.new("ShaderNodeTexCoord")
wsep = wt.nodes.new("ShaderNodeSeparateXYZ")
wr = wt.nodes.new("ShaderNodeValToRGB")
els = wr.color_ramp.elements
els[0].position = 0.42; els[0].color = (0.42, 0.45, 0.46, 1.0)
els[1].position = 0.86; els[1].color = (0.20, 0.38, 0.78, 1.0)
e1 = els.new(0.50); e1.color = (0.86, 0.90, 0.96, 1.0)
e2 = els.new(0.62); e2.color = (0.46, 0.64, 0.90, 1.0)
wt.links.new(wtc.outputs["Generated"], wsep.inputs["Vector"])
wt.links.new(wsep.outputs["Z"], wr.inputs["Fac"])
wt.links.new(wr.outputs["Color"], wbg.inputs["Color"])
wbg.inputs["Strength"].default_value = 1.35
wt.links.new(wbg.outputs["Background"], wout.inputs["Surface"])

# ---------- Retune lights ----------
def set_light(name, energy=None, color=None):
    o = bpy.data.objects.get(name)
    if o and o.type == 'LIGHT':
        if energy is not None: o.data.energy = energy
        if color is not None: o.data.color = color

set_light("LGT_Sun_Key", energy=7.5, color=(1.0, 0.86, 0.70))
try: bpy.data.objects["LGT_Sun_Key"].data.angle = math.radians(1.4)
except Exception as e: print("sun angle", e)
for i in range(1, 5):
    set_light(f"LGT_WinFill_{i:02d}", energy=16.0, color=(0.68, 0.82, 1.0))
set_light("LGT_CeilingFill_01", energy=28.0, color=(1.0, 0.90, 0.80))
set_light("LGT_CeilingFill_02", energy=28.0, color=(1.0, 0.90, 0.80))
set_light("LGT_BoardWash", energy=20.0, color=(1.0, 0.94, 0.86))

print("retuned OK | world strength:", wbg.inputs["Strength"].default_value)
for n in ["LGT_Sun_Key","LGT_WinFill_01","LGT_CeilingFill_01","LGT_BoardWash"]:
    o = bpy.data.objects[n]; print(" ", n, o.data.energy, tuple(round(c,3) for c in o.data.color))
