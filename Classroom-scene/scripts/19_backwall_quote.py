"""
19_backwall_quote.py -- framed Albert Einstein quote poster on the BACK wall, centred.

Adds 02_Set_Dressing/SD_BackWallQuote with one wall-hung assembly:
  SM_Poster_EinsteinQuote   single mesh (frame + raised molding + backing + print face)
                            carrying M_Frame_Wood (reused procedural UV-grain wood) and
                            M_Poster_EinsteinQuote (texture map).
Texture:
  textures/einstein_quote_poster.jpg  866 x 1300 JPEG, downloaded from
  https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg
  ("The true sign of intelligence is not knowledge but imagination." - Albert Einstein,
  motivational classroom poster, via Walmart Images).
  The image is loaded as a packed sRGB datablock TEX_Poster_EinsteinQuote and stored with
  the relative path //../textures/einstein_quote_poster.jpg.  Material
  M_Poster_EinsteinQuote: UVMap -> ShaderNodeTexImage (Cubic, EXTEND, sRGB) -> Principled
  Base Color, Roughness 0.75, Specular 0.25, Metallic 0 -- same satin finish as the other
  framed prints in the scene.

Placement (world metres, BACK wall face Y = -3.25, room toward +Y):
  The back wall is the wall behind the student desks (opposite the chalkboard front wall).
  The poster hangs centred on it at X = 0.00, Z = 1.75.
  Print 0.6995 x 1.0500 m (exact 866:1300 portrait aspect), frame outer 0.8195 x 1.1700 m,
  depth 0.042 m (35 mm rail + 7 mm raised molding), world bbox
  X -0.4098..0.4098, Y -3.2500..-3.2080, Z 1.1650..2.3350.
  Washer: 1.035 m above the baseboard (top Z 0.13), 0.625 m below the ceiling beam soffit
  (Z 2.96), ~2.086 m clear of the walnut back-wall bookcase (ends X -2.496).
  Frame assembled exactly like the poster/world-map frames (mitred wood ring + raised
  inner molding + 12 mm backing board + print at +0.002 m proud of backing, hidden 4 mm
  UV overlap with EXTEND, 2.5 mm Bevel + WeightedNormal).  Geometry is built in the
  poster-frame local wall coordinates, UV-mapped, rotated onto the back wall with a
  proper Z-180 rotation (local +x -> world -X = screen right when looking -Y at the back
  wall, local +y -> world -Y into the wall) and baked into the mesh; rotation (0,0,0),
  scale (1,1,1), origin at the wall-plane centre.

Idempotent: removes only prior SM_Poster_EinsteinQuote / SD_BackWallQuote contents, its
orphan mesh, unused M_Poster_EinsteinQuote material and unused TEX_Poster_EinsteinQuote
image before rebuilding.  No other objects or materials are touched.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")

WALL_Y = -3.25
CX, CZ = 0.0, 1.75
PRINT_H = 1.050
FRAME_W = 0.060
FRAME_DEPTH = 0.035
MOLD_INSET = 0.014
MOLD_PROUD = 0.007
MOLD_BITE = 0.001
BACKING_T = 0.012
POSTER_PROUD = 0.002
POSTER_OVERLAP = 0.004
BEVEL = 0.0025
BEVEL_ANGLE = 35.0
BACKING_INSET = 0.003
UV_OFF = (0.29, 0.61)

# local (poster-frame) axes: x = wall-plane horizontal, y = depth (toward room = -y),
# z = vertical.  Proper rotation R_BACK maps +x -> world -X (screen right when looking
# -Y at the back wall from inside the room), +y -> world -Y (into the wall), +z -> +Z.
R_BACK = Matrix(((-1.0, 0.0, 0.0, 0.0),
                 (0.0, -1.0, 0.0, 0.0),
                 (0.0, 0.0, 1.0, 0.0),
                 (0.0, 0.0, 0.0, 1.0)))

# ---------------------------------------------------------------- collection + cleanup
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)
col = bpy.data.collections.get("SD_BackWallQuote")
if col is None:
    col = bpy.data.collections.new("SD_BackWallQuote")
if col.name not in sd_parent.children:
    sd_parent.children.link(col)

for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name == "SM_Poster_EinsteinQuote" or o.name.startswith("SM_BackWallQuote_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and (me.name.startswith("SM_BackWallQuote_") or me.name == "SM_Poster_EinsteinQuote_mesh"):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.users == 0 and m.name == "M_Poster_EinsteinQuote":
        bpy.data.materials.remove(m)
for img in list(bpy.data.images):
    if img.users == 0 and img.name == "TEX_Poster_EinsteinQuote":
        bpy.data.images.remove(img)

WOOD = bpy.data.materials.get("M_Frame_Wood")
if WOOD is None:
    raise RuntimeError("M_Frame_Wood missing; run 11_science_posters.py first")

# ---------------------------------------------------------------- load + pack texture
src = os.path.join(TEX_DIR, "einstein_quote_poster.jpg")
if not os.path.isfile(src):
    raise FileNotFoundError("Einstein quote poster texture missing: " + src)
img = bpy.data.images.load(src, check_existing=False)
img.name = "TEX_Poster_EinsteinQuote"
img.colorspace_settings.name = "sRGB"
pw, ph = int(img.size[0]), int(img.size[1])
if (pw, ph) != (866, 1300):
    raise RuntimeError("Unexpected Einstein poster size: %sx%s (expected 866x1300)" % (pw, ph))
img.pack()
REL = "//../textures/einstein_quote_poster.jpg"
img.filepath = REL
img.filepath_raw = REL
if img.packed_file is None:
    raise RuntimeError("Einstein poster image failed to pack")
PRINT_W = PRINT_H * pw / float(ph)   # exact source aspect, ~0.699462 m


def make_quote_material():
    m = bpy.data.materials.new("M_Poster_EinsteinQuote")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (360, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (40, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-640, 20)
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.name = "Einstein Quote Image"; tex.label = "Einstein Quote (sRGB)"
    tex.image = img
    tex.interpolation = "Cubic"
    tex.extension = "EXTEND"
    tex.location = (-360, 20)
    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.75
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Specular IOR Level"].default_value = 0.25
    bsdf.inputs["Coat Weight"].default_value = 0.0
    m.diffuse_color = (0.06, 0.06, 0.06, 1.0)
    m.roughness = 0.75
    return m


QUOTE_MAT = make_quote_material()

# ---------------------------------------------------------------- mesh builders (local frame coords)
def add_ring(bm, ox, oz, ix, iz, y_back, y_front):
    outer = [(-ox, -oz), (ox, -oz), (ox, oz), (-ox, oz)]
    inner = [(-ix, -iz), (ix, -iz), (ix, iz), (-ix, iz)]
    of = [bm.verts.new((x, y_front, z)) for x, z in outer]
    ob = [bm.verts.new((x, y_back, z)) for x, z in outer]
    inf = [bm.verts.new((x, y_front, z)) for x, z in inner]
    inb = [bm.verts.new((x, y_back, z)) for x, z in inner]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.append(bm.faces.new((of[i], of[j], inf[j], inf[i])))
        faces.append(bm.faces.new((ob[j], ob[i], inb[i], inb[j])))
        faces.append(bm.faces.new((of[j], of[i], ob[i], ob[j])))
        faces.append(bm.faces.new((inf[i], inf[j], inb[j], inb[i])))
    for f in faces:
        f.material_index = 0
        f.smooth = False
    return faces


def add_box(bm, center, size, mat_index):
    before = set(bm.faces)
    mx = Matrix.Translation(Vector(center)) @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=mx)
    out = []
    for f in bm.faces:
        if f not in before:
            f.material_index = mat_index
            f.smooth = False
            out.append(f)
    return out


def wood_uv(f, co, half_h, ju, jv):
    n = f.normal
    fc = f.calc_center_median()
    if abs(n.y) >= abs(n.x) and abs(n.y) >= abs(n.z):
        horizontal = abs(fc.z) > half_h + 1e-4
        return ((co.x + ju, co.z + jv) if horizontal else (co.z + ju, co.x + jv))
    if abs(n.z) >= abs(n.x):
        return (co.x + ju, co.y + jv)
    return (co.z + ju, co.x + jv)


# ---------------------------------------------------------------- build frame assembly
W, H = PRINT_W, PRINT_H
ox = W * 0.5 + FRAME_W
oz = H * 0.5 + FRAME_W
ix, iz = W * 0.5, H * 0.5

bm = bmesh.new()
uv_layer = bm.loops.layers.uv.new("UVMap")

# backing board, flush on wall Y = -3.25 (local y = 0)
bx = 2.0 * ox - 2.0 * BACKING_INSET
bz = 2.0 * oz - 2.0 * BACKING_INSET
add_box(bm, (0.0, -BACKING_T * 0.5, 0.0), (bx, BACKING_T, bz), 0)
# mitred wooden frame ring + raised inner molding
add_ring(bm, ox, oz, ix, iz, 0.0, -FRAME_DEPTH)
oxm, ozm = ox - MOLD_INSET, oz - MOLD_INSET
ixm, izm = ix + MOLD_INSET, iz + MOLD_INSET
add_ring(bm, oxm, ozm, ixm, izm, -(FRAME_DEPTH - MOLD_BITE), -(FRAME_DEPTH + MOLD_PROUD))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
bm.normal_update()

# print plane, +0.002 m proud of backing, extended 4 mm under the rails with EXTEND
yp = -(BACKING_T + POSTER_PROUD)
pe = POSTER_OVERLAP
px, pz = ix + pe, iz + pe
pf = bm.faces.new([bm.verts.new((-px, yp, -pz)), bm.verts.new((px, yp, -pz)),
                   bm.verts.new((px, yp, pz)), bm.verts.new((-px, yp, pz))])
pf.material_index = 1
pf.smooth = False
bm.normal_update()
if pf.normal.y > 0.0:
    pf.normal_flip()
    bm.normal_update()
for l in pf.loops:
    co = l.vert.co
    l[uv_layer].uv = ((co.x + W * 0.5) / W, (co.z + H * 0.5) / H)

ju, jv = UV_OFF
for f in bm.faces:
    if f is pf:
        continue
    for l in f.loops:
        l[uv_layer].uv = wood_uv(f, l.vert.co, H * 0.5, ju, jv)

# rotate the local wall-frame geometry onto the back wall and bake into the mesh
bmesh.ops.transform(bm, matrix=R_BACK, verts=bm.verts[:])

me = bpy.data.meshes.new("SM_Poster_EinsteinQuote_mesh")
bm.to_mesh(me)
bm.free()
me.materials.append(WOOD)
me.materials.append(QUOTE_MAT)
me.update()

ob = bpy.data.objects.new("SM_Poster_EinsteinQuote", me)
col.objects.link(ob)
ob.location = (CX, WALL_Y, CZ)
ob.rotation_euler = (0.0, 0.0, 0.0)
ob.scale = (1.0, 1.0, 1.0)

b = ob.modifiers.new("Bevel", "BEVEL")
b.width = BEVEL
b.segments = 2
b.limit_method = "ANGLE"
b.angle_limit = math.radians(BEVEL_ANGLE)
b.use_clamp_overlap = True
try:
    b.harden_normals = True
except Exception:
    pass
wn = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
wn.keep_sharp = True
wn.weight = 50
try:
    wn.mode = "FACE_AREA"
except Exception:
    pass

ob["poster_image"] = "textures/einstein_quote_poster.jpg"
ob["poster_orientation"] = "portrait"
ob["poster_title"] = "The true sign of intelligence is not knowledge but imagination. - Albert Einstein"
ob["frame_material"] = "M_Frame_Wood"
ob["poster_material"] = "M_Poster_EinsteinQuote"
ob["frame_size_m"] = [round(2.0 * ox, 4), round(FRAME_DEPTH + MOLD_PROUD, 4), round(2.0 * oz, 4)]
ob["image_area_m"] = [round(W, 4), round(H, 4)]
ob["image_source"] = "https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg"
ob["wall"] = "back wall, centred (X = 0.00, Y = -3.25)"

bpy.context.view_layer.update()


def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


def overlap(a, c, tol=1e-4):
    return all(a[0][i] < c[1][i] - tol and a[1][i] > c[0][i] + tol for i in range(3))


mn, mx = wbbox(ob)
print("BACK-WALL EINSTEIN QUOTE POSTER -- %s" % ob.name)
print("  texture %s | %dx%d px | print %.4f x %.4f m | frame %.4f x %.4f x %.4f m | centre (%.4f, %.2f, %.2f)"
      % (os.path.basename(src), pw, ph, W, H, 2 * ox, FRAME_DEPTH + MOLD_PROUD, 2 * oz, CX, WALL_Y, CZ))
print("  world bbox X %.4f..%.4f Y %.4f..%.4f Z %.4f..%.4f | verts %d polys %d tris %d | mats %s | mods %s"
      % (mn.x, mx.x, mn.y, mx.y, mn.z, mx.z, len(me.vertices), len(me.polygons),
         sum(len(p.vertices) - 2 for p in me.polygons), [m.name for m in me.materials], [m.type for m in ob.modifiers]))

# checks: material chain/image, transforms, placement, clearances, wall, collisions
tex = next(n for n in QUOTE_MAT.node_tree.nodes if n.type == "TEX_IMAGE")
bsdf = next(n for n in QUOTE_MAT.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
if not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color" for l in QUOTE_MAT.node_tree.links):
    raise RuntimeError("Einstein poster TEX_IMAGE not linked to Base Color")
if tex.image.colorspace_settings.name != "sRGB" or tex.image.packed_file is None:
    raise RuntimeError("Einstein poster image not packed/sRGB")
if tuple(round(v, 6) for v in ob.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in ob.scale) != (1.0, 1.0, 1.0):
    raise RuntimeError("Einstein poster object has unapplied rotation/scale")
if abs(mn.y - WALL_Y) > 1e-4:
    raise RuntimeError("Einstein poster is not flush on the back wall (Y min %.5f)" % mn.y)
if abs((mn.x + mx.x) * 0.5 - CX) > 1e-4:
    raise RuntimeError("Einstein poster is not horizontally centred on the back wall")
if not (1.10 < mn.z and mx.z < 2.45):
    raise RuntimeError("Einstein poster vertical placement out of intended band: Z %.3f..%.3f" % (mn.z, mx.z))
print("  clearance above baseboard (top Z 0.13): %.4f m | below ceiling beam soffit (Z 2.96): %.4f m"
      % (mn.z - 0.13, 2.96 - mx.z))
shelf = bpy.data.objects.get("SM_Bookcase_BackWall")
if shelf is not None:
    smn, smx = wbbox(shelf)
    print("  horizontal gap to back-wall bookcase (frame): %.4f m" % (mn.x - smx.x))
    if overlap((mn, mx), (smn, smx)):
        raise RuntimeError("Einstein poster overlaps the back-wall bookcase")
# no collisions with any other mesh
for other in bpy.data.objects:
    if other.type != "MESH" or other.name == ob.name:
        continue
    if overlap((mn, mx), wbbox(other)):
        raise RuntimeError("%s intersects %s" % (ob.name, other.name))
print("  COLLISION CHECK: clear of every other mesh | VERTICAL BAND: PASS | CENTRED: PASS | WALL-FLUSH: PASS")
print("QUOTE MATERIAL:", QUOTE_MAT.name, "| roughness", bsdf.inputs["Roughness"].default_value,
      "| TEX_IMAGE->BaseColor True | image", tex.image.name, tuple(tex.image.size), tex.image.colorspace_settings.name,
      "packed", tex.image.packed_file is not None, "| path", tex.image.filepath)
print("TOTAL OBJECTS / MATERIALS / IMAGES:", len(bpy.data.objects), "/", len(bpy.data.materials), "/",
      sum(1 for i in bpy.data.images if i.name.startswith("TEX_")))
