"""
20_blackboard_texture.py -- swaps the chalkboard main surface texture to the supplied
"PHOTOSYNTHESIS" chalk-art image.

Target: ENV_Chalkboard_Slate (3.6 x 0.028 x 1.5 m box on the front wall, front face at
Y = 3.222 facing the room) and its material M_ENV_Slate_Chalkboard (reused, same
datablock/name so every existing reference and material count is unchanged).

Texture:
  textures/blackboard_photosynthesis.webp  3061 x 1312 WebP, downloaded from
  https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_000659_2ae51afd-be44-46ca-b192-e693154ec14b.7784f50ff5fb8957f81a83b1c87144328f552d73f8e9a66a5ad1602754c39baf.png
  (chalkboard "PHOTOSYNTHESIS" diagram: Sunlight, leaf cutaway, chlorophyll, stomata,
  CO2 / H2O / Glucose / O2 labels, "How it works" list and the balanced equation).
  Stored as the packed sRGB datablock TEX_Chalkboard_Photosynthesis with the relative path
  //../textures/blackboard_photosynthesis.webp.

What it changes (idempotent):
  1. ENV_Chalkboard_Slate gets a UVMap layer (it had none): the front (-Y) face spans
     u 0..1 across the 3.6 m width and a centred vertical slice v 0.0139..0.9861 of the
     source (cover fit: the 3061:1312 image drawn 3.6 m wide would be 1.543 m tall, so the
     top/bottom 1.4 % each are cropped -- no stretching).  All other faces (edges / back,
     hidden by the oak frame and wall) sample a dark corner patch.
  2. Material M_ENV_Slate_Chalkboard is rebuilt around the image while keeping the
     procedural slate character for sheen:
       UVMap -> ShaderNodeTexImage ("Chalkboard Image", sRGB, Cubic, EXTEND) -> Base Color
       Texture Coordinate (Object) -> Mapping -> Noise -> Map Range 0.42..0.78 -> Roughness
       0.55..0.78; a second Noise (scale 120) -> Bump (strength 0.10, distance 0.0008) ->
       Normal; Specular IOR Level 0.32, Metallic 0, Coat 0.
  Geometry, object transform, lights, camera and every other material are untouched.
"""
import bpy
import os

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")

slate = bpy.data.objects.get("ENV_Chalkboard_Slate")
if slate is None or slate.type != "MESH":
    raise RuntimeError("ENV_Chalkboard_Slate missing; run 01_environment.py first")
mat = bpy.data.materials.get("M_ENV_Slate_Chalkboard")
if mat is None:
    raise RuntimeError("M_ENV_Slate_Chalkboard missing; run 03_materials_world_lights_retune.py first")

IMG_NAME = "TEX_Chalkboard_Photosynthesis"
SRC_FILE = "blackboard_photosynthesis.webp"
src = os.path.join(TEX_DIR, SRC_FILE)
if not os.path.isfile(src):
    raise FileNotFoundError("Blackboard texture missing: " + src)

# ---------------------------------------------------------------- clear old image / rebuild material shell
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
pw, ph = int(img.size[0]), int(img.size[1])
if (pw, ph) != (3061, 1312):
    raise RuntimeError("Unexpected blackboard texture size: %sx%s (expected 3061x1312)" % (pw, ph))
img.pack()
REL = "//../textures/" + SRC_FILE
img.filepath = REL
img.filepath_raw = REL
if img.packed_file is None:
    raise RuntimeError("Blackboard image failed to pack")

# ---------------------------------------------------------------- UVs on the slate mesh
me = slate.data
nx = [v.co.x for v in me.vertices]
nz = [v.co.z for v in me.vertices]
xmin, xmax = min(nx), max(nx)
zmin, zmax = min(nz), max(nz)
target_aspect = (xmax - xmin) / (zmax - zmin)      # 3.6 / 1.5 = 2.4
src_aspect = pw / float(ph)                        # 3061 / 1312 = 2.3333
uvl = me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")
me.uv_layers.active = uvl
uvl.active_render = True
front_faces = 0
for poly in me.polygons:
    front = poly.normal.y < -0.5
    if front:
        front_faces += 1
    for li in poly.loop_indices:
        if front:
            v = me.vertices[me.loops[li].vertex_index].co
            u = (v.x - xmin) / (xmax - xmin)
            v_raw = (v.z - zmin) / (zmax - zmin)
            if src_aspect > target_aspect:
                # source wider than slate: crop left/right equally, full height
                vis = target_aspect / src_aspect
                u = 0.5 + (u - 0.5) * vis
            else:
                # source narrower than slate: crop top/bottom equally, full width
                vis = src_aspect / target_aspect
                v_raw = 0.5 + (v_raw - 0.5) * vis
            uvl.data[li].uv = (u, v_raw)
        else:
            # hidden edges / back: plain dark corner patch
            uvl.data[li].uv = (0.03, 0.04)
me.update()
if front_faces != 1:
    raise RuntimeError("Expected exactly one front (-Y) slate face, found %d" % front_faces)

# ---------------------------------------------------------------- rebuild M_ENV_Slate_Chalkboard
out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (620, 40)
bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (300, 40)
nt.links.new(bsdf.outputs[0], out.inputs["Surface"])

uvn = nt.nodes.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-860, 220)
tex = nt.nodes.new("ShaderNodeTexImage")
tex.name = "Chalkboard Image"; tex.label = "Photosynthesis Chalkboard (sRGB)"
tex.image = img
tex.interpolation = "Cubic"
tex.extension = "EXTEND"
tex.location = (-560, 220)
nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])

# slate sheen variation + micro bump (kept from the original procedural material)
coord = nt.nodes.new("ShaderNodeTexCoord"); coord.location = (-860, -180)
mapping = nt.nodes.new("ShaderNodeMapping"); mapping.vector_type = "POINT"; mapping.location = (-660, -180)
mapping.inputs["Scale"].default_value = (0.9, 1.0, 4.5)
nt.links.new(coord.outputs["Object"], mapping.inputs["Vector"])
noise = nt.nodes.new("ShaderNodeTexNoise"); noise.location = (-440, -180)
noise.inputs["Scale"].default_value = 1.5
noise.inputs["Detail"].default_value = 6.0
noise.inputs["Roughness"].default_value = 0.62
noise.inputs["Distortion"].default_value = 0.9
nt.links.new(mapping.outputs["Vector"], noise.inputs["Vector"])
rrange = nt.nodes.new("ShaderNodeMapRange"); rrange.location = (-200, -180)
rrange.inputs["From Min"].default_value = 0.42
rrange.inputs["From Max"].default_value = 0.78
rrange.inputs["To Min"].default_value = 0.55
rrange.inputs["To Max"].default_value = 0.78
nt.links.new(noise.outputs["Factor"], rrange.inputs["Value"])
nt.links.new(rrange.outputs["Result"], bsdf.inputs["Roughness"])

micro = nt.nodes.new("ShaderNodeTexNoise"); micro.location = (-440, -480)
micro.inputs["Scale"].default_value = 120.0
micro.inputs["Detail"].default_value = 4.0
micro.inputs["Roughness"].default_value = 0.6
micro.inputs["Distortion"].default_value = 0.0
nt.links.new(coord.outputs["Object"], micro.inputs["Vector"])
bump = nt.nodes.new("ShaderNodeBump"); bump.location = (-160, -480)
bump.inputs["Strength"].default_value = 0.10
bump.inputs["Distance"].default_value = 0.0008
nt.links.new(micro.outputs["Factor"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

bsdf.inputs["Specular IOR Level"].default_value = 0.32
bsdf.inputs["Metallic"].default_value = 0.0
if "Coat Weight" in bsdf.inputs:
    bsdf.inputs["Coat Weight"].default_value = 0.0
mat.diffuse_color = (0.055, 0.065, 0.07, 1.0)
mat.roughness = 0.66

me.materials.clear()
me.materials.append(mat)

# ---------------------------------------------------------------- validation
if not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color" for l in nt.links):
    raise RuntimeError("Chalkboard TEX_IMAGE not linked to Base Color")
if tex.image.colorspace_settings.name != "sRGB" or tex.image.packed_file is None:
    raise RuntimeError("Chalkboard image not packed/sRGB")
if slate.material_slots[0].material != mat:
    raise RuntimeError("ENV_Chalkboard_Slate is not using M_ENV_Slate_Chalkboard")
if uvl.name != "UVMap":
    raise RuntimeError("Slate UV layer is not named UVMap")
uvs = [tuple(round(c, 5) for c in uvl.data[li].uv) for li in me.polygons[3].loop_indices]
print("BLACKBOARD TEXTURE -- %s | %s" % (slate.name, mat.name))
print("  texture %s | %dx%d px | aspect %.4f (slate %.4f) | packed %s | path %s"
      % (SRC_FILE, pw, ph, src_aspect, target_aspect, img.packed_file is not None, img.filepath))
print("  UVMap front-face UVs:", uvs, "| hidden faces -> dark corner (0.03, 0.04)")
print("  material chain: UVMap -> TEX_IMAGE (%s, %s, %s) -> Base Color | Roughness %.2f | Specular %.2f"
      % (tex.image.name, tex.image.colorspace_settings.name, tex.interpolation, mat.roughness,
         bsdf.inputs["Specular IOR Level"].default_value))
print("  slate material slots:", [s.material.name if s.material else None for s in slate.material_slots],
      "| UV layers:", [u.name for u in me.uv_layers])
print("  CAM_Blackboard rig present:", bpy.data.objects.get("CAM_Blackboard") is not None,
      "| CAM_Chalkboard texture image users:", img.users)
print("TOTAL OBJECTS / MATERIALS / TEX IMAGES:", len(bpy.data.objects), "/", len(bpy.data.materials), "/",
      sum(1 for i in bpy.data.images if i.name.startswith("TEX_")))
