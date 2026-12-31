"""
34_open_notebook_texture.py -- Stage 15: apply the supplied open-notebook "PHOTOSYNTHESIS"
spread texture to all open student notebooks.

In this scene the open student notebooks are the five open books `SM_SD_Textbook_01` ..
`SM_SD_Textbook_05` on the student desks (built by `09_set_dressing.py` in the
`SD_Textbooks` collection; the closed `SM_SD_Notebook_01..09` and the teacher-desk spiral
`SM_Notebook_01` are not open and are left untouched).

Texture:
  textures/open_notebook_photosynthesis.webp -- 2720 x 1530 WebP (299,064 B), downloaded from
  https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_035603_096720cf-d709-454d-b12f-0b652bd80b94.8b5549559cacfd3d7fffc67ac94740fd6355a6f7f10c59b5780c2f6c7ffdee1b.png
  (an open two-page notebook spread: "PHOTOSYNTHESIS" title, leaf anatomy, chloroplast,
  light-dependent reactions, Calvin cycle, rate graphs and a summary box, with a centre
  binding). Stored as the packed sRGB datablock `TEX_OpenNotebook_Photosynthesis` with the
  relative path `//../textures/open_notebook_photosynthesis.webp`.

What it changes (idempotent; no vertex, transform, modifier or object changes):
  1. Adds a new UV layer `OpenNotebookUV` to the five open-textbook meshes and maps the six
     top page faces of each book (the +Z top faces of its left/right page stacks) onto the
     paper interior of the texture (crop u 0.045..0.957, image v 0.045..0.950 in Blender UV,
     i.e. rows 0.050..0.955 from the top -- inside the photographed pages' rounded corners).
     The crop is aspect-preserving, fitted to the open page width (0.292 m x 0.16299 m,
     aspect 1.7915), centred front-to-back: the remaining near/far page bands (the outer
     0.0295 m at each edge of the 0.222 m page depth) keep the cream paper colour.
  2. Adds the material `M_SD_OpenNotebook_Pages` (91st material): UV Map `OpenNotebookUV` ->
     Image Texture (sRGB, Cubic, EXTEND) -> MixRGB (masked to the fitted image rectangle,
     cream colour (0.886, 0.869, 0.764) outside it) -> Principled Base Color; roughness
     driven by Object coords -> Noise (scale 22) -> Map Range 0.35..0.65 -> 0.70..0.82
     (the Stage-9 LD_Rough* paper pattern); Specular IOR Level 0.5, Metallic 0, Coat 0.
     The cream bands use the paper colour sampled from the texture (sRGB ~242, 240, 226).
  3. Assigns that material (4th slot) to those 30 top page faces (6 per book); every other
     face keeps its existing cover / cream paper / spine material. The 48 faces, 64 verts,
     object transforms, bevel/weighted-normal modifiers and 5 textbook placements are
     unchanged.
"""
import bpy
import math
import os
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")

IMG_NAME = "TEX_OpenNotebook_Photosynthesis"
MAT_NAME = "M_SD_OpenNotebook_Pages"
UV_NAME = "OpenNotebookUV"
SRC_FILE = "open_notebook_photosynthesis.webp"
PAPER_MAT = "M_SD_Paper_Cream"

# Texture paper interior (fractions of the 2720 x 1530 image, rows measured from the top).
CROP_U0, CROP_U1 = 0.045, 0.957
CROP_ROW0, CROP_ROW1 = 0.050, 0.955
V_BOT = 1.0 - CROP_ROW1     # 0.045  (Blender UV, bottom)
V_TOP = 1.0 - CROP_ROW0     # 0.950  (Blender UV, top)

# Cream paper colour matched to the texture's page paper (linear RGB).
BAND_COLOR = (0.886, 0.869, 0.764, 1.0)

TARGETS = ["SM_SD_Textbook_%02d" % i for i in range(1, 6)]
EXPECTED_TOP_FACES = 6      # 3 page-stack boxes per side x 2 sides

src = os.path.join(TEX_DIR, SRC_FILE)
if not os.path.isfile(src):
    raise FileNotFoundError("Open-notebook texture missing: " + src)

paper_mat = bpy.data.materials.get(PAPER_MAT)
if paper_mat is None:
    raise RuntimeError("%s missing; run 09_set_dressing.py first" % PAPER_MAT)

objs = []
for name in TARGETS:
    ob = bpy.data.objects.get(name)
    if ob is None or ob.type != "MESH":
        raise RuntimeError("%s missing; run 09_set_dressing.py first" % name)
    objs.append(ob)

# ---------------------------------------------------------------- material shell
mat = bpy.data.materials.get(MAT_NAME)
if mat is None:
    mat = bpy.data.materials.new(MAT_NAME)
mat.use_nodes = True
nt = mat.node_tree
nt.nodes.clear()

old = bpy.data.images.get(IMG_NAME)
if old is not None:
    for m in bpy.data.materials:
        if m.node_tree is not None:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image is old:
                    n.image = None
    if old.users == 0:
        bpy.data.images.remove(old)

# ---------------------------------------------------------------- load + pack texture
img = bpy.data.images.load(src, check_existing=False)
img.name = IMG_NAME
img.colorspace_settings.name = "sRGB"
iw, ih = int(img.size[0]), int(img.size[1])
if (iw, ih) != (2720, 1530):
    raise RuntimeError("Unexpected open-notebook texture size: %sx%s (expected 2720x1530)" % (iw, ih))
img.pack()
REL = "//../textures/" + SRC_FILE
img.filepath = REL
img.filepath_raw = REL
if img.packed_file is None:
    raise RuntimeError("Open-notebook image failed to pack")

crop_w_px = (CROP_U1 - CROP_U0) * iw
crop_h_px = (CROP_ROW1 - CROP_ROW0) * ih
SRC_ASPECT = crop_w_px / crop_h_px        # 1.7915

# ---------------------------------------------------------------- build material
out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (720, 40)
bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (360, 40)
bsdf.inputs["Specular IOR Level"].default_value = 0.5
bsdf.inputs["Metallic"].default_value = 0.0
bsdf.inputs["Coat Weight"].default_value = 0.0
nt.links.new(bsdf.outputs[0], out.inputs["Surface"])

uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = UV_NAME; uvn.location = (-900, 260)
uvn.name = "OpenNotebook UV"
tex = nt.nodes.new("ShaderNodeTexImage")
tex.name = "OpenNotebook Image"
tex.label = "Open Notebook Spread (sRGB)"
tex.image = img
tex.interpolation = "Cubic"
tex.extension = "EXTEND"
tex.location = (-640, 260)
nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])

# vertical mask: 1 inside [V_BOT, V_TOP] (fitted image), 0 on the cream bands
sep = nt.nodes.new("ShaderNodeSeparateXYZ"); sep.location = (-640, -60)
sep.name = "Band Mask Split"
nt.links.new(uvn.outputs["UV"], sep.inputs["Vector"])
gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.location = (-440, -40)
gt.name = "Inside V Bottom"
gt.inputs[1].default_value = V_BOT
nt.links.new(sep.outputs["Y"], gt.inputs[0])
lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.location = (-440, -190)
lt.name = "Inside V Top"
lt.inputs[1].default_value = V_TOP
nt.links.new(sep.outputs["Y"], lt.inputs[0])
mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.location = (-240, -110)
mul.name = "Image Mask"
nt.links.new(gt.outputs[0], mul.inputs[0])
nt.links.new(lt.outputs[0], mul.inputs[1])

mix = nt.nodes.new("ShaderNodeMixRGB")
mix.blend_type = "MIX"
mix.use_clamp = True
mix.location = (60, 180)
mix.name = "Paper Bands vs Spread"
mix.inputs["Color1"].default_value = BAND_COLOR
mix.inputs["Color2"].default_value = (1.0, 1.0, 1.0, 1.0)
nt.links.new(mul.outputs[0], mix.inputs["Fac"])
nt.links.new(tex.outputs["Color"], mix.inputs["Color2"])
nt.links.new(mix.outputs["Color"], bsdf.inputs["Base Color"])

# Stage-9 paper roughness pattern: Object coords -> Noise -> Map Range -> Roughness
tc = nt.nodes.new("ShaderNodeTexCoord"); tc.location = (-900, -380); tc.name = "LD_RoughCoord"
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-680, -380); nz.name = "LD_RoughNoise"
nz.inputs["Scale"].default_value = 22.0
nz.inputs["Detail"].default_value = 2.0
nz.inputs["Roughness"].default_value = 0.5
mr = nt.nodes.new("ShaderNodeMapRange"); mr.location = (-440, -380); mr.name = "LD_RoughMap"
mr.clamp = True
mr.inputs["From Min"].default_value = 0.35
mr.inputs["From Max"].default_value = 0.65
mr.inputs["To Min"].default_value = 0.70
mr.inputs["To Max"].default_value = 0.82
nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
nt.links.new(nz.outputs[0], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

# ---------------------------------------------------------------- UVs + material assignment
total_faces = 0
report = []
for ob in objs:
    me = ob.data
    mats = list(me.materials)
    if paper_mat not in mats:
        raise RuntimeError("%s has no %s slot" % (ob.name, PAPER_MAT))
    paper_idx = mats.index(paper_mat)
    if mat in mats:
        new_idx = mats.index(mat)
    else:
        me.materials.append(mat)
        new_idx = len(me.materials) - 1
    uvl = me.uv_layers.get(UV_NAME) or me.uv_layers.new(name=UV_NAME)
    me.uv_layers.active = uvl
    uvl.active_render = True

    # page rectangle from the +Z top faces of the paper stacks. Each book's yaw is
    # baked into its mesh vertices (object rotation is 0), so build the page frame from
    # the two topmost page tops: u = left page -> right page, v = away from the student
    # (+y world side, the side facing the chalkboard).
    top = [p for p in me.polygons if p.material_index in (paper_idx, new_idx) and p.normal.z > 0.99]
    if len(top) != EXPECTED_TOP_FACES:
        raise RuntimeError("%s: expected %d top page faces, found %d" % (ob.name, EXPECTED_TOP_FACES, len(top)))
    zmax = max(p.center.z for p in top)
    upper = [p for p in top if abs(p.center.z - zmax) < 1e-5]
    if len(upper) != 2:
        raise RuntimeError("%s: expected 2 topmost page faces, found %d" % (ob.name, len(upper)))
    d = upper[1].center - upper[0].center
    u_axis = Vector((d.x, d.y, 0.0)).normalized()
    if u_axis.x < 0.0:
        u_axis = -u_axis
    v_axis = Vector((-u_axis.y, u_axis.x, 0.0))        # 90 deg CCW -> points to +y (far side)
    if v_axis.y < 0.0:
        raise RuntimeError("%s: unexpected page orientation (v axis %s)" % (ob.name, tuple(v_axis)))
    coords = [me.vertices[me.loops[li].vertex_index].co for p in top for li in p.loop_indices]
    pus = [c.x * u_axis.x + c.y * u_axis.y for c in coords]
    pvs = [c.x * v_axis.x + c.y * v_axis.y for c in coords]
    umin, umax, vmin, vmax = min(pus), max(pus), min(pvs), max(pvs)
    page_w = umax - umin
    page_d = vmax - vmin
    v_mid = 0.5 * (vmin + vmax)
    disp_h = page_w / SRC_ASPECT                      # fitted image depth on the page
    yaw_deg = math.degrees(math.atan2(u_axis.y, u_axis.x))

    for p in top:
        p.material_index = new_idx
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            pu = co.x * u_axis.x + co.y * u_axis.y
            pv = co.x * v_axis.x + co.y * v_axis.y
            u = CROP_U0 + (pu - umin) / page_w * (CROP_U1 - CROP_U0)
            v = 0.5 * (V_BOT + V_TOP) + (pv - v_mid) / disp_h * (V_TOP - V_BOT)
            uvl.data[li].uv = (u, v)
    me.update()
    total_faces += len(top)
    report.append("%s: yaw %.2f deg, page %.4f x %.4f m, image %.4f m deep, bands %.4f m each, UVs u %.4f..%.4f v %.4f..%.4f, top faces -> slot %d (%s)"
                  % (ob.name, yaw_deg, page_w, page_d, disp_h, 0.5 * (page_d - disp_h), CROP_U0, CROP_U1, V_BOT, V_TOP, new_idx, MAT_NAME))

# ---------------------------------------------------------------- report
print("OPEN NOTEBOOK TEXTURE: %s %dx%d packed=%s path=%s" % (IMG_NAME, iw, ih, img.packed_file is not None, img.filepath))
print("OPEN NOTEBOOK TEXTURE: material %s (users %d), UV layer %s, crop u %.3f..%.3f v %.3f..%.3f (aspect %.4f), band colour %s"
      % (MAT_NAME, mat.users, UV_NAME, CROP_U0, CROP_U1, V_BOT, V_TOP, SRC_ASPECT, BAND_COLOR[:3]))
for r in report:
    print("OPEN NOTEBOOK TEXTURE:", r)
print("OPEN NOTEBOOK TEXTURE DONE: %d open student notebooks textured, %d top page faces assigned; 48 faces / 64 verts per book unchanged"
      % (len(objs), total_faces))
