"""
18_world_map.py — framed political world map on the right sidewall, right next to the
oak wall shelves (between the shelves and the corner-door casing).

Adds 02_Set_Dressing/SD_RightWallMap with one wall-hung assembly:
  SM_Poster_WorldMap   single mesh (frame + raised molding + backing + print face)
                       carrying M_Frame_Wood (reused procedural UV-grain wood) and
                       M_Poster_WorldMap (texture map).
Texture:
  textures/world_map.jpg  2476 x 1942 JPEG, downloaded from
  https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg
  ("The World Political" — National Geographic map, via MapTrove).
  The image is loaded as a packed sRGB datablock TEX_Poster_WorldMap and stored with the
  relative path //../textures/world_map.jpg.  Material M_Poster_WorldMap:
  UVMap -> ShaderNodeTexImage (Cubic, EXTEND, sRGB) -> Principled Base Color,
  Roughness 0.75, Specular 0.25, Metallic 0 — same matte/satin finish as the four science
  posters, with a ShaderNodeTexImage fed from textures/ as required.

Placement (world metres, right wall face X = 4.25, room toward -X):
  print 1.140 x 0.8941 m (exact 2476:1942 aspect), frame outer 1.260 x 1.0141 m,
  depth 0.042 m (35 mm rail + 7 mm raised molding), centre (4.25, 0.48, 1.75),
  world bbox X 4.208..4.250, Y -0.150..1.110, Z 1.243..2.257.
  Gaps: 0.200 m to the right-wall shelves (frame ends at Y -0.35), 0.215 m to the door
  casing (starts Y 1.325), well above the baseboard and below the beams.
  The map frame is assembled exactly like the poster frames (mitred wood ring + raised
  inner molding + 12 mm backing board + print at +0.002 m proud of backing, hidden 4 mm
  UV overlap with EXTEND, 2.5 mm Bevel + WeightedNormal). Geometry is built in the poster
  frame's local wall coordinates, UV-mapped, rotated onto the right wall (proper rotation)
  and baked into the mesh; rotation (0,0,0), scale (1,1,1), origin at the wall-plane centre.

Idempotent: removes only prior SM_Poster_WorldMap / SD_RightWallMap contents, its orphan
mesh, unused M_Poster_WorldMap material and unused TEX_Poster_WorldMap image before
rebuilding. No other objects or materials are touched.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")

WALL_X = 4.25
CY, CZ = 0.48, 1.75
PRINT_W = 1.140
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
UV_OFF = (0.47, 0.83)

# local (poster-frame) axes: x = wall-plane horizontal, y = depth (toward room = -y),
# z = vertical.  Proper rotation R maps +x -> world -Y (screen right when looking +X at
# the right wall), +y -> world +X, +z -> world +Z.
R_WALL = Matrix(((0.0, 1.0, 0.0, 0.0),
                 (-1.0, 0.0, 0.0, 0.0),
                 (0.0, 0.0, 1.0, 0.0),
                 (0.0, 0.0, 0.0, 1.0)))

# ---------------------------------------------------------------- collection + cleanup
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)
col = bpy.data.collections.get("SD_RightWallMap")
if col is None:
    col = bpy.data.collections.new("SD_RightWallMap")
if col.name not in sd_parent.children:
    sd_parent.children.link(col)

for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name == "SM_Poster_WorldMap" or o.name.startswith("SM_WorldMap_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and (me.name.startswith("SM_WorldMap_") or me.name == "SM_Poster_WorldMap_mesh"):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.users == 0 and m.name == "M_Poster_WorldMap":
        bpy.data.materials.remove(m)
for img in list(bpy.data.images):
    if img.users == 0 and img.name == "TEX_Poster_WorldMap":
        bpy.data.images.remove(img)

WOOD = bpy.data.materials.get("M_Frame_Wood")
if WOOD is None:
    raise RuntimeError("M_Frame_Wood missing; run 11_science_posters.py first")

# ---------------------------------------------------------------- load + pack texture
src = os.path.join(TEX_DIR, "world_map.jpg")
if not os.path.isfile(src):
    raise FileNotFoundError("World map texture missing: " + src)
img = bpy.data.images.load(src, check_existing=False)
img.name = "TEX_Poster_WorldMap"
img.colorspace_settings.name = "sRGB"
pw, ph = int(img.size[0]), int(img.size[1])
if (pw, ph) != (2476, 1942):
    raise RuntimeError("Unexpected world map size: %sx%s (expected 2476x1942)" % (pw, ph))
img.pack()
REL = "//../textures/world_map.jpg"
img.filepath = REL
img.filepath_raw = REL
if img.packed_file is None:
    raise RuntimeError("World map image failed to pack")
PRINT_H = PRINT_W * ph / float(pw)   # exact source aspect, ~0.894087 m


def make_map_material():
    m = bpy.data.materials.new("M_Poster_WorldMap")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (360, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (40, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-640, 20)
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.name = "World Map Image"; tex.label = "World Map (sRGB)"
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
    m.diffuse_color = (0.62, 0.62, 0.60, 1.0)
    m.roughness = 0.75
    return m


MAP_MAT = make_map_material()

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

# backing board, flush on wall X = 4.25 (local y = 0)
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

# rotate the local wall-frame geometry onto the right wall and bake into the mesh
bmesh.ops.transform(bm, matrix=R_WALL, verts=bm.verts[:])

me = bpy.data.meshes.new("SM_Poster_WorldMap_mesh")
bm.to_mesh(me)
bm.free()
me.materials.append(WOOD)
me.materials.append(MAP_MAT)
me.update()

ob = bpy.data.objects.new("SM_Poster_WorldMap", me)
col.objects.link(ob)
ob.location = (WALL_X, CY, CZ)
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

ob["poster_image"] = "textures/world_map.jpg"
ob["poster_orientation"] = "landscape"
ob["frame_material"] = "M_Frame_Wood"
ob["poster_material"] = "M_Poster_WorldMap"
ob["frame_size_m"] = [round(2.0 * ox, 4), round(FRAME_DEPTH + MOLD_PROUD, 4), round(2.0 * oz, 4)]
ob["image_area_m"] = [round(W, 4), round(H, 4)]
ob["image_source"] = "https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg"
ob["image_title"] = "The World Political (National Geographic, via MapTrove)"

bpy.context.view_layer.update()


def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


def overlap(a, c, tol=1e-4):
    return all(a[0][i] < c[1][i] - tol and a[1][i] > c[0][i] + tol for i in range(3))


mn, mx = wbbox(ob)
print("RIGHT-WALL WORLD MAP — %s" % ob.name)
print("  texture %s | %dx%d px | print %.4f x %.4f m | frame %.4f x %.4f x %.4f m | centre (%.4f, %.2f, %.2f)"
      % (os.path.basename(src), pw, ph, W, H, 2 * ox, FRAME_DEPTH + MOLD_PROUD, 2 * oz, WALL_X, CY, CZ))
print("  world bbox X %.4f..%.4f Y %.4f..%.4f Z %.4f..%.4f | verts %d polys %d tris %d | mats %s | mods %s"
      % (mn.x, mx.x, mn.y, mx.y, mn.z, mx.z, len(me.vertices), len(me.polygons),
         sum(len(p.vertices) - 2 for p in me.polygons), [m.name for m in me.materials], [m.type for m in ob.modifiers]))

# checks: material chain/image, transforms, placement, clearances vs shelves, door casing, wall
tex = next(n for n in MAP_MAT.node_tree.nodes if n.type == "TEX_IMAGE")
bsdf = next(n for n in MAP_MAT.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
if not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color" for l in MAP_MAT.node_tree.links):
    raise RuntimeError("World map TEX_IMAGE not linked to Base Color")
if tex.image.colorspace_settings.name != "sRGB" or tex.image.packed_file is None:
    raise RuntimeError("World map image not packed/sRGB")
if tuple(round(v, 6) for v in ob.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in ob.scale) != (1.0, 1.0, 1.0):
    raise RuntimeError("World map object has unapplied rotation/scale")
if abs(mx.x - WALL_X) > 1e-4:
    raise RuntimeError("World map is not flush on right wall (X max %.5f)" % mx.x)
shelf = bpy.data.objects.get("SM_WallShelf_RightWall")
books = bpy.data.objects.get("SM_WallShelf_RightWall_Books")
door = bpy.data.objects.get("ENV_Door_Frame")
if shelf is not None:
    smn, smx = wbbox(shelf)
    bmn, bmx = wbbox(books) if books is not None else (Vector((0, 0, 0)), Vector((0, 0, 0)))
    print("  Gap to right-wall shelves (frame) Y: %.4f m | to shelf books: %.4f m"
          % (mn.y - smx.y, mn.y - bmx.y if books is not None else float('nan')))
    if overlap((mn, mx), (smn, smx)) or (books is not None and overlap((mn, mx), (bmn, bmx))):
        raise RuntimeError("World map overlaps the right-wall shelves/books")
else:
    print("  WARNING: SM_WallShelf_RightWall not found; shelf gap not checked")
if door is not None:
    dmn, dmx = wbbox(door)
    print("  Gap to corner door casing (frame) Y: %.4f m" % (dmn.y - mx.y))
    if overlap((mn, mx), (dmn, dmx)):
        raise RuntimeError("World map overlaps the door casing")
# no collisions with any other mesh
for other in bpy.data.objects:
    if other.type != "MESH" or other.name == ob.name:
        continue
    if overlap((mn, mx), wbbox(other)):
        raise RuntimeError("%s intersects %s" % (ob.name, other.name))
if not (1.15 < mn.z and mx.z < 2.40):
    raise RuntimeError("World map vertical placement out of intended band: Z %.3f..%.3f" % (mn.z, mx.z))
print("MAP MATERIAL:", MAP_MAT.name, "| roughness", bsdf.inputs["Roughness"].default_value,
      "| TEX_IMAGE->BaseColor True | image", tex.image.name, tuple(tex.image.size), tex.image.colorspace_settings.name,
      "packed", tex.image.packed_file is not None, "| path", tex.image.filepath)
print("TOTAL OBJECTS / MATERIALS:", len(bpy.data.objects), "/", len(bpy.data.materials))
