"""
28_wood_pbr_textures.py -- Stage 10: real 4K wood PBR textures for every wooden material.

Replaces the procedural wood shaders of the 12 wooden materials with Poly Haven 4K CC0
photogrammetry/scan texture sets (found/downloaded with the Chrome MCP browser from
https://polyhaven.com/textures/wood). Nothing moves: object transforms, vertex positions
and topology are untouched. What it does (idempotent):

1. Texture sets (textures/Wood/<id>/, 4096 x 4096 JPG; packed into the .blend as
   TEX_Wood_<Set>_Color / _Normal / _Roughness / _Specular, paths //../textures/Wood/...):
     Floor     = wooden_floor_01  (Wooden Floor 01,  dims 1988 mm, grain along image U)
     DarkWood  = dark_wood        (Dark Wood,         dims 2000 mm, grain along image U)
     OakVeneer = oak_veneer_01    (Oak Veneer 01,     dims 1830 mm, grain along image V)
     Teak      = teak_veneer      (Teak Veneer,       dims 1000 mm, grain along image U)
     Walnut    = walnut_veneer    (Walnut Veneer,     dims 1800 mm, grain along image V)
   Per set: *_diff_4k.jpg -> Base Color (sRGB); *_nor_gl_4k.jpg -> Tangent Normal Map
   (Non-Color, OpenGL +Y); *_rough_4k.jpg -> Roughness through Map Range (Non-Color);
   *_spec_4k.jpg -> Specular IOR Level (Non-Color). The specular map is derived from the
   roughness map (source libraries are metal/rough): spec = clamp(0.70 - 0.40 * rough)
   (rough 0.20 -> 0.62, 0.50 -> 0.50, 0.75 -> 0.40), saved as 4K 8-bit grayscale JPG.
   All 20 JPGs are Packed into the .blend (5 sets x 4 maps).

2. UV layer "WoodUV" added to every mesh that uses a wooden material (existing UV layers,
   e.g. the poster frames' "UVMap", are left alone). It stores per-face planar coordinates
   in METRES: U along the grain direction, V across it. Grain direction per face = the
   projection of the face's longest edge onto the face plane (so beams, window casings,
   door stiles/rails, shelves, desk tops, chair slats and legs, poster-frame bars and
   pencils each get grain running along their own length); the wooden apple (organic
   mesh, SM_DeskFigurine / M_Desk_Wood) uses a fixed local X grain axis instead.

3. The 12 wooden materials are rebuilt around one Principled BSDF:
     UV Map (WoodUV) -> Mapping (scale 1/tile metres; rotation Z +90 deg for V-grain
     image sets so the image grain axis follows the UV U axis)
     -> Image Texture Color  -> Hue/Saturation/Value -> (optional Multiply tint) -> Base Color
     -> Image Texture Normal -> Normal Map (tangent, strength per material) -> Normal
     -> Image Texture Roughness -> Map Range (source range -> AgX-safe roughness range) -> Roughness
     -> Image Texture Specular -> Specular IOR Level
   Existing scalar Principled settings are preserved (Coat Weight/Roughness, IOR, etc.).
   The old procedural wood noise/ramp/bump nodes are removed (the 12 wood Bump nodes are
   replaced by proper tangent-space Normal Maps).

   Material -> set / tile size / notes:
     M_ENV_OakFloor_Worn               Floor     1.988 m  (floor + hallway door exterior)
     M_ENV_OakBeam_X / _Y / _Z         DarkWood  2.000 m  (ceiling beams, baseboards, chalk
                                                           tray, chalkboard frame, coat hooks)
     M_Frame_Wood                      DarkWood  0.750 m  (6 poster frames)
     M_ENV_OakWindow_X / _Y / _Z       OakVeneer 1.830 m  (window joinery, doors, wall shelf)
     M_SD_Pencil_Wood                  OakVeneer 0.220 m  (15 pencils)
     M_Hero_Desk_Wood_Oak              Teak      1.000 m  (16 student desks + 16 chairs)
     M_Desk_Wood                       Teak      0.250 m  (wooden apple figurine, fixed X grain)
     M_Hero_TeacherDesk_Walnut         Walnut    1.050 m  (teacher desk, teacher chair, bookcase)

Stage 17: the WoodUV projection lives in the shared helper scripts/wood_uv.py
(build_wood_uvs()), imported here and also called at the end of 16_bookshelves.py and
24_classroom_details.py, so the meshes those scripts rebuild keep their WoodUV layer when
they are re-run on the finished scene. The helper's material list is checked against
MATERIALS below.

Usage: run after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24 and 26 (or via
run_all.py). Requires textures/Wood/<set>/*.jpg (20 wood texture files: 15 Poly Haven 4K
maps + 5 derived 4K specular maps -- 5 sets x 4 maps).
"""
import bpy
import math
import os
import sys
from mathutils import Vector

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)
from wood_uv import WOOD_MATERIALS, UV_LAYER, build_wood_uvs  # noqa: E402  (Stage 17 shared helper)

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WOOD_DIR = os.path.join(ROOT, "textures", "Wood")
REL_BASE = "//../textures/Wood"
SITE = "Poly Haven"
LICENSE = "CC0 1.0 (Poly Haven)"

# ------------------------------------------------------------------ texture sets
# grain: which image axis the wood grain follows ("U" = horizontal, "V" = vertical).
SETS = {
    "Floor": {
        "id": "wooden_floor_01", "title": "Wooden Floor 01",
        "page": "https://polyhaven.com/a/wooden_floor_01",
        "authors": "Charlotte Baglioni (scanning), Rico Cilliers (processing)",
        "tile_m": 1.988, "grain": "U",
    },
    "DarkWood": {
        "id": "dark_wood", "title": "Dark Wood",
        "page": "https://polyhaven.com/a/dark_wood",
        "authors": "Dario Barresi (baking), Dimitrios Savva (photography), Rico Cilliers (tiling)",
        "tile_m": 2.000, "grain": "U",
    },
    "OakVeneer": {
        "id": "oak_veneer_01", "title": "Oak Veneer 01",
        "page": "https://polyhaven.com/a/oak_veneer_01",
        "authors": "Jenelle van Heerden",
        "tile_m": 1.830, "grain": "V",
    },
    "Teak": {
        "id": "teak_veneer", "title": "Teak Veneer",
        "page": "https://polyhaven.com/a/teak_veneer",
        "authors": "Jenelle van Heerden",
        "tile_m": 1.000, "grain": "U",
    },
    "Walnut": {
        "id": "walnut_veneer", "title": "Walnut Veneer",
        "page": "https://polyhaven.com/a/walnut_veneer",
        "authors": "Jenelle van Heerden",
        "tile_m": 1.800, "grain": "V",
    },
}
# role -> (filename suffix, colorspace, blurb)
MAP_ROLES = {
    "Color": ("diff", "sRGB", "Poly Haven Diffuse 4K"),
    "Normal": ("nor_gl", "Non-Color", "Poly Haven Normal GL 4K (OpenGL +Y)"),
    "Roughness": ("rough", "Non-Color", "Poly Haven Roughness 4K"),
    "Specular": ("spec", "Non-Color", "derived 4K specular map: clamp(0.70 - 0.40 * roughness)"),
}
EXPECT_SIZE = (4096, 4096)

# ------------------------------------------------------------------ materials
# tile: metres covered by one texture repeat.
# rough: (from_min, from_max, to_min, to_max) for the Roughness Map Range node.
# normal: tangent Normal Map strength. hsv: (saturation, value). tint: Base Color multiply.
MATERIALS = {
    "M_ENV_OakFloor_Worn": dict(set="Floor", tile=1.988, normal=0.50,
                                rough=(0.18, 0.30, 0.24, 0.42), sat=0.94, val=0.97, tint=(1.00, 1.00, 1.00)),
    "M_ENV_OakBeam_X": dict(set="DarkWood", tile=2.000, normal=0.55,
                            rough=(0.50, 0.74, 0.46, 0.68), sat=0.82, val=1.10, tint=(1.00, 1.22, 1.30)),
    "M_ENV_OakBeam_Y": dict(set="DarkWood", tile=2.000, normal=0.55,
                            rough=(0.50, 0.74, 0.46, 0.68), sat=0.82, val=1.10, tint=(1.00, 1.22, 1.30)),
    "M_ENV_OakBeam_Z": dict(set="DarkWood", tile=2.000, normal=0.55,
                            rough=(0.50, 0.74, 0.46, 0.68), sat=0.82, val=1.10, tint=(1.00, 1.22, 1.30)),
    "M_Frame_Wood": dict(set="DarkWood", tile=0.750, normal=0.40,
                         rough=(0.50, 0.74, 0.40, 0.58), sat=0.95, val=1.06, tint=(1.00, 1.12, 1.08)),
    "M_ENV_OakWindow_X": dict(set="OakVeneer", tile=1.830, normal=0.38,
                              rough=(0.30, 0.75, 0.30, 0.56), sat=1.10, val=0.90, tint=(1.00, 1.00, 1.00)),
    "M_ENV_OakWindow_Y": dict(set="OakVeneer", tile=1.830, normal=0.38,
                              rough=(0.30, 0.75, 0.30, 0.56), sat=1.10, val=0.90, tint=(1.00, 1.00, 1.00)),
    "M_ENV_OakWindow_Z": dict(set="OakVeneer", tile=1.830, normal=0.38,
                              rough=(0.30, 0.75, 0.30, 0.56), sat=1.10, val=0.90, tint=(1.00, 1.00, 1.00)),
    "M_SD_Pencil_Wood": dict(set="OakVeneer", tile=0.220, normal=0.15,
                             rough=(0.30, 0.75, 0.55, 0.72), sat=0.90, val=1.15, tint=(1.00, 1.00, 1.00)),
    "M_Hero_Desk_Wood_Oak": dict(set="Teak", tile=1.000, normal=0.38,
                                 rough=(0.58, 0.78, 0.28, 0.46), sat=0.97, val=0.98, tint=(1.00, 1.00, 1.00)),
    "M_Desk_Wood": dict(set="Teak", tile=0.250, normal=0.25,
                        rough=(0.58, 0.78, 0.30, 0.44), sat=1.00, val=1.00, tint=(1.00, 1.00, 1.00),
                        fixed_axis="X"),
    "M_Hero_TeacherDesk_Walnut": dict(set="Walnut", tile=1.050, normal=0.38,
                                      rough=(0.45, 0.67, 0.24, 0.42), sat=1.12, val=0.82, tint=(1.00, 1.00, 1.00)),
}
# scalar Principled inputs carried over from the old procedural materials
KEEP_INPUTS = ("Metallic", "IOR", "Alpha", "Coat Weight", "Coat Roughness", "Coat IOR",
               "Sheen Weight", "Sheen Roughness", "Emission Strength", "Transmission Weight",
               "Specular Tint")


def _image_path(set_key, role):
    s = SETS[set_key]
    suffix = MAP_ROLES[role][0]
    return os.path.join(WOOD_DIR, s["id"], "%s_%s_4k.jpg" % (s["id"], suffix))


def _rel_path(set_key, role):
    s = SETS[set_key]
    suffix = MAP_ROLES[role][0]
    return "%s/%s/%s_%s_4k.jpg" % (REL_BASE, s["id"], s["id"], suffix)


def _image_name(set_key, role):
    return "TEX_Wood_%s_%s" % (set_key, role)


def load_wood_images():
    """(Re)load, colour-manage and pack the 5 x 4 wood PBR maps. Returns name -> image."""
    images = {}
    for set_key, s in SETS.items():
        for role, (suffix, colorspace, blurb) in MAP_ROLES.items():
            path = _image_path(set_key, role)
            rel = _rel_path(set_key, role)
            name = _image_name(set_key, role)
            if not os.path.isfile(path):
                raise RuntimeError("Missing wood texture: %s" % path)
            old = bpy.data.images.get(name)
            if old is not None:
                bpy.data.images.remove(old)
            img = bpy.data.images.load(path, check_existing=False)
            img.name = name
            img.colorspace_settings.name = colorspace
            if tuple(int(v) for v in img.size) != EXPECT_SIZE:
                raise RuntimeError("%s is %s, expected 4096x4096" % (path, tuple(img.size)))
            img.pack()
            img.filepath = rel
            img.filepath_raw = rel
            url = "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/%s/%s_%s_4k.jpg" % (s["id"], s["id"], suffix)
            if role != "Specular":
                # derived maps are original work, not a Poly Haven download -> no source_url
                img["source_url"] = url
            img["source_page"] = s["page"]
            img["source_site"] = SITE
            img["license"] = LICENSE
            img["authors"] = s["authors"]
            img["role"] = blurb
            img["texture_set"] = "%s (%s)" % (s["title"], s["id"])
            if img.packed_file is None or len(img.packed_file.data) != os.path.getsize(path):
                raise RuntimeError("Packing failed for %s" % name)
            images[(set_key, role)] = img
    return images


def wooden_materials():
    return [bpy.data.materials[n] for n in MATERIALS if bpy.data.materials.get(n)]


def _link(nt, a_sock, b_sock):
    nt.links.new(a_sock, b_sock)


def rebuild_wood_material(name, cfg, images):
    m = bpy.data.materials.get(name)
    if m is None:
        raise RuntimeError("Wood material missing: %s" % name)
    m.use_nodes = True
    nt = m.node_tree
    old_p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    kept = {}
    if old_p is not None:
        for s in old_p.inputs:
            if s.name in KEEP_INPUTS and not s.is_linked:
                v = s.default_value
                try:
                    kept[s.name] = tuple(float(x) for x in v)
                except TypeError:
                    kept[s.name] = float(v)
    nt.nodes.clear()
    set_key = cfg["set"]
    s = SETS[set_key]
    tile = float(cfg["tile"])
    grain_v = (s["grain"] == "V")

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.name = "Material Output"
    out.location = (760, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.name = "Principled BSDF"
    bsdf.location = (420, 0)
    for k, v in kept.items():
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = v
    bsdf.inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1.0)  # replaced by texture link
    bsdf.inputs["Roughness"].default_value = 0.5
    _link(nt, bsdf.outputs["BSDF"], out.inputs["Surface"])

    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.name = "UVMap_Wood"
    uv.label = "UV: %s (metres, U along grain)" % UV_LAYER
    uv.uv_map = UV_LAYER
    uv.location = (-1120, 0)

    mp = nt.nodes.new("ShaderNodeMapping")
    mp.name = "WoodMapping"
    mp.label = "Mapping (tile %.3f m%s)" % (tile, ", image V = grain" if grain_v else "")
    mp.vector_type = 'POINT'
    mp.location = (-920, 0)
    sc = 1.0 / tile
    mp.inputs["Scale"].default_value = (sc, sc, 1.0)
    if grain_v:
        # rotate 90 deg so the image's vertical (V) grain axis follows UV U (along grain)
        mp.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(90.0))
    _link(nt, uv.outputs["UV"], mp.inputs["Vector"])

    def tex(role, y):
        t = nt.nodes.new("ShaderNodeTexImage")
        t.name = "Tex_%s" % role
        t.label = "%s  %s  (%s)" % (_image_name(set_key, role), s["id"], MAP_ROLES[role][2])
        t.image = images[(set_key, role)]
        t.projection = 'FLAT'
        t.interpolation = 'Linear'
        t.extension = 'REPEAT'
        t.location = (-640, y)
        _link(nt, mp.outputs["Vector"], t.inputs["Vector"])
        return t

    # ---- Base Color: Color texture -> HSV -> optional tint multiply
    tex_color = tex("Color", 320)
    sat, val = cfg.get("sat", 1.0), cfg.get("val", 1.0)
    tint = tuple(cfg.get("tint", (1.0, 1.0, 1.0)))
    color_sock = tex_color.outputs["Color"]
    hsv = None
    if abs(sat - 1.0) > 1e-6 or abs(val - 1.0) > 1e-6:
        hsv = nt.nodes.new("ShaderNodeHueSaturation")
        hsv.name = "WoodHSB"
        hsv.label = "Hue/Saturation/Value (sat %.2f, val %.2f)" % (sat, val)
        hsv.location = (-300, 320)
        hsv.inputs["Hue"].default_value = 0.5
        hsv.inputs["Saturation"].default_value = sat
        hsv.inputs["Value"].default_value = val
        hsv.inputs["Fac"].default_value = 1.0
        _link(nt, color_sock, hsv.inputs["Color"])
        color_sock = hsv.outputs["Color"]
    if any(abs(c - 1.0) > 1e-6 for c in tint):
        mix = nt.nodes.new("ShaderNodeMix")
        mix.name = "WoodTint"
        mix.label = "Tint multiply (%.2f, %.2f, %.2f)" % tint
        mix.data_type = 'RGBA'
        mix.blend_type = 'MULTIPLY'
        mix.location = (-40, 320)
        f_in = next(si for si in mix.inputs if si.identifier == "Factor_Float")
        a_in = next(si for si in mix.inputs if si.identifier == "A_Color")
        b_in = next(si for si in mix.inputs if si.identifier == "B_Color")
        f_in.default_value = 1.0
        _link(nt, color_sock, a_in)
        b_in.default_value = (tint[0], tint[1], tint[2], 1.0)
        color_sock = next(so for so in mix.outputs if so.identifier == "Result_Color")
    _link(nt, color_sock, bsdf.inputs["Base Color"])

    # ---- Normal: Normal GL texture -> Normal Map (tangent space) -> Normal
    tex_nor = tex("Normal", 0)
    nmap = nt.nodes.new("ShaderNodeNormalMap")
    nmap.name = "WoodNormalMap"
    nmap.label = "Normal Map (tangent, strength %.2f)" % cfg["normal"]
    nmap.space = 'TANGENT'
    nmap.uv_map = UV_LAYER
    nmap.inputs["Strength"].default_value = cfg["normal"]
    nmap.location = (-300, 40)
    _link(nt, tex_nor.outputs["Color"], nmap.inputs["Color"])
    _link(nt, nmap.outputs["Normal"], bsdf.inputs["Normal"])

    # ---- Roughness: Roughness texture -> Map Range -> Roughness
    tex_rough = tex("Roughness", -300)
    fmin, fmax, tmin, tmax = cfg["rough"]
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.name = "WoodRoughMapRange"
    mr.label = "Roughness Map Range (%.2f-%.2f -> %.2f-%.2f)" % (fmin, fmax, tmin, tmax)
    mr.data_type = 'FLOAT'
    mr.interpolation_type = 'LINEAR'
    mr.clamp = True
    mr.location = (-300, -300)
    mr.inputs["From Min"].default_value = fmin
    mr.inputs["From Max"].default_value = fmax
    mr.inputs["To Min"].default_value = tmin
    mr.inputs["To Max"].default_value = tmax
    _link(nt, tex_rough.outputs["Color"], mr.inputs["Value"])
    _link(nt, mr.outputs["Result"], bsdf.inputs["Roughness"])

    # ---- Specular: derived Specular texture -> Specular IOR Level
    tex_spec = tex("Specular", -620)
    _link(nt, tex_spec.outputs["Color"], bsdf.inputs["Specular IOR Level"])

    m["wood_texture_set"] = "%s (%s)" % (s["title"], s["id"])
    m["wood_texture_page"] = s["page"]
    m["wood_texture_license"] = LICENSE
    m["wood_texture_tile_m"] = tile
    return m


def main():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    if set(MATERIALS) != set(WOOD_MATERIALS):
        raise RuntimeError("MATERIALS / wood_uv.WOOD_MATERIALS mismatch: %s" %
                           sorted(set(MATERIALS) ^ set(WOOD_MATERIALS)))
    images = load_wood_images()
    uv_stats = build_wood_uvs(meshes=bpy.data.meshes)
    for name, cfg in MATERIALS.items():
        rebuild_wood_material(name, cfg, images)
    # ---- report
    print("WOOD PBR: %d texture sets, %d packed images" % (len(SETS), len(images)))
    for set_key, s in SETS.items():
        paths = [_image_path(set_key, r) for r in MAP_ROLES]
        total = sum(os.path.getsize(p) for p in paths)
        print("  %-9s %-16s %s  %d files, %.2f MB  grain=%s" % (set_key, s["id"], s["title"], len(paths), total / 1e6, s["grain"]))
    print("WOOD UV:", uv_stats)
    for name, cfg in MATERIALS.items():
        m = bpy.data.materials[name]
        nt = m.node_tree
        p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        texs = [n.image.name for n in nt.nodes if n.type == 'TEX_IMAGE']
        mr = next(n for n in nt.nodes if n.name == "WoodRoughMapRange")
        nm = next(n for n in nt.nodes if n.name == "WoodNormalMap")
        print("  %-28s set=%-9s tile=%.3f normal=%.2f rough->(%.2f..%.2f) color_linked=%s rough_linked=%s spec_linked=%s ntex=%d" % (
            name, cfg["set"], cfg["tile"], nm.inputs["Strength"].default_value,
            mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value,
            p.inputs["Base Color"].is_linked, p.inputs["Roughness"].is_linked,
            p.inputs["Specular IOR Level"].is_linked, len(texs)))


if __name__ == "__main__":
    main()
