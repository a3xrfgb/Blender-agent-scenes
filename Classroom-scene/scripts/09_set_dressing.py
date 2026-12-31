"""
09_set_dressing.py — Mode C set dressing for the classroom scene.

Adds, under 02_Set_Dressing:
  SD_Notebooks (9), SD_Textbooks (5 open), SD_Pencils (13),
  SD_Wastebasket (steel bin + 9 crumpled paper wads filling it to half height),
  SD_Chalk (7 pieces on the tray),
  SD_WallClock (1 above the chalkboard), SD_PendantLights (3 fixtures).

Self-contained and idempotent: removes only prior SM_SD_* objects / SD_* child
collections and M_SD_* materials, then rebuilds them from scratch.
All tabletop objects are grounded by evaluated-bbox min Z to their support.
"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix

scene = bpy.context.scene
RAD = math.radians

# ---------------------------------------------------------------- collections
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)

for ch in list(sd_parent.children):
    if ch.name.startswith("SD_"):
        for o in list(ch.objects):
            bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(ch)
for o in list(bpy.data.objects):
    if o.name.startswith("SM_SD_"):
        bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.name.startswith("SM_SD_") and me.users == 0:
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.name.startswith("M_SD_") and m.users == 0:
        bpy.data.materials.remove(m)

def sd_col(name):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
    if c.name not in sd_parent.children:
        sd_parent.children.link(c)
    return c

COL_NB   = sd_col("SD_Notebooks")
COL_TB   = sd_col("SD_Textbooks")
COL_PEN  = sd_col("SD_Pencils")
COL_WB   = sd_col("SD_Wastebasket")
COL_CHK  = sd_col("SD_Chalk")
COL_CLK  = sd_col("SD_WallClock")
COL_PEND = sd_col("SD_PendantLights")

# ---------------------------------------------------------------- materials
def make_mat(name, color, rough=0.5, metal=0.0, spec=0.5, coat=0.0,
             coat_rough=0.12, emission=None, emit_strength=0.0):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (300, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (0, 0)
    nt.links.new(bsdf.outputs[0], out.inputs[0])
    def sin(k, v):
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = v
    sin("Base Color", (color[0], color[1], color[2], 1.0))
    sin("Roughness", rough)
    sin("Metallic", metal)
    sin("Specular IOR Level", spec)
    sin("Coat Weight", coat)
    sin("Coat Roughness", coat_rough)
    if emission is not None:
        sin("Emission Color", (emission[0], emission[1], emission[2], 1.0))
        sin("Emission Strength", emit_strength)
    m.diffuse_color = (color[0], color[1], color[2], 1.0)
    m.roughness = rough
    m.metallic = metal
    return m

CHALK_WHITE  = bpy.data.materials.get("M_ENV_Chalk_White")
CHALK_YELLOW = bpy.data.materials.get("M_ENV_Chalk_Yellow")
if CHALK_WHITE is None:
    CHALK_WHITE = make_mat("M_ENV_Chalk_White", (0.82, 0.82, 0.78), rough=0.9, spec=0.35)
if CHALK_YELLOW is None:
    CHALK_YELLOW = make_mat("M_ENV_Chalk_Yellow", (0.76, 0.60, 0.16), rough=0.9, spec=0.35)

MAT = {}
MAT["chalk_pink"]  = make_mat("M_SD_Chalk_Pink", (0.62, 0.19, 0.24), rough=0.92, spec=0.30)
MAT["pen_yellow"]  = make_mat("M_SD_Pencil_Paint", (0.80, 0.52, 0.06), rough=0.36, coat=0.25, coat_rough=0.15)
MAT["wood"]        = make_mat("M_SD_Pencil_Wood", (0.63, 0.44, 0.26), rough=0.70)
MAT["graphite"]    = make_mat("M_SD_Graphite", (0.050, 0.050, 0.056), rough=0.32, metal=0.15)
MAT["eraser"]      = make_mat("M_SD_Eraser_Pink", (0.72, 0.33, 0.36), rough=0.88)
MAT["paper"]       = make_mat("M_SD_Paper_Cream", (0.82, 0.78, 0.68), rough=0.82)
MAT["crumpled"]    = make_mat("M_SD_Paper_Crumpled", (0.87, 0.85, 0.79), rough=0.90, spec=0.28)
MAT["nb_blue"]     = make_mat("M_SD_Notebook_Blue", (0.075, 0.20, 0.40), rough=0.55, coat=0.12, coat_rough=0.30)
MAT["nb_green"]    = make_mat("M_SD_Notebook_Green", (0.11, 0.30, 0.17), rough=0.55, coat=0.12, coat_rough=0.30)
MAT["nb_red"]      = make_mat("M_SD_Notebook_Red", (0.48, 0.085, 0.07), rough=0.55, coat=0.12, coat_rough=0.30)
MAT["spine"]       = make_mat("M_SD_Notebook_Spine", (0.040, 0.043, 0.050), rough=0.50)
MAT["tb_teal"]     = make_mat("M_SD_Textbook_Teal", (0.060, 0.26, 0.27), rough=0.50, coat=0.10, coat_rough=0.32)
MAT["tb_burg"]     = make_mat("M_SD_Textbook_Burgundy", (0.32, 0.055, 0.08), rough=0.50, coat=0.10, coat_rough=0.32)
MAT["tb_ochre"]    = make_mat("M_SD_Textbook_Ochre", (0.58, 0.38, 0.11), rough=0.55, coat=0.08, coat_rough=0.35)
MAT["steel"]       = make_mat("M_SD_Wastebasket_Steel", (0.36, 0.38, 0.40), rough=0.30, metal=0.90)
MAT["brass"]       = make_mat("M_SD_Brass", (0.68, 0.47, 0.18), rough=0.28, metal=1.0)
MAT["clock_frame"] = make_mat("M_SD_Clock_Frame", (0.045, 0.047, 0.052), rough=0.45, metal=0.20)
MAT["clock_face"]  = make_mat("M_SD_Clock_Face", (0.82, 0.79, 0.68), rough=0.72)
MAT["ink"]         = make_mat("M_SD_Ink", (0.040, 0.040, 0.046), rough=0.50)
MAT["red"]         = make_mat("M_SD_Accent_Red", (0.55, 0.06, 0.05), rough=0.45)
MAT["enamel"]      = make_mat("M_SD_Pendant_Enamel", (0.035, 0.10, 0.075), rough=0.32, coat=0.35, coat_rough=0.12)
MAT["reflector"]   = make_mat("M_SD_Pendant_Reflector", (0.82, 0.77, 0.62), rough=0.42, metal=0.25)
MAT["cord"]        = make_mat("M_SD_Cord", (0.045, 0.040, 0.034), rough=0.68)
MAT["bulb"]        = make_mat("M_SD_Bulb_Emissive", (1.0, 0.80, 0.52), rough=0.25,
                              emission=(1.0, 0.70, 0.38), emit_strength=14.0)

# ---------------------------------------------------------------- mesh builder
class MB:
    """Thin bmesh wrapper with per-object material slots."""
    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []
    def slot(self, mat):
        if mat not in self.mats:
            self.mats.append(mat)
        return self.mats.index(mat)
    def _new(self, before):
        return [f for f in self.bm.faces if f not in before]
    def box(self, center, size, mat, rot=None, smooth=False):
        before = set(self.bm.faces)
        m = Matrix.Translation(Vector(center))
        if rot is not None:
            m = m @ rot
        m = m @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=m)
        faces = self._new(before)
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
            f.smooth = smooth
        return faces
    def cone(self, p1, p2, r1, r2, mat, segs=16, smooth=True, caps=True, tri_caps=False):
        p1 = Vector(p1); p2 = Vector(p2)
        d = p2 - p1
        L = d.length
        q = Vector((0, 0, 1)).rotation_difference(d.normalized())
        m = Matrix.Translation((p1 + p2) * 0.5) @ q.to_matrix().to_4x4()
        before = set(self.bm.faces)
        kw = dict(cap_ends=caps, cap_tris=tri_caps, segments=segs,
                  radius1=max(r1, 1e-5), radius2=max(r2, 1e-5), depth=L, matrix=m)
        try:
            bmesh.ops.create_cone(self.bm, **kw)
        except TypeError:
            kw.pop("radius1"); kw.pop("radius2")
            kw["diameter1"] = r1 * 2; kw["diameter2"] = r2 * 2
            bmesh.ops.create_cone(self.bm, **kw)
        faces = self._new(before)
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
        if smooth:
            self.smooth(faces)
        return faces
    def lathe(self, profile, band_mats, mx=None, segs=48, smooth=True):
        """Revolve (r,z) profile around local Z. band_mats: int or list per band."""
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
        is_list = isinstance(band_mats, (list, tuple))
        single_mi = None if is_list else self.slot(band_mats)
        for i in range(len(rings) - 1):
            A, B = rings[i], rings[i + 1]
            mi = self.slot(band_mats[i]) if is_list else single_mi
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
            self.smooth(faces)
        return faces
    def torus(self, R, r, mat, z0=0.0, major=48, minor=10, mx=None):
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
                p = Vector((rr * math.cos(u), rr * math.sin(u), z0 + r * math.sin(v)))
                row.append(bm.verts.new(mx @ p))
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
        self.smooth(faces)
        return faces
    def sphere(self, center, r, mat, u=16, v=10, lump=0.0, seed=0):
        center = Vector(center)
        before = set(self.bm.faces)
        kw = dict(u_segments=u, v_segments=v, radius=r, matrix=Matrix.Translation(center))
        try:
            bmesh.ops.create_uvsphere(self.bm, **kw)
        except TypeError:
            kw.pop("radius"); kw["diameter"] = r * 2
            bmesh.ops.create_uvsphere(self.bm, **kw)
        faces = self._new(before)
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
        if lump > 0.0:
            for vt in {v for f in faces for v in f.verts}:
                d = vt.co - center
                n = d.normalized() if d.length > 1e-9 else Vector((0, 0, 1))
                w = (0.50 * math.sin(6.7 * n.x + 1.7 * seed) * math.cos(5.9 * n.y + 0.6 * seed)
                     + 0.32 * math.sin(10.3 * n.z + 2.3 * seed + 4.0 * n.x)
                     + 0.18 * math.cos(14.1 * n.x + 11.7 * n.y + 3.1 * seed))
                vt.co = center + d * (1.0 + lump * w)
        self.smooth(faces)
        return faces
    def prism(self, poly, z0, z1, mat, mx_xy=None, smooth=False):
        """Extrude 2D (x,y) polygon between z0 and z1. mx_xy: optional 4x4 in XY."""
        if mx_xy is None:
            mx_xy = Matrix.Identity(4)
        bm = self.bm
        bot, top = [], []
        for (x, y) in poly:
            p = mx_xy @ Vector((x, y, 0.0))
            bot.append(bm.verts.new((p.x, p.y, z0)))
            top.append(bm.verts.new((p.x, p.y, z1)))
        n = len(poly)
        mi = self.slot(mat)
        fs = []
        f_top = bm.faces.new(top); f_bot = bm.faces.new(list(reversed(bot)))
        fs += [f_top, f_bot]
        for i in range(n):
            j = (i + 1) % n
            fs.append(bm.faces.new((bot[i], bot[j], top[j], top[i])))
        for f in fs:
            f.material_index = mi
            f.smooth = smooth
        return fs
    def smooth(self, faces, angle_deg=38.0):
        lim = math.radians(angle_deg)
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

# ---------------------------------------------------------------- finishing
def axis_x(x0):
    """Matrix mapping lathe local Z to world +X starting at x0."""
    return Matrix.Translation((x0, 0.0, 0.0)) @ Matrix.Rotation(RAD(90), 4, 'Y')

def bake_mesh(name, mb, yaw_deg=0.0, ground=True):
    bm = mb.bm
    if yaw_deg:
        bmesh.ops.rotate(bm, cent=(0.0, 0.0, 0.0),
                         matrix=Matrix.Rotation(RAD(yaw_deg), 3, 'Z'), verts=bm.verts[:])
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

def place_obj(name, me, col, loc, bevel=None, wn=True, angle=40.0):
    obj = bpy.data.objects.new(name, me)
    col.objects.link(obj)
    obj.location = Vector(loc)
    obj.rotation_euler = (0.0, 0.0, 0.0)
    obj.scale = (1.0, 1.0, 1.0)
    add_mods(obj, bevel=bevel, wn=wn, angle=angle)
    return obj

def finish_table(name, mb, col, wx, wy, top_z, yaw_deg=0.0, bevel=0.0006, wn=True, angle=40.0):
    me = bake_mesh(name, mb, yaw_deg=yaw_deg, ground=True)
    return place_obj(name, me, col, (wx, wy, top_z), bevel=bevel, wn=wn, angle=angle)

# ---------------------------------------------------------------- notebooks
def make_notebook(name, wx, wy, top_z, yaw_deg, cover_mat):
    mb = MB()
    m_cov = mb.slot(cover_mat)
    m_pag = mb.slot(MAT["paper"])
    m_spn = mb.slot(MAT["spine"])
    # back cover
    mb.box((0.0, 0.0, 0.0011), (0.160, 0.220, 0.0022), cover_mat)
    # page block (inset)
    mb.box((0.0, 0.0, 0.0070), (0.154, 0.213, 0.0096), MAT["paper"])
    # front cover
    mb.box((0.0, 0.0, 0.0129), (0.160, 0.220, 0.0022), cover_mat)
    # cloth spine tape along left edge (wraps full height)
    mb.box((-0.0772, 0.0, 0.0075), (0.0066, 0.219, 0.0150), MAT["spine"])
    # cream label on front cover
    mb.box((0.010, 0.020, 0.0145), (0.084, 0.056, 0.0010), MAT["paper"])
    return finish_table(name, mb, COL_NB, wx, wy, top_z, yaw_deg=yaw_deg, bevel=0.0004, angle=40.0)

# ---------------------------------------------------------------- open textbooks
def textbook_cover_mat(key):
    return {"teal": MAT["tb_teal"], "burg": MAT["tb_burg"], "ochre": MAT["tb_ochre"]}[key]

def make_textbook(name, wx, wy, top_z, yaw_deg, cover_key):
    cover = textbook_cover_mat(cover_key)
    mb = MB()
    m_cov = mb.slot(cover)
    m_pag = mb.slot(MAT["paper"])
    m_gut = mb.slot(MAT["spine"])
    # hard cover
    mb.box((0.0, 0.0, 0.0016), (0.310, 0.230, 0.0032), cover)
    # recessed gutter spine strip
    mb.box((0.0, 0.0, 0.0084), (0.0064, 0.222, 0.0104), MAT["spine"])
    # two stepped page stacks (left/right)
    for s in (-1.0, 1.0):
        cx = lambda a, b: s * (a + b) * 0.5
        w = lambda a, b: (b - a)
        mb.box((cx(0.0034, 0.1460), 0.0, 0.0058), (w(0.0034, 0.1460), 0.222, 0.0052), MAT["paper"])
        mb.box((cx(0.0044, 0.1440), 0.0, 0.01015), (w(0.0044, 0.1440), 0.218, 0.0035), MAT["paper"])
        mb.box((cx(0.0054, 0.1415), 0.0, 0.0133), (w(0.0054, 0.1415), 0.214, 0.0028), MAT["paper"])
    return finish_table(name, mb, COL_TB, wx, wy, top_z, yaw_deg=yaw_deg, bevel=0.0006, angle=40.0)

# ---------------------------------------------------------------- pencils
def make_pencil(name, wx, wy, top_z, yaw_deg):
    mb = MB()
    mb.slot(MAT["eraser"]); mb.slot(MAT["brass"]); mb.slot(MAT["pen_yellow"])
    mb.slot(MAT["wood"]); mb.slot(MAT["graphite"])
    # eraser (-0.09075 .. -0.08075)
    er = [(0.0, 0.0), (0.0023, 0.0004), (0.0034, 0.0017), (0.0034, 0.0088),
          (0.0032, 0.0099), (0.0, 0.0100)]
    mb.lathe(er, MAT["eraser"], mx=axis_x(-0.09075), segs=14)
    # brass ferrule (-0.08075 .. -0.07075) with two rolled ridges
    fe = [(0.0, 0.0), (0.0036, 0.0), (0.0040, 0.0006), (0.0040, 0.0024),
          (0.00425, 0.0029), (0.0040, 0.0035), (0.0040, 0.0048),
          (0.00425, 0.0053), (0.0040, 0.0059), (0.0040, 0.0092),
          (0.0036, 0.0100), (0.0, 0.0100)]
    mb.lathe(fe, MAT["brass"], mx=axis_x(-0.08075), segs=14)
    # hexagonal painted body (-0.07075 .. 0.06925), flat faces
    mb.lathe([(0.0, 0.0), (0.0037, 0.0), (0.0037, 0.1400), (0.0, 0.1400)],
             MAT["pen_yellow"], mx=axis_x(-0.07075), segs=6, smooth=False)
    # sharpened wood cone (0.06925 .. 0.08625)
    wd = [(0.0, 0.0), (0.0036, 0.0), (0.0035, 0.0012), (0.0027, 0.0055),
          (0.0018, 0.0105), (0.00105, 0.0158), (0.0010, 0.0170), (0.0, 0.0170)]
    mb.lathe(wd, MAT["wood"], mx=axis_x(0.06925), segs=14)
    # graphite point (0.08625 .. 0.09075)
    gr = [(0.0, 0.0), (0.00098, 0.0), (0.00098, 0.0007), (0.00042, 0.0030), (0.0, 0.0045)]
    mb.lathe(gr, MAT["graphite"], mx=axis_x(0.08625), segs=14)
    return finish_table(name, mb, COL_PEN, wx, wy, top_z, yaw_deg=yaw_deg, bevel=0.00022, angle=36.0)

# ---------------------------------------------------------------- chalk pieces
def make_chalk(name, wx, wy, yaw_deg, length, mat):
    r = 0.0065
    h = length * 0.5
    mb = MB()
    prof = [(0.0, -h), (r * 0.86, -h + 0.0003), (r, -h + 0.0020),
            (r, h - 0.0020), (r * 0.86, h - 0.0003), (0.0, h)]
    # lathe local Z -> +X, after yaw it lies along the tray
    mb.lathe(prof, mat, mx=axis_x(0.0), segs=16)
    o = finish_table(name, mb, COL_CHK, wx, wy, 0.935, yaw_deg=yaw_deg, bevel=0.0004, angle=44.0)
    return o

# ---------------------------------------------------------------- wastebasket
def make_wastebasket():
    mb = MB()
    mb.slot(MAT["steel"])
    # closed thick shell: outer bottom -> outer wall -> rim -> inner wall -> inner bottom
    shell = [
        (0.0, 0.000), (0.104, 0.000), (0.112, 0.006), (0.128, 0.120),
        (0.146, 0.250), (0.154, 0.324), (0.157, 0.331), (0.158, 0.336),
        (0.150, 0.336), (0.147, 0.331), (0.143, 0.322), (0.126, 0.250),
        (0.104, 0.122), (0.094, 0.018), (0.090, 0.014), (0.0, 0.014),
    ]
    mb.lathe(shell, MAT["steel"], segs=48)
    # rolled bead around the rim
    mb.torus(0.1535, 0.0066, MAT["steel"], z0=0.3330, major=56, minor=10)
    me = bake_mesh("SM_SD_Wastebasket_01", mb, ground=False)
    return place_obj("SM_SD_Wastebasket_01", me, COL_WB, (2.92, 2.94, 0.0), bevel=None, wn=True)

# ---------------------------------------------------------------- crumpled paper
def crumple_wad(name, center, radii, rot_deg, seed, mat, subdiv=3):
    """One squished paper wad: an icosphere clamped against random fold planes
    (flat facets), dented by a few soft concavities, then squashed to an ellipsoid."""
    rng = random.Random(seed)
    mb = MB()
    bm = mb.bm
    before = set(bm.faces)
    try:
        bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    except TypeError:
        bmesh.ops.create_icosphere(bm, subdivisions=subdiv, diameter=2.0)
    faces = [f for f in bm.faces if f not in before]
    verts = {v for f in faces for v in f.verts}
    folds = []
    for _ in range(rng.randint(8, 11)):
        n = Vector((rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0)))
        if n.length > 1e-3:
            folds.append((n.normalized(), rng.uniform(0.64, 0.92)))
    dents = []
    for _ in range(rng.randint(4, 7)):
        n = Vector((rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0)))
        if n.length > 1e-3:
            dents.append((n.normalized(), rng.uniform(0.10, 0.24), rng.uniform(0.28, 0.46)))
    rx_, ry_, rz_ = [RAD(a) for a in rot_deg]
    R = Matrix.Rotation(rz_, 4, 'Z') @ Matrix.Rotation(ry_, 4, 'Y') @ Matrix.Rotation(rx_, 4, 'X')
    for v in verts:
        u = v.co.normalized()
        r = 1.0
        for n, c in folds:
            d = u.dot(n)
            if d > 1e-4 and c / d < r:
                r = c / d
        for n, amp, sig in dents:
            d = u.dot(n)
            if d > 0.0:
                r -= amp * math.exp(-((1.0 - d) / sig) ** 2)
        r += rng.uniform(-0.035, 0.035)
        if r < 0.42:
            r = 0.42
        p = Vector((u.x * r * radii[0], u.y * r * radii[1], u.z * r * radii[2]))
        v.co = R @ p
    mi = mb.slot(mat)
    for f in faces:
        f.material_index = mi
        f.smooth = False
    me = bake_mesh(name, mb, ground=False)
    return place_obj(name, me, COL_WB, center, bevel=None, wn=True)

# (suffix, offset from bin axis (m), ellipsoid radii (m), orientation deg, seed)
PAPER_WADS = [
    (1, ( 0.030,  0.014, 0.051), (0.050, 0.045, 0.036), ( 12,  -8,  25), 101),
    (2, (-0.031,  0.019, 0.049), (0.046, 0.050, 0.034), ( -9,  14, -40), 102),
    (3, ( 0.000, -0.036, 0.053), (0.052, 0.047, 0.038), ( 18,   6,  80), 103),
    (4, ( 0.028, -0.022, 0.100), (0.048, 0.044, 0.040), ( -6, -18,  15), 104),
    (5, (-0.026, -0.020, 0.104), (0.047, 0.052, 0.035), ( 20,  10, -60), 105),
    (6, (-0.008,  0.036, 0.102), (0.050, 0.046, 0.039), (-14,   8, 110), 106),
    (7, ( 0.020,  0.022, 0.148), (0.046, 0.043, 0.034), (  8,  16,   5), 107),
    (8, (-0.026,  0.004, 0.146), (0.046, 0.050, 0.036), (-18,  -6,  50), 108),
    (9, ( 0.006, -0.028, 0.152), (0.044, 0.046, 0.038), ( 10, -12, 140), 109),
]

def make_crumpled_paper():
    bx, by = 2.92, 2.94
    for suffix, (dx, dy, dz), radii, rot, seed in PAPER_WADS:
        crumple_wad("SM_SD_CrumpledPaper_%02d" % suffix,
                    (bx + dx, by + dy, dz), radii, rot, seed, MAT["crumpled"])

# ---------------------------------------------------------------- wall clock
def make_clock(wall_y=3.25, center_z=2.84):
    mb = MB()
    for m in (MAT["clock_frame"], MAT["brass"], MAT["clock_face"], MAT["ink"]):
        mb.slot(m)
    # lathe axis = clock depth toward the room, mapped to local -Y
    MZ = Matrix.Rotation(RAD(90), 4, 'X')
    # housing + brass bezel (closed solid)
    housing = [
        (0.000, 0.000), (0.170, 0.000), (0.180, 0.009), (0.186, 0.026),
        (0.184, 0.038), (0.176, 0.046), (0.162, 0.046), (0.158, 0.040), (0.000, 0.040),
    ]
    bands = [MAT["clock_frame"], MAT["clock_frame"], MAT["clock_frame"],
             MAT["clock_frame"], MAT["brass"], MAT["brass"], MAT["brass"],
             MAT["clock_frame"]]
    mb.lathe(housing, bands, mx=MZ, segs=64)
    # cream dial (closed thin disc, slightly domed edge)
    dial = [
        (0.000, 0.0412), (0.150, 0.0412), (0.158, 0.0416), (0.160, 0.0426),
        (0.160, 0.0438), (0.158, 0.0446), (0.150, 0.0450), (0.000, 0.0450),
    ]
    mb.lathe(dial, MAT["clock_face"], mx=MZ, segs=64)
    # minute / hour ticks on the dial front (local Y = -depth)
    for m in range(60):
        if m % 5 == 0:
            continue
        th = RAD(m * 6.0)
        r = 0.1465
        mb.box((r * math.sin(th), -(0.0450 + 0.0008), r * math.cos(th)),
               (0.0022, 0.0016, 0.0085), MAT["ink"],
               rot=Matrix.Rotation(th, 4, 'Y'))
    for h in range(12):
        th = RAD(h * 30.0)
        r = 0.1365
        mb.box((r * math.sin(th), -(0.0450 + 0.0011), r * math.cos(th)),
               (0.0062, 0.0022, 0.0205), MAT["clock_frame"],
               rot=Matrix.Rotation(th, 4, 'Y'))
    # hands, extruded in the clock plane; angle clockwise from 12 o'clock
    def hand(poly, depth_back, depth_front, mat, theta_deg):
        th = RAD(theta_deg)
        R = Matrix.Rotation(th, 4, 'Y')
        bm = mb.bm
        front, back = [], []
        for (x, y) in poly:
            p = R @ Vector((x, 0.0, y))
            front.append(bm.verts.new((p.x, -depth_front, p.z)))
            back.append(bm.verts.new((p.x, -depth_back, p.z)))
        mi = mb.slot(mat)
        n = len(poly)
        fs = [bm.faces.new(front), bm.faces.new(list(reversed(back)))]
        for i in range(n):
            j = (i + 1) % n
            fs.append(bm.faces.new((back[i], back[j], front[j], front[i])))
        for f in fs:
            f.material_index = mi
            f.smooth = False
    hour_poly = [(-0.0080, -0.020), (0.0080, -0.020), (0.0070, 0.030), (0.0110, 0.060),
                 (0.0045, 0.094), (-0.0045, 0.094), (-0.0110, 0.060), (-0.0070, 0.030)]
    min_poly = [(-0.0055, -0.022), (0.0055, -0.022), (0.0050, 0.045), (0.0085, 0.078),
                (0.0032, 0.136), (-0.0032, 0.136), (-0.0085, 0.078), (-0.0050, 0.045)]
    sec_poly = [(-0.0016, -0.032), (0.0016, -0.032), (0.0012, 0.085), (0.0018, 0.142),
                (0.0000, 0.148), (-0.0018, 0.142), (-0.0012, 0.085)]
    hour_deg = (10.0 + 10.0 / 60.0 + 36.0 / 3600.0) / 12.0 * 360.0   # ~305.3 deg
    min_deg = (10.0 + 36.0 / 60.0) * 6.0                               # 63.6 deg
    sec_deg = 36.0 * 6.0                                               # 216 deg
    hand(hour_poly, 0.0462, 0.0502, MAT["clock_frame"], hour_deg)
    hand(min_poly, 0.0508, 0.0546, MAT["clock_frame"], min_deg)
    hand(sec_poly, 0.0552, 0.0572, MAT["red"], sec_deg)
    # brass centre cap
    cap = [(0.0, 0.0445), (0.0100, 0.0445), (0.0125, 0.0465), (0.0125, 0.0585),
           (0.0100, 0.0608), (0.0042, 0.0615), (0.0, 0.0615)]
    mb.lathe(cap, MAT["brass"], mx=MZ, segs=32)
    me = bake_mesh("SM_SD_Clock", mb, ground=False)
    return place_obj("SM_SD_Clock", me, COL_CLK, (0.0, wall_y, center_z), bevel=None, wn=True)

# ---------------------------------------------------------------- pendant lights
def pendant_mesh():
    mb = MB()
    for m in (MAT["brass"], MAT["cord"], MAT["enamel"], MAT["reflector"], MAT["bulb"]):
        mb.slot(m)
    # ceiling canopy (origin at beam underside, grows downward = -Z)
    canopy = [(0.0, 0.000), (0.040, 0.000), (0.052, -0.004), (0.062, -0.014),
              (0.064, -0.024), (0.056, -0.032), (0.014, -0.032), (0.008, -0.028), (0.0, -0.028)]
    mb.lathe(canopy, MAT["brass"], segs=40)
    # cord
    mb.lathe([(0.0, -0.026), (0.0038, -0.026), (0.0038, -0.470), (0.0, -0.470)],
             MAT["cord"], segs=12)
    # brass lamp holder
    socket = [(0.0, -0.445), (0.008, -0.445), (0.011, -0.455), (0.019, -0.476),
              (0.0225, -0.505), (0.0225, -0.590), (0.0255, -0.606), (0.0255, -0.622),
              (0.0225, -0.632), (0.0225, -0.652), (0.017, -0.664), (0.010, -0.668), (0.0, -0.668)]
    mb.lathe(socket, MAT["brass"], segs=28)
    # bulb (emissive)
    mb.sphere((0.0, 0.0, -0.705), 0.047, MAT["bulb"], u=24, v=16)
    # hollow shade: enamel outside, brass rim, cream reflector inside
    shade = [
        (0.000, -0.508), (0.046, -0.510), (0.060, -0.524), (0.074, -0.548),
        (0.112, -0.615), (0.152, -0.692), (0.182, -0.770), (0.193, -0.820),
        (0.189, -0.820), (0.178, -0.770), (0.148, -0.694), (0.108, -0.618),
        (0.070, -0.553), (0.055, -0.530), (0.042, -0.520), (0.000, -0.517),
    ]
    bands = ([MAT["enamel"]] * 7) + [MAT["brass"]] + ([MAT["reflector"]] * 7)
    mb.lathe(shade, bands, segs=56)
    return bake_mesh("SM_SD_Pendant_01", mb, ground=False)

# ================================================================ build: tabletop
bpy.context.view_layer.update()

DESK_TOP_Z = 0.760
TEACHER_TOP_Z = 0.762

def desk_world(r, c, lx, ly, local_yaw):
    d = bpy.data.objects.get("SM_Desk_R%dC%d" % (r, c))
    if d is None:
        raise RuntimeError("Missing student desk SM_Desk_R%dC%d" % (r, c))
    p = d.matrix_world @ Vector((lx, ly, 0.0))
    dy = math.degrees(d.matrix_world.to_euler('XYZ').z)
    return p.x, p.y, dy + local_yaw

# ---- notebooks (9): 8 on student desks + 1 on the teacher blotter
NOTEBOOKS = [
    (1, 2, "nb_blue",  -0.13,  0.04,  12.0),
    (1, 4, "nb_green",  0.12,  0.03,   9.0),
    (2, 1, "nb_green",  0.10, -0.02,  -8.0),
    (2, 4, "nb_red",   -0.13,  0.06,  15.0),
    (3, 2, "nb_blue",   0.10,  0.02, -11.0),
    (4, 1, "nb_green", -0.02,  0.02,   6.0),
    (4, 2, "nb_blue",   0.03, -0.03,  -9.0),
    (4, 3, "nb_red",    0.10,  0.02,  10.0),
]
for i, (r, c, key, lx, ly, yaw) in enumerate(NOTEBOOKS, 1):
    wx, wy, wyaw = desk_world(r, c, lx, ly, yaw)
    make_notebook("SM_SD_Notebook_%02d" % i, wx, wy, DESK_TOP_Z, wyaw, MAT[key])
make_notebook("SM_SD_Notebook_09", -3.50, 2.40, TEACHER_TOP_Z, -78.0, MAT["nb_red"])

# ---- open textbooks (5)
TEXTBOOKS = [
    (1, 3, "teal",   0.00,  0.00,  -6.0),
    (2, 3, "ochre",  0.02,  0.02,   8.0),
    (3, 3, "burg",  -0.01,  0.00, -10.0),
    (3, 4, "teal",  -0.01,  0.01,   5.0),
    (4, 4, "ochre",  0.00,  0.01,   7.0),
]
for i, (r, c, key, lx, ly, yaw) in enumerate(TEXTBOOKS, 1):
    wx, wy, wyaw = desk_world(r, c, lx, ly, yaw)
    make_textbook("SM_SD_Textbook_%02d" % i, wx, wy, DESK_TOP_Z, wyaw, key)

# ---- pencils (13): 12 on student desks + 1 on the teacher blotter
PENCILS = [
    (1, 2,  0.16, -0.10, -22.0),
    (1, 3, -0.02, -0.185,  4.0),
    (1, 4, -0.19, -0.02,  74.0),
    (2, 2, -0.05,  0.06, -32.0),
    (2, 3,  0.00, -0.19,  -3.0),
    (2, 4,  0.17, -0.08, -35.0),
    (3, 2, -0.20, -0.05,  80.0),
    (3, 3,  0.03, -0.19,   2.0),
    (3, 4,  0.01, -0.185, -4.0),
    (4, 2, -0.20,  0.04,  70.0),
    (4, 3, -0.22, -0.03,  84.0),
    (4, 4,  0.12, -0.185, -22.0),
]
for i, (r, c, lx, ly, yaw) in enumerate(PENCILS, 1):
    wx, wy, wyaw = desk_world(r, c, lx, ly, yaw)
    make_pencil("SM_SD_Pencil_%02d" % i, wx, wy, DESK_TOP_Z, wyaw)
make_pencil("SM_SD_Pencil_13", -3.13, 2.34, TEACHER_TOP_Z, 12.0)

# ---- chalk pieces on the tray (shelf top Z = 0.935, behind the lip)
CHALK = [
    ("White",  CHALK_WHITE,  -1.45, 3.136,  1.5, 0.075),
    ("White",  CHALK_WHITE,   0.05, 3.134, -1.2, 0.078),
    ("White",  CHALK_WHITE,   1.05, 3.139,  2.2, 0.080),
    ("Yellow", CHALK_YELLOW, -1.05, 3.137, -2.0, 0.070),
    ("Yellow", CHALK_YELLOW,  0.20, 3.133,  1.8, 0.048),
    ("Pink",   MAT["chalk_pink"], -0.20, 3.135, -1.6, 0.060),
    ("Pink",   MAT["chalk_pink"],  1.45, 3.138,  2.5, 0.052),
]
_chalk_n = {}
for label, mat, x, y, yaw, length in CHALK:
    _chalk_n[label] = _chalk_n.get(label, 0) + 1
    nm = "SM_SD_Chalk_%s_%02d" % (label, _chalk_n[label])
    make_chalk(nm, x, y, yaw, length, mat)

# ---- wastebasket, wall clock, pendant lights
make_wastebasket()
make_crumpled_paper()
make_clock(wall_y=3.25, center_z=2.84)

pend_me = pendant_mesh()
PENDANTS = [
    ("SM_SD_Pendant_01", (-1.90, -1.30, 2.96)),
    ("SM_SD_Pendant_02", (-2.10,  0.00, 2.96)),
    ("SM_SD_Pendant_03", ( 2.40,  1.30, 2.96)),
]
for nm, loc in PENDANTS:
    place_obj(nm, pend_me, COL_PEND, loc, bevel=None, wn=True)

# ---- refresh matrices / evaluated bounds so downstream tools (manifest, QA) see world transforms
bpy.context.view_layer.update()

# ---- summary
sd_objs = [o for o in sd_parent.all_objects]
print("[09_set_dressing] SM_SD objects:", len(sd_objs))
for c in sd_parent.children:
    print("  %-18s %d" % (c.name, len(c.all_objects)))
print("[09_set_dressing] new M_SD materials:", len([m for m in bpy.data.materials if m.name.startswith("M_SD_")]))
print("[09_set_dressing] done")

