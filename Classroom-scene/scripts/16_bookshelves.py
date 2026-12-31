"""
16_bookshelves.py — wooden bookcase on the back wall and wooden wall bookshelves on the
right sidewall, both filled with procedurally built books.

Adds two dedicated sub-collections under 02_Set_Dressing:

  SD_BackWallBookcase (back-left corner, against ENV_Wall_Back at Y = -3.25):
    SM_Bookcase_BackWall        walnut frame case: sides, back, recessed toe-kick plinth,
                                fixed shelf, centre stile + upper divider, 3 open shelves,
                                stepped crown cap, 2 shaker-style cabinet doors with brass
                                knobs. Walnut reuses M_Hero_TeacherDesk_Walnut (grain along X).
    SM_Bookcase_BackWall_Books  2 bays x 4 rows of books (upright and leaning), built from
                                cover boards + recessed page blocks + brass/cream spine
                                bands.  X -4.08..-2.52, Y -3.223..-2.862 (crown), Z 0..2.135.

  SD_RightWallShelves (right sidewall X = 4.25, toward the back; the left sidewall is all
  windows, so the matching wall shelves are on the free right sidewall):
    SM_WallShelf_RightWall      oak 2-bay x 3-tier wall shelf: 3 uprights, back rail and
                                3 shelves (45 mm boards, front edges at X = 4.010).
                                Oak reuses M_ENV_OakWindow_Y (grain along Y).
    SM_WallShelf_RightWall_Books  2 bays x 3 shelves of books. X 4.010..4.250,
                                Y -2.45..-0.35, Z 1.20..~2.50.

Book cover materials: existing M_SD_Textbook_Burgundy / Teal / Ochre, M_SD_Notebook_Blue /
Green / Red, plus new M_Book_Plum, M_Book_Slate, M_Book_Cream, M_Book_Rust, paper block
M_Book_Pages and spine bands reused M_SD_Brass. Book layout is generated with a fixed RNG
seed (20261230) so the scene rebuilds identically.

Stage 16 — book cover label textures: the OUTSIDE face only of every spine label box is
printed with one of four public-domain / CC0 antique bookbinder and bookseller labels from
Wikimedia Commons (credits.md §12), packed as TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}
(textures/book_label_{barclay.jpg,puvill.jpg,petzman.png,marbled.jpg}) through the new
materials M_Book_Label_{Barclay,Puvill,Petzman,Marbled} (UV layer "LabelUV" on the two book
meshes, sRGB Cubic EXTEND image -> Base Color, Object coords -> Noise -> Map Range ->
Roughness, no Bump). The 1 mm label edges / hidden back keep the original plain
pages/cream/gold material. Labels are mapped upright (no mirroring) and a separate RNG
stream (seed + 16) chooses the variant, so the main 20261230 layout stream and all book
geometry are unchanged.

Stage 17 — wood grain on the rebuilt frames: the script now calls the shared
scripts/wood_uv.py helper (build_wood_uvs()) at the end, which restores the grain-aligned
"WoodUV" layer on the rebuilt walnut bookcase and oak wall shelf (and all other wood
meshes). Re-running 16 on the finished scene used to drop WoodUV from those two meshes,
so their Poly Haven wood maps sampled one flat texel until 28 ran again. It also calls
scripts/pbr_polish.py (polish_materials) so the 5 M_Book_* materials keep the Stage-9
roughness-variation polish, Base Color clamp (0.04–0.85) and Bump cap (≤ 0.08) when
re-run on a finished scene.

Idempotent: removes only objects, orphan meshes and unused M_Book_* materials belonging to
these two collections, then rebuilds. All new objects have rotation (0, 0, 0) and scale
(1, 1, 1); frame geometry is world-baked with Bevel + WeightedNormal modifiers, books are
merged into one mesh per unit with no modifiers.
"""
import bpy
import bmesh
import math
import os
import random
import sys
from mathutils import Vector, Matrix

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)
import wood_uv  # Stage 17: shared WoodUV projection (scripts/wood_uv.py)
import pbr_polish  # Stage 17: Stage-9 polish mirror (clamp, bump cap, roughness, paper bump)

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = 20261230
rng = random.Random(SEED)

# ---------------------------------------------------------------- collections
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)


def child_col(name):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in sd_parent.children:
        sd_parent.children.link(c)
    return c


col_case = child_col("SD_BackWallBookcase")
col_wall = child_col("SD_RightWallShelves")

# ---------------------------------------------------------------- idempotent cleanup
for c in (col_case, col_wall):
    for o in list(c.objects):
        bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith("SM_Bookcase_") or o.name.startswith("SM_WallShelf_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and (me.name.startswith("SM_Bookcase_") or me.name.startswith("SM_WallShelf_")):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.users == 0 and m.name.startswith("M_Book_"):
        bpy.data.materials.remove(m)

# ---------------------------------------------------------------- Stage-16 label textures
# Four public-domain / CC0 antique bookbinder / bookseller labels from Wikimedia Commons
# (credits.md §12):
#   Barclay  - "Andrew Barclay bookbinding label 3.jpg" (PD, 594x536)    engraved bookbinder label
#   Puvill   - "Bookseller's label of Libreria Puvill ..." (CC0, 2342x1215) red ornate label
#   Petzman  - "Label of A. P. Petzman bookbinding workshop.png" (PD, 1619x772) bold B/W label
#   Marbled  - "Marbled-paper-1869.jpg" (PD, 960x1286 cropped/thumb)      marbled paper
SEED_LABELS = SEED + 16
label_rng = random.Random(SEED_LABELS)
LABEL_TEX_DIR = os.path.join(ROOT, "textures")
LABEL_TEXTURES = [
    ("Barclay", "book_label_barclay.jpg",  594,  536, 0.60, 0.72, 30),
    ("Puvill",  "book_label_puvill.jpg",  2342, 1215, 0.62, 0.74, 25),
    ("Petzman", "book_label_petzman.png", 1619,  772, 0.58, 0.70, 20),
    ("Marbled", "book_label_marbled.jpg",  960, 1286, 0.60, 0.72, 25),
]
# drop stale Stage-16 label images from earlier texture sets (e.g. when re-running on a file
# built with a previous label selection)
_keep_lbl = {"TEX_BookLabel_" + k for k, *_ in LABEL_TEXTURES}
for _img in list(bpy.data.images):
    if _img.name.startswith("TEX_BookLabel_") and _img.name not in _keep_lbl:
        for _m in list(bpy.data.materials):
            if _m.node_tree is not None:
                for _n in _m.node_tree.nodes:
                    if _n.type == "TEX_IMAGE" and _n.image is _img:
                        _n.image = None
        if _img.users == 0:
            bpy.data.images.remove(_img)

LABEL_IMAGES = []
for key, fn, iw, ih, rlo, rhi, wt in LABEL_TEXTURES:
    nm = "TEX_BookLabel_" + key
    old = bpy.data.images.get(nm)
    if old is not None:
        for m in list(bpy.data.materials):
            if m.node_tree is not None:
                for n in m.node_tree.nodes:
                    if n.type == "TEX_IMAGE" and n.image is old:
                        n.image = None
        if old.users == 0:
            bpy.data.images.remove(old)
    src = os.path.join(LABEL_TEX_DIR, fn)
    if not os.path.isfile(src):
        raise FileNotFoundError("Book label texture missing: " + src)
    img = bpy.data.images.load(src, check_existing=False)
    img.name = nm
    img.colorspace_settings.name = "sRGB"
    if (int(img.size[0]), int(img.size[1])) != (iw, ih):
        raise RuntimeError("Unexpected book label texture size for %s: %sx%s (expected %dx%d)"
                           % (fn, img.size[0], img.size[1], iw, ih))
    img.pack()
    rel = "//../textures/" + fn
    img.filepath = rel
    img.filepath_raw = rel
    if img.packed_file is None:
        raise RuntimeError("Book label image failed to pack: " + fn)
    LABEL_IMAGES.append(img)

# ---------------------------------------------------------------- materials
WALNUT = bpy.data.materials.get("M_Hero_TeacherDesk_Walnut")
OAK_Y = bpy.data.materials.get("M_ENV_OakWindow_Y")
BRASS = bpy.data.materials.get("M_Hero_Brass_Hardware")
EXISTING = {
    "burgundy": bpy.data.materials.get("M_SD_Textbook_Burgundy"),
    "teal": bpy.data.materials.get("M_SD_Textbook_Teal"),
    "ochre": bpy.data.materials.get("M_SD_Textbook_Ochre"),
    "blue": bpy.data.materials.get("M_SD_Notebook_Blue"),
    "green": bpy.data.materials.get("M_SD_Notebook_Green"),
    "red": bpy.data.materials.get("M_SD_Notebook_Red"),
    "gold": bpy.data.materials.get("M_SD_Brass"),
}
for nm, mat in [("M_Hero_TeacherDesk_Walnut", WALNUT), ("M_ENV_OakWindow_Y", OAK_Y),
                ("M_Hero_Brass_Hardware", BRASS)] + [("existing " + k, v) for k, v in EXISTING.items()]:
    if mat is None:
        raise RuntimeError("Required existing material missing: " + nm)


def make_book_mat(name, color, rough=0.62, spec=0.32, grain=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (260, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (0, 0)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    bsdf.inputs["Base Color"].default_value = (color[0], color[1], color[2], 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Specular IOR Level"].default_value = spec
    if grain:
        tc = nt.nodes.new("ShaderNodeTexCoord"); tc.location = (-600, -140)
        noise = nt.nodes.new("ShaderNodeTexNoise"); noise.location = (-400, -140)
        noise.inputs["Scale"].default_value = 85.0
        noise.inputs["Detail"].default_value = 2.0
        noise.inputs["Roughness"].default_value = 0.55
        bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-180, -140)
        bump.inputs["Strength"].default_value = 0.10
        bump.inputs["Distance"].default_value = 0.0008
        nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
        nt.links.new(noise.outputs[0], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    m.diffuse_color = (color[0], color[1], color[2], 1.0)
    m.roughness = rough
    m.metallic = 0.0
    return m


def get_book_mat(name, color, rough=0.62, spec=0.32, grain=False):
    # M_Book_Rust is also reused by the teacher-desk apple figurine (script 22 runs after
    # this script in the build), so on a re-run of 16 on the finished scene it still has a
    # user: reuse the existing datablock instead of creating a ".001" duplicate.
    m = bpy.data.materials.get(name)
    if m is not None:
        return m
    return make_book_mat(name, color, rough=rough, spec=spec, grain=grain)


M_PLUM = get_book_mat("M_Book_Plum", (0.17, 0.055, 0.15), rough=0.62, grain=True)
M_SLATE = get_book_mat("M_Book_Slate", (0.10, 0.13, 0.17), rough=0.66, grain=True)
M_CREAM = get_book_mat("M_Book_Cream", (0.60, 0.53, 0.41), rough=0.72, grain=True)
M_RUST = get_book_mat("M_Book_Rust", (0.36, 0.12, 0.045), rough=0.64, grain=True)
PAGES = get_book_mat("M_Book_Pages", (0.78, 0.74, 0.64), rough=0.88, spec=0.20, grain=True)
GOLD = EXISTING["gold"]
CREAM = M_CREAM


def make_label_mat(name, img, rough_lo, rough_hi):
    """Stage-16 printed book-label material: UV Map LabelUV -> packed sRGB image (Cubic,
    EXTEND) -> Base Color; Object coords -> Noise (scale 22, detail 2) -> Map Range
    0.35..0.65 -> rough_lo..rough_hi -> Roughness; one Principled BSDF, no Bump node."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (560, 40)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (260, 40)
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Coat Weight"].default_value = 0.0
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "LabelUV"; uvn.location = (-620, 180)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "Label Image"
    tex.label = "Book Cover Label (sRGB)"; tex.location = (-380, 180)
    tex.image = img
    tex.interpolation = "Cubic"
    tex.extension = "EXTEND"
    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    tc = nt.nodes.new("ShaderNodeTexCoord"); tc.location = (-620, -180); tc.name = "LD_RoughCoord"
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-420, -180); nz.name = "LD_RoughNoise"
    nz.inputs["Scale"].default_value = 22.0
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.5
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.location = (-200, -180); mr.name = "LD_RoughMap"
    mr.clamp = True
    mr.inputs["From Min"].default_value = 0.35
    mr.inputs["From Max"].default_value = 0.65
    mr.inputs["To Min"].default_value = rough_lo
    mr.inputs["To Max"].default_value = rough_hi
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs[0], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    m.diffuse_color = (0.72, 0.66, 0.55, 1.0)
    m.roughness = rough_lo
    m.metallic = 0.0
    return m


LABEL_MATS = []
for (key, fn, iw, ih, rlo, rhi, wt), img in zip(LABEL_TEXTURES, LABEL_IMAGES):
    LABEL_MATS.append(make_label_mat("M_Book_Label_" + key, img, rlo, rhi))
LABEL_WEIGHTS = [t[6] for t in LABEL_TEXTURES]
LABEL_COUNTS = {"labels": 0, "by_variant": {m.name: 0 for m in LABEL_MATS}, "uv_layer": 0}

COVER_KEYS = ["burgundy", "teal", "ochre", "blue", "green", "red", "plum", "slate", "cream", "rust"]
COVER_MATS = [EXISTING["burgundy"], EXISTING["teal"], EXISTING["ochre"], EXISTING["blue"],
              EXISTING["green"], EXISTING["red"], M_PLUM, M_SLATE, M_CREAM, M_RUST]
COVER_WEIGHTS = [15, 10, 10, 10, 9, 8, 9, 12, 8, 9]


# ---------------------------------------------------------------- bmesh builders
class MB:
    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []
        self.uv_label = None

    def ensure_label_uv(self):
        if self.uv_label is None:
            self.uv_label = self.bm.loops.layers.uv.new("LabelUV")
        return self.uv_label

    def slot(self, mat):
        if mat not in self.mats:
            self.mats.append(mat)
        return self.mats.index(mat)

    def _new_faces(self, before):
        return [f for f in self.bm.faces if f not in before]

    def box(self, x0, x1, y0, y1, z0, z1, mat, xf=None):
        before = set(self.bm.faces)
        local = Matrix.Translation(((x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5)) @ \
            Matrix.Diagonal((abs(x1 - x0), abs(y1 - y0), abs(z1 - z0), 1.0))
        mx = (xf @ local) if xf is not None else local
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=mx)
        fs = self._new_faces(before)
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = False
        return fs

    def cylinder(self, p1, p2, r, mat, segs=16, smooth=True, caps=True):
        p1, p2 = Vector(p1), Vector(p2)
        d = p2 - p1
        L = d.length
        q = Vector((0, 0, 1)).rotation_difference(d.normalized())
        mx = Matrix.Translation((p1 + p2) * 0.5) @ q.to_matrix().to_4x4()
        before = set(self.bm.faces)
        kw = dict(cap_ends=caps, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=L, matrix=mx)
        try:
            bmesh.ops.create_cone(self.bm, **kw)
        except TypeError:
            kw.pop("radius1"); kw.pop("radius2")
            kw["diameter1"] = 2 * r; kw["diameter2"] = 2 * r
            bmesh.ops.create_cone(self.bm, **kw)
        fs = self._new_faces(before)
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
        fs = self._new_faces(before)
        mi = self.slot(mat)
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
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


# ---------------------------------------------------------------- back-wall bookcase constants
BC_X0, BC_X1 = -4.08, -2.52
BC_XC = (BC_X0 + BC_X1) * 0.5                 # -3.30
BC_YB, BC_YF = -3.223, -2.902                 # just in front of the back-wall baseboard face (-3.228)
PT = 0.035                                    # side panel thickness
BT = 0.014                                    # back panel thickness
SH_T = 0.032                                  # open shelf thickness
SIDE_TOP = 2.080                              # top of sides / underside of crown
SHELF_FRONT = BC_YF - 0.020                   # open shelves are recessed 20 mm behind the face
SPINE_BACK_Y = BC_YF - 0.028                  # book spines sit 6 mm behind the open-shelf front edge
BC_SHELF_TOPS = [0.705, 1.065, 1.390, 1.710]
BC_CROWN_TOP = 2.135
BC_BAYS = [(BC_X0 + PT, BC_XC - 0.015), (BC_XC + 0.015, BC_X1 - PT)]   # inner bay extents

# right-wall shelves constants
RW_Y0, RW_Y1 = -2.45, -0.35
RW_XW, RW_XF = 4.250, 4.010
RW_SHELF_T = 0.045
RW_SHELF_TOPS = [1.300, 1.740, 2.180]
RW_UPRIGHTS = [(-2.450, -2.410), (-1.420, -1.380), (-0.390, -0.350)]
RW_BAYS = [(-2.410, -1.420), (-1.380, -0.390)]
RW_XBACK = 4.246
RW_TOP = 2.220
R_WALL = Matrix(((0.0, -1.0, 0.0, 0.0),
                 (1.0, 0.0, 0.0, 0.0),
                 (0.0, 0.0, 1.0, 0.0),
                 (0.0, 0.0, 0.0, 1.0)))


# ---------------------------------------------------------------- books
def add_book(mb, xf, w, d, h, cover, rng, lean=False):
    """One hardback: cover boards, recessed cream page block, spine, optional label/bands."""
    xa, xb = (-w, 0.0) if lean else (0.0, w)
    th = 0.004
    # left/right cover boards (large faces perpendicular to the shelf direction)
    mb.box(xa, xa + th, 0.0, d, 0.0, h, cover, xf)
    mb.box(xb - th, xb, 0.0, d, 0.0, h, cover, xf)
    # page block recessed 6 mm top/bottom and behind the spine
    mb.box(xa + th, xb - th, 0.004, d - 0.006, 0.006, h - 0.006, PAGES, xf)
    # spine board facing the room
    mb.box(xa, xb, d - 0.006, d, 0.0, h, cover, xf)
    if w >= 0.030:
        r = rng.random()
        if r < 0.62:
            z0 = h * rng.uniform(0.60, 0.69)
            z1 = min(h - 0.030, z0 + rng.uniform(0.030, 0.050))
            lab = rng.choice((PAGES, CREAM, GOLD))
            lab_x0, lab_x1 = xa + 0.003, xb - 0.003
            lab_faces = mb.box(lab_x0, lab_x1, d, d + 0.0010, z0, z1, lab, xf)
            # Stage 16: texture ONLY the outside face (local +Y face of the label box).
            # The 4 x 1 mm edges and hidden back keep the plain lab material.
            inv = xf.inverted()
            fo = max(lab_faces, key=lambda f: (inv @ f.calc_center_median()).y)
            lmat = label_rng.choices(LABEL_MATS, weights=LABEL_WEIGHTS, k=1)[0]
            fo.material_index = mb.slot(lmat)
            uvl = mb.ensure_label_uv()
            for lp in fo.loops:
                co = inv @ lp.vert.co
                # viewer's right = local -x; label artwork is upright on +z (never mirrored)
                u = (lab_x1 - co.x) / (lab_x1 - lab_x0)
                v = (co.z - z0) / (z1 - z0)
                lp[uvl].uv = (min(1.0, max(0.0, u)), min(1.0, max(0.0, v)))
            LABEL_COUNTS["labels"] += 1
            LABEL_COUNTS["by_variant"][lmat.name] += 1
            zc = h * rng.uniform(0.16, 0.24)
            mb.box(xa + 0.002, xb - 0.002, d, d + 0.0008, zc, zc + 0.005, GOLD, xf)
        elif r < 0.88:
            for frac in (0.18, 0.82):
                zc = h * frac
                mb.box(xa + 0.002, xb - 0.002, d, d + 0.0008, zc, zc + 0.005, GOLD, xf)


def xf_back(cursor, w, d, z_shelf, theta):
    if theta is None:
        return Matrix.Translation((cursor, SPINE_BACK_Y - d, z_shelf))
    px = cursor + w * math.cos(theta) + 0.002
    return Matrix.Translation((px, SPINE_BACK_Y - d, z_shelf)) @ Matrix.Rotation(theta, 4, "Y")


def xf_right(cursor, w, d, z_shelf, theta):
    if theta is None:
        return Matrix.Translation((RW_XBACK, cursor, z_shelf)) @ R_WALL
    py = cursor + w * math.cos(theta) + 0.002
    return Matrix.Translation((RW_XBACK, py, z_shelf)) @ R_WALL @ Matrix.Rotation(theta, 4, "Y")


def fill_row(mb, rng, start, end, clear_h, h_min, h_max, d_min, d_max, z_shelf, make_xf):
    cursor = start + 0.012
    limit = end - 0.012
    force_upright = False
    n = 0
    guard = 0
    while guard < 220:
        guard += 1
        if cursor >= limit - 0.022:
            break
        if not force_upright:
            # occasional natural gap between groups of books
            if cursor > start + 0.075 and rng.random() < 0.16:
                cursor += rng.uniform(0.012, 0.036)
                if cursor >= limit - 0.030:
                    break
            # occasional leaning book, resting against the next upright book
            if (limit - cursor) > 0.13 and cursor > start + 0.060 and rng.random() < 0.14:
                w = rng.uniform(0.028, 0.042)
                theta = math.radians(rng.uniform(8.0, 14.0))
                hcap = (clear_h - 0.020 - w * math.sin(theta)) / math.cos(theta)
                h = min(h_max, hcap)
                if h >= h_min:
                    reserve = w * math.cos(theta) + 0.002 + h * math.sin(theta) + 0.002
                    if cursor + reserve + 0.034 <= limit:
                        d = rng.uniform(d_min, d_max)
                        xf = make_xf(cursor, w, d, z_shelf, theta)
                        cover = rng.choices(COVER_MATS, weights=COVER_WEIGHTS, k=1)[0]
                        add_book(mb, xf, w, d, h, cover, rng, lean=True)
                        cursor += reserve
                        n += 1
                        force_upright = True
                        continue
            w = rng.uniform(0.024, 0.052)
            if rng.random() < 0.16:
                w = rng.uniform(0.050, 0.064)
            if cursor + w > limit:
                break
            d = rng.uniform(d_min, d_max)
            h = rng.uniform(h_min, h_max)
            xf = make_xf(cursor, w, d, z_shelf, None)
            cover = rng.choices(COVER_MATS, weights=COVER_WEIGHTS, k=1)[0]
            add_book(mb, xf, w, d, h, cover, rng, lean=False)
            cursor += w + rng.uniform(0.0010, 0.0032)
            n += 1
            force_upright = False
        else:
            # the upright neighbour a leaning book rests on
            w = rng.uniform(0.026, 0.048)
            if cursor + w > limit:
                break
            d = rng.uniform(d_min, d_max)
            h = rng.uniform(h_min, h_max)
            xf = make_xf(cursor, w, d, z_shelf, None)
            cover = rng.choices(COVER_MATS, weights=COVER_WEIGHTS, k=1)[0]
            add_book(mb, xf, w, d, h, cover, rng, lean=False)
            cursor += w + 0.0015
            n += 1
            force_upright = False
    return n, cursor


# ---------------------------------------------------------------- build back-wall bookcase
def build_bookcase_frame():
    mb = MB()
    # side panels
    mb.box(BC_X0, BC_X0 + PT, BC_YB, BC_YF, 0.0, SIDE_TOP, WALNUT)
    mb.box(BC_X1 - PT, BC_X1, BC_YB, BC_YF, 0.0, SIDE_TOP, WALNUT)
    # back panel (behind frame / doors / shelves)
    mb.box(BC_X0 + 0.010, BC_X1 - 0.010, BC_YB, BC_YB + BT, 0.085, SIDE_TOP, WALNUT)
    # recessed toe-kick plinth
    mb.box(BC_X0 + PT, BC_X1 - PT, BC_YB + 0.010, BC_YF - 0.030, 0.0, 0.085, WALNUT)
    # bottom board
    mb.box(BC_X0 + PT, BC_X1 - PT, BC_YB + BT, BC_YF, 0.085, 0.125, WALNUT)
    # lower centre stile
    mb.box(BC_XC - 0.0175, BC_XC + 0.0175, BC_YB + BT, BC_YF, 0.125, 0.655, WALNUT)
    # fixed shelf above the cabinet doors (top at 0.705)
    mb.box(BC_X0 + PT, BC_X1 - PT, BC_YB + BT, SHELF_FRONT, 0.655, 0.705, WALNUT)
    # upper centre divider
    mb.box(BC_XC - 0.015, BC_XC + 0.015, BC_YB + BT, SHELF_FRONT - 0.004, 0.705, SIDE_TOP, WALNUT)
    # three open shelves
    for ztop in BC_SHELF_TOPS[1:]:
        mb.box(BC_X0 + PT, BC_X1 - PT, BC_YB + BT, SHELF_FRONT, ztop - SH_T, ztop, WALNUT)
    # top cap + stepped crown
    mb.box(BC_X0 - 0.010, BC_X1 + 0.010, BC_YB, BC_YF + 0.022, SIDE_TOP, SIDE_TOP + 0.025, WALNUT)
    mb.box(BC_X0 - 0.024, BC_X1 + 0.024, BC_YB, BC_YF + 0.040, SIDE_TOP + 0.025, BC_CROWN_TOP, WALNUT)
    # two shaker-style cabinet doors + brass knobs
    doors = [
        (BC_X0 + PT + 0.004, BC_XC - 0.0175 - 0.003),
        (BC_XC + 0.0175 + 0.003, BC_X1 - PT - 0.004),
    ]
    dz0, dz1 = 0.132, 0.650
    st = 0.055
    front = BC_YF - 0.003
    back = front - 0.020
    for di, (dx0, dx1) in enumerate(doors):
        # stiles + rails
        mb.box(dx0, dx0 + st, back, front, dz0, dz1, WALNUT)
        mb.box(dx1 - st, dx1, back, front, dz0, dz1, WALNUT)
        mb.box(dx0 + st, dx1 - st, back, front, dz0, dz0 + st, WALNUT)
        mb.box(dx0 + st, dx1 - st, back, front, dz1 - st, dz1, WALNUT)
        # recessed panel
        mb.box(dx0 + st, dx1 - st, back + 0.002, front - 0.010, dz0 + st, dz1 - st, WALNUT)
        # brass knob near the centre stile
        kx = (dx1 - 0.028) if di == 0 else (dx0 + 0.028)
        mb.cylinder((kx, front - 0.012, 0.470), (kx, front + 0.022, 0.470), 0.0065, BRASS, segs=16)
        mb.sphere((kx, front + 0.031, 0.470), 0.0155, BRASS, u=18, v=10)
    return finish("SM_Bookcase_BackWall", mb, col_case, bevel=0.0018, wn=True)


def build_bookcase_books():
    mb = MB()
    total = 0
    rows = []
    for i, ztop in enumerate(BC_SHELF_TOPS):
        znext = BC_SHELF_TOPS[i + 1] - SH_T if i + 1 < len(BC_SHELF_TOPS) else SIDE_TOP
        clear = znext - ztop
        hmin, hmax = [(0.195, 0.305), (0.180, 0.275), (0.178, 0.270), (0.205, 0.335)][i]
        rows.append((ztop, clear, hmin, min(hmax, clear - 0.012), 0.155, 0.205))
    counts = []
    for bay in BC_BAYS:
        rowcounts = []
        for (z_shelf, clear, hmin, hmax, dmin, dmax) in rows:
            n, used = fill_row(mb, rng, bay[0], bay[1], clear, hmin, hmax, dmin, dmax, z_shelf, xf_back)
            rowcounts.append(n)
            total += n
        counts.append(rowcounts)
    ob = finish("SM_Bookcase_BackWall_Books", mb, col_case)
    return ob, total, counts


# ---------------------------------------------------------------- build right-wall shelves
def build_right_shelf_frame():
    mb = MB()
    # uprights (end + centre)
    for y0, y1 in RW_UPRIGHTS:
        mb.box(4.022, RW_XW, y0, y1, 1.200, RW_TOP, OAK_Y)
    # wall back rail
    mb.box(4.228, RW_XW, RW_Y0, RW_Y1, 1.220, 2.200, OAK_Y)
    # shelf boards
    for ztop in RW_SHELF_TOPS:
        mb.box(RW_XF, RW_XW, RW_Y0, RW_Y1, ztop - RW_SHELF_T, ztop, OAK_Y)
    return finish("SM_WallShelf_RightWall", mb, col_wall, bevel=0.0018, wn=True)


def build_right_shelf_books():
    mb = MB()
    total = 0
    rows = []
    for i, ztop in enumerate(RW_SHELF_TOPS):
        znext = RW_SHELF_TOPS[i + 1] - RW_SHELF_T if i + 1 < len(RW_SHELF_TOPS) else None
        clear = (znext - ztop) if znext is not None else 0.345
        hmax = 0.310 if i < 2 else 0.320
        rows.append((ztop, clear, 0.192, min(hmax, clear - 0.012), 0.165, 0.215))
    counts = []
    for bay in RW_BAYS:
        rowcounts = []
        for (z_shelf, clear, hmin, hmax, dmin, dmax) in rows:
            n, used = fill_row(mb, rng, bay[0], bay[1], clear, hmin, hmax, dmin, dmax, z_shelf, xf_right)
            rowcounts.append(n)
            total += n
        counts.append(rowcounts)
    ob = finish("SM_WallShelf_RightWall_Books", mb, col_wall)
    return ob, total, counts


# ---------------------------------------------------------------- build everything
frame_case = build_bookcase_frame()
books_case, n_case, counts_case = build_bookcase_books()
frame_wall = build_right_shelf_frame()
books_wall, n_wall, counts_wall = build_right_shelf_books()
bpy.context.view_layer.update()

# ---------------------------------------------------------------- report + checks
def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


def aabb_overlap(a, b, tol=1e-4):
    return all(a[0][i] < b[1][i] - tol and a[1][i] > b[0][i] + tol for i in range(3))


print("BOOKSHELVES — back-wall bookcase (walnut) + right sidewall shelves (oak)")
for o in sorted(list(col_case.objects) + list(col_wall.objects), key=lambda x: x.name):
    mn, mx = wbbox(o)
    print("  %-30s X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f | v %d p %d t %d | mats %d | mods %s"
          % (o.name, mn.x, mx.x, mn.y, mx.y, mn.z, mx.z, len(o.data.vertices), len(o.data.polygons),
             sum(len(p.vertices) - 2 for p in o.data.polygons), len(o.data.materials),
             [m.type for m in o.modifiers]))
print("  Back bookcase books: %d (rows per bay %s) | right shelves books: %d (rows per bay %s) | TOTAL %d"
      % (n_case, counts_case, n_wall, counts_wall, n_case + n_wall))
print("  Book cover materials:", [m.name for m in COVER_MATS])
print("  New materials:", [m.name for m in bpy.data.materials if m.name.startswith("M_Book_")])
for o in (books_case, books_wall):
    uv = o.data.uv_layers.get("LabelUV")
    LABEL_COUNTS["uv_layer"] += 1 if uv is not None else 0
    if uv is None:
        raise RuntimeError(o.name + " has no LabelUV layer")
print("  BOOK LABELS (Stage 16): %d printed outside faces on %d books | LabelUV layers: %d/2 | variants %s"
      % (LABEL_COUNTS["labels"], n_case + n_wall, LABEL_COUNTS["uv_layer"], LABEL_COUNTS["by_variant"]))
if LABEL_COUNTS["labels"] < 40:
    raise RuntimeError("Too few printed book labels: %d" % LABEL_COUNTS["labels"])
if any(v == 0 for v in LABEL_COUNTS["by_variant"].values()):
    raise RuntimeError("A book label texture variant is unused: %s" % LABEL_COUNTS["by_variant"])

# geometric checks
expected = {"SM_Bookcase_BackWall", "SM_Bookcase_BackWall_Books", "SM_WallShelf_RightWall", "SM_WallShelf_RightWall_Books"}
got = set(o.name for o in list(col_case.objects) + list(col_wall.objects))
if got != expected:
    raise RuntimeError("Unexpected bookshelf objects: %s" % sorted(got))
if n_case < 110 or n_wall < 100:
    raise RuntimeError("Too few books generated: back %d, right %d" % (n_case, n_wall))

# containment: books inside their frames, frames in free space
bmn, bmx = wbbox(books_case)
if not (bmn.x >= BC_X0 + PT - 1e-3 and bmx.x <= BC_X1 - PT + 1e-3 and bmn.y >= BC_YB + BT - 1e-3
        and bmx.y <= SHELF_FRONT - 1e-3 and bmn.z >= BC_SHELF_TOPS[0] - 1e-3 and bmx.z <= SIDE_TOP + 1e-3):
    raise RuntimeError("Back-bookcase books leave the case interior: %s .. %s" % (bmn, bmx))
wmn, wmx = wbbox(books_wall)
if not (wmn.x >= RW_XF - 1e-3 and wmx.x <= RW_XW + 1e-3 and wmn.y >= RW_Y0 + 0.038
        and wmx.y <= RW_Y1 - 0.038 and wmn.z >= RW_SHELF_TOPS[0] - 1e-3 and wmx.z <= 2.60):
    raise RuntimeError("Right-wall books leave the shelf interior: %s .. %s" % (wmn, wmx))

# collision test against all pre-existing mesh objects (exclude our four and the hidden door cutter)
new_names = expected | {"ENV_Door_Cutter"}
# Stage-9 atmosphere objects are added after this script in the build; they enclose the
# room by design, so ignore them when this script is re-run on the finished scene.
atmo_skip = {"SM_Volumetric_Domain", "SM_DustMotes"}
for o in (frame_case, frame_wall):
    obb = wbbox(o)
    for other in bpy.data.objects:
        if other.type != "MESH" or other.name in new_names or other.name in atmo_skip:
            continue
        if aabb_overlap(obb, wbbox(other)):
            raise RuntimeError("%s intersects %s" % (o.name, other.name))

# bookcase clearances
fmn, fmx = wbbox(frame_case)
print("  Clearances: bookcase to window casing (X -4.232) %.3f m | to R4C1 desk (X -2.285) %.3f m | to floor %.3f m"
      % (fmn.x - (-4.232), (-2.285) - fmx.x, fmn.z))
print("  Right shelves: front X %.3f (room side) | wall X %.3f | Z %.3f..%.3f | all inside X>=4.010, clear of door casing (Y<=-0.35)"
      % (wbbox(frame_wall)[0].x, wbbox(frame_wall)[1].x, wbbox(frame_wall)[0].z, wbbox(frame_wall)[1].z))

for o in (frame_case, books_case, frame_wall, books_wall):
    if tuple(round(v, 6) for v in o.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in o.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + o.name)
if scene.camera is None or scene.camera.name != "CAM_Main":
    print("WARNING: active scene camera is", scene.camera.name if scene.camera else None)

# useful metadata
frame_case["wood_material"] = "M_Hero_TeacherDesk_Walnut"
frame_wall["wood_material"] = "M_ENV_OakWindow_Y"
books_case["book_count"] = n_case
books_wall["book_count"] = n_wall
books_case["generator"] = "16_bookshelves.py seed %d" % SEED
books_wall["generator"] = "16_bookshelves.py seed %d" % SEED

# Stage 17: the rebuilt frames need the grain-aligned WoodUV projection again (re-running
# this script on the finished scene used to drop the layer that 28 added earlier, leaving
# the bookcase / wall shelf with a flat texture sample).
print("  WOOD UV (Stage 17): refreshing WoodUV on the rebuilt bookcase and wall shelf")
wood_uv.build_wood_uvs()
# Stage 17: also keep the Stage-9 roughness-variation polish on the M_Book_* materials this
# script creates (script 26 adds the same nodes in a clean build; it skips them when present).
_pol = pbr_polish.polish_materials(
    rough_names=("M_Book_Plum", "M_Book_Slate", "M_Book_Cream", "M_Book_Rust", "M_Book_Pages"))
print("  PBR POLISH (Stage 17): roughness variation added", _pol["rough"])

print("TOTAL OBJECTS / MATERIALS:", len(bpy.data.objects), "/", len(bpy.data.materials))
