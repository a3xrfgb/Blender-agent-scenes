"""
24_classroom_details.py -- Mode C room-level hardware & utility props in
02_Set_Dressing/Classroom_Details (15 objects, all flush on existing walls/floors).

Contents:
  SM_WallOutlet_Front_Teacher   front wall (Y=3.25) X -2.36, Z 0.35 - beside the teacher desk
  SM_WallOutlet_Front_Right     front wall X  2.55, Z 0.35 - right of the chalkboard
  SM_WallOutlet_Back_Right      back wall  (Y=-3.25) X  1.85, Z 0.35
  SM_WallOutlet_Back_Left       back wall  X -1.40, Z 0.35 - between bookcase and Einstein poster
  SM_WallOutlet_Left_Window     left wall  (X=-4.25) Y  0.755, Z 0.35 - under window 3
  SM_WallOutlet_Right_Back      right wall (X= 4.25) Y -1.55, Z 0.35 - below the wall shelves
      (all: duplex receptacles on rounded matte off-white faceplate 0.070 x 0.114 x 0.008 m,
       two raised receptacle bodies with dark slots + ground holes, steel mounting screw)
  SM_AC_Unit                    floor-standing low-wall AC / PTAC cabinet, light gray metal
                                housing, right wall back corner (world X 4.036..4.250,
                                Y -3.20..-2.48, Z 0..~0.66); rear bottom notch clears the
                                existing right baseboard (X 4.228..4.25, Z 0..0.13) and the
                                plinth rests flush on the floor Z=0; louvered front grilles
                                (7 upper + 4 lower angled slats), top exhaust grille (7 bars),
                                dark control bezel with green emissive status LED + label
  SM_LightSwitch                right wall X=4.25, Y 1.20, Z 1.20 - between the world map
                                (ends Y 1.11) and the corner door casing (starts Y 1.325);
                                off-white faceplate 0.075 x 0.120, dark surround, tilted
                                rocker paddle, two steel screws
  SM_Baseboard_Trim_01..04      four oak baseboard infill runs on the left wall under
                                windows 1-4 (Y -2.84..-1.69, -1.33..-0.18, 0.18..1.33,
                                1.69..2.84; X -4.25..-4.228, Z 0..0.13) matching the existing
                                5 pier baseboards, closing the floor/wall seam around the
                                full room perimeter
  SM_FireExtinguisher           red stored-pressure extinguisher on the front wall right
                                section (axis X 4.04, Y 3.181, bbox Z 0.700..1.207): red cylinder
                                R 0.055 with domed shoulder, steel valve, two handles (red
                                carry handle + steel squeeze lever), front pressure gauge
                                (dark bezel, off-white dial, needle), rubber hose + nozzle
                                with steel clamp band, wall bracket (steel backplate, two
                                clamp bands and blocks) and a full-colour "WET CHEMICAL"
                                sign label (UV-mapped from textures/fire_extinguisher_wet_
                                chemical.jpg, cropped to the sign and wrapped 120 deg around
                                the front of the cylinder, Z 0.782..1.048)
  SM_CoatHooks                  back wall right section, clear of CAM_Main sightlines:
                                oak rail 0.94 x 0.105 x 0.022 m + top cubby shelf; five
                                double hooks (steel upper horn + lower horn with ball tips)
                                centred at (2.85, -3.25, 1.72)
  SM_PowerStrip_Cable           surge strip on the floor at the front wall near the teacher
                                desk edge: off-white body 0.30 x 0.056 x 0.030 m with five
                                outlets (dark slots + ground hole), rocker switch, green
                                surge LED, dark end collar; off-white plug seated in the
                                lower socket of SM_WallOutlet_Front_Teacher and a curved
                                dark cable (R 0.0034 m tube) drooping from the plug down
                                the wall to the floor, sweeps around the strip's LEFT end
                                (outside the strip body) and enters its strain-relief collar
                                coaxially (Stage 16: smooth 24-segment tube, Catmull-Rom
                                curve; strip anchor moved to X -2.35 so the loop clears the
                                teacher-desk footprint)

Materials: 6 new shared materials -- M_Plastic_OffWhite (matte off-white plastic: outlets,
light switch, power strip body/sockets, plug, gauge dial), M_Plastic_Dark (dark plastic /
rubber: slots, rocker surround, cable, AC grilles/bezels, extinguisher hose/gauge bezel),
M_Plastic_LightGray (light-gray AC housing/slats and socket modules), M_Metal_Red (red
enamel extinguisher body/handle), M_LED_Green (green emissive AC/power-strip LEDs) and
M_FireExtinguisher_Label (UV-mapped wet-chemical sign: ShaderNodeUVMap -> ShaderNodeTexImage
"TEX_FireExtinguisher_WetChemical", sRGB, Cubic, EXTEND -> Base Color; roughness 0.42, coat
0.15).  The image textures/fire_extinguisher_wet_chemical.jpg (1772 x 1772 JPEG, 113,608 B,
lindensigns.org) is loaded, packed into the .blend and stored as //../textures/... .
Reused project materials: M_Desk_Steel (screws, brackets, hooks, extinguisher valve/
bracket/clamps/gauge bezel/nozzle clip), M_ENV_OakBeam_X (coat-hook rail), M_ENV_OakBeam_Y
(baseboard infill runs).

All geometry is built in local frames with rotation/scale baked into the meshes: every
object has rotation (0,0,0), scale (1,1,1); wall-mounted meshes start exactly on their
wall face (no z-fighting; backs touch the wall plane), floor items rest at Z=0.  The script
checks each object's back/floor contact, bounds, height bands and that no new object AABB
overlaps any existing mesh (the only allowed new-new overlap is the power-strip plug seated
in SM_WallOutlet_Front_Teacher).
Stage 17 — wood grain on the rebuilt wooden hardware: at the end the script calls the
shared scripts/wood_uv.py helper (build_wood_uvs()), restoring the grain-aligned "WoodUV"
layer on the 4 rebuilt oak baseboard trim infills and the oak coat-hook rail (the rest of
the object set has no wood materials). Re-running 24 on the finished scene previously
dropped WoodUV from those 5 meshes. It also calls scripts/pbr_polish.py (polish_materials)
so the 4 plastic/metal materials and M_FireExtinguisher_Label keep their Stage-9 Base Color
clamp (0.04–0.85), Bump cap, roughness variation and paper micro-bump polish when re-run on
a finished scene.

Idempotent: removes only its own collection contents/objects/meshes/materials first.
"""
import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)
import wood_uv  # Stage 17: shared WoodUV projection (scripts/wood_uv.py)
import pbr_polish  # Stage 17: Stage-9 polish mirror (clamp, bump cap, roughness, paper bump)

RAD = math.radians
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scene = bpy.context.scene

COL_NAME = "Classroom_Details"
OUTLET_NAMES = ["SM_WallOutlet_Front_Teacher", "SM_WallOutlet_Front_Right", "SM_WallOutlet_Back_Right",
                "SM_WallOutlet_Back_Left", "SM_WallOutlet_Left_Window", "SM_WallOutlet_Right_Back"]
TRIM_NAMES = ["SM_Baseboard_Trim_01", "SM_Baseboard_Trim_02", "SM_Baseboard_Trim_03", "SM_Baseboard_Trim_04"]
NEW_OBJS = OUTLET_NAMES + ["SM_AC_Unit", "SM_LightSwitch", "SM_FireExtinguisher", "SM_CoatHooks",
                           "SM_PowerStrip_Cable"] + TRIM_NAMES
NEW_PREFIXES = ("SM_WallOutlet_", "SM_Baseboard_Trim_", "SM_AC_Unit", "SM_LightSwitch",
                "SM_FireExtinguisher", "SM_CoatHooks", "SM_PowerStrip_Cable")
NEW_MATS = ["M_Plastic_OffWhite", "M_Plastic_Dark", "M_Plastic_LightGray", "M_Metal_Red", "M_LED_Green",
            "M_FireExtinguisher_Label"]
EXT_TEX = "TEX_FireExtinguisher_WetChemical"
EXT_FILE = "fire_extinguisher_wet_chemical.jpg"
EXT_SIZE = (1772, 1772)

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
    if me.users == 0 and me.name.endswith("_mesh") and (me.name[:-5] in NEW_OBJS or me.name.startswith(NEW_PREFIXES)):
        bpy.data.meshes.remove(me)
for m in list(bpy.data.materials):
    if m.name in NEW_MATS:
        bpy.data.materials.remove(m, do_unlink=True)
for im in list(bpy.data.images):
    if im.name == EXT_TEX or im.name.startswith(EXT_TEX + "."):
        bpy.data.images.remove(im)


# ---------------------------------------------------------------- materials
def principled(name, color, rough=0.5, metal=0.0, spec=0.5, coat=0.0, coat_rough=0.03,
               emission=None, emission_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (520, 0)
    bs = nt.nodes.new("ShaderNodeBsdfPrincipled"); bs.location = (200, 0)
    nt.links.new(bs.outputs[0], out.inputs["Surface"])
    bs.inputs["Base Color"].default_value = (color[0], color[1], color[2], 1.0)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Specular IOR Level"].default_value = spec
    if "Coat Weight" in bs.inputs:
        bs.inputs["Coat Weight"].default_value = coat
    if "Coat Roughness" in bs.inputs:
        bs.inputs["Coat Roughness"].default_value = coat_rough
    if emission is not None:
        if "Emission Color" in bs.inputs:
            bs.inputs["Emission Color"].default_value = (emission[0], emission[1], emission[2], 1.0)
        if "Emission Strength" in bs.inputs:
            bs.inputs["Emission Strength"].default_value = emission_strength
    m.diffuse_color = (color[0], color[1], color[2], 1.0)
    m.roughness = rough
    m.metallic = metal
    return m, nt, bs


def add_micro_bump(nt, bs, scale=90.0, strength=0.035, distance=0.0004):
    coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-760, -160)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-540, -160)
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.5
    nt.links.new(coord.outputs["Object"], nz.inputs["Vector"])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.location = (-260, -160)
    bmp.inputs["Strength"].default_value = strength
    bmp.inputs["Distance"].default_value = distance
    nt.links.new(nz.outputs["Factor"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bs.inputs["Normal"])


M_OFFWHITE, nt, bs = principled("M_Plastic_OffWhite", (0.74, 0.73, 0.68), rough=0.55, spec=0.35)
add_micro_bump(nt, bs, scale=70.0, strength=0.03, distance=0.0003)
M_DARK, _, _ = principled("M_Plastic_Dark", (0.035, 0.037, 0.042), rough=0.55, spec=0.35)
M_LIGHTGRAY, nt, bs = principled("M_Plastic_LightGray", (0.67, 0.68, 0.66), rough=0.42, spec=0.45)
add_micro_bump(nt, bs, scale=85.0, strength=0.04, distance=0.0004)
M_RED, nt, bs = principled("M_Metal_Red", (0.46, 0.045, 0.032), rough=0.32, metal=0.25, spec=0.50,
                           coat=0.25, coat_rough=0.10)
add_micro_bump(nt, bs, scale=120.0, strength=0.02, distance=0.0002)
M_LED, _, _ = principled("M_LED_Green", (0.06, 0.40, 0.12), rough=0.25, spec=0.5,
                         emission=(0.10, 0.90, 0.32), emission_strength=4.0)

# ---- external wet-chemical fire-extinguisher sign texture (loaded, packed, credited in credits.md)
TEX_DIR = os.path.join(ROOT, "textures")
_ext_src = os.path.join(TEX_DIR, EXT_FILE)
if not os.path.isfile(_ext_src):
    raise FileNotFoundError("Fire extinguisher texture missing: " + _ext_src)
EXT_IMG = bpy.data.images.load(_ext_src, check_existing=False)
EXT_IMG.name = EXT_TEX
EXT_IMG.colorspace_settings.name = "sRGB"
if tuple(int(v) for v in EXT_IMG.size) != EXT_SIZE:
    raise RuntimeError("%s size %s != expected %dx%d" % (EXT_FILE, tuple(EXT_IMG.size), EXT_SIZE[0], EXT_SIZE[1]))
EXT_IMG.pack()
_ext_rel = "//../textures/" + EXT_FILE
EXT_IMG.filepath = _ext_rel
EXT_IMG.filepath_raw = _ext_rel
if EXT_IMG.packed_file is None:
    raise RuntimeError("Fire extinguisher texture failed to pack: " + EXT_FILE)
EXT_IMG["source_url"] = "https://lindensigns.org/wp-content/uploads/WET-CHEMCIAL-Fire-Extinguisher.jpg"
EXT_IMG["source_site"] = "lindensigns.org (Linden Signs & Graphics)"

M_EXT, nt, bs = principled("M_FireExtinguisher_Label", (0.88, 0.88, 0.86), rough=0.42, spec=0.42,
                           coat=0.15, coat_rough=0.10)
uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-700, 40)
tex = nt.nodes.new("ShaderNodeTexImage")
tex.name = "Wet Chemical Label"; tex.label = "Wet Chemical Sign (sRGB)"
tex.image = EXT_IMG; tex.interpolation = "Cubic"; tex.extension = "EXTEND"; tex.location = (-420, 40)
nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
nt.links.new(tex.outputs["Color"], bs.inputs["Base Color"])
bs.inputs["Base Color"].default_value = (0.88, 0.88, 0.86, 1.0)

E_STEEL = bpy.data.materials.get("M_Desk_Steel")
E_OAK_X = bpy.data.materials.get("M_ENV_OakBeam_X")
E_OAK_Y = bpy.data.materials.get("M_ENV_OakBeam_Y")
for nm, mm in (("M_Desk_Steel", E_STEEL), ("M_ENV_OakBeam_X", E_OAK_X), ("M_ENV_OakBeam_Y", E_OAK_Y)):
    if mm is None:
        raise RuntimeError("Missing reused material " + nm)


# ---------------------------------------------------------------- bmesh helpers
def rounded_rect_pts(cx, cy, w, h, r, n_corner=4):
    hw, hh = w * 0.5, h * 0.5
    corners = [(cx + hw - r, cy + hh - r, 0.0), (cx - hw + r, cy + hh - r, 90.0),
               (cx - hw + r, cy - hh + r, 180.0), (cx + hw - r, cy - hh + r, 270.0)]
    pts = []
    for ccx, ccy, a0 in corners:
        for k in range(n_corner + 1):
            a = RAD(a0 + 90.0 * k / n_corner)
            pts.append((ccx + r * math.cos(a), ccy + r * math.sin(a)))
    return pts


def axis_neg_y(x0, y0, z0):
    """Lathe local +Z -> world -Y; local X -> +X, local Y -> +Z."""
    return Matrix.Translation((x0, y0, z0)) @ Matrix.Rotation(RAD(90.0), 4, 'X')


def axis_pos_y(x0, y0, z0):
    """Lathe local +Z -> world +Y; local X -> +X, local Y -> -Z."""
    return Matrix.Translation((x0, y0, z0)) @ Matrix.Rotation(RAD(-90.0), 4, 'X')


def axis_pos_x(x0, y0, z0):
    """Lathe local +Z -> world +X; local X -> -Z, local Y -> Y."""
    return Matrix.Translation((x0, y0, z0)) @ Matrix.Rotation(RAD(90.0), 4, 'Y')


def axis_neg_x(x0, y0, z0):
    """Lathe local +Z -> world -X; local X -> +Z, local Y -> Y."""
    return Matrix.Translation((x0, y0, z0)) @ Matrix.Rotation(RAD(-90.0), 4, 'Y')


class MB:
    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []
        self.uvl = self.bm.loops.layers.uv.new("UVMap")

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

    def box(self, center, size, mat, rot=None, smooth=False):
        mx = Matrix.Translation(Vector(center))
        if rot is not None:
            mx = mx @ rot.to_4x4()
        mx = mx @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
        before = set(self.bm.faces)
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=mx)
        faces = [f for f in self.bm.faces if f not in before]
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
            f.smooth = smooth
        return faces

    def prism_xz(self, pts, y0, y1, mat, xf=None):
        bm = self.bm
        n = len(pts)

        def pt(x, y, z):
            v = Vector((x, y, z))
            if xf is not None:
                v = xf @ v
            return v
        a = [bm.verts.new(pt(x, y0, z)) for x, z in pts]
        b = [bm.verts.new(pt(x, y1, z)) for x, z in pts]
        faces = [bm.faces.new(list(reversed(a))), bm.faces.new(b)]
        for i in range(n):
            j = (i + 1) % n
            faces.append(bm.faces.new((a[i], a[j], b[j], b[i])))
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
            f.smooth = False
        return faces

    def prism_xy(self, pts, z0, z1, mat):
        bm = self.bm
        n = len(pts)
        a = [bm.verts.new((x, y, z0)) for x, y in pts]
        b = [bm.verts.new((x, y, z1)) for x, y in pts]
        faces = [bm.faces.new(list(reversed(a))), bm.faces.new(b)]
        for i in range(n):
            j = (i + 1) % n
            faces.append(bm.faces.new((a[i], a[j], b[j], b[i])))
        mi = self.slot(mat)
        for f in faces:
            f.material_index = mi
            f.smooth = False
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
                ring = [bm.verts.new(mx @ Vector((r * math.cos(2.0 * math.pi * j / segs),
                                                   r * math.sin(2.0 * math.pi * j / segs), z)))
                        for j in range(segs)]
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

    def tube(self, pts, radii, mat, segs=10, smooth=True, caps=True, smooth_angle=48.0):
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
            ref = Vector((0.0, 0.0, 1.0)) if abs(t.z) < 0.9 else Vector((1.0, 0.0, 0.0))
            n1 = t.cross(ref)
            if n1.length < 1e-6:
                n1 = t.cross(Vector((1.0, 0.0, 0.0)))
            n1.normalize()
            n2 = t.cross(n1); n2.normalize()
            ring = [self.bm.verts.new(p + radii[i] * (math.cos(2.0 * math.pi * j / segs) * n1 +
                                                       math.sin(2.0 * math.pi * j / segs) * n2))
                    for j in range(segs)]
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

    def torus(self, R, r, mat, mx=None, major=32, minor=8, smooth=True):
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

    def sphere(self, center, radii, mat, u=16, v=10):
        if not isinstance(radii, (list, tuple)):
            radii = (radii, radii, radii)
        mm = Matrix.Translation(Vector(center)) @ Matrix.Diagonal((radii[0], radii[1], radii[2], 1.0))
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


def bake(name, mb, loc, pre_rot=None, rot_z_deg=0.0, ground=False):
    bm = mb.bm
    if pre_rot is not None:
        bmesh.ops.transform(bm, matrix=pre_rot, verts=bm.verts[:])
    if rot_z_deg:
        bmesh.ops.rotate(bm, cent=(0.0, 0.0, 0.0), matrix=Matrix.Rotation(RAD(rot_z_deg), 3, 'Z'), verts=bm.verts[:])
    if ground and len(bm.verts):
        minz = min(v.co.z for v in bm.verts)
        bmesh.ops.translate(bm, vec=(0.0, 0.0, -minz), verts=bm.verts[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name + "_mesh")
    bm.to_mesh(me); bm.free()
    for m in mb.mats:
        me.materials.append(m)
    me.update()
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    ob.location = Vector(loc)
    ob.rotation_euler = (0.0, 0.0, 0.0)
    ob.scale = (1.0, 1.0, 1.0)
    MADE.append(ob)
    return ob


def add_mods(ob, bevel=None, wn=True, angle=40.0):
    if bevel:
        b = ob.modifiers.new("Bevel", "BEVEL")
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
        w = ob.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        w.keep_sharp = True
        w.weight = 50
        try:
            w.mode = 'FACE_AREA'
        except Exception:
            pass


MADE = []


# ================================================================ 1) WALL OUTLETS
def make_outlet(name, loc, rot_z_deg):
    """Canonical front-wall frame: local x along wall, y=0 at wall face, room = -y, z up."""
    mb = MB()
    # faceplate (rounded, 70 x 114 mm, 8 mm thick)
    plate = rounded_rect_pts(0.0, 0.0, 0.070, 0.114, 0.006, n_corner=4)
    mb.prism_xz(plate, 0.0, -0.008, M_OFFWHITE)
    # two raised receptacle bodies (36 x 31 mm)
    for zc in (0.0225, -0.0225):
        body = rounded_rect_pts(0.0, zc, 0.036, 0.031, 0.0035, n_corner=3)
        mb.prism_xz(body, -0.006, -0.0105, M_OFFWHITE)
        # two vertical slots + round-ish ground hole, slightly proud of the receptacle body
        for dx in (-0.0082, 0.0082):
            mb.box((dx, -0.01045, zc), (0.0032, 0.0012, 0.0145), M_DARK)
        mb.lathe([(0.0, 0.0), (0.0028, 0.0), (0.0028, 0.0013), (0.0, 0.0013)], M_DARK,
                 mx=axis_neg_y(0.0, -0.0098, zc - 0.0105), segs=12, smooth=False)
    # mounting screw between receptacles
    mb.lathe([(0.0, 0.0), (0.0034, 0.0), (0.0034, 0.0026), (0.0030, 0.0029), (0.0, 0.0029)], E_STEEL,
             mx=axis_neg_y(0.0, -0.0066, 0.0), segs=16, smooth=True)
    mb.box((0.0, -0.0096, 0.0), (0.0046, 0.0005, 0.0009), M_DARK)
    ob = bake(name, mb, loc, rot_z_deg=rot_z_deg)
    add_mods(ob, bevel=0.0011, wn=True, angle=35.0)
    return ob


# ================================================================ 2) AC / PTAC UNIT
def make_ac_unit():
    """World-aligned local frame anchored at the right wall/floor point (4.25, -2.84, 0):
       local x <= 0 protrudes into the room, wall at x=0, local y in [-0.36, 0.36], z=0 floor."""
    mb = MB()
    # main cabinet (above the baseboard line) and recessed plinth (in front of the baseboard)
    mb.box((-0.107, 0.0, 0.390), (0.214, 0.720, 0.520), M_LIGHTGRAY)       # x -0.214..0, y +-0.36, z 0.13..0.65
    mb.box((-0.1135, 0.0, 0.065), (0.183, 0.700, 0.130), M_LIGHTGRAY)     # x -0.205..-0.022, y +-0.35, z 0..0.13
    # upper front louver grille: dark panel + 7 angled slats
    mb.box((-0.2170, 0.0, 0.5150), (0.0060, 0.620, 0.1450), M_DARK)       # x -0.220..-0.214
    for i in range(7):
        zc = 0.4550 + i * 0.0200
        mb.box((-0.2245, 0.0, zc), (0.0180, 0.600, 0.0036), M_LIGHTGRAY,
               rot=Matrix.Rotation(RAD(32.0), 3, 'Y'))
    # lower intake grille: dark panel + 4 angled slats
    mb.box((-0.2170, 0.0, 0.2400), (0.0060, 0.620, 0.0850), M_DARK)       # z 0.1975..0.2825
    for i in range(4):
        zc = 0.2090 + i * 0.0190
        mb.box((-0.2245, 0.0, zc), (0.0180, 0.600, 0.0034), M_LIGHTGRAY,
               rot=Matrix.Rotation(RAD(32.0), 3, 'Y'))
    # top exhaust grille: dark panel + 7 bars
    mb.box((-0.1150, 0.0, 0.6515), (0.150, 0.580, 0.0030), M_DARK)        # z 0.650..0.653
    for i in range(7):
        yc = -0.240 + i * 0.080
        mb.box((-0.1150, yc, 0.6555), (0.130, 0.008, 0.0045), M_LIGHTGRAY)  # z 0.65325..0.65775
    # control bezel with status LED + small label strip (front, near the +y end)
    mb.box((-0.2175, 0.2850, 0.6150), (0.0070, 0.0950, 0.0320), M_DARK)   # x -0.221..-0.214
    mb.box((-0.2225, 0.2580, 0.6150), (0.0030, 0.0100, 0.0080), M_LED)    # green status LED, proud 3mm
    mb.box((-0.2214, 0.2970, 0.6150), (0.0012, 0.0420, 0.0110), M_OFFWHITE)
    # two small steel screws on the front panel below the lower grille (facing -X into the room)
    for yc in (-0.300, 0.300):
        mb.lathe([(0.0, 0.0), (0.0038, 0.0), (0.0038, 0.0024), (0.0032, 0.0028), (0.0, 0.0028)], E_STEEL,
                 mx=axis_neg_x(-0.2140, yc, 0.170), segs=14, smooth=True)
    ob = bake("SM_AC_Unit", mb, (4.25, -2.84, 0.0))
    add_mods(ob, bevel=0.0025, wn=True, angle=38.0)
    return ob


# ================================================================ 3) LIGHT SWITCH
def make_light_switch():
    """Canonical front-wall-like frame (outward = -Y); placed on the right wall with rot_z=-90."""
    mb = MB()
    plate = rounded_rect_pts(0.0, 0.0, 0.075, 0.120, 0.006, n_corner=4)
    mb.prism_xz(plate, 0.0, -0.008, M_OFFWHITE)
    surround = rounded_rect_pts(0.0, 0.0, 0.032, 0.050, 0.0045, n_corner=3)
    mb.prism_xz(surround, -0.0070, -0.0090, M_DARK)
    # tilted rocker paddle (built flat then rotated about X and shifted forward)
    rocker = rounded_rect_pts(0.0, 0.0, 0.0235, 0.0410, 0.0035, n_corner=3)
    xf = Matrix.Translation((0.0, -0.0125, 0.0)) @ Matrix.Rotation(RAD(9.0), 4, 'X')
    mb.prism_xz(rocker, -0.0030, 0.0030, M_OFFWHITE, xf=xf)
    # two faceplate screws
    for zc in (0.0510, -0.0510):
        mb.lathe([(0.0, 0.0), (0.0028, 0.0), (0.0028, 0.0024), (0.0, 0.0024)], E_STEEL,
                 mx=axis_neg_y(0.0, -0.0068, zc), segs=14, smooth=True)
        mb.box((0.0, -0.0094, zc), (0.0038, 0.0004, 0.0008), M_DARK)
    ob = bake("SM_LightSwitch", mb, (4.25, 1.20, 1.20), rot_z_deg=-90.0)
    add_mods(ob, bevel=0.0011, wn=True, angle=35.0)
    return ob


# ================================================================ 4) BASEBOARD TRIM INFILLS
def make_baseboard_trim(idx, y0, y1):
    mb = MB()
    length = y1 - y0
    mb.box((0.0, 0.0, 0.065), (0.022, length, 0.130), E_OAK_Y)
    ob = bake("SM_Baseboard_Trim_%02d" % idx, mb, (-4.239, 0.5 * (y0 + y1), 0.0))
    add_mods(ob, bevel=0.0025, wn=True, angle=40.0)
    return ob


# ================================================================ 5) FIRE EXTINGUISHER
def make_fire_extinguisher():
    """Local frame anchored at the front-wall point (4.04, 3.25, 0): room = -y, wall at y=0."""
    mb = MB()
    yc = -0.069     # cylinder axis distance in front of wall
    # cylinder body with domed shoulder (bottom Z 0.70, top Z 1.13)
    body = [(0.0, 0.700), (0.020, 0.702), (0.040, 0.708), (0.052, 0.718), (0.055, 0.730),
            (0.055, 1.075), (0.053, 1.088), (0.047, 1.100), (0.036, 1.110), (0.024, 1.118),
            (0.016, 1.124), (0.014, 1.130), (0.0, 1.130)]
    mb.lathe(body, M_RED, mx=Matrix.Translation((0.0, yc, 0.0)), segs=36, smooth=True, smooth_angle=55.0)
    # steel valve body
    valve = [(0.0, 1.130), (0.020, 1.132), (0.022, 1.140), (0.022, 1.166), (0.017, 1.176),
             (0.012, 1.181), (0.0, 1.181)]
    mb.lathe(valve, E_STEEL, mx=Matrix.Translation((0.0, yc, 0.0)), segs=24, smooth=True, smooth_angle=40.0)
    # carry handle (red) and squeeze lever (steel)
    mb.box((0.0, yc - 0.040, 1.176), (0.030, 0.096, 0.009), M_RED)
    mb.box((0.0, yc - 0.044, 1.200), (0.026, 0.100, 0.007), E_STEEL,
           rot=Matrix.Rotation(RAD(4.0), 3, 'X'))
    # pivot pin across the valve/handles (cylinder along X)
    mb.lathe([(0.0, 0.0), (0.006, 0.0), (0.006, 0.036), (0.0, 0.036)], E_STEEL,
             mx=axis_pos_x(-0.018, yc - 0.004, 1.186), segs=12, smooth=True)
    # pressure gauge on the front of the valve (facing -Y)
    z_g = 1.150
    mb.lathe([(0.0, 0.0), (0.025, 0.0), (0.025, 0.016), (0.0, 0.016)], M_DARK,
             mx=axis_neg_y(0.0, yc - 0.020, z_g), segs=24, smooth=True)
    mb.lathe([(0.0, 0.0), (0.0205, 0.0), (0.0205, 0.0016), (0.0, 0.0016)], M_OFFWHITE,
             mx=axis_neg_y(0.0, yc - 0.036, z_g), segs=24, smooth=False)
    mb.box((0.0032, yc - 0.0384, z_g + 0.0045), (0.0022, 0.0008, 0.0150), M_DARK,
           rot=Matrix.Rotation(RAD(35.0), 3, 'Y'))
    # wall bracket: backplate + two clamp bands with connecting blocks
    mb.box((0.0, -0.0030, 0.9000), (0.050, 0.0060, 0.1900), E_STEEL)       # y -0.006..0, z 0.805..0.995
    for zc in (0.965, 0.835):
        mb.torus(0.0585, 0.0032, E_STEEL, mx=Matrix.Translation((0.0, yc, zc)), major=36, minor=8)
        mb.box((0.0, -0.0075, zc), (0.030, 0.0120, 0.0200), E_STEEL)       # links plate to band
    # hose clip band around the lower body
    mb.torus(0.0600, 0.0035, E_STEEL, mx=Matrix.Translation((0.0, yc, 0.940)), major=36, minor=8)
    # rubber hose from the valve down the side to a nozzle
    hose = [(0.020, yc - 0.010, 1.150), (0.050, yc - 0.038, 1.136), (0.056, yc - 0.044, 1.110),
            (0.064, yc - 0.022, 0.940), (0.056, yc - 0.032, 0.865), (0.050, yc - 0.042, 0.842)]
    mb.tube(hose, 0.0065, M_DARK, segs=10, smooth=True, caps=True)
    # nozzle pointing down
    mn = Matrix.Translation((0.050, yc - 0.042, 0.842))
    nozzle = [(0.0, 0.0), (0.0080, 0.0), (0.0080, -0.006), (0.0062, -0.024), (0.0048, -0.030), (0.0, -0.030)]
    mb.lathe(nozzle, M_DARK, mx=mn, segs=16, smooth=True, smooth_angle=40.0)
    # full-colour "WET CHEMICAL" sign label wrapped around the front of the cylinder.
    # Texture: textures/fire_extinguisher_wet_chemical.jpg (1772 x 1772), UV-cropped to the
    # printed sign rectangle (pixel bbox ~513..1258 x 26..1745, padded 6 px inside its border).
    # Label 0.266 m tall, 120 deg front arc -> arc length 0.1154 m, matching the sign's
    # natural aspect (746:1720 = 0.434, 0.1154:0.266 = 0.434): no stretching.
    nseg = 16
    z0, z1 = 0.782, 1.048
    r_in, r_out = 0.0548, 0.0558
    half = RAD(60.0)
    angs = [-half + 2.0 * half * i / nseg for i in range(nseg + 1)]
    ring_in_f = [mb.bm.verts.new((r_in * math.sin(a), yc - r_in * math.cos(a), z0)) for a in angs]
    ring_in_b = [mb.bm.verts.new((r_in * math.sin(a), yc - r_in * math.cos(a), z1)) for a in angs]
    ring_out_f = [mb.bm.verts.new((r_out * math.sin(a), yc - r_out * math.cos(a), z0)) for a in angs]
    ring_out_b = [mb.bm.verts.new((r_out * math.sin(a), yc - r_out * math.cos(a), z1)) for a in angs]
    mi = mb.slot(M_EXT)
    W = float(EXT_SIZE[0])
    u_lo, u_hi = 519.0 / W, 1252.0 / W                    # inside the black sign border (513..1258)
    v_lo, v_hi = 1.0 - 1739.0 / W, 1.0 - 32.0 / W         # inside top/bottom border (26..1745)
    uvl = mb.uvl
    white_uv = (8.0 / W, 1.0 - 8.0 / W)                   # white paper margin for hidden inner/edge faces
    for i in range(nseg):
        # front (outer) face carries the sign texture, u along the arc, v up the label
        f = mb.bm.faces.new((ring_out_f[i], ring_out_f[i + 1], ring_out_b[i + 1], ring_out_b[i]))
        f.material_index = mi
        f.smooth = True
        ua = u_lo + (u_hi - u_lo) * i / nseg
        ub = u_lo + (u_hi - u_lo) * (i + 1) / nseg
        for lp, uv in zip(f.loops, ((ua, v_lo), (ub, v_lo), (ub, v_hi), (ua, v_hi))):
            lp[uvl].uv = uv
        # back (inside cylinder) and 1 mm edge strips
        for quad in ((ring_in_f[i], ring_in_b[i], ring_in_b[i + 1], ring_in_f[i + 1]),
                     (ring_out_f[i], ring_in_f[i], ring_in_f[i + 1], ring_out_f[i + 1]),
                     (ring_out_b[i], ring_out_b[i + 1], ring_in_b[i + 1], ring_in_b[i])):
            try:
                f = mb.bm.faces.new(quad)
            except ValueError:
                continue
            f.material_index = mi
            f.smooth = True
            for lp in f.loops:
                lp[uvl].uv = white_uv
    for quad in ((ring_out_f[0], ring_out_b[0], ring_in_b[0], ring_in_f[0]),
                 (ring_out_f[nseg], ring_in_f[nseg], ring_in_b[nseg], ring_out_b[nseg])):
        try:
            f = mb.bm.faces.new(quad)
        except ValueError:
            continue
        f.material_index = mi
        f.smooth = False
        for lp in f.loops:
            lp[uvl].uv = white_uv
    ob = bake("SM_FireExtinguisher", mb, (4.04, 3.25, 0.0))
    add_mods(ob, bevel=0.0018, wn=True, angle=36.0)
    return ob


# ================================================================ 6) COAT HOOKS / CUBBY RAIL
def make_coat_hooks():
    """Local frame on the back wall: x along wall, y outward into the room (+Y), z up from rail centre."""
    mb = MB()
    mb.box((0.0, 0.011, 0.0), (0.940, 0.022, 0.105), E_OAK_X)              # rail 0.94 x 0.105 x 0.022
    mb.box((0.0, 0.036, 0.0615), (0.940, 0.050, 0.018), E_OAK_X)           # top cubby shelf lip
    for xh in (-0.34, -0.17, 0.0, 0.17, 0.34):
        # escutcheon disc on the rail face
        mb.lathe([(0.0, 0.0), (0.0135, 0.0), (0.0135, 0.008), (0.0125, 0.010), (0.0, 0.010)], E_STEEL,
                 mx=axis_pos_y(xh, 0.020, -0.012), segs=18, smooth=True)
        # upper horn curving out and upward, ball tip
        upper = [(xh, 0.025, -0.012), (xh, 0.044, -0.010), (xh, 0.058, -0.004),
                 (xh, 0.066, 0.008), (xh, 0.068, 0.022), (xh, 0.064, 0.034)]
        mb.tube(upper, 0.0048, E_STEEL, segs=10, smooth=True, caps=True)
        mb.sphere((xh, 0.0625, 0.0365), 0.0064, E_STEEL, u=16, v=10)
        # lower horn curving out and downward, smaller ball tip
        lower = [(xh, 0.030, -0.016), (xh, 0.046, -0.027), (xh, 0.057, -0.039), (xh, 0.061, -0.052)]
        mb.tube(lower, 0.0042, E_STEEL, segs=10, smooth=True, caps=True)
        mb.sphere((xh, 0.062, -0.0555), 0.0054, E_STEEL, u=14, v=8)
    ob = bake("SM_CoatHooks", mb, (2.85, -3.25, 1.72))
    add_mods(ob, bevel=0.0022, wn=True, angle=38.0)
    return ob


# ================================================================ 7) POWER STRIP + CABLE
STRIP_ANCHOR_X = -2.35        # Stage 16: moved 5 cm off the teacher-desk side (was -2.40)
STRIP_ANCHOR_Y = 3.196
PLUG_LOCAL_X = -0.010         # wall outlet SM_WallOutlet_Front_Teacher is at world X -2.36 -> local -0.010


def catmull_rom(points, samples_per_segment=8):
    """Uniform Catmull-Rom resampling of a control polyline (endpoints reflected)."""
    pts = [Vector(p) for p in points]
    n = len(pts)
    out = []
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i] * 2.0 - pts[i + 1]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1] * 2.0 - pts[i]
        for s in range(samples_per_segment):
            t = s / float(samples_per_segment)
            t2 = t * t
            t3 = t2 * t
            out.append(0.5 * ((2.0 * p1) + (-p0 + p2) * t +
                              (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2 +
                              (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3))
    out.append(pts[-1])
    return out


def make_power_strip_cable():
    """Local frame anchored at (STRIP_ANCHOR_X, STRIP_ANCHOR_Y, 0) on the floor; local
    y = worldY - 3.196 (front wall face local y=+0.054; baseboard front +0.032).

    Stage-16 cable fix: the strip anchor moved from X -2.40 to -2.35 (5 cm away from the
    teacher desk; plug local x -0.010 keeps it in the wall outlet at world X -2.36). The
    cable is now a smooth 24-segment tube on a Catmull-Rom curve (134 rings, radius 0.0034):
    it exits the plug bottom, drapes down the wall clear of the baseboard, lands on the
    floor, sweeps left in front of the strip, loops around the strip's LEFT end and enters
    the dark strain-relief collar coaxially at local (-0.170, 0, 0.015) from outside the
    body. It no longer passes through the strip body or the outlet modules."""
    mb = MB()
    # strip body 0.30 x 0.056 x 0.030, rounded ends
    body = rounded_rect_pts(0.0, 0.0, 0.300, 0.056, 0.012, n_corner=4)
    mb.prism_xy(body, 0.0, 0.030, M_OFFWHITE)
    # five outlets (raised rounded modules with dark slots + ground hole)
    for xi in (-0.100, -0.055, -0.010, 0.035, 0.080):
        mod = rounded_rect_pts(xi, 0.0, 0.034, 0.030, 0.0045, n_corner=3)
        mb.prism_xy(mod, 0.0295, 0.0314, M_OFFWHITE)
        for dx in (-0.0070, 0.0070):
            mb.box((xi + dx, 0.0015, 0.0314), (0.0030, 0.0115, 0.0007), M_DARK)
        mb.lathe([(0.0, 0.0), (0.0024, 0.0), (0.0024, 0.0005), (0.0, 0.0005)], M_DARK,
                 mx=Matrix.Translation((xi, -0.0085, 0.0311)), segs=12, smooth=False)
    # rocker switch + green surge LED
    mb.box((0.124, 0.0, 0.0318), (0.016, 0.026, 0.0038), M_DARK,
           rot=Matrix.Rotation(RAD(7.0), 3, 'Y'))
    mb.lathe([(0.0, 0.0), (0.0026, 0.0), (0.0026, 0.0022), (0.0, 0.0022)], M_LED,
             mx=Matrix.Translation((0.104, 0.013, 0.0296)), segs=16, smooth=True)
    # dark strain-relief collar at the strip's left end
    mb.lathe([(0.0, 0.0), (0.0064, 0.0), (0.0064, 0.016), (0.0048, 0.022), (0.0, 0.022)], M_DARK,
             mx=axis_pos_x(-0.170, 0.0, 0.015), segs=16, smooth=True, smooth_angle=40.0)
    # plug seated in the lower socket of SM_WallOutlet_Front_Teacher (world X -2.36)
    px = PLUG_LOCAL_X
    mb.box((px, 0.0325, 0.3275), (0.024, 0.022, 0.032), M_OFFWHITE)
    # cable control points (local): plug bottom -> wall drop -> floor sweep -> left-end loop
    # -> coaxial entry into the collar mouth at (-0.170, 0, 0.015), ending 1.4 cm inside it.
    ctrl = [
        (px, 0.026, 0.311),               # embedded 0.5 mm into the plug bottom
        (px, 0.024, 0.296),
        (px + 0.002, 0.020, 0.262),
        (px + 0.010, 0.012, 0.212),
        (px + 0.026, 0.000, 0.152),
        (px + 0.044, -0.018, 0.096),
        (px + 0.050, -0.040, 0.054),
        (px + 0.040, -0.066, 0.022),
        (px + 0.016, -0.086, 0.0065),
        (px - 0.020, -0.096, 0.0038),
        (-0.086, -0.098, 0.0038),
        (-0.118, -0.094, 0.0038),
        (-0.158, -0.080, 0.0038),
        (-0.190, -0.060, 0.0040),
        (-0.207, -0.036, 0.0052),
        (-0.210, -0.016, 0.0082),
        (-0.201, -0.003, 0.0120),
        (-0.186, 0.001, 0.0147),
        (-0.170, 0.000, 0.0150),          # collar mouth (enters along +x)
        (-0.156, 0.000, 0.0150),          # 14 mm inside the collar bore (hidden)
    ]
    cable = catmull_rom(ctrl, samples_per_segment=7)
    mb.tube(cable, 0.0034, M_DARK, segs=24, smooth=True, caps=True, smooth_angle=55.0)
    ob = bake("SM_PowerStrip_Cable", mb, (STRIP_ANCHOR_X, STRIP_ANCHOR_Y, 0.0))
    add_mods(ob, bevel=0.0012, wn=True, angle=40.0)
    return ob


# ================================================================ BUILD
print("BUILDING Classroom_Details under 02_Set_Dressing ...")
OUTLETS = [
    ("SM_WallOutlet_Front_Teacher", (-2.36, 3.25, 0.35), 0.0),
    ("SM_WallOutlet_Front_Right", (2.55, 3.25, 0.35), 0.0),
    ("SM_WallOutlet_Back_Right", (1.85, -3.25, 0.35), 180.0),
    ("SM_WallOutlet_Back_Left", (-1.40, -3.25, 0.35), 180.0),
    ("SM_WallOutlet_Left_Window", (-4.25, 0.755, 0.35), 90.0),
    ("SM_WallOutlet_Right_Back", (4.25, -1.55, 0.35), -90.0),
]
for nm, loc, rz in OUTLETS:
    make_outlet(nm, loc, rz)
make_ac_unit()
make_light_switch()
for i, (ya, yb) in enumerate(((-2.84, -1.69), (-1.33, -0.18), (0.18, 1.33), (1.69, 2.84)), 1):
    make_baseboard_trim(i, ya, yb)
make_fire_extinguisher()
make_coat_hooks()
make_power_strip_cable()
bpy.context.view_layer.update()


# ================================================================ VALIDATION
def wbbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


def aabb_overlap(a, b, tol=2e-4):
    return all(a[0][i] < b[1][i] - tol and a[1][i] > b[0][i] + tol for i in range(3))


boxes = {o.name: wbbox(o) for o in MADE}
existing = [o for o in bpy.data.objects if o.type == "MESH" and o not in MADE]
print("VALIDATION: bounds, wall/floor contact, collisions ...")
for o in MADE:
    mn, mx = boxes[o.name]
    if tuple(round(v, 6) for v in o.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in o.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + o.name)
    if o.name.startswith("SM_WallOutlet_"):
        if o.name in ("SM_WallOutlet_Front_Teacher", "SM_WallOutlet_Front_Right"):
            if abs(mx.y - 3.25) > 1e-4: raise RuntimeError(o.name + " not flush on front wall")
        elif o.name.startswith("SM_WallOutlet_Back_"):
            if abs(mn.y + 3.25) > 1e-4: raise RuntimeError(o.name + " not flush on back wall")
        elif o.name.startswith("SM_WallOutlet_Left_"):
            if abs(mn.x + 4.25) > 1e-4: raise RuntimeError(o.name + " not flush on left wall")
        elif o.name.startswith("SM_WallOutlet_Right_"):
            if abs(mx.x - 4.25) > 1e-4: raise RuntimeError(o.name + " not flush on right wall")
        if abs((mn.z + mx.z) * 0.5 - 0.35) > 0.002: raise RuntimeError(o.name + " centre not near Z 0.35")
    elif o.name == "SM_LightSwitch":
        if abs(mx.x - 4.25) > 1e-4: raise RuntimeError("Light switch not flush on right wall")
        if abs((mn.z + mx.z) * 0.5 - 1.20) > 0.002: raise RuntimeError("Light switch not near Z 1.20")
    elif o.name == "SM_AC_Unit":
        if abs(mx.x - 4.25) > 1e-4 or abs(mn.z) > 1e-4: raise RuntimeError("AC unit not flush on wall/floor")
        if not (mx.y < -2.45 and mn.y > -3.25): raise RuntimeError("AC unit out of back-right corner zone")
    elif o.name.startswith("SM_Baseboard_Trim_"):
        if abs(mn.x + 4.25) > 1e-4 or abs(mn.z) > 1e-4 or abs(mx.z - 0.13) > 1e-4:
            raise RuntimeError(o.name + " not flush at floor/left wall")
    elif o.name == "SM_FireExtinguisher":
        if abs(mx.y - 3.25) > 1e-4: raise RuntimeError("Fire extinguisher not flush on front wall")
        if mn.z < 0.30: raise RuntimeError("Fire extinguisher too low")
    elif o.name == "SM_CoatHooks":
        if abs(mn.y + 3.25) > 1e-4: raise RuntimeError("Coat hooks not flush on back wall")
        if mn.z < 1.50: raise RuntimeError("Coat hooks too low")
    elif o.name == "SM_PowerStrip_Cable":
        if abs(mn.z) > 1e-4: raise RuntimeError("Power strip not resting on floor")
        if mn.x < -4.10 - 1e-4: raise RuntimeError("Power strip out of room")
    print("  %-28s bbox X %7.4f..%7.4f  Y %7.4f..%7.4f  Z %6.4f..%6.4f"
          % (o.name, mn.x, mx.x, mn.y, mx.y, mn.z, mx.z))

allow_new = {frozenset(("SM_PowerStrip_Cable", "SM_WallOutlet_Front_Teacher"))}
skip_existing = {("SM_AC_Unit", "ENV_Baseboard_Right"), ("SM_AC_Unit", "ENV_Wall_Right"),
                 ("SM_PowerStrip_Cable", "ENV_Baseboard_Front"), ("SM_PowerStrip_Cable", "ENV_Wall_Front")}
names = [o.name for o in MADE]
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        if frozenset((a, b)) in allow_new:
            continue
        if aabb_overlap(boxes[a], boxes[b]):
            raise RuntimeError("New objects overlap: %s / %s" % (a, b))
# Stage-9 atmosphere objects (added after this script in the build) enclose the room by
# design, so ignore them when this script is re-run on the finished scene.
atmo_skip = {"SM_Volumetric_Domain", "SM_DustMotes"}
for ex in existing:
    if ex.name in atmo_skip:
        continue
    emn, emx = wbbox(ex)
    for nm in names:
        if (nm, ex.name) in skip_existing:
            continue
        if aabb_overlap(boxes[nm], (emn, emx)):
            raise RuntimeError("%s overlaps existing mesh %s" % (nm, ex.name))

# vertex-level clearance for the two intentionally notched/near-wall objects
ac = bpy.data.objects["SM_AC_Unit"]
for v in ac.data.vertices:
    w = ac.matrix_world @ v.co
    if w.x > 4.25 + 1e-4:
        raise RuntimeError("AC unit passes through the right wall (x %.4f)" % w.x)
    if w.z < 0.1290 and w.x > 4.228 + 5e-4:
        raise RuntimeError("AC plinth enters the right baseboard (x %.4f at z %.4f)" % (w.x, w.z))
    if w.z > 0.1310 and w.x > 4.25 + 1e-4:
        raise RuntimeError("AC cabinet passes wall")
ps = bpy.data.objects["SM_PowerStrip_Cable"]
for v in ps.data.vertices:
    w = ps.matrix_world @ v.co
    if w.y > 3.25 + 1e-4:
        raise RuntimeError("Power strip passes through the front wall (y %.4f)" % w.y)
    if w.z < 0.1350 and w.y > 3.228 - 2e-4:
        raise RuntimeError("Power strip/cable enters the front baseboard (y %.4f at z %.4f)" % (w.y, w.z))
    if w.x < -2.58 - 1e-4:
        raise RuntimeError("Power strip/cable enters the teacher desk footprint (x %.4f)" % w.x)
# extinguisher sign label: packed sRGB texture, UVMap present, material assigned to front arc, upright UVs
ext = bpy.data.objects["SM_FireExtinguisher"]
if EXT_IMG.packed_file is None or EXT_IMG.colorspace_settings.name != "sRGB":
    raise RuntimeError("Fire extinguisher label image not packed sRGB")
if ext.data.uv_layers.get("UVMap") is None:
    raise RuntimeError("SM_FireExtinguisher has no UVMap")
if "M_FireExtinguisher_Label" not in [m.name for m in ext.data.materials]:
    raise RuntimeError("SM_FireExtinguisher is missing M_FireExtinguisher_Label")
me = ext.data
uvd = me.uv_layers["UVMap"].data
mi_lab = [m.name for m in me.materials].index("M_FireExtinguisher_Label")
lab_faces = [p for p in me.polygons if p.material_index == mi_lab]
if len(lab_faces) == 0:
    raise RuntimeError("SM_FireExtinguisher label faces missing")
_W = float(EXT_SIZE[0])
white_uv = (8.0 / _W, 1.0 - 8.0 / _W)
u_lo, u_hi = 519.0 / _W, 1252.0 / _W
v_lo, v_hi = 1.0 - 1739.0 / _W, 1.0 - 32.0 / _W
z0, z1 = 0.782, 1.048
tex_uvs = []
for p in lab_faces:
    for li in p.loop_indices:
        uv = uvd[li].uv
        if not (abs(uv[0] - white_uv[0]) < 1e-6 and abs(uv[1] - white_uv[1]) < 1e-6):
            tex_uvs.append((uv[0], uv[1], me.vertices[me.loops[li].vertex_index].co.z))
if not tex_uvs:
    raise RuntimeError("SM_FireExtinguisher label has no texture-mapped outer faces")
if min(t[0] for t in tex_uvs) < u_lo - 1e-5 or max(t[0] for t in tex_uvs) > u_hi + 1e-5:
    raise RuntimeError("SM_FireExtinguisher label U outside crop")
if min(t[1] for t in tex_uvs) < v_lo - 1e-5 or max(t[1] for t in tex_uvs) > v_hi + 1e-5:
    raise RuntimeError("SM_FireExtinguisher label V outside crop")
v_at_top = [t[1] for t in tex_uvs if t[2] > z1 - 1e-4]
v_at_bot = [t[1] for t in tex_uvs if t[2] < z0 + 1e-4]
if not (abs(min(v_at_top) - v_hi) < 1e-5 and abs(min(v_at_bot) - v_lo) < 1e-5):
    raise RuntimeError("SM_FireExtinguisher label is flipped or offset vertically")
print("  EXTINGUISHER LABEL: %d texture-mapped loops, U %.4f..%.4f, V %.4f..%.4f (upright: top Z %.3f -> V %.4f), %s %s packed=%s path=%s"
      % (len(tex_uvs), min(t[0] for t in tex_uvs), max(t[0] for t in tex_uvs),
         min(t[1] for t in tex_uvs), max(t[1] for t in tex_uvs), z1, v_hi,
         EXT_IMG.name, tuple(int(v) for v in EXT_IMG.size), EXT_IMG.packed_file is not None, EXT_IMG.filepath))
print("  AC clearances: cabinet max X %.4f vs wall 4.25; low-Z (plinth) max X %.4f vs baseboard front 4.228"
      % (max((ac.matrix_world @ v.co).x for v in ac.data.vertices),
         max((ac.matrix_world @ v.co).x for v in ac.data.vertices if (ac.matrix_world @ v.co).z < 0.129)))
lo = [(ps.matrix_world @ v.co) for v in ps.data.vertices]
print("  POWER STRIP clearances: low-Z max Y %.4f vs baseboard front 3.228; overall min X %.4f vs desk edge -2.58; plug max Y %.4f (wall 3.25)"
      % (max(w.y for w in lo if w.z < 0.135), min(w.x for w in lo), max(w.y for w in lo)))
print("VALIDATION PASSED: flush wall/floor contact, bounds and zero unintended overlaps (plug-in-outlet / baseboard notch checks allowed).")

# Stage 17: keep the grain-aligned WoodUV projection on the rebuilt wooden objects (baseboard
# trim infills + coat-hook rail); re-running this script on the finished scene used to drop
# the layer that 28 added earlier.
print("WOOD UV (Stage 17): refreshing WoodUV on the rebuilt baseboard trims and coat-hook rail")
wood_uv.build_wood_uvs()
# Stage 17: keep the Stage-9 polish on the plastic/metal/label materials this script creates
# (script 26 adds the same nodes in a clean build; it skips the materials when present).
_pol = pbr_polish.polish_materials(
    rough_names=("M_Metal_Red", "M_Plastic_Dark", "M_Plastic_LightGray", "M_Plastic_OffWhite",
                 "M_FireExtinguisher_Label"),
    paper_names=("M_FireExtinguisher_Label",))
print("PBR POLISH (Stage 17): roughness variation added %s | paper bump added %s"
      % (_pol["rough"], _pol["paper"]))

# ---------------------------------------------------------------- report
print("CLASSROOM DETAILS (%d objects in %s / %s):" % (len(MADE), sd_parent.name, COL_NAME))
tv = tp = tt = 0
for o in MADE:
    me = o.data
    nv, np, nt = len(me.vertices), len(me.polygons), sum(len(p.vertices) - 2 for p in me.polygons)
    tv += nv; tp += np; tt += nt
    print("  %-28s | loc (%7.3f, %7.3f, %6.3f) | v %4d p %4d t %5d | mods %-14s | mats %s"
          % (o.name, o.location.x, o.location.y, o.location.z, nv, np, nt,
             ",".join(m.type for m in o.modifiers), [m.name for m in me.materials]))
print("  NEW DETAILS GEOMETRY TOTAL: %d verts / %d polys / %d tris" % (tv, tp, tt))
print("TOTAL OBJECTS / MESHES / MATERIALS / CAMERAS / TEX IMAGES: %d / %d / %d / %d / %d"
      % (len(bpy.data.objects), sum(1 for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.materials),
         sum(1 for o in bpy.data.objects if o.type == "CAMERA"), sum(1 for i in bpy.data.images if i.name.startswith("TEX_"))))
