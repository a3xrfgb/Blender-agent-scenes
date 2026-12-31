"""
35_wall_plaster_texture.py -- Stage 18: real 4K painted-plaster wall texture on all four walls.

Replaces the procedural beige plaster of M_ENV_Plaster_Wall (used by every classroom wall
box) with Poly Haven's free 4K CC0 scanned texture "Beige Wall 001" (beige_wall_001) by
Dimitrios Savva (photography) and Rico Cilliers (processing), found with the Chrome MCP
browser on https://polyhaven.com/textures/concrete/plaster-stucco (credits.md §14):

  textures/Wall/beige_wall_001/beige_wall_001_diff_4k.jpg   4096x4096 sRGB   -> TEX_Wall_BeigeWall001_Color
  textures/Wall/beige_wall_001/beige_wall_001_nor_gl_4k.jpg 4096x4096 Non-Color -> TEX_Wall_BeigeWall001_Normal
  textures/Wall/beige_wall_001/beige_wall_001_rough_4k.jpg 4096x4096 Non-Color -> TEX_Wall_BeigeWall001_Roughness

What it does (idempotent, geometry untouched):
  1. Loads, checks (4096x4096) and packs the three 4K maps with relative paths
     //../textures/Wall/beige_wall_001/... (packed bytes equal the files on disk).
  2. Adds/refreshes the per-face world-space planar "WallUV" layer (metres) on every mesh
     that uses M_ENV_Plaster_Wall - the back, front, right and left (5 piers + 4 lintels +
     4 sills) wall boxes, 16 room wall meshes total, plus the hallway diorama's wall faces
     in ENV_Door_Exterior (17 users). UVs are projected in world coordinates (U/V along
     the wall plane, dominant normal axis per face) so the plaster pattern is continuous
     across all pieces of one wall and across the 4 sides; the mapping node divides by the
     texture's real 3.0 m tile size (one repeat = 3.0 x 3.0 m).
  3. Rebuilds M_ENV_Plaster_Wall around one Principled BSDF:
       UV Map (WallUV) -> Mapping (scale 1/3.0) -> Image Texture Color (sRGB, Linear, Repeat)
         -> HSV (saturation/value matched to the Stage-9 wall palette) -> optional tint
         -> Base Color
       -> Image Texture Normal GL (Non-Color) -> Normal Map (tangent, WallUV, strength 0.55) -> Normal
       -> Image Texture Roughness (Non-Color) -> Map Range (0.43-0.90 -> 0.62-0.90) -> Roughness
     Other Principled settings (Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat 0, Sheen 0)
     are preserved. The old procedural Noise/ColorRamp/Bump nodes are replaced (Bump nodes
     28 -> 27). No Stage-9 roughness-variation chain is added on top because the scanned
     Roughness map + Map Range already drive roughness.

Run after 01 (walls exist) and 26/28 (lookdev/wood passes). Stage 18 adds it as the
24th and last BUILD_SCRIPTS entry (after 34), so the saved render settings, open-notebook
spread, camera passes and Stage-9 wood polish are already in place.
"""
import bpy
import os

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures", "Wall", "beige_wall_001")
REL_BASE = "//../textures/Wall/beige_wall_001"
MAT_NAME = "M_ENV_Plaster_Wall"
UV_LAYER = "WallUV"
TILE_M = 3.0
EXPECT_SIZE = (4096, 4096)

SET = {
    "id": "beige_wall_001",
    "title": "Beige Wall 001",
    "page": "https://polyhaven.com/a/beige_wall_001",
    "authors": "Dimitrios Savva (photography), Rico Cilliers (processing)",
    "license": "CC0 1.0 (Poly Haven)",
    "tile_m": TILE_M,
    "suffix": "diff",
}
MAP_ROLES = {
    "Color": ("diff_4k.jpg", "sRGB", "Poly Haven Diffuse 4K"),
    "Normal": ("nor_gl_4k.jpg", "Non-Color", "Poly Haven Normal GL 4K (OpenGL +Y)"),
    "Roughness": ("rough_4k.jpg", "Non-Color", "Poly Haven Roughness 4K"),
}
# material tuning
HSV_SAT = 0.84
HSV_VAL = 1.34
TINT = (1.00, 1.02, 1.08)
NORMAL_STRENGTH = 0.55
ROUGH_FROM = (0.43, 0.90)
ROUGH_TO = (0.62, 0.90)


def _path(role):
    return os.path.join(TEX_DIR, "beige_wall_001_" + MAP_ROLES[role][0])


def _rel(role):
    return "%s/beige_wall_001_%s" % (REL_BASE, MAP_ROLES[role][0])


def _img_name(role):
    return "TEX_Wall_BeigeWall001_%s" % role


def load_wall_images():
    images = {}
    for role, (fn, colorspace, blurb) in MAP_ROLES.items():
        path = _path(role)
        if not os.path.isfile(path):
            raise RuntimeError("Missing wall texture: %s" % path)
        name = _img_name(role)
        old = bpy.data.images.get(name)
        if old is not None:
            bpy.data.images.remove(old)
        img = bpy.data.images.load(path, check_existing=False)
        img.name = name
        img.colorspace_settings.name = colorspace
        if tuple(int(v) for v in img.size) != EXPECT_SIZE:
            raise RuntimeError("%s is %s, expected 4096x4096" % (path, tuple(img.size)))
        img.pack()
        img.filepath = _rel(role)
        img.filepath_raw = _rel(role)
        img["source_url"] = "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/beige_wall_001/beige_wall_001_%s" % fn
        img["source_page"] = SET["page"]
        img["source_site"] = "Poly Haven"
        img["license"] = SET["license"]
        img["authors"] = SET["authors"]
        img["role"] = blurb
        img["texture_set"] = "%s (%s)" % (SET["title"], SET["id"])
        if img.packed_file is None or len(img.packed_file.data) != os.path.getsize(path):
            raise RuntimeError("Packing failed for %s" % name)
        images[role] = img
    return images


def wall_objects():
    out = []
    for o in bpy.data.objects:
        if o.type == "MESH" and any(s.material and s.material.name == MAT_NAME for s in o.material_slots):
            out.append(o)
    return sorted(out, key=lambda o: o.name)


def project_mesh_wall_uv(obj):
    """World-space metres, per-face planar UV (dominant world normal axis)."""
    me = obj.data
    uvl = me.uv_layers.get(UV_LAYER)
    if uvl is None:
        uvl = me.uv_layers.new(name=UV_LAYER)
    mw = obj.matrix_world
    nmat = mw.to_3x3().inverted().transposed()
    wco = [mw @ v.co for v in me.vertices]
    us = []
    vs = []
    for poly in me.polygons:
        n = (nmat @ poly.normal).normalized()
        ax, ay, az = abs(n.x), abs(n.y), abs(n.z)
        for li in poly.loop_indices:
            w = wco[me.loops[li].vertex_index]
            if ax >= ay and ax >= az:
                u, v = w.y, w.z
            elif ay >= az:
                u, v = w.x, w.z
            else:
                u, v = w.x, w.y
            uvl.data[li].uv = (u, v)
            us.append(u)
            vs.append(v)
    return len(me.polygons), (min(us), max(us)), (min(vs), max(vs))


def build_wall_uvs():
    stats = []
    for obj in wall_objects():
        # keep any existing UV layers (e.g. WoodUV on the hallway box) and add/update WallUV
        npoly, ur, vr = project_mesh_wall_uv(obj)
        stats.append((obj.name, npoly, ur, vr))
    # cutter: give the Boolean cutter a matching WallUV so cut reveal faces inherit the
    # same world-space plaster projection on ENV_Wall_Right's door opening
    cut = bpy.data.objects.get("ENV_Door_Cutter")
    cut_added = False
    if cut is not None and cut.type == "MESH":
        if cut.data.uv_layers.get(UV_LAYER) is None:
            cut_added = True
        project_mesh_wall_uv(cut)
    return stats, cut_added


def rebuild_wall_material(images):
    m = bpy.data.materials.get(MAT_NAME)
    if m is None:
        raise RuntimeError("Material missing: %s" % MAT_NAME)
    m.use_nodes = True
    nt = m.node_tree
    old_p = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    keep = {}
    if old_p is not None:
        for s in old_p.inputs:
            if s.name in ("Metallic", "IOR", "Alpha", "Coat Weight", "Coat Roughness", "Coat IOR",
                          "Sheen Weight", "Sheen Roughness", "Emission Strength", "Transmission Weight",
                          "Specular Tint", "Specular IOR Level") and not s.is_linked:
                v = s.default_value
                keep[s.name] = tuple(float(x) for x in v) if hasattr(v, "__len__") else float(v)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.name = "Material Output"; out.location = (700, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.name = "Principled BSDF"; bsdf.location = (360, 0)
    for k, v in keep.items():
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = v
    bsdf.inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.8
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    uvm = nt.nodes.new("ShaderNodeUVMap"); uvm.name = "UVMap_Wall"
    uvm.label = "UV: WallUV (metres, world-space planar)"
    uvm.uv_map = UV_LAYER
    uvm.location = (-1080, 0)
    mp = nt.nodes.new("ShaderNodeMapping"); mp.name = "WallMapping"
    mp.label = "Mapping (tile %.2f m)" % TILE_M
    mp.vector_type = 'POINT'
    mp.location = (-880, 0)
    sc = 1.0 / TILE_M
    mp.inputs["Scale"].default_value = (sc, sc, 1.0)
    nt.links.new(uvm.outputs["UV"], mp.inputs["Vector"])

    def tex(role, y):
        t = nt.nodes.new("ShaderNodeTexImage")
        t.name = "Tex_%s" % role
        t.label = "%s  %s  (%s)" % (_img_name(role), SET["id"], MAP_ROLES[role][2])
        t.image = images[role]
        t.projection = 'FLAT'
        t.interpolation = 'Linear'
        t.extension = 'REPEAT'
        t.location = (-640, y)
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
        return t

    # Base Color: scanned diffuse -> HSV -> tint multiply
    tc = tex("Color", 320)
    sock = tc.outputs["Color"]
    hsv = nt.nodes.new("ShaderNodeHueSaturation"); hsv.name = "WallHSB"
    hsv.label = "Hue/Saturation/Value (sat %.2f, val %.2f)" % (HSV_SAT, HSV_VAL)
    hsv.location = (-320, 320)
    hsv.inputs["Hue"].default_value = 0.5
    hsv.inputs["Saturation"].default_value = HSV_SAT
    hsv.inputs["Value"].default_value = HSV_VAL
    hsv.inputs["Fac"].default_value = 1.0
    nt.links.new(sock, hsv.inputs["Color"])
    sock = hsv.outputs["Color"]
    if any(abs(c - 1.0) > 1e-6 for c in TINT):
        mix = nt.nodes.new("ShaderNodeMix"); mix.name = "WallTint"
        mix.label = "Tint multiply (%.2f, %.2f, %.2f)" % TINT
        mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.location = (-60, 320)
        f_in = next(si for si in mix.inputs if si.identifier == "Factor_Float")
        a_in = next(si for si in mix.inputs if si.identifier == "A_Color")
        b_in = next(si for si in mix.inputs if si.identifier == "B_Color")
        f_in.default_value = 1.0
        nt.links.new(sock, a_in)
        b_in.default_value = (TINT[0], TINT[1], TINT[2], 1.0)
        sock = next(so for so in mix.outputs if so.identifier == "Result_Color")
    nt.links.new(sock, bsdf.inputs["Base Color"])

    # Normal
    tn = tex("Normal", 0)
    nmap = nt.nodes.new("ShaderNodeNormalMap"); nmap.name = "WallNormalMap"
    nmap.label = "Normal Map (tangent, strength %.2f)" % NORMAL_STRENGTH
    nmap.space = 'TANGENT'; nmap.uv_map = UV_LAYER
    nmap.inputs["Strength"].default_value = NORMAL_STRENGTH
    nmap.location = (-320, 0)
    nt.links.new(tn.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])

    # Roughness
    tr = tex("Roughness", -320)
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.name = "WallRoughMapRange"
    mr.label = "Roughness Map Range (%.2f-%.2f -> %.2f-%.2f)" % (ROUGH_FROM + ROUGH_TO)
    mr.data_type = 'FLOAT'; mr.interpolation_type = 'LINEAR'; mr.clamp = True
    mr.location = (-320, -320)
    mr.inputs["From Min"].default_value = ROUGH_FROM[0]
    mr.inputs["From Max"].default_value = ROUGH_FROM[1]
    mr.inputs["To Min"].default_value = ROUGH_TO[0]
    mr.inputs["To Max"].default_value = ROUGH_TO[1]
    nt.links.new(tr.outputs["Color"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    m["wall_texture_set"] = "%s (%s)" % (SET["title"], SET["id"])
    m["wall_texture_page"] = SET["page"]
    m["wall_texture_license"] = SET["license"]
    m["wall_texture_tile_m"] = TILE_M
    return m


def main():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    images = load_wall_images()
    stats, cut_added = build_wall_uvs()
    m = rebuild_wall_material(images)
    # ---- report + checks
    objs = wall_objects()
    bpy.context.view_layer.update()
    print("WALL PLASTER (Stage 18): %s %s packed (%d x %d, %.2f m tile) -> %s" % (
        SET["title"], SET["id"], EXPECT_SIZE[0], EXPECT_SIZE[1], TILE_M, MAT_NAME))
    tv = tp = 0
    for name, npoly, ur, vr in stats:
        ob = bpy.data.objects[name]
        tv += len(ob.data.vertices); tp += npoly
        print("  %-26s polys %4d  WallUV u %8.3f..%8.3f  v %7.3f..%7.3f  layers %s" % (
            name, npoly, ur[0], ur[1], vr[0], vr[1], [u.name for u in ob.data.uv_layers]))
    print("  TOTALS: %d wall objects, %d verts / %d polys, cutter WallUV added: %s" % (len(stats), tv, tp, cut_added))
    print("  WALL MATERIAL: %d nodes %s" % (len(m.node_tree.nodes), sorted(n.type for n in m.node_tree.nodes)))
    print("  IMAGES:", [(r, _img_name(r), tuple(images[r].size), images[r].colorspace_settings.name) for r in MAP_ROLES])
    missing = [o.name for o in objs if o.data.uv_layers.get(UV_LAYER) is None]
    if missing:
        raise RuntimeError("Missing WallUV on " + str(missing))
    if len(objs) != 17:
        raise RuntimeError("Expected 17 M_ENV_Plaster_Wall users, found %d: %s" % (len(objs), [o.name for o in objs]))
    if any(len(o.data.uv_layers[UV_LAYER].data) == 0 for o in objs):
        raise RuntimeError("Empty WallUV layer on a wall")
    print("WALL PLASTER DONE: 17 wall objects textured with WallUV (back/front/right + left piers/lintels/sills + hallway walls)")


if __name__ == "__main__":
    main()
