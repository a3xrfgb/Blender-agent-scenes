"""
14_hanging_solar_system.py — 3D hanging solar-system mobile for the classroom ceiling.

Adds a dedicated collection 02_Set_Dressing/SD_HangingSolarSystem containing:
  SM_Solar_Sun, SM_Solar_Mercury, SM_Solar_Venus, SM_Solar_Earth, SM_Solar_Moon,
  SM_Solar_Mars, SM_Solar_Jupiter, SM_Solar_Saturn, SM_Solar_Uranus, SM_Solar_Neptune
      10 equirectangular-textured UV spheres (Earth's Moon included), each with a
      baked axial tilt, object rotation (0,0,0), scale (1,1,1);
  SM_Solar_SaturnRing      annulus with the CC BY 4.0 ring-alpha texture (radial U);
  SM_Solar_Frame           brass ceiling canopies, suspension collars, boom rod and end knobs;
  SM_Solar_Cords           two brass-style suspension cords + ten planet strings.

Textures (from https://www.solarsystemscope.com/textures/, Attribution 4.0 International /
CC BY 4.0), downloaded to textures/ as 2048 x 1024 equirectangular 2K JPGs (ring PNG):
  2k_sun.jpg, 2k_mercury.jpg, 2k_venus_atmosphere.jpg, 2k_earth_daymap.jpg, 2k_moon.jpg,
  2k_mars.jpg, 2k_jupiter.jpg, 2k_saturn.jpg, 2k_saturn_ring_alpha.png, 2k_uranus.jpg,
  2k_neptune.jpg
Each image is packed into the .blend and stored with a relative path //../textures/<file>.
Planet materials: ShaderNodeTexImage (sRGB, Cubic) -> Principled Base Color, roughness
0.55-0.90, Specular 0.25; the Sun also drives Emission Color (strength 1.6); the ring
connects the texture alpha to Principled Alpha and uses BLENDED transparency.

Layout (world metres): the mobile hangs over the central desks in the clear bay Y = -0.60,
between the ceiling beams at Y = -1.30 and Y = 0.00, with canopies on the ceiling slab
(Z = 3.20). A brass boom (X -0.47 .. 2.40, Z 2.78) is suspended by two cords; the Sun hangs
at the left end and the planets run left-to-right in order Mercury, Venus, Earth (+ Moon),
Mars, Jupiter, Saturn (tilted rings), Uranus, Neptune, staggered in Y and Z for a 3D mobile.
The lowest point (Saturn's ring) stays above Z = 2.0, clear of desks (0.76) and the pendant
lamps (all outside the X -0.47..2.40 / Y -0.90..-0.30 footprint).

Idempotent: removes only prior objects in SD_HangingSolarSystem, SM_Solar_* orphan meshes,
unused M_Solar_* materials and unused TEX_Solar_* images, then rebuilds. No lights, cameras
or other collections are touched.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")
RAD = math.radians

# ---------------------------------------------------------------- collections + cleanup
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)
col = bpy.data.collections.get("SD_HangingSolarSystem")
if col is None:
    col = bpy.data.collections.new("SD_HangingSolarSystem")
if col.name not in sd_parent.children:
    sd_parent.children.link(col)

for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith("SM_Solar_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.name.startswith("SM_Solar_") and me.users == 0:
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.name.startswith("M_Solar_") and m.users == 0:
        bpy.data.materials.remove(m)
for img in list(bpy.data.images):
    if img.name.startswith("TEX_Solar_") and img.users == 0:
        bpy.data.images.remove(img)

# ---------------------------------------------------------------- constants / layout
CEIL_Z = 3.20
BOOM_Y = -0.60
BOOM_Z = 2.78
BOOM_R = 0.012
BOOM_X0, BOOM_X1 = -0.47, 2.40
WIRE_XS = (0.20, 1.73)
WIRE_R = 0.0022
STRING_R = 0.0015
SATURN_TILT_DEG = 26.73
SATURN_RING_YAW_DEG = -18.0
SAT_R = 0.108
SAT_RING_IN, SAT_RING_OUT = 0.130, 0.215

# key: (source file, image datablock, expected pixel size)
TEX_SPECS = {
    "Sun":          ("2k_sun.jpg", "TEX_Solar_Sun", (2048, 1024)),
    "Mercury":      ("2k_mercury.jpg", "TEX_Solar_Mercury", (2048, 1024)),
    "Venus":        ("2k_venus_atmosphere.jpg", "TEX_Solar_Venus", (2048, 1024)),
    "Earth":        ("2k_earth_daymap.jpg", "TEX_Solar_Earth", (2048, 1024)),
    "Moon":         ("2k_moon.jpg", "TEX_Solar_Moon", (2048, 1024)),
    "Mars":         ("2k_mars.jpg", "TEX_Solar_Mars", (2048, 1024)),
    "Jupiter":      ("2k_jupiter.jpg", "TEX_Solar_Jupiter", (2048, 1024)),
    "Saturn":       ("2k_saturn.jpg", "TEX_Solar_Saturn", (2048, 1024)),
    "SaturnRing":   ("2k_saturn_ring_alpha.png", "TEX_Solar_SaturnRing", (2048, 125)),
    "Uranus":       ("2k_uranus.jpg", "TEX_Solar_Uranus", (2048, 1024)),
    "Neptune":      ("2k_neptune.jpg", "TEX_Solar_Neptune", (2048, 1024)),
}

# key, radius (m), world centre (x, y, z), material roughness, axial tilt (deg), UV sphere segs/rings
BODIES = [
    ("Sun",     0.190, (-0.25, -0.60, 2.43), 0.46,   7.25, (40, 20)),
    ("Mercury", 0.032, ( 0.02, -0.46, 2.30), 0.88,   0.03, (28, 14)),
    ("Venus",   0.050, ( 0.23, -0.74, 2.17), 0.82, 177.40, (32, 16)),
    ("Earth",   0.055, ( 0.48, -0.52, 2.38), 0.55,  23.44, (40, 20)),
    ("Moon",    0.015, ( 0.595, -0.56, 2.38), 0.90,  6.68, (24, 12)),
    ("Mars",    0.040, ( 0.73, -0.70, 2.21), 0.86,  25.19, (32, 16)),
    ("Jupiter", 0.130, ( 1.07, -0.50, 2.34), 0.82,   3.13, (48, 24)),
    ("Saturn",  0.108, ( 1.50, -0.68, 2.12), 0.82,  SATURN_TILT_DEG, (44, 22)),
    ("Uranus",  0.075, ( 1.87, -0.50, 2.38), 0.78,  97.77, (40, 20)),
    ("Neptune", 0.072, ( 2.21, -0.68, 2.21), 0.80,  28.32, (40, 20)),
]
BODY_POS = {b[0]: b[2] for b in BODIES}
BODY_RAD = {b[0]: b[1] for b in BODIES}

# ---------------------------------------------------------------- load + pack textures
IMAGES = {}
for key, (fname, img_name, expected) in TEX_SPECS.items():
    path = os.path.join(TEX_DIR, fname)
    if not os.path.isfile(path):
        raise FileNotFoundError("Solar-system texture missing: " + path)
    img = bpy.data.images.load(path, check_existing=False)
    img.name = img_name
    img.colorspace_settings.name = "sRGB"
    if fname.lower().endswith(".png"):
        img.alpha_mode = "STRAIGHT"
    size = (int(img.size[0]), int(img.size[1]))
    if size != expected:
        raise RuntimeError("Unexpected size for %s: %s (expected %s)" % (fname, size, expected))
    img.pack()
    rel = "//../textures/" + fname
    img.filepath = rel
    img.filepath_raw = rel
    if img.packed_file is None:
        raise RuntimeError("Failed to pack " + fname)
    IMAGES[key] = img

# ---------------------------------------------------------------- materials
def _in(node, name, value):
    if name not in node.inputs:
        raise KeyError("Missing socket %r on %s" % (name, node.name))
    node.inputs[name].default_value = value


def make_planet_material(key, img, rough, sun=False):
    name = "M_Solar_" + key
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (360, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (40, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-640, 20)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "Planet Map"; tex.label = key + " map (sRGB)"
    tex.image = img
    tex.interpolation = "Cubic"
    tex.extension = "EXTEND"
    tex.location = (-360, 20)
    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    _in(bsdf, "Roughness", rough)
    _in(bsdf, "Metallic", 0.0)
    _in(bsdf, "Specular IOR Level", 0.22 if sun else 0.28)
    _in(bsdf, "Coat Weight", 0.0)
    if sun:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        _in(bsdf, "Emission Strength", 1.6)
        _in(bsdf, "Specular IOR Level", 0.15)
    m.diffuse_color = (0.75, 0.62, 0.45, 1.0) if key == "Sun" else (0.45, 0.42, 0.38, 1.0)
    m.roughness = rough
    m.metallic = 0.0
    return m


def make_ring_material(img):
    m = bpy.data.materials.new("M_Solar_SaturnRing")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (360, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (40, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-640, 20)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "Ring Map"; tex.label = "Saturn ring alpha (sRGB)"
    tex.image = img
    tex.interpolation = "Cubic"
    tex.extension = "EXTEND"
    tex.location = (-360, 20)
    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    _in(bsdf, "Roughness", 0.78)
    _in(bsdf, "Metallic", 0.0)
    _in(bsdf, "Specular IOR Level", 0.18)
    _in(bsdf, "Coat Weight", 0.0)
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        pass
    try:
        m.blend_method = "BLEND"
    except Exception:
        pass
    try:
        m.use_transparent_shadow = True
    except Exception:
        pass
    m.use_backface_culling = False
    m.diffuse_color = (0.55, 0.50, 0.42, 1.0)
    m.roughness = 0.78
    return m


def make_cord_material():
    m = bpy.data.materials.new("M_Solar_Cord")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (260, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (0, 0)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    _in(bsdf, "Base Color", (0.026, 0.022, 0.019, 1.0))
    _in(bsdf, "Roughness", 0.84)
    _in(bsdf, "Metallic", 0.0)
    _in(bsdf, "Specular IOR Level", 0.20)
    m.diffuse_color = (0.026, 0.022, 0.019, 1.0)
    m.roughness = 0.84
    return m


MATS = {}
for key, (_, _, _) in TEX_SPECS.items():
    if key == "SaturnRing":
        MATS[key] = make_ring_material(IMAGES[key])
    else:
        rough = next(b[3] for b in BODIES if b[0] == key)
        MATS[key] = make_planet_material(key, IMAGES[key], rough, sun=(key == "Sun"))
CORD = make_cord_material()
BRASS = bpy.data.materials.get("M_Hero_Brass_Hardware")
if BRASS is None:
    raise RuntimeError("M_Hero_Brass_Hardware missing; run scripts 01-03 first")

# ---------------------------------------------------------------- mesh helpers
def finish(name, bm, mats, loc=(0.0, 0.0, 0.0)):
    me = bpy.data.meshes.new(name + "_mesh")
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    me.update()
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    ob.location = Vector(loc)
    ob.rotation_euler = (0.0, 0.0, 0.0)
    ob.scale = (1.0, 1.0, 1.0)
    return ob


def make_uv_sphere(name, radius, material, tilt_deg, loc, segs=40, rings=20):
    """Equirectangular-mapped UV sphere with a duplicated seam column (u=0..1)."""
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    R = Matrix.Rotation(RAD(tilt_deg), 4, "X")
    grid = []
    for i in range(rings + 1):
        lat = -math.pi * 0.5 + math.pi * i / rings
        if i == 0 or i == rings:
            grid.append([bm.verts.new(R @ Vector((0.0, 0.0, radius * math.sin(lat))))])
        else:
            rr = radius * math.cos(lat)
            zz = radius * math.sin(lat)
            row = []
            for j in range(segs + 1):
                lon = 2.0 * math.pi * j / segs
                row.append(bm.verts.new(R @ Vector((rr * math.cos(lon), rr * math.sin(lon), zz))))
            grid.append(row)
    # south cap
    south = grid[0][0]
    for j in range(segs):
        f = bm.faces.new((south, grid[1][j], grid[1][j + 1]))
        uvs = [((j + 0.5) / segs, 0.0), (j / segs, 1.0 / rings), ((j + 1) / segs, 1.0 / rings)]
        for lp, uv in zip(f.loops, uvs):
            lp[uv_layer].uv = uv
        f.material_index = 0
        f.smooth = True
    # rings
    for i in range(1, rings - 1):
        v0, v1 = i / rings, (i + 1) / rings
        for j in range(segs):
            a, b, c, d = grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]
            f = bm.faces.new((a, b, c, d))
            u0, u1 = j / segs, (j + 1) / segs
            uvs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
            for lp, uv in zip(f.loops, uvs):
                lp[uv_layer].uv = uv
            f.material_index = 0
            f.smooth = True
    # north cap
    north = grid[rings][0]
    for j in range(segs):
        f = bm.faces.new((grid[rings - 1][j], grid[rings - 1][j + 1], north))
        uvs = [(j / segs, (rings - 1) / rings), ((j + 1) / segs, (rings - 1) / rings), ((j + 0.5) / segs, 1.0)]
        for lp, uv in zip(f.loops, uvs):
            lp[uv_layer].uv = uv
        f.material_index = 0
        f.smooth = True
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return finish(name, bm, [material], loc)


def make_saturn_ring(name, material, loc):
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    R = Matrix.Rotation(RAD(SATURN_RING_YAW_DEG), 4, "Z") @ Matrix.Rotation(RAD(SATURN_TILT_DEG), 4, "X")
    segs = 80
    inner, outer = [], []
    for j in range(segs):
        a = 2.0 * math.pi * j / segs
        inner.append(bm.verts.new(R @ Vector((SAT_RING_IN * math.cos(a), SAT_RING_IN * math.sin(a), 0.0))))
        outer.append(bm.verts.new(R @ Vector((SAT_RING_OUT * math.cos(a), SAT_RING_OUT * math.sin(a), 0.0))))
    for j in range(segs):
        k = (j + 1) % segs
        f = bm.faces.new((inner[j], outer[j], outer[k], inner[k]))
        for lp, uv in zip(f.loops, ((0.0, 0.5), (1.0, 0.5), (1.0, 0.5), (0.0, 0.5))):
            lp[uv_layer].uv = uv
        f.material_index = 0
        f.smooth = False
    bm.normal_update()
    return finish(name, bm, [material], loc)


class MB:
    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []

    def slot(self, mat):
        if mat not in self.mats:
            self.mats.append(mat)
        return self.mats.index(mat)

    def cylinder(self, p1, p2, r, mat, segs=16, smooth=True, caps=True, r2=None):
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
        fs = [f for f in self.bm.faces if f not in before]
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs

    def sphere(self, center, radius, mat, u=18, v=10, smooth=True):
        before = set(self.bm.faces)
        kw = dict(u_segments=u, v_segments=v, radius=radius, matrix=Matrix.Translation(Vector(center)))
        try:
            bmesh.ops.create_uvsphere(self.bm, **kw)
        except TypeError:
            kw.pop("radius"); kw["diameter"] = radius * 2
            bmesh.ops.create_uvsphere(self.bm, **kw)
        fs = [f for f in self.bm.faces if f not in before]
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs


# ---------------------------------------------------------------- build bodies
objects = []
for key, radius, loc, rough, tilt, (segs, rings) in BODIES:
    ob = make_uv_sphere("SM_Solar_" + key, radius, MATS[key], tilt, loc, segs=segs, rings=rings)
    ob["solar_body"] = key
    ob["radius_m"] = radius
    ob["axial_tilt_deg"] = tilt
    ob["texture_source"] = "https://www.solarsystemscope.com/textures/"
    ob["texture_license"] = "CC BY 4.0 (Attribution 4.0 International)"
    ob["texture_file"] = "textures/" + TEX_SPECS[key][0]
    ob["material"] = MATS[key].name
    objects.append(ob)

ring = make_saturn_ring("SM_Solar_SaturnRing", MATS["SaturnRing"], BODY_POS["Saturn"])
ring["solar_body"] = "SaturnRing"
ring["texture_source"] = "https://www.solarsystemscope.com/textures/"
ring["texture_license"] = "CC BY 4.0 (Attribution 4.0 International)"
ring["texture_file"] = "textures/" + TEX_SPECS["SaturnRing"][0]
objects.append(ring)

# ---------------------------------------------------------------- brass boom + ceiling canopies
fm = MB()
fm.cylinder((BOOM_X0, BOOM_Y, BOOM_Z), (BOOM_X1, BOOM_Y, BOOM_Z), BOOM_R, BRASS, segs=20)
fm.sphere((BOOM_X0, BOOM_Y, BOOM_Z), 0.019, BRASS, u=16, v=10)
fm.sphere((BOOM_X1, BOOM_Y, BOOM_Z), 0.019, BRASS, u=16, v=10)
for wx in WIRE_XS:
    # collar on the boom + ceiling canopy + small boss
    fm.cylinder((wx - 0.020, BOOM_Y, BOOM_Z), (wx + 0.020, BOOM_Y, BOOM_Z), BOOM_R + 0.006, BRASS, segs=18)
    fm.cylinder((wx, BOOM_Y, CEIL_Z - 0.020), (wx, BOOM_Y, CEIL_Z), 0.046, BRASS, segs=24)
    fm.cylinder((wx, BOOM_Y, CEIL_Z - 0.034), (wx, BOOM_Y, CEIL_Z - 0.020), 0.018, BRASS, segs=18)
bmesh.ops.recalc_face_normals(fm.bm, faces=fm.bm.faces[:])
frame = finish("SM_Solar_Frame", fm.bm, fm.mats)
bpy.context.view_layer.update()
objects.append(frame)

# ---------------------------------------------------------------- cords: 2 suspension + 10 planet strings
cm = MB()
for wx in WIRE_XS:
    cm.cylinder((wx, BOOM_Y, CEIL_Z - 0.020), (wx, BOOM_Y, BOOM_Z + BOOM_R - 0.002), WIRE_R, CORD, segs=10)
for key, radius, loc, rough, tilt, segs_rings in BODIES:
    x, y, z = loc
    top = (x, BOOM_Y, BOOM_Z - BOOM_R - 0.002)
    bottom = (x, y, z + radius - 0.002)
    cm.cylinder(top, bottom, STRING_R, CORD, segs=8)
bmesh.ops.recalc_face_normals(cm.bm, faces=cm.bm.faces[:])
cords = finish("SM_Solar_Cords", cm.bm, cm.mats)
objects.append(cords)

bpy.context.view_layer.update()

# ---------------------------------------------------------------- report + verification
def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


print("HANGING SOLAR SYSTEM — %d objects in %s" % (len(col.objects), col.name))
allmn = Vector((1e9, 1e9, 1e9))
allmx = Vector((-1e9, -1e9, -1e9))
for o in sorted(col.objects, key=lambda x: x.name):
    mn, mx = wbbox(o)
    for i in range(3):
        allmn[i] = min(allmn[i], mn[i]); allmx[i] = max(allmx[i], mx[i])
    mat_names = [m.name for m in o.data.materials]
    print("  %-20s %-7s centre (%6.3f, %6.3f, %6.3f) bbox X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f | v %d p %d | mats %s"
          % (o.name, o.type, o.location.x, o.location.y, o.location.z, mn.x, mx.x, mn.y, mx.y, mn.z, mx.z,
             len(o.data.vertices), len(o.data.polygons), mat_names))
print("  MOBILE EXTENT: X %.3f..%.3f | Y %.3f..%.3f | Z %.3f..%.3f"
      % (allmn.x, allmx.x, allmn.y, allmx.y, allmn.z, allmx.z))
print("  Clearances: ceiling beam Y=-1.30 edge -1.21 -> %.3f m | beam Y=0 edge -0.09 -> %.3f m | lowest point above floor -> %.3f m"
      % (allmn.y - (-1.21), (-0.09) - allmx.y, allmn.z))

# checks
expected = sorted(["SM_Solar_" + b[0] for b in BODIES] + ["SM_Solar_SaturnRing", "SM_Solar_Frame", "SM_Solar_Cords"])
if sorted(o.name for o in col.objects) != expected:
    raise RuntimeError("Unexpected SD_HangingSolarSystem contents: %s" % sorted(o.name for o in col.objects))
if allmn.y <= -1.21 or allmx.y >= -0.09:
    raise RuntimeError("Solar mobile enters a ceiling beam footprint (Y %.3f..%.3f)" % (allmn.y, allmx.y))
if allmn.z < 1.95:
    raise RuntimeError("Solar mobile hangs too low (Z min %.3f)" % allmn.z)
if abs(allmx.z - CEIL_Z) > 0.002:
    raise RuntimeError("Ceiling canopies are not flush with ceiling Z=3.20 (max Z %.4f)" % allmx.z)
for o in objects:
    if tuple(round(v, 6) for v in o.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in o.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + o.name)
for key, mat in MATS.items():
    tex = next((n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE"), None)
    if tex is None:
        raise RuntimeError("Missing image texture node on " + mat.name)
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    if not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color" for l in mat.node_tree.links):
        raise RuntimeError("Texture not linked to Base Color on " + mat.name)
    if tex.image is None or tex.image.packed_file is None or tex.image.colorspace_settings.name != "sRGB":
        raise RuntimeError("Image not packed/sRGB on " + mat.name)
    if key == "SaturnRing" and not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Alpha" for l in mat.node_tree.links):
        raise RuntimeError("Ring alpha not linked on " + mat.name)
if scene.camera is None or scene.camera.name != "CAM_Main":
    print("WARNING: active scene camera is", scene.camera.name if scene.camera else None)
print("SOLAR MATERIALS:", sorted(m.name for m in bpy.data.materials if m.name.startswith("M_Solar_")))
print("SOLAR IMAGES:", [(i.name, tuple(i.size), i.colorspace_settings.name, i.packed_file is not None, i.filepath)
                        for i in bpy.data.images if i.name.startswith("TEX_Solar_")])
print("TOTAL OBJECTS / MATERIALS:", len(bpy.data.objects), "/", len(bpy.data.materials))
