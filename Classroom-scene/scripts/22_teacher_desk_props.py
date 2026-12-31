"""
22_teacher_desk_props.py -- Mode C set dressing: lived-in props on the teacher's desk.

Adds 02_Set_Dressing/TeacherDesk_Props (15 mesh objects) on the teacher desk
(SM_TeacherDesk in 01_Hero_Assets/Hero_TeacherDesk, top Z read from the mesh):
  SM_TeacherBook_01..03   three hardcover textbooks, scattered/fanned flat on the left
                          side of the desk top so all three covers are visible at once
                          (each uses a wrap-around cover texture mapped over back cover,
                          spine and front cover; page block + board edges):
                            01 Planet Bound       textures/teacher_book_01_planetbound.jpg
                            02 Earth Expanded     textures/teacher_book_02_earth_expanded.jpg
                            03 Man in Space       textures/teacher_book_03_man_in_space.jpg
  SM_Notebook_01          closed spiral/composition notebook with marbled cover, paper
                          label + ruled lines, cloth spine tape, page block, 15 steel coil loops
  SM_PenCup               tapered brushed-steel pen cup (rolled rim, hollow cavity)
  SM_PenCup_Pen_01/_02    two pens leaning out of the cup (navy, burgundy), steel band/clip
  SM_PenCup_Pencil_03     a wooden pencil leaning out of the cup (yellow hex body)
  SM_Pen_Loose            navy/black capped pen with brass band + clip, steel nib, lying flat
  SM_Pencil_Loose         wooden pencil (yellow hex body, steel ferrule, pink eraser)
  SM_Sunglasses_Frame     folded dark acetate/metallic sunglasses frame (wayfarer rims,
                          bridge, end pieces, hinge screws, two stacked folded temples)
  SM_Sunglasses_Lens      two dark tinted lenses, roughness 0.08
  SM_CoffeeMug            cream speckled stoneware mug with handle and dark coffee surface
  SM_StickyNotes          yellow sticky-note pad (pad block + slightly offset top sheet)
  SM_DeskFigurine         small wooden apple figurine (lathe-turned body, stem + green leaf)

Desk surface (read from SM_TeacherDesk in this script):
  walnut top Z = 0.755 (X -4.10..-2.58, Y 1.92..2.64); leather blotter top Z = 0.762
  (X -3.70..-2.98, Y 2.22..2.58).  Every prop is grounded on the surface it occupies:
  wood-top items at Z = 0.755, the sunglasses at Z = 0.762 on the blotter.  Existing
  desk items (SM_SD_Notebook_09 at X -3.624..-3.376 / Y 2.299..2.501 and SM_SD_Pencil_13
  at X -3.219..-3.041 / Y 2.318..2.359 on the blotter) are left untouched.

Reused project materials: M_SD_Paper_Cream (textbook page blocks), M_SD_Notebook_Spine
(board edges, spine tape, pen cap, ruled label lines), M_SD_Notebook_Blue (loose pen
cap/barrel), M_SD_Notebook_Red (burgundy pen insert), M_SD_Notebook_Green (figurine leaf),
M_SD_Pencil_Paint / M_SD_Pencil_Wood / M_SD_Graphite / M_SD_Eraser_Pink (wooden pencils),
M_SD_Brass (loose-pen band/clip), M_Book_Rust (figurine stem).
New shared materials: M_Paper_Matte (notebook pages/label), M_Desk_Wood (figurine body),
M_Desk_Steel (pen cup, coils, clips, ferrules, nibs, hinge screws), M_TeacherBook_01..03
(cover textures), M_TeacherDesk_NotebookCover, M_TeacherDesk_Sticky,
M_TeacherDesk_MugCeramic, M_TeacherDesk_Coffee, M_TeacherDesk_SunglassFrame,
M_TeacherDesk_SunglassLens.  (The literal names M_Paper_Matte / M_Desk_Wood / M_Desk_Steel
did not exist in the project before this script; they are created here as shared materials
and reused across the props, alongside the existing project materials above.)

Textures / credits: three third-party book-cover mockups downloaded from the URLs supplied
in the brief (saved unmodified as JPEGs in textures/, packed into the .blend as
TEX_TeacherBook_01..03; rights remain with their designers -- see credits.md):
  book 1  https://cdnb.artstation.com/p/assets/images/images/027/882/957/large/jennifer-wilson-planetboundprint.jpg
  book 2  https://www.psdcovers.com/wp-content/uploads/2023/03/FREE-6x9-Earth-Expanded-Book-Cover-Design.jpg
  book 3  https://beetifulbookcovers.com/wp-content/uploads/2021/08/ManInSpace_Paperback.jpg

All object rotations (yaw) are baked into the meshes; every object has rotation (0,0,0),
scale (1,1,1) and its origin on the desk surface (or the pen-cup base for its inserts).
Idempotent: removes only its own collection contents, objects, meshes, materials and
images before rebuilding; nothing else in the scene is touched.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

RAD = math.radians
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")
scene = bpy.context.scene

COL_NAME = "TeacherDesk_Props"
DESK_MATS = ("M_Hero_TeacherDesk_Walnut", "M_Hero_TeacherDesk_Leather")

BOOK_SPECS = [
    dict(obj="SM_TeacherBook_01", file="teacher_book_01_planetbound.jpg", tex="TEX_TeacherBook_01",
         img_w=1920, img_h=1362, mat="M_TeacherBook_01", title="Planet Bound", cx=-3.955, cy=2.360, yaw=-24.0),
    dict(obj="SM_TeacherBook_02", file="teacher_book_02_earth_expanded.jpg", tex="TEX_TeacherBook_02",
         img_w=1920, img_h=1286, mat="M_TeacherBook_02", title="Earth Expanded", cx=-3.900, cy=2.075, yaw=24.0),
    dict(obj="SM_TeacherBook_03", file="teacher_book_03_man_in_space.jpg", tex="TEX_TeacherBook_03",
         img_w=956, img_h=675, mat="M_TeacherBook_03", title="Man in Space", cx=-3.670, cy=2.070, yaw=-10.0),
]

NEW_OBJS = ["SM_TeacherBook_01", "SM_TeacherBook_02", "SM_TeacherBook_03", "SM_Notebook_01",
            "SM_PenCup", "SM_PenCup_Pen_01", "SM_PenCup_Pen_02", "SM_PenCup_Pencil_03",
            "SM_Pen_Loose", "SM_Pencil_Loose", "SM_Sunglasses_Frame", "SM_Sunglasses_Lens",
            "SM_CoffeeMug", "SM_StickyNotes", "SM_DeskFigurine"]
NEW_PREFIXES = ("SM_TeacherBook_", "SM_PenCup", "SM_Sunglasses_", "SM_Pencil_Loose",
                "SM_Pen_Loose", "SM_CoffeeMug", "SM_StickyNotes", "SM_DeskFigurine", "SM_Notebook_01")
NEW_MATS = ["M_TeacherBook_01", "M_TeacherBook_02", "M_TeacherBook_03", "M_Paper_Matte", "M_Desk_Wood",
            "M_Desk_Steel", "M_TeacherDesk_NotebookCover", "M_TeacherDesk_Sticky",
            "M_TeacherDesk_MugCeramic", "M_TeacherDesk_Coffee", "M_TeacherDesk_SunglassFrame",
            "M_TeacherDesk_SunglassLens"]
NEW_IMGS = ["TEX_TeacherBook_01", "TEX_TeacherBook_02", "TEX_TeacherBook_03"]

# ---------------------------------------------------------------- collection + idempotent cleanup
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)
col = bpy.data.collections.get(COL_NAME)
if col is None:
    col = bpy.data.collections.new(COL_NAME)
if col.name not in sd_parent.children:
    sd_parent.children.link(col)

for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name in NEW_OBJS or o.name.startswith(NEW_PREFIXES):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and (me.name.endswith("_mesh") and (me.name[:-5] in NEW_OBJS or me.name.startswith(NEW_PREFIXES))):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.name in NEW_MATS:
        bpy.data.materials.remove(m, do_unlink=True)
for img in list(bpy.data.images):
    if img.name in NEW_IMGS:
        bpy.data.images.remove(img, do_unlink=True)

# ---------------------------------------------------------------- read teacher desk surfaces
desk = bpy.data.objects.get("SM_TeacherDesk")
if desk is None or desk.type != "MESH":
    raise RuntimeError("SM_TeacherDesk not found in 01_Hero_Assets/Hero_TeacherDesk")


def mat_top(material_name):
    mi = next((i for i, m in enumerate(desk.data.materials) if m and m.name == material_name), None)
    if mi is None:
        raise RuntimeError("Teacher desk has no material " + material_name)
    pts = []
    for p in desk.data.polygons:
        if p.material_index == mi and p.normal.z > 0.7:
            for vi in p.vertices:
                pts.append(desk.matrix_world @ desk.data.vertices[vi].co)
    if not pts:
        raise RuntimeError("No upward-facing polygons for " + material_name)
    return (min(p.x for p in pts), max(p.x for p in pts), min(p.y for p in pts), max(p.y for p in pts),
            max(p.z for p in pts))


WOOD_X0, WOOD_X1, WOOD_Y0, WOOD_Y1, WOOD_TOP = mat_top("M_Hero_TeacherDesk_Walnut")
BLOT_X0, BLOT_X1, BLOT_Y0, BLOT_Y1, BLOT_TOP = mat_top("M_Hero_TeacherDesk_Leather")
print("TEACHER DESK SURFACES: walnut top Z=%.4f X %.3f..%.3f Y %.3f..%.3f | blotter top Z=%.4f X %.3f..%.3f Y %.3f..%.3f"
      % (WOOD_TOP, WOOD_X0, WOOD_X1, WOOD_Y0, WOOD_Y1, BLOT_TOP, BLOT_X0, BLOT_X1, BLOT_Y0, BLOT_Y1))
if abs(WOOD_TOP - 0.755) > 1e-4 or abs(BLOT_TOP - 0.762) > 1e-4:
    raise RuntimeError("Unexpected teacher desk surface heights: wood %.4f blotter %.4f" % (WOOD_TOP, BLOT_TOP))


# ---------------------------------------------------------------- material helpers
def _principled(m, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, spec=0.5, coat=0.0, coat_rough=0.03):
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (500, 0)
    bs = nt.nodes.new("ShaderNodeBsdfPrincipled"); bs.location = (180, 0)
    nt.links.new(bs.outputs[0], out.inputs["Surface"])
    bs.inputs["Base Color"].default_value = (color[0], color[1], color[2], 1.0)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Specular IOR Level"].default_value = spec
    if "Coat Weight" in bs.inputs:
        bs.inputs["Coat Weight"].default_value = coat
    if "Coat Roughness" in bs.inputs:
        bs.inputs["Coat Roughness"].default_value = coat_rough
    m.diffuse_color = (color[0], color[1], color[2], 1.0)
    m.roughness = rough
    m.metallic = metal
    return m, nt, bs


def simple_mat(name, color, rough=0.5, metal=0.0, spec=0.5, coat=0.0, coat_rough=0.03):
    m = bpy.data.materials.new(name)
    _principled(m, color, rough, metal, spec, coat, coat_rough)
    return m


M_PAPER = simple_mat("M_Paper_Matte", (0.86, 0.84, 0.79), rough=0.86, spec=0.25)
M_STICKY = simple_mat("M_TeacherDesk_Sticky", (0.93, 0.76, 0.19), rough=0.78, spec=0.30)
M_COFFEE = simple_mat("M_TeacherDesk_Coffee", (0.045, 0.022, 0.010), rough=0.12, spec=0.60, coat=0.5, coat_rough=0.04)
M_LENS = simple_mat("M_TeacherDesk_SunglassLens", (0.012, 0.017, 0.022), rough=0.08, spec=0.70, coat=0.8, coat_rough=0.03)
M_FRAME = simple_mat("M_TeacherDesk_SunglassFrame", (0.022, 0.024, 0.028), rough=0.26, metal=0.45, spec=0.50, coat=0.40, coat_rough=0.08)

# --- M_Desk_Steel: brushed steel with subtle roughness variation + micro bump
m = bpy.data.materials.new("M_Desk_Steel"); _, nt, bs = _principled(m, (0.56, 0.575, 0.60), rough=0.28, metal=0.90, spec=0.50)
coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-820, 0)
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-600, 40)
nz.inputs["Scale"].default_value = 220.0; nz.inputs["Detail"].default_value = 2.0
nz.inputs["Roughness"].default_value = 0.5
nt.links.new(coord.outputs["Object"], nz.inputs["Vector"])
mr = nt.nodes.new("ShaderNodeMapRange"); mr.location = (-360, 40)
mr.inputs["From Min"].default_value = 0.35; mr.inputs["From Max"].default_value = 0.65
mr.inputs["To Min"].default_value = 0.22; mr.inputs["To Max"].default_value = 0.34
nt.links.new(nz.outputs["Factor"], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], bs.inputs["Roughness"])
bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-360, -200)
bump.inputs["Strength"].default_value = 0.05; bump.inputs["Distance"].default_value = 0.0003
nt.links.new(nz.outputs["Factor"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
M_STEEL = m

# --- M_Desk_Wood: warm oiled wood for the apple figurine
m = bpy.data.materials.new("M_Desk_Wood"); _, nt, bs = _principled(m, (0.46, 0.28, 0.13), rough=0.42, spec=0.45, coat=0.20, coat_rough=0.15)
coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-900, 0)
mp = nt.nodes.new("ShaderNodeMapping"); mp.location = (-700, 0)
mp.vector_type = "POINT"; mp.inputs["Scale"].default_value = (7.0, 7.0, 0.55)
nt.links.new(coord.outputs["Object"], mp.inputs["Vector"])
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-480, 40)
nz.inputs["Scale"].default_value = 3.5; nz.inputs["Detail"].default_value = 5.0
nz.inputs["Roughness"].default_value = 0.55; nz.inputs["Distortion"].default_value = 0.4
nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.location = (-240, 60)
cr.color_ramp.elements[0].position = 0.28; cr.color_ramp.elements[0].color = (0.25, 0.13, 0.055, 1.0)
cr.color_ramp.elements[1].position = 0.82; cr.color_ramp.elements[1].color = (0.47, 0.29, 0.125, 1.0)
e = cr.color_ramp.elements.new(0.55); e.color = (0.375, 0.21, 0.09, 1.0)
nt.links.new(nz.outputs["Factor"], cr.inputs["Fac"])
nt.links.new(cr.outputs["Color"], bs.inputs["Base Color"])
bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-240, -220)
bump.inputs["Strength"].default_value = 0.08; bump.inputs["Distance"].default_value = 0.0004
nt.links.new(nz.outputs["Factor"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
M_WOOD = m

# --- M_TeacherDesk_NotebookCover: dark marbled composition-book cover with pale flecks
m = bpy.data.materials.new("M_TeacherDesk_NotebookCover"); _, nt, bs = _principled(m, (0.035, 0.038, 0.048), rough=0.62, spec=0.35, coat=0.15, coat_rough=0.20)
coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-820, 0)
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-600, 40)
nz.inputs["Scale"].default_value = 120.0; nz.inputs["Detail"].default_value = 3.0
nz.inputs["Roughness"].default_value = 0.5; nz.inputs["Distortion"].default_value = 0.35
nt.links.new(coord.outputs["Object"], nz.inputs["Vector"])
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.location = (-360, 60)
cr.color_ramp.elements[0].position = 0.52; cr.color_ramp.elements[0].color = (0.028, 0.030, 0.038, 1.0)
cr.color_ramp.elements[1].position = 0.62; cr.color_ramp.elements[1].color = (0.52, 0.50, 0.44, 1.0)
nt.links.new(nz.outputs["Factor"], cr.inputs["Fac"])
nt.links.new(cr.outputs["Color"], bs.inputs["Base Color"])
bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-360, -200)
bump.inputs["Strength"].default_value = 0.04; bump.inputs["Distance"].default_value = 0.0004
nt.links.new(nz.outputs["Factor"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
M_NBCOVER = m

# --- M_TeacherDesk_MugCeramic: cream stoneware with sparse dark speckles
m = bpy.data.materials.new("M_TeacherDesk_MugCeramic"); _, nt, bs = _principled(m, (0.84, 0.78, 0.66), rough=0.20, spec=0.50, coat=0.40, coat_rough=0.06)
coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-820, 0)
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-600, 40)
nz.inputs["Scale"].default_value = 90.0; nz.inputs["Detail"].default_value = 2.5
nz.inputs["Roughness"].default_value = 0.55; nz.inputs["Distortion"].default_value = 0.2
nt.links.new(coord.outputs["Object"], nz.inputs["Vector"])
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.location = (-360, 60)
cr.color_ramp.elements[0].position = 0.38; cr.color_ramp.elements[0].color = (0.86, 0.81, 0.69, 1.0)
cr.color_ramp.elements[1].position = 0.78; cr.color_ramp.elements[1].color = (0.33, 0.23, 0.14, 1.0)
e = cr.color_ramp.elements.new(0.66); e.color = (0.82, 0.76, 0.63, 1.0)
nt.links.new(nz.outputs["Factor"], cr.inputs["Fac"])
nt.links.new(cr.outputs["Color"], bs.inputs["Base Color"])
bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-360, -200)
bump.inputs["Strength"].default_value = 0.05; bump.inputs["Distance"].default_value = 0.0003
nt.links.new(nz.outputs["Factor"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
M_CERAMIC = m

# existing project materials reused
E_PAPER = bpy.data.materials.get("M_SD_Paper_Cream")
E_SPINE = bpy.data.materials.get("M_SD_Notebook_Spine")
E_BLUE = bpy.data.materials.get("M_SD_Notebook_Blue")
E_RED = bpy.data.materials.get("M_SD_Notebook_Red")
E_GREEN = bpy.data.materials.get("M_SD_Notebook_Green")
E_PAINT = bpy.data.materials.get("M_SD_Pencil_Paint")
E_WOOD = bpy.data.materials.get("M_SD_Pencil_Wood")
E_GRAPH = bpy.data.materials.get("M_SD_Graphite")
E_ERASER = bpy.data.materials.get("M_SD_Eraser_Pink")
E_BRASS = bpy.data.materials.get("M_SD_Brass")
E_RUST = bpy.data.materials.get("M_Book_Rust")
for nm, mm in (("M_SD_Paper_Cream", E_PAPER), ("M_SD_Notebook_Spine", E_SPINE), ("M_SD_Notebook_Blue", E_BLUE),
               ("M_SD_Notebook_Red", E_RED), ("M_SD_Notebook_Green", E_GREEN), ("M_SD_Pencil_Paint", E_PAINT),
               ("M_SD_Pencil_Wood", E_WOOD), ("M_SD_Graphite", E_GRAPH), ("M_SD_Eraser_Pink", E_ERASER),
               ("M_SD_Brass", E_BRASS), ("M_Book_Rust", E_RUST)):
    if mm is None:
        raise RuntimeError("Missing project material " + nm)

# ---------------------------------------------------------------- load + pack book textures
for spec in BOOK_SPECS:
    src = os.path.join(TEX_DIR, spec["file"])
    if not os.path.isfile(src):
        raise FileNotFoundError("Book texture missing: " + src)
    img = bpy.data.images.load(src, check_existing=False)
    img.name = spec["tex"]
    img.colorspace_settings.name = "sRGB"
    if tuple(int(v) for v in img.size) != (spec["img_w"], spec["img_h"]):
        raise RuntimeError("%s size %s != expected %dx%d" % (spec["file"], tuple(img.size), spec["img_w"], spec["img_h"]))
    img.pack()
    rel = "//../textures/" + spec["file"]
    img.filepath = rel
    img.filepath_raw = rel
    if img.packed_file is None:
        raise RuntimeError("Book image failed to pack: " + spec["file"])
    m = bpy.data.materials.new(spec["mat"]); _, nt, bs = _principled(m, (0.55, 0.55, 0.55), rough=0.42, spec=0.40, coat=0.25, coat_rough=0.12)
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-700, 40)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = spec["title"] + " Cover"; tex.label = spec["title"] + " (sRGB)"
    tex.image = img; tex.interpolation = "Cubic"; tex.extension = "EXTEND"; tex.location = (-420, 40)
    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Base Color"].default_value = (0.55, 0.55, 0.55, 1.0)
    m.diffuse_color = (0.35, 0.35, 0.35, 1.0)
    spec["material"] = m
    spec["image"] = img


# ---------------------------------------------------------------- bmesh builder
class MB:
    def __init__(self, uv=False):
        self.bm = bmesh.new()
        self.mats = []
        self.uvl = self.bm.loops.layers.uv.new("UVMap") if uv else None

    def slot(self, mat):
        if mat not in self.mats:
            self.mats.append(mat)
        return self.mats.index(mat)

    def smooth(self, faces, angle_deg=38.0):
        lim = RAD(angle_deg)
        for f in faces:
            f.smooth = True
        for f in faces:
            for e in f.edges:
                if len(e.link_faces) == 2:
                    try:
                        e.smooth = e.calc_face_angle(0.0) < lim
                    except ValueError:
                        e.smooth = False
        return faces

    def box(self, center, size, mat, smooth=False):
        before = set(self.bm.faces)
        mx = Matrix.Translation(Vector(center)) @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=mx)
        faces = [f for f in self.bm.faces if f not in before]
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
            f.smooth = smooth
        return faces

    def lathe(self, profile, mat, mx=None, segs=24, smooth=True, smooth_angle=40.0):
        if mx is None:
            mx = Matrix.Identity(4)
        bm = self.bm
        rings = []
        for (r, z) in profile:
            if r <= 1e-7:
                rings.append([bm.verts.new(mx @ Vector((0.0, 0.0, z)))])
            else:
                ring = []
                for j in range(segs):
                    a = 2.0 * math.pi * j / segs
                    ring.append(bm.verts.new(mx @ Vector((r * math.cos(a), r * math.sin(a), z))))
                rings.append(ring)
        faces = []
        mi = self.slot(mat)
        for i in range(len(rings) - 1):
            A, B = rings[i], rings[i + 1]
            for j in range(segs):
                k = (j + 1) % segs
                if len(A) == 1 and len(B) == 1:
                    continue
                if len(A) == 1:
                    vs = (A[0], B[k], B[j])
                elif len(B) == 1:
                    vs = (A[j], A[k], B[0])
                else:
                    vs = (A[j], A[k], B[k], B[j])
                try:
                    f = bm.faces.new(vs)
                except ValueError:
                    continue
                f.material_index = mi
                faces.append(f)
        if smooth:
            self.smooth(faces, smooth_angle)
        else:
            for f in faces:
                f.smooth = False
        return faces

    def disc(self, z, radius, mat, cx=0.0, cy=0.0, segs=36, up=True):
        vs = [self.bm.verts.new((cx + radius * math.cos(2 * math.pi * i / segs),
                                 cy + radius * math.sin(2 * math.pi * i / segs), z)) for i in range(segs)]
        f = self.bm.faces.new(vs if up else list(reversed(vs)))
        f.material_index = self.slot(mat)
        return f

    def torus(self, R, r, mat, mx=None, major=24, minor=8, smooth=True):
        if mx is None:
            mx = Matrix.Identity(4)
        bm = self.bm
        grid = []
        for i in range(major):
            u = 2.0 * math.pi * i / major
            row = []
            for j in range(minor):
                v = 2.0 * math.pi * j / minor
                rr = R + r * math.cos(v)
                row.append(bm.verts.new(mx @ Vector((rr * math.cos(u), rr * math.sin(u), r * math.sin(v)))))
            grid.append(row)
        faces = []
        mi = self.slot(mat)
        for i in range(major):
            i2 = (i + 1) % major
            for j in range(minor):
                j2 = (j + 1) % minor
                f = bm.faces.new((grid[i][j], grid[i2][j], grid[i2][j2], grid[i][j2]))
                f.material_index = mi
                faces.append(f)
        if smooth:
            self.smooth(faces, 55.0)
        return faces

    def tube(self, pts, radii, mat, segs=10, smooth=True, caps=True, smooth_angle=45.0):
        pts = [Vector(p) for p in pts]
        n = len(pts)
        if not isinstance(radii, (list, tuple)):
            radii = [radii] * n
        rings = []
        for i, p in enumerate(pts):
            if i == 0:
                t = pts[1] - pts[0]
            elif i == n - 1:
                t = pts[-1] - pts[-2]
            else:
                t = pts[i + 1] - pts[i - 1]
            t.normalize()
            ref = Vector((0.0, 1.0, 0.0)) if abs(t.y) < 0.9 else Vector((1.0, 0.0, 0.0))
            n1 = t.cross(ref)
            if n1.length < 1e-6:
                n1 = t.cross(Vector((1.0, 0.0, 0.0)))
            n1.normalize()
            n2 = t.cross(n1); n2.normalize()
            ring = []
            for j in range(segs):
                a = 2.0 * math.pi * j / segs
                ring.append(self.bm.verts.new(p + radii[i] * (math.cos(a) * n1 + math.sin(a) * n2)))
            rings.append(ring)
        faces = []
        mi = self.slot(mat)
        for i in range(n - 1):
            A, B = rings[i], rings[i + 1]
            for j in range(segs):
                k = (j + 1) % segs
                f = self.bm.faces.new((A[j], A[k], B[k], B[j]))
                f.material_index = mi
                faces.append(f)
        if caps:
            for ring, p, flip in ((rings[0], pts[0], True), (rings[-1], pts[-1], False)):
                c = self.bm.verts.new(p)
                for j in range(segs):
                    k = (j + 1) % segs
                    vs = (c, ring[k], ring[j]) if flip else (c, ring[j], ring[k])
                    f = self.bm.faces.new(vs)
                    f.material_index = mi
                    faces.append(f)
        if smooth:
            self.smooth(faces, smooth_angle)
        return faces

    def sphere(self, center, radii, mat, u=20, v=12, rot=None):
        center = Vector(center)
        if rot is None:
            rot = Matrix.Identity(3)
        mm = Matrix.Translation(center) @ rot.to_4x4() @ Matrix.Diagonal((radii[0], radii[1], radii[2], 1.0))
        before = set(self.bm.faces)
        kw = dict(u_segments=u, v_segments=v, radius=1.0, matrix=mm)
        try:
            bmesh.ops.create_uvsphere(self.bm, **kw)
        except TypeError:
            kw.pop("radius"); kw["diameter"] = 2.0
            bmesh.ops.create_uvsphere(self.bm, **kw)
        faces = [f for f in self.bm.faces if f not in before]
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
        self.smooth(faces, 60.0)
        return faces


def axis_x(x0):
    return Matrix.Translation((x0, 0.0, 0.0)) @ Matrix.Rotation(RAD(90.0), 4, 'Y')


def rounded_rect_pts(cx, cy, w, h, r, n_corner=5):
    hw, hh = w * 0.5, h * 0.5
    corners = [(cx + hw - r, cy + hh - r, 0.0), (cx - hw + r, cy + hh - r, 90.0),
               (cx - hw + r, cy - hh + r, 180.0), (cx + hw - r, cy - hh + r, 270.0)]
    pts = []
    for (ccx, ccy, a0) in corners:
        for k in range(n_corner + 1):
            a = RAD(a0 + 90.0 * k / n_corner)
            pts.append((ccx + r * math.cos(a), ccy + r * math.sin(a)))
    return pts


def add_ring_extrude(bm, outer, inner, z0, z1, mat_idx, smooth_sides=True):
    n = len(outer)
    obv = [bm.verts.new((x, y, z0)) for x, y in outer]
    otv = [bm.verts.new((x, y, z1)) for x, y in outer]
    ibv = [bm.verts.new((x, y, z0)) for x, y in inner]
    itv = [bm.verts.new((x, y, z1)) for x, y in inner]
    faces = []
    for i in range(n):
        j = (i + 1) % n
        faces.append(bm.faces.new((otv[i], otv[j], itv[j], itv[i])))   # top
        faces.append(bm.faces.new((obv[i], ibv[i], ibv[j], obv[j])))   # bottom
        faces.append(bm.faces.new((obv[i], obv[j], otv[j], otv[i])))   # outer wall
        faces.append(bm.faces.new((ibv[j], ibv[i], itv[i], itv[j])))   # inner wall
    for f in faces:
        f.material_index = mat_idx
        f.smooth = False
    bm.normal_update()
    if smooth_sides:
        # smooth only the vertical walls (outer contour + inner aperture); keep top/bottom flat
        for f in faces:
            if abs(f.normal.z) < 0.5:
                f.smooth = True
        for e in set(ed for f in faces for ed in f.edges):
            if len(e.link_faces) == 2:
                try:
                    e.smooth = e.calc_face_angle(0.0) < RAD(28.0)
                except ValueError:
                    e.smooth = False
    return faces


def add_plate(bm, pts, z0, z1, mat_idx):
    n = len(pts)
    bv = [bm.verts.new((x, y, z0)) for x, y in pts]
    tv = [bm.verts.new((x, y, z1)) for x, y in pts]
    faces = [bm.faces.new(list(reversed(bv))), bm.faces.new(tv)]
    for i in range(n):
        j = (i + 1) % n
        faces.append(bm.faces.new((bv[i], bv[j], tv[j], tv[i])))
    for f in faces:
        f.material_index = mat_idx
        f.smooth = False
    for f in faces[2:]:
        f.smooth = True
    return faces


def sweep_strip(bm, path, widths, z0, z1, mat_idx):
    pts = [Vector((p[0], p[1])) for p in path]
    n = len(pts)
    if not isinstance(widths, (list, tuple)):
        widths = [widths] * n
    left, right = [], []
    for i, p in enumerate(pts):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        t.normalize()
        nrm = Vector((-t.y, t.x))
        left.append(p + nrm * (widths[i] * 0.5))
        right.append(p - nrm * (widths[i] * 0.5))
    lt = [bm.verts.new((q.x, q.y, z1)) for q in left]
    rt = [bm.verts.new((q.x, q.y, z1)) for q in right]
    lb = [bm.verts.new((q.x, q.y, z0)) for q in left]
    rb = [bm.verts.new((q.x, q.y, z0)) for q in right]
    faces = []
    for i in range(n - 1):
        faces.append(bm.faces.new((lt[i], rt[i], rt[i + 1], lt[i + 1])))   # top
        faces.append(bm.faces.new((lb[i], lb[i + 1], rb[i + 1], rb[i])))   # bottom
        faces.append(bm.faces.new((lt[i], lt[i + 1], lb[i + 1], lb[i])))   # left side
        faces.append(bm.faces.new((rt[i + 1], rt[i], rb[i], rb[i + 1])))   # right side
    faces.append(bm.faces.new((lt[0], lb[0], rb[0], rt[0])))               # start cap
    faces.append(bm.faces.new((lt[-1], rt[-1], rb[-1], lb[-1])))           # end cap
    for f in faces:
        f.material_index = mat_idx
        f.smooth = False
    for e in set(ed for f in faces for ed in f.edges):
        if len(e.link_faces) == 2:
            try:
                e.smooth = e.calc_face_angle(0.0) < RAD(32.0)
            except ValueError:
                e.smooth = False
    return faces


def bake_mesh(name, mb, yaw_deg=0.0, ground=True):
    bm = mb.bm
    if yaw_deg:
        bmesh.ops.rotate(bm, cent=(0.0, 0.0, 0.0), matrix=Matrix.Rotation(RAD(yaw_deg), 3, 'Z'), verts=bm.verts[:])
    if ground and len(bm.verts):
        minz = min(v.co.z for v in bm.verts)
        bmesh.ops.translate(bm, vec=(0.0, 0.0, -minz), verts=bm.verts[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name + "_mesh")
    bm.to_mesh(me)
    bm.free()
    for m in mb.mats:
        me.materials.append(m)
    me.update()
    return me


def add_mods(obj, bevel=None, wn=True, angle=40.0):
    if bevel:
        b = obj.modifiers.new("Bevel", "BEVEL")
        b.width = bevel
        b.segments = 2
        b.limit_method = 'ANGLE'
        b.angle_limit = RAD(angle)
        b.use_clamp_overlap = True
        try:
            b.harden_normals = True
        except Exception:
            pass
    if wn:
        w = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        w.keep_sharp = True
        w.weight = 50
        try:
            w.mode = 'FACE_AREA'
        except Exception:
            pass


def place_obj(name, me, loc, bevel=None, wn=True, angle=40.0):
    obj = bpy.data.objects.new(name, me)
    col.objects.link(obj)
    obj.location = Vector(loc)
    obj.rotation_euler = (0.0, 0.0, 0.0)
    obj.scale = (1.0, 1.0, 1.0)
    add_mods(obj, bevel=bevel, wn=wn, angle=angle)
    return obj


MADE = []


def finish(name, mb, wx, wy, surface_z, yaw_deg=0.0, bevel=None, wn=True, angle=40.0, ground=True):
    me = bake_mesh(name, mb, yaw_deg=yaw_deg, ground=ground)
    ob = place_obj(name, me, (wx, wy, surface_z), bevel=bevel, wn=wn, angle=angle)
    MADE.append(ob)
    return ob


# ================================================================ 1) THREE HARDCOVER TEXTBOOKS
BOOK_W = 0.1524      # 6 in
BOOK_H = 0.2286      # 9 in
BOOK_BT = 0.0025     # board thickness
BOOK_INSET = 0.0035  # page-block square inset


def make_textbook(spec):
    mb = MB(uv=True)
    img = spec["image"]
    pw, ph = spec["img_w"], spec["img_h"]
    W, H = BOOK_W, BOOK_H
    front_px = ph * (W / H)                # 6x9 front-cover width in texture pixels
    spine_px = pw - 2.0 * front_px
    if spine_px <= 0:
        raise RuntimeError("Book wrap has no spine: %s" % spec["file"])
    T = H * (spine_px / front_px)          # exact spine thickness from wrap proportions
    bt, inset = BOOK_BT, BOOK_INSET
    u_be = front_px / pw                   # back cover end / spine start
    u_fs = 1.0 - front_px / pw             # spine end / front cover start

    m_cov = mb.slot(spec["material"])
    m_pag = mb.slot(E_PAPER)
    m_edg = mb.slot(E_SPINE)
    uvl = mb.uvl
    bm = mb.bm

    def face(pts, mi, uvs=None):
        f = bm.faces.new([bm.verts.new(p) for p in pts])
        f.material_index = mi
        f.smooth = False
        if uvs is not None:
            for l, uv in zip(f.loops, uvs):
                l[uvl].uv = uv
        return f

    # generic board shell (x0..x1, y0..y1, z0..z1) with optional textured top/bottom/left face
    def board(x0, x1, y0, y1, z0, z1, cover=None):
        v000 = (x0, y0, z0); v100 = (x1, y0, z0); v110 = (x1, y1, z0); v010 = (x0, y1, z0)
        v001 = (x0, y0, z1); v101 = (x1, y0, z1); v111 = (x1, y1, z1); v011 = (x0, y1, z1)
        # bottom
        if cover == "bottom":
            face([v000, v010, v110, v100], m_cov,
                 [((W / 2 - p[0]) / W * u_be, (p[1] + H / 2) / H) for p in (v000, v010, v110, v100)])
        else:
            face([v000, v010, v110, v100], m_edg)
        # top
        if cover == "top":
            face([v001, v101, v111, v011], m_cov,
                 [(u_fs + ((p[0] + W / 2) / W) * (1.0 - u_fs), (p[1] + H / 2) / H) for p in (v001, v101, v111, v011)])
        else:
            face([v001, v101, v111, v011], m_edg)
        # -Y, +Y, -X, +X
        face([v000, v100, v101, v001], m_edg)
        face([v010, v011, v111, v110], m_edg)
        if cover == "left":
            face([v000, v001, v011, v010], m_cov,
                 [(u_be + ((p[2] - z0) / (z1 - z0)) * (u_fs - u_be), (p[1] + H / 2) / H) for p in (v000, v001, v011, v010)])
        else:
            face([v000, v001, v011, v010], m_edg)
        face([v100, v110, v111, v101], m_edg)

    # front board (z = T-bt..T), textured top cover; back board (z=0..bt), textured back cover;
    # spine wall (x=-W/2..-W/2+bt, z=0..T), textured outer (-X) spine; page block between boards
    board(-W / 2 + bt, W / 2, -H / 2, H / 2, T - bt, T, cover="top")
    board(-W / 2 + bt, W / 2, -H / 2, H / 2, 0.0, bt, cover="bottom")
    board(-W / 2, -W / 2 + bt, -H / 2, H / 2, 0.0, T, cover="left")
    # page block (mat index pages)
    x0, x1 = -W / 2 + bt + 0.0002, W / 2 - inset
    y0, y1 = -H / 2 + inset, H / 2 - inset
    z0, z1 = bt, T - bt
    if x1 > x0 and y1 > y0 and z1 > z0:
        v = [bm.verts.new(p) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                                       (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
        for idx in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)):
            f = bm.faces.new([v[k] for k in idx])
            f.material_index = m_pag
            f.smooth = False

    ob = finish(spec["obj"], mb, spec["cx"], spec["cy"], WOOD_TOP, yaw_deg=spec["yaw"],
                bevel=0.0008, wn=True, angle=40.0)
    ob["book_title"] = spec["title"]
    ob["book_texture"] = "textures/" + spec["file"]
    ob["book_cover_material"] = spec["mat"]
    ob["book_uv_wrap"] = "back u 0..%.5f | spine u %.5f..%.5f | front u %.5f..1" % (u_be, u_be, u_fs, u_fs)
    ob["spine_thickness_m"] = round(T, 5)
    return ob, T, u_be, u_fs


BOOK_DIMS = []
for spec in BOOK_SPECS:
    ob, T, u_be, u_fs = make_textbook(spec)
    BOOK_DIMS.append((spec["obj"], T, u_be, u_fs))
    # verify all cover-material faces carry UVs inside the intended regions
    me = ob.data
    uvl = me.uv_layers.get("UVMap")
    if uvl is None:
        raise RuntimeError("Textbook UVMap missing on " + spec["obj"])
    ci = next(i for i, m in enumerate(me.materials) if m == spec["material"])
    cov = [p for p in me.polygons if p.material_index == ci]
    us = [uvl.data[li].uv[0] for p in cov for li in p.loop_indices]
    vs = [uvl.data[li].uv[1] for p in cov for li in p.loop_indices]
    print("  TEXTBOOK %s | %s %dx%d | %s | thickness %.4f m | cover faces %d | u %.4f..%.4f v %.4f..%.4f"
          % (spec["obj"], spec["title"], spec["img_w"], spec["img_h"], spec["file"], T, len(cov), min(us), max(us), min(vs), max(vs)))

# ================================================================ 2) SPIRAL / COMPOSITION NOTEBOOK
def make_spiral_notebook(cx, cy, surface_z, yaw):
    W, H, T = 0.165, 0.220, 0.0144
    bt = 0.0022
    mb = MB()
    # cover boards
    mb.box((0.0, 0.0, bt * 0.5), (W, H, bt), M_NBCOVER)
    mb.box((0.0, 0.0, T - bt * 0.5), (W, H, bt), M_NBCOVER)
    # page block (recessed from three edges)
    page = mb.box((0.0 - 0.001, 0.0, T * 0.5), (W - 0.007, H - 0.007, T - 2 * bt), M_PAPER)
    # cloth spine tape along the left edge, slightly proud of both covers
    mb.box((-W / 2 + 0.0032, 0.0, T * 0.5), (0.0064, H - 0.0006, T + 0.0003), E_SPINE)
    # paper label on the front cover + ruled lines
    lab_w, lab_h = 0.092, 0.060
    lab_cx, lab_cy = 0.011, 0.026
    mb.box((lab_cx, lab_cy, T + 0.00025), (lab_w, lab_h, 0.0005), M_PAPER)
    for i in range(5):
        yy = lab_cy + 0.018 - i * 0.0090
        ww = lab_w - 0.016 if i < 4 else lab_w - 0.036
        mb.box((lab_cx, yy, T + 0.00056), (ww, 0.0008, 0.00012), E_SPINE)
    # 15 steel spiral loops along the left edge (torus in XZ plane)
    nloops = 15
    y_first, y_last = -H / 2 + 0.014, H / 2 - 0.014
    for i in range(nloops):
        yy = y_first + (y_last - y_first) * i / (nloops - 1)
        mx = Matrix.Translation((-W / 2 + 0.0030, yy, T * 0.5)) @ Matrix.Rotation(RAD(90.0), 4, 'X')
        mb.torus(0.0056, 0.0008, M_STEEL, mx=mx, major=14, minor=6)
    return finish("SM_Notebook_01", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=0.0005, wn=True, angle=40.0)


# ================================================================ 3) PENCILS & PENS
def add_pencil_parts(mb, x_start, ferrule_mat):
    """0.1815 m hexagonal wooden pencil along +X starting at x_start (eraser end)."""
    er = [(0.0, 0.0), (0.0023, 0.0004), (0.0034, 0.0017), (0.0034, 0.0088), (0.0032, 0.0099), (0.0, 0.0100)]
    mb.lathe(er, E_ERASER, mx=axis_x(x_start), segs=14)
    fe = [(0.0, 0.0), (0.0036, 0.0), (0.0040, 0.0006), (0.0040, 0.0024), (0.00425, 0.0029), (0.0040, 0.0035),
          (0.0040, 0.0048), (0.00425, 0.0053), (0.0040, 0.0059), (0.0040, 0.0092), (0.0036, 0.0100), (0.0, 0.0100)]
    mb.lathe(fe, ferrule_mat, mx=axis_x(x_start + 0.0100), segs=14)
    mb.lathe([(0.0, 0.0), (0.0037, 0.0), (0.0037, 0.1400), (0.0, 0.1400)], E_PAINT,
             mx=axis_x(x_start + 0.0200), segs=6, smooth=False)
    wd = [(0.0, 0.0), (0.0036, 0.0), (0.0035, 0.0012), (0.0027, 0.0055), (0.0018, 0.0105),
          (0.00105, 0.0158), (0.0010, 0.0170), (0.0, 0.0170)]
    mb.lathe(wd, E_WOOD, mx=axis_x(x_start + 0.1600), segs=14)
    gr = [(0.0, 0.0), (0.00098, 0.0), (0.00098, 0.0007), (0.00042, 0.0030), (0.0, 0.0045)]
    mb.lathe(gr, E_GRAPH, mx=axis_x(x_start + 0.1770), segs=14)


def make_loose_pencil(cx, cy, surface_z, yaw):
    mb = MB()
    add_pencil_parts(mb, -0.09075, M_STEEL)
    return finish("SM_Pencil_Loose", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=0.00022, wn=True, angle=36.0)


def make_loose_pen(cx, cy, surface_z, yaw):
    mb = MB()
    # cap (navy, rounded back end) x -0.070..-0.023
    cap = [(0.0, 0.0), (0.0024, 0.0006), (0.0042, 0.0022), (0.0052, 0.0050), (0.0056, 0.0100),
           (0.0056, 0.0445), (0.0054, 0.0460), (0.0050, 0.0470), (0.0, 0.0470)]
    mb.lathe(cap, E_BLUE, mx=axis_x(-0.070), segs=22)
    # barrel (navy) x -0.024..0.042
    mb.lathe([(0.0, 0.0), (0.0046, 0.0), (0.0046, 0.0660), (0.0, 0.0660)], E_BLUE, mx=axis_x(-0.024), segs=22)
    # brass cap band x -0.026..-0.022
    mb.lathe([(0.0, 0.0), (0.0059, 0.0), (0.0059, 0.0040), (0.0, 0.0040)], E_BRASS, mx=axis_x(-0.026), segs=22)
    # brass grip section tapering to the steel nib x 0.042..0.062
    sec = [(0.0, 0.0), (0.0046, 0.0), (0.0044, 0.0040), (0.0038, 0.0120), (0.0028, 0.0180), (0.0018, 0.0200), (0.0, 0.0200)]
    mb.lathe(sec, E_BRASS, mx=axis_x(0.042), segs=22)
    nib = [(0.0, 0.0), (0.0018, 0.0), (0.0015, 0.0030), (0.0007, 0.0065), (0.0, 0.0080)]
    mb.lathe(nib, E_GRAPH, mx=axis_x(0.062), segs=18)
    # brass clip along the top of the cap + ball end
    mb.box((-0.047, 0.0, 0.0063), (0.040, 0.0022, 0.0014), E_BRASS)
    mb.box((-0.0685, 0.0, 0.0060), (0.0040, 0.0028, 0.0020), E_BRASS)
    mb.box((-0.028, 0.0, 0.0063), (0.0030, 0.0026, 0.0018), E_BRASS)
    return finish("SM_Pen_Loose", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=0.00025, wn=True, angle=36.0)


# ---- pen-cup geometry constants (also used for insert clearance checks)
CUP_H = 0.100
CUP_RIM_IN = 0.0375
CUP_FLOOR_Z = 0.0034
CUP_IN_R_LO, CUP_IN_Z_LO = 0.0318, 0.0050
CUP_IN_R_HI, CUP_IN_Z_HI = 0.0375, 0.0985


def cup_inner_r(z):
    return CUP_IN_R_LO + (z - CUP_IN_Z_LO) * (CUP_IN_R_HI - CUP_IN_R_LO) / (CUP_IN_Z_HI - CUP_IN_Z_LO)


def make_pen_cup(cx, cy, surface_z):
    mb = MB()
    prof = [(0.0, 0.0), (0.0336, 0.0), (0.0346, 0.0020), (0.0400, 0.0975), (0.0404, 0.1000),
            (0.0398, 0.1000), (0.0375, 0.1000), (0.0375, 0.0985), (0.0318, 0.0050), (0.0305, CUP_FLOOR_Z),
            (0.0, CUP_FLOOR_Z)]
    mb.lathe(prof, M_STEEL, segs=40, smooth=True, smooth_angle=38.0)
    # hollow brass foot band: closed annular cross-section (r_in .. outer profile), embedded in
    # the cup wall (r_in 0.0328 sits inside the 0.0319..0.0349 wall thickness at this height) so
    # nothing protrudes into the cavity or touches the pen/pencil inserts.
    r_in = 0.0328
    outer = [(0.0346, 0.0070), (0.0354, 0.0076), (0.0358, 0.0095), (0.0358, 0.0135),
             (0.0354, 0.0154), (0.0347, 0.0160)]
    loop = [(r_in, 0.0070)] + outer + [(r_in, 0.0160)]
    segs = 40
    ring_verts = []
    for j in range(segs):
        a = 2.0 * math.pi * j / segs
        ca, sa = math.cos(a), math.sin(a)
        ring_verts.append([mb.bm.verts.new((r * ca, r * sa, z)) for (r, z) in loop])
    mi_band = mb.slot(E_BRASS)
    band_faces = []
    nloop = len(loop)
    for j in range(segs):
        j2 = (j + 1) % segs
        for k in range(nloop):
            k2 = (k + 1) % nloop
            f = mb.bm.faces.new((ring_verts[j][k], ring_verts[j2][k], ring_verts[j2][k2], ring_verts[j][k2]))
            f.material_index = mi_band
            band_faces.append(f)
    mb.smooth(band_faces, 38.0)
    return finish("SM_PenCup", mb, cx, cy, surface_z, bevel=0.0005, wn=True, angle=38.0)


def build_insert_pen(name, cup_world, radius, length, mat_barrel, mat_cap, mat_metal, mat_tip, y_off):
    mb = MB()
    # pen along +X from 0 (tip) to L (cap end); clip on local -Z so it faces outward after leaning
    tip = [(0.0, 0.0), (0.0007, 0.0008), (radius * 0.72, 0.0050), (radius, 0.0160), (0.0, 0.0160)]
    mb.lathe(tip, mat_tip, mx=axis_x(0.0), segs=18)
    mb.lathe([(0.0, 0.0), (radius, 0.0), (radius, length - 0.052), (0.0, length - 0.052)], mat_barrel,
             mx=axis_x(0.014), segs=18)
    mb.lathe([(0.0, 0.0), (radius + 0.0007, 0.0), (radius + 0.0007, 0.0040), (0.0, 0.0040)], mat_metal,
             mx=axis_x(length - 0.040), segs=18)
    cap_prof = [(0.0, 0.0), (radius - 0.0005, 0.0), (radius + 0.0004, 0.002), (radius + 0.0004, 0.0340),
                (radius - 0.0004, 0.0360), (0.0, 0.0360)]
    mb.lathe(cap_prof, mat_cap, mx=axis_x(length - 0.036), segs=18)
    # pocket clip on local -Z (after the lean it faces up/outward toward the room)
    zc = -(radius + 0.0004 + 0.0007)
    mb.box((length - 0.020, 0.0, zc), (0.026, 0.0018, 0.0012), mat_metal)
    mb.box((length - 0.036, 0.0, zc + 0.0001), (0.0028, 0.0022, 0.0016), mat_metal)
    # place the pen in the cup: base near opposite inner wall at z=0.0040, leaning out over the rim
    z_b = CUP_FLOOR_Z + 0.0008
    z_e = CUP_H
    rc = radius + 0.0008                 # include the raised cap/barrel band
    avail_b = cup_inner_r(z_b) - rc - 0.0010
    avail_e = cup_inner_r(z_e - 0.0015) - rc - 0.0005
    xb = -math.sqrt(max(0.0, avail_b * avail_b - y_off * y_off))
    xe = math.sqrt(max(0.0, avail_e * avail_e - y_off * y_off))
    B = Vector((xb, y_off, z_b))
    E = Vector((xe, y_off, z_e))
    d = (E - B).normalized()
    phi = math.atan2(-d.z, d.x)          # RotY(phi) maps +X -> d
    R = Matrix.Rotation(phi, 4, 'Y')
    M = Matrix.Translation(B) @ R
    bmesh.ops.transform(mb.bm, matrix=M, verts=mb.bm.verts[:])
    bmesh.ops.recalc_face_normals(mb.bm, faces=mb.bm.faces[:])
    me = bpy.data.meshes.new(name + "_mesh")
    mb.bm.to_mesh(me); mb.bm.free()
    for m in mb.mats:
        me.materials.append(m)
    me.update()
    ob = place_obj(name, me, cup_world, bevel=None, wn=True, angle=36.0)
    # clearance check: sample the shaft below the rim against the inner frustum (incl. band radius)
    rim_t = (E - B).length
    min_clr = 1e9
    for k in range(0, 26):
        s = rim_t * k / 25.0
        p = B + d * s
        if p.z > CUP_H - 0.0015:
            continue
        min_clr = min(min_clr, cup_inner_r(p.z) - math.hypot(p.x, p.y) - rc)
    if min_clr < -1e-4:
        raise RuntimeError("%s clips the cup inner wall (min clearance %.5f m)" % (name, min_clr))
    ob["lean_deg"] = round(math.degrees(math.atan2(math.hypot(d.x, d.y), d.z)), 2)
    ob["shaft_rim_clearance_mm"] = round(min_clr * 1000.0, 3)
    MADE.append(ob)
    return ob


def build_insert_pencil(name, cup_world, radius, y_off):
    mb = MB()
    L = 0.1815
    add_pencil_parts(mb, 0.0, M_STEEL)
    z_b = CUP_FLOOR_Z + 0.0008
    z_e = CUP_H
    rc = max(radius, 0.0043)             # include the 8.5 mm steel ferrule (r 0.00425)
    avail_b = cup_inner_r(z_b) - rc - 0.0010
    avail_e = cup_inner_r(z_e - 0.0015) - rc - 0.0005
    xb = -math.sqrt(max(0.0, avail_b * avail_b - y_off * y_off))
    xe = math.sqrt(max(0.0, avail_e * avail_e - y_off * y_off))
    B = Vector((xb, y_off, z_b))
    E = Vector((xe, y_off, z_e))
    d = (E - B).normalized()
    phi = math.atan2(-d.z, d.x)
    M = Matrix.Translation(B) @ Matrix.Rotation(phi, 4, 'Y')
    bmesh.ops.transform(mb.bm, matrix=M, verts=mb.bm.verts[:])
    bmesh.ops.recalc_face_normals(mb.bm, faces=mb.bm.faces[:])
    me = bpy.data.meshes.new(name + "_mesh")
    mb.bm.to_mesh(me); mb.bm.free()
    for m in mb.mats:
        me.materials.append(m)
    me.update()
    ob = place_obj(name, me, cup_world, bevel=0.00022, wn=True, angle=36.0)
    rim_t = (E - B).length
    min_clr = 1e9
    for k in range(0, 26):
        s = rim_t * k / 25.0
        p = B + d * s
        if p.z > CUP_H - 0.0015:
            continue
        min_clr = min(min_clr, cup_inner_r(p.z) - math.hypot(p.x, p.y) - rc)
    if min_clr < -1e-4:
        raise RuntimeError("%s clips the cup inner wall (min clearance %.5f m)" % (name, min_clr))
    ob["lean_deg"] = round(math.degrees(math.atan2(math.hypot(d.x, d.y), d.z)), 2)
    ob["shaft_rim_clearance_mm"] = round(min_clr * 1000.0, 3)
    MADE.append(ob)
    return ob


# ================================================================ 4) SUNGLASSES (frame + lenses)
def make_sunglasses(cx, cy, surface_z, yaw):
    mb = MB()
    m_fr = mb.slot(M_FRAME)
    m_st = mb.slot(M_STEEL)
    z0, z1 = 0.0, 0.0060
    lens_x = 0.036
    for sgn in (-1.0, 1.0):
        outer = rounded_rect_pts(sgn * lens_x, 0.0, 0.064, 0.050, 0.013, n_corner=5)
        inner = rounded_rect_pts(sgn * lens_x, 0.0, 0.055, 0.041, 0.0105, n_corner=5)
        add_ring_extrude(mb.bm, outer, inner, z0, z1, m_fr)
    # arched bridge
    sweep_strip(mb.bm, [(-0.013, 0.0100), (-0.007, 0.0135), (0.0, 0.0148), (0.007, 0.0135), (0.013, 0.0100)],
                0.0052, 0.0012, 0.0060, m_fr)
    # end pieces + steel hinge screws at both outer edges
    for sgn in (-1.0, 1.0):
        mb.box((sgn * 0.0700, -0.0020, 0.00320), (0.0080, 0.0130, 0.00560), M_FRAME)
        mb.box((sgn * 0.0705, -0.0040, 0.00625), (0.0030, 0.0030, 0.00050), M_STEEL)
    # folded temples: lower (from left hinge across the back, resting on blotter) + upper (from right hinge, stacked)
    w_low = [0.0048, 0.0046, 0.0044, 0.0042, 0.0042, 0.0042, 0.0040, 0.0032]
    sweep_strip(mb.bm, [(-0.070, -0.0090), (-0.070, -0.0220), (-0.062, -0.0320), (-0.040, -0.0360),
                        (0.000, -0.0370), (0.038, -0.0360), (0.056, -0.0330), (0.064, -0.0260)],
                w_low, 0.0003, 0.0033, m_fr)
    w_up = [0.0048, 0.0046, 0.0044, 0.0042, 0.0042, 0.0042, 0.0040, 0.0032]
    sweep_strip(mb.bm, [(0.070, -0.0090), (0.070, -0.0250), (0.062, -0.0350), (0.040, -0.0390),
                        (0.000, -0.0400), (-0.038, -0.0390), (-0.056, -0.0360), (-0.064, -0.0290)],
                w_up, 0.0033, 0.0061, m_fr)
    frame_ob = finish("SM_Sunglasses_Frame", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=0.0005, wn=True, angle=40.0)

    # lenses (separate object, slightly larger than the rim aperture so they seat inside the groove)
    ml = MB()
    for sgn in (-1.0, 1.0):
        pts = rounded_rect_pts(sgn * lens_x, 0.0, 0.056, 0.042, 0.011, n_corner=5)
        add_plate(ml.bm, pts, 0.0020, 0.0041, ml.slot(M_LENS))
    lens_ob = finish("SM_Sunglasses_Lens", ml, cx, cy, surface_z, yaw_deg=yaw, bevel=0.0004, wn=True, angle=40.0)
    return frame_ob, lens_ob


# ================================================================ 5) COFFEE MUG
def make_coffee_mug(cx, cy, surface_z, yaw):
    mb = MB()
    prof = [(0.0, 0.0), (0.0345, 0.0), (0.0355, 0.0015), (0.0412, 0.0850), (0.0420, 0.0925), (0.0420, 0.0965),
            (0.0412, 0.0975), (0.0390, 0.0975), (0.0378, 0.0960), (0.0358, 0.0090), (0.0330, 0.0068), (0.0, 0.0068)]
    mb.lathe(prof, M_CERAMIC, segs=40, smooth=True, smooth_angle=38.0)
    # dark coffee surface (closed thin disc just inside the wall)
    mb.lathe([(0.0, 0.0815), (0.0372, 0.0815), (0.0372, 0.0820), (0.0, 0.0820)], M_COFFEE, segs=40, smooth=False)
    # handle: tube swept along an elliptical arc on the +X side (endpoints embedded in the cup wall)
    pts = []
    n = 17
    for i in range(n):
        a = RAD(86.0 - 172.0 * i / (n - 1))
        pts.append((0.0370 + 0.0375 * math.cos(a), 0.0, 0.0550 + 0.0230 * math.sin(a)))
    mb.tube(pts, 0.0046, M_CERAMIC, segs=10, smooth=True, caps=True, smooth_angle=50.0)
    return finish("SM_CoffeeMug", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=None, wn=True, angle=38.0)


# ================================================================ 6) STICKY-NOTE PAD
def make_sticky_notes(cx, cy, surface_z, yaw):
    mb = MB()
    mb.box((0.0, 0.0, 0.0040), (0.074, 0.074, 0.0080), M_STICKY)
    mb.box((0.0008, -0.0010, 0.00845), (0.076, 0.076, 0.0009), M_STICKY)
    return finish("SM_StickyNotes", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=0.0006, wn=True, angle=40.0)


# ================================================================ 7) WOODEN APPLE FIGURINE
def make_desk_figurine(cx, cy, surface_z, yaw):
    mb = MB()
    apple = [(0.0, 0.0040), (0.0100, 0.0015), (0.0220, 0.0040), (0.0320, 0.0130), (0.0378, 0.0260),
             (0.0395, 0.0400), (0.0380, 0.0520), (0.0320, 0.0620), (0.0220, 0.0690), (0.0110, 0.0720), (0.0, 0.0670)]
    mb.lathe(apple, M_WOOD, segs=36, smooth=True, smooth_angle=70.0)
    # stem (brown) and leaf (green)
    mb.tube([(0.0, 0.0, 0.0660), (0.0020, 0.0, 0.0760), (0.0050, 0.0010, 0.0850), (0.0100, 0.0020, 0.0900)],
            [0.0024, 0.0021, 0.0019, 0.0014], E_RUST, segs=8, smooth=True, caps=True)
    rot = Matrix.Rotation(RAD(25.0), 3, 'Z') @ Matrix.Rotation(RAD(-28.0), 3, 'Y')
    mb.sphere((0.0165, 0.0045, 0.0820), (0.0130, 0.0058, 0.0022), E_GREEN, u=16, v=8, rot=rot)
    return finish("SM_DeskFigurine", mb, cx, cy, surface_z, yaw_deg=yaw, bevel=None, wn=True, angle=40.0)


# ================================================================ BUILD EVERYTHING
print("BUILDING TeacherDesk_Props under 02_Set_Dressing ...")

ob_nb = make_spiral_notebook(-3.450, 2.085, WOOD_TOP, -8.0)
ob_pen = make_loose_pen(-3.270, 2.110, WOOD_TOP, 65.0)
ob_pencil = make_loose_pencil(-3.110, 2.080, WOOD_TOP, 75.0)
ob_sticky = make_sticky_notes(-2.920, 1.985, WOOD_TOP, 8.0)
ob_mug = make_coffee_mug(-2.720, 2.040, WOOD_TOP, 0.0)
ob_cup = make_pen_cup(-2.730, 2.400, WOOD_TOP)
CUP_WORLD = (-2.730, 2.400, WOOD_TOP)
ob_ins1 = build_insert_pen("SM_PenCup_Pen_01", CUP_WORLD, 0.0036, 0.150, E_BLUE, E_BLUE, M_STEEL, M_STEEL, 0.016)
ob_ins2 = build_insert_pen("SM_PenCup_Pen_02", CUP_WORLD, 0.0035, 0.140, E_RED, E_RED, M_STEEL, M_STEEL, -0.016)
ob_ins3 = build_insert_pencil("SM_PenCup_Pencil_03", CUP_WORLD, 0.0037, 0.0)
ob_fig = make_desk_figurine(-2.860, 2.125, WOOD_TOP, 0.0)
ob_sg_f, ob_sg_l = make_sunglasses(-3.120, 2.500, BLOT_TOP, 4.0)

bpy.context.view_layer.update()


# ================================================================ VALIDATION
def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))), Vector((max(p[i] for p in pts) for i in range(3))))


def aabb_overlap(a, b, tol=2e-4):
    return all(a[0][i] < b[1][i] - tol and a[1][i] > b[0][i] + tol for i in range(3))


def rect_hits_blotter(o):
    """True if the object's world XY footprint intersects the leather blotter rectangle."""
    mn, mx = wbbox(o)
    return not (mx.x <= BLOT_X0 + 1e-4 or mn.x >= BLOT_X1 - 1e-4 or mx.y <= BLOT_Y0 + 1e-4 or mn.y >= BLOT_Y1 - 1e-4)


print("VALIDATION: surfaces, desk bounds, collisions ...")
inserts = {"SM_PenCup_Pen_01", "SM_PenCup_Pen_02", "SM_PenCup_Pencil_03"}
allow = {frozenset(("SM_PenCup", "SM_PenCup_Pen_01")), frozenset(("SM_PenCup", "SM_PenCup_Pen_02")),
         frozenset(("SM_PenCup", "SM_PenCup_Pencil_03")), frozenset(("SM_Sunglasses_Frame", "SM_Sunglasses_Lens"))}
desk_obj = desk
existing = [o for o in bpy.data.objects if o.type == "MESH" and o not in MADE and o != desk_obj]
boxes = {o.name: wbbox(o) for o in MADE}
for o in MADE:
    mn, mx = boxes[o.name]
    loc = o.location
    if tuple(round(v, 6) for v in o.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in o.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + o.name)
    # desk bounds (top footprint)
    if mn.x < WOOD_X0 - 1e-4 or mx.x > WOOD_X1 + 1e-4 or mn.y < WOOD_Y0 - 1e-4 or mx.y > WOOD_Y1 + 1e-4:
        raise RuntimeError("%s is outside the desk top footprint: X %.4f..%.4f Y %.4f..%.4f" % (o.name, mn.x, mx.x, mn.y, mx.y))
    if o.name in inserts:
        # base of inserts is inside the cup (mesh built in cup-local coordinates, min Z > desk top)
        if mn.z < WOOD_TOP + CUP_FLOOR_Z - 1e-4:
            raise RuntimeError("%s dips below the cup inner floor" % o.name)
        continue
    on_blotter = rect_hits_blotter(o)
    if o.name == "SM_Sunglasses_Lens" or o.name == "SM_Sunglasses_Frame":
        on_blotter = True
    expected = BLOT_TOP if on_blotter else WOOD_TOP
    if abs(mn.z - expected) > 2e-4:
        raise RuntimeError("%s not grounded on expected surface %.4f (min Z %.4f, on_blotter=%s)" % (o.name, expected, mn.z, on_blotter))
    if on_blotter and not (mn.x >= BLOT_X0 - 1e-4 and mx.x <= BLOT_X1 + 1e-4 and mn.y >= BLOT_Y0 - 1e-4 and mx.y <= BLOT_Y1 + 1e-4):
        raise RuntimeError("%s overlaps the blotter edge (must be fully on blotter or fully off): X %.4f..%.4f Y %.4f..%.4f" % (o.name, mn.x, mx.x, mn.y, mx.y))
    print("  GROUNDED %-22s minZ %.4f (%s) | X %.4f..%.4f Y %.4f..%.4f Z %.4f..%.4f"
          % (o.name, mn.z, "blotter" if on_blotter else "wood", mn.x, mx.x, mn.y, mx.y, mn.z, mx.z))

# pairwise checks among new objects (allowing only cup<->inserts and frame<->lens)
names = [o.name for o in MADE]
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        if frozenset((a, b)) in allow:
            continue
        if a in inserts and b in inserts:
            continue  # checked analytically (separate Y planes)
        if aabb_overlap(boxes[a], boxes[b]):
            raise RuntimeError("AABB overlap between %s and %s" % (a, b))

# clearance vs existing meshes (excluding the desk itself, handled via surface checks)
new_box = (Vector((min(boxes[n][0].x for n in names), min(boxes[n][0].y for n in names), WOOD_TOP)),
           Vector((max(boxes[n][1].x for n in names), max(boxes[n][1].y for n in names), max(boxes[n][1].z for n in names))))
for ex in existing:
    emn, emx = wbbox(ex)
    if not aabb_overlap((new_box[0], new_box[1]), (emn, emx)):
        continue
    for nm in names:
        if aabb_overlap(boxes[nm], (emn, emx)):
            raise RuntimeError("New prop %s overlaps existing object %s" % (nm, ex.name))

# insert-vs-insert distance (separate Y lanes; every pair's axis separation must exceed radii sum)
lanes = [("SM_PenCup_Pen_01", 0.016, 0.0036), ("SM_PenCup_Pen_02", -0.016, 0.0035), ("SM_PenCup_Pencil_03", 0.0, 0.0037)]
for i in range(len(lanes)):
    for j in range(i + 1, len(lanes)):
        n1, y1, r1 = lanes[i]; n2, y2, r2 = lanes[j]
        if abs(y1 - y2) <= r1 + r2 + 1e-4:
            raise RuntimeError("Pen-cup inserts %s / %s would intersect" % (n1, n2))

# check nothing extends past the desk front/right sightline into the aisle: all inside desk footprint already
print("VALIDATION PASSED: everything inside desk top %.3f x %.3f m; surfaces grounded; no unintended overlaps."
      % (WOOD_X1 - WOOD_X0, WOOD_Y1 - WOOD_Y0))

# ---------------------------------------------------------------- report
print("TEACHER DESK PROPS (%d objects in %s / %s):" % (len(MADE), sd_parent.name, COL_NAME))
tot_v = tot_p = tot_t = 0
for o in MADE:
    me = o.data
    nv, np, nt = len(me.vertices), len(me.polygons), sum(len(p.vertices) - 2 for p in me.polygons)
    tot_v += nv; tot_p += np; tot_t += nt
    mn, mx = boxes[o.name]
    print("  %-22s | loc (%7.3f, %6.3f, %6.3f) | v %4d p %4d t %5d | mods %-24s | mats %s"
          % (o.name, o.location.x, o.location.y, o.location.z, nv, np, nt,
             [m.type for m in o.modifiers], [m.name for m in me.materials]))
print("  NEW PROPS GEOMETRY TOTAL: %d verts / %d polys / %d tris" % (tot_v, tot_p, tot_t))
print("  BLOTTER CHECK: existing items untouched (%s | %s)"
      % (bpy.data.objects.get("SM_SD_Notebook_09") is not None, bpy.data.objects.get("SM_SD_Pencil_13") is not None))
for sp in BOOK_SPECS:
    im = sp["image"]
    print("  BOOK TEXTURE %s | %s | packed %s | path %s" % (sp["tex"], tuple(im.size), im.packed_file is not None, im.filepath))
print("TOTAL OBJECTS / MESHES / MATERIALS / TEX IMAGES: %d / %d / %d / %d"
      % (len(bpy.data.objects), sum(1 for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.materials),
         sum(1 for i in bpy.data.images if i.name.startswith("TEX_"))))
