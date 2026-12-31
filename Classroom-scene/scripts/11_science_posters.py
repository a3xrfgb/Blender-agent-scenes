"""
11_science_posters.py — mounted, framed educational science posters for the front wall.

Adds four framed poster assemblies under 02_Set_Dressing/FrontWall_ScienceArt:
  SM_Poster_PeriodicTable  (landscape, textures/periodic_table.png)   -> left band, behind teacher desk
  SM_Poster_Planets        (landscape, textures/planets_chart.png)    -> left band, behind teacher desk
  SM_Poster_AtomModel      (portrait,  textures/atom_model.png)       -> right band, opposite the chalkboard
  SM_Poster_VolcanoDiagram (portrait,  textures/volcano_diagram.png)  -> right band, opposite the chalkboard

Each SM_Poster_* object is one complete wall-hung assembly built at real-world scale
(metric, 1 unit = 1 m) with geometry baked in the front-wall plane (wall face Y = +3.25,
room toward -Y) and rotation / scale already applied (rotation 0, scale 1):
  * M_Frame_Wood  — mitred wooden frame rails with a raised inner molding, plus a thin
                    backing board. M_Frame_Wood is a procedural UV-grain wood material
                    (grain runs along each rail); frame rails are 55 mm wide, 34 mm deep,
                    the raised molding adds 7 mm, the backing board is 12 mm thick.
  * M_Poster_*    — one material per poster; a ShaderNodeTexImage loads the PNG from
                    textures/ into Principled BSDF Base Color (sRGB), roughness 0.75,
                    low specular. Images are packed into the .blend and the stored path
                    is relative (//../textures/<file>, correct from blend/*.blend).
  * The poster face sits at Y = wall - 0.014 m, i.e. +0.002 m proud of the backing-board
    face (Y = wall - 0.012 m), recessed behind the 34 mm frame face. Its UVs map the
    exact inner opening (W x H) to 0..1; the 4 mm perimeter hidden under the rails maps
    just outside 0..1 and uses texture extension EXTEND so the visible print is never
    cropped and its outer edge is hidden under the frame where the bevel modifier acts.

Layout (front wall face Y = 3.25, clear bands beside the chalkboard frame X = +/-1.885):
  left band  X in (-4.25, -1.885): PeriodicTable (left) + Planets (right), landscape,
             frames 0.75 m tall, tops at Z 2.42, bottoms 1.67 (clear of desk 0.762 / chair 0.998)
  right band X in ( 1.885,  4.25): AtomModel (left) + VolcanoDiagram (right), portrait,
             frames 0.97 m tall, tops at Z 2.32, bottoms 1.35 (below the sightline of the
             right pendant lamp at Z 2.14 / Y 1.30 from the main aisle)

Self-contained and idempotent: removes only prior SM_Poster_* objects / meshes, the
M_Frame_Wood and M_Poster_* materials and TEX_Poster_* images, then rebuilds everything.
CAM_Main stays the active camera; no other collection, object or material is touched.
"""
import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

scene = bpy.context.scene
ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_DIR = os.path.join(ROOT, "textures")

# ---------------------------------------------------------------- constants (metres)
WALL_Y = 3.25                 # front wall face, room is toward -Y
FRAME_W = 0.055               # wooden rail width
FRAME_DEPTH = 0.034           # rail depth into the room
MOLD_INSET = 0.013            # raised molding inset from both rail edges
MOLD_PROUD = 0.007            # raised molding proud of the rail face
MOLD_BITE = 0.001             # molding sunk into the rail face (no coplanar overlap)
BACKING_T = 0.012             # backing board thickness (flush on wall)
POSTER_PROUD = 0.002          # poster face proud of backing-board face
POSTER_OVERLAP = 0.004        # poster plane extension hidden under the rails
BEVEL = 0.0022                # non-destructive bevel width
BEVEL_ANGLE = 35.0
BACKING_INSET = 0.003         # backing board inset behind the rails
CHALK_X = 1.885               # chalkboard frame outer half-width
ROOM_X = 4.25

SPECS = [
    dict(key="PeriodicTable", object="SM_Poster_PeriodicTable", material="M_Poster_PeriodicTable",
         image="TEX_Poster_PeriodicTable", file="periodic_table.png", img_h=0.64,
         band="left", order=0, orientation="landscape", uv_off=(0.00, 0.00)),
    dict(key="Planets", object="SM_Poster_Planets", material="M_Poster_Planets",
         image="TEX_Poster_Planets", file="planets_chart.png", img_h=0.64,
         band="left", order=1, orientation="landscape", uv_off=(0.31, 0.17)),
    dict(key="AtomModel", object="SM_Poster_AtomModel", material="M_Poster_AtomModel",
         image="TEX_Poster_AtomModel", file="atom_model.png", img_h=0.86,
         band="right", order=0, orientation="portrait", uv_off=(0.62, 0.34)),
    dict(key="VolcanoDiagram", object="SM_Poster_VolcanoDiagram", material="M_Poster_VolcanoDiagram",
         image="TEX_Poster_VolcanoDiagram", file="volcano_diagram.png", img_h=0.86,
         band="right", order=1, orientation="portrait", uv_off=(0.93, 0.51)),
]

# Front-wall bands beside the chalkboard. Each band is centred between wall edge and board frame.
BANDS = {
    "left":  dict(center_x=(-ROOM_X - CHALK_X) * 0.5, gap=0.14, top_z=2.42,
                  edge_inner=-CHALK_X, edge_outer=-ROOM_X),
    "right": dict(center_x=(CHALK_X + ROOM_X) * 0.5, gap=0.16, top_z=2.32,
                  edge_inner=CHALK_X, edge_outer=ROOM_X),
}

# ---------------------------------------------------------------- collection
sd_parent = bpy.data.collections.get("02_Set_Dressing")
if sd_parent is None:
    sd_parent = bpy.data.collections.new("02_Set_Dressing")
    scene.collection.children.link(sd_parent)

col = bpy.data.collections.get("FrontWall_ScienceArt")
if col is None:
    col = bpy.data.collections.new("FrontWall_ScienceArt")
if col.name not in sd_parent.children:
    sd_parent.children.link(col)

# ---------------------------------------------------------------- idempotent cleanup (only our assets)
for ob in list(col.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for ob in list(bpy.data.objects):
    if ob.name.startswith("SM_Poster_"):
        bpy.data.objects.remove(ob, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.name.startswith("SM_Poster_") and me.users == 0:
        bpy.data.meshes.remove(me)
for mat in list(bpy.data.materials):
    if (mat.name == "M_Frame_Wood" or mat.name.startswith("M_Poster_")) and mat.users == 0:
        bpy.data.materials.remove(mat)
for img in list(bpy.data.images):
    if img.name.startswith("TEX_Poster_") and img.users == 0:
        bpy.data.images.remove(img)

# ---------------------------------------------------------------- load + pack poster images
for spec in SPECS:
    path = os.path.join(TEX_DIR, spec["file"])
    if not os.path.isfile(path):
        raise FileNotFoundError("Poster texture missing: " + path)
    img = bpy.data.images.load(path, check_existing=False)
    img.name = spec["image"]
    img.colorspace_settings.name = "sRGB"
    img.alpha_mode = "STRAIGHT"
    w_px, h_px = int(img.size[0]), int(img.size[1])
    if w_px <= 0 or h_px <= 0:
        raise RuntimeError("Poster image failed to load: " + path)
    img.pack()
    rel = "//../textures/" + spec["file"]      # relative to blend/*.blend; packed data makes it self-contained
    img.filepath = rel
    img.filepath_raw = rel
    if img.packed_file is None:
        raise RuntimeError("Poster image failed to pack: " + path)
    aspect = w_px / float(h_px)
    orientation = "landscape" if w_px > h_px else "portrait"
    if orientation != spec["orientation"]:
        raise RuntimeError("Orientation mismatch for %s: image is %s, spec says %s"
                           % (spec["key"], orientation, spec["orientation"]))
    spec["image_data"] = img
    spec["px"] = (w_px, h_px)
    spec["aspect"] = aspect
    spec["img_w"] = spec["img_h"] * aspect
    spec["outer_w"] = spec["img_w"] + 2.0 * FRAME_W
    spec["outer_h"] = spec["img_h"] + 2.0 * FRAME_W

# ---------------------------------------------------------------- layout inside each clear wall band
for band_name, cfg in BANDS.items():
    group = sorted((s for s in SPECS if s["band"] == band_name), key=lambda s: s["order"])
    total = sum(s["outer_w"] for s in group) + cfg["gap"] * (len(group) - 1)
    band_left = cfg["edge_outer"] if cfg["edge_outer"] < cfg["edge_inner"] else cfg["edge_inner"]
    band_right = cfg["edge_inner"] if cfg["edge_outer"] < cfg["edge_inner"] else cfg["edge_outer"]
    cfg["band_left"], cfg["band_right"] = band_left, band_right
    if total > (band_right - band_left) - 0.04:
        raise RuntimeError("Poster pair on %s band leaves less than 2 cm margin: total %.3f m" % (band_name, total))
    cursor = cfg["center_x"] - total * 0.5
    cfg["used_left"], cfg["used_right"] = cursor, cursor + total
    cfg["margin_inner"] = band_right - cfg["used_right"] if band_name == "left" else cfg["used_left"] - band_left
    cfg["margin_outer"] = cfg["used_left"] - band_left if band_name == "left" else band_right - cfg["used_right"]
    cfg["top_margin"] = cfg["top_z"]
    for s in group:
        s["center_x"] = cursor + s["outer_w"] * 0.5
        s["center_z"] = cfg["top_z"] - s["outer_h"] * 0.5
        s["bottom_z"] = cfg["top_z"] - s["outer_h"]
        cursor += s["outer_w"] + cfg["gap"]

# ---------------------------------------------------------------- material helpers
def _set_input(node, key, value):
    if key not in node.inputs:
        raise KeyError("Socket %r not found on %s (%s)" % (key, node.name, node.bl_idname))
    node.inputs[key].default_value = value


def _set_ramp(ramp_node, stops, interpolation="LINEAR"):
    cr = ramp_node.color_ramp
    cr.interpolation = interpolation
    els = cr.elements
    while len(els) > 1:
        els.remove(els[-1])
    els[0].position = stops[0][0]
    els[0].color = stops[0][1]
    for pos, color in stops[1:]:
        e = els.new(pos)
        e.color = color


def make_frame_wood():
    """Procedural M_Frame_Wood: two layers of stretched noise along the rail UVs, warm browns."""
    name = "M_Frame_Wood"
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (560, 40)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (240, 40)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])

    uvn = nt.nodes.new("ShaderNodeUVMap")
    uvn.uv_map = "UVMap"
    uvn.label = "Rail UV (U along rail, V across)"
    uvn.location = (-1120, 120)

    # main grain streaks: long along U, tight across V
    mp1 = nt.nodes.new("ShaderNodeMapping")
    mp1.location = (-920, 230)
    mp1.label = "Grain Stretch"
    _set_input(mp1, "Scale", (0.38, 13.0, 1.0))
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.location = (-700, 230)
    n1.label = "Grain Streaks"
    _set_input(n1, "Scale", 2.2)
    _set_input(n1, "Detail", 8.0)
    _set_input(n1, "Roughness", 0.62)
    _set_input(n1, "Lacunarity", 2.0)
    _set_input(n1, "Distortion", 1.45)
    ramp1 = nt.nodes.new("ShaderNodeValToRGB")
    ramp1.location = (-470, 240)
    ramp1.label = "Walnut / Honey Ramp"
    _set_ramp(ramp1, [
        (0.30, (0.055, 0.024, 0.010, 1.0)),
        (0.505, (0.205, 0.093, 0.034, 1.0)),
        (0.72, (0.455, 0.265, 0.105, 1.0)),
    ])

    # fine pore / figure layer multiplied on top
    mp2 = nt.nodes.new("ShaderNodeMapping")
    mp2.location = (-920, -120)
    mp2.label = "Fine Figure Stretch"
    _set_input(mp2, "Scale", (0.90, 36.0, 1.0))
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.location = (-700, -110)
    n2.label = "Fine Figure"
    _set_input(n2, "Scale", 2.0)
    _set_input(n2, "Detail", 5.0)
    _set_input(n2, "Roughness", 0.55)
    _set_input(n2, "Lacunarity", 2.0)
    _set_input(n2, "Distortion", 0.85)
    ramp2 = nt.nodes.new("ShaderNodeValToRGB")
    ramp2.location = (-470, -100)
    ramp2.label = "Figure Contrast"
    _set_ramp(ramp2, [
        (0.36, (0.58, 0.54, 0.50, 1.0)),
        (0.68, (1.0, 1.0, 1.0, 1.0)),
    ])

    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.location = (-120, 120)
    mix.label = "Grain x Figure"
    _set_input(mix, "Fac", 1.0)

    # roughness follows the grain a little (satin varnished wood)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.location = (-120, -180)
    mr.label = "Roughness Range"
    _set_input(mr, "From Min", 0.30)
    _set_input(mr, "From Max", 0.72)
    _set_input(mr, "To Min", 0.42)
    _set_input(mr, "To Max", 0.60)

    bump = nt.nodes.new("ShaderNodeBump")
    bump.location = (-120, -400)
    bump.label = "Grain Relief"
    _set_input(bump, "Strength", 0.22)
    _set_input(bump, "Distance", 0.0012)

    nt.links.new(uvn.outputs["UV"], mp1.inputs["Vector"])
    nt.links.new(uvn.outputs["UV"], mp2.inputs["Vector"])
    nt.links.new(mp1.outputs["Vector"], n1.inputs["Vector"])
    nt.links.new(mp2.outputs["Vector"], n2.inputs["Vector"])
    nt.links.new(n1.outputs[0], ramp1.inputs[0])
    nt.links.new(n2.outputs[0], ramp2.inputs[0])
    nt.links.new(ramp1.outputs[0], mix.inputs[1])
    nt.links.new(ramp2.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    nt.links.new(n1.outputs[0], mr.inputs["Value"])
    nt.links.new(mr.outputs[0], bsdf.inputs["Roughness"])
    nt.links.new(n1.outputs[0], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    _set_input(bsdf, "Metallic", 0.0)
    _set_input(bsdf, "Specular IOR Level", 0.38)
    _set_input(bsdf, "Coat Weight", 0.08)
    _set_input(bsdf, "Coat Roughness", 0.30)
    m.diffuse_color = (0.26, 0.13, 0.055, 1.0)
    m.roughness = 0.52
    m.metallic = 0.0
    return m


def make_poster_material(mat_name, img, rough=0.75):
    """M_Poster_*: ShaderNodeTexImage (sRGB) -> Principled Base Color, matte/satin paper."""
    m = bpy.data.materials.get(mat_name) or bpy.data.materials.new(mat_name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (360, 20)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (40, 20)
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])

    uvn = nt.nodes.new("ShaderNodeUVMap")
    uvn.uv_map = "UVMap"
    uvn.location = (-640, 20)

    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.name = "Poster Image"
    tex.label = "Poster Image (sRGB)"
    tex.location = (-360, 20)
    tex.image = img
    tex.interpolation = "Cubic"
    tex.extension = "EXTEND"

    nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])

    _set_input(bsdf, "Roughness", rough)
    _set_input(bsdf, "Metallic", 0.0)
    _set_input(bsdf, "Specular IOR Level", 0.25)
    _set_input(bsdf, "Coat Weight", 0.0)
    _set_input(bsdf, "IOR", 1.45)
    m.diffuse_color = (0.62, 0.62, 0.60, 1.0)
    m.roughness = rough
    m.metallic = 0.0
    return m


WOOD = make_frame_wood()

# ---------------------------------------------------------------- mesh helpers
def add_ring(bm, ox, oz, ix, iz, y_back, y_front, mat_index):
    """Closed mitred rectangular ring (torus topology, 16 quads) in the XZ plane."""
    outer = [(-ox, -oz), (ox, -oz), (ox, oz), (-ox, oz)]   # BL, BR, TR, TL
    inner = [(-ix, -iz), (ix, -iz), (ix, iz), (-ix, iz)]
    of = [bm.verts.new((x, y_front, z)) for x, z in outer]
    ob = [bm.verts.new((x, y_back, z)) for x, z in outer]
    inf = [bm.verts.new((x, y_front, z)) for x, z in inner]
    inb = [bm.verts.new((x, y_back, z)) for x, z in inner]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.append(bm.faces.new((of[i], of[j], inf[j], inf[i])))     # front ring
        faces.append(bm.faces.new((ob[j], ob[i], inb[i], inb[j])))     # back ring
        faces.append(bm.faces.new((of[j], of[i], ob[i], ob[j])))       # outer wall
        faces.append(bm.faces.new((inf[i], inf[j], inb[j], inb[i])))   # inner wall
    for f in faces:
        f.material_index = mat_index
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
    """UV in metres for a wood face: grain (U) runs along the length of every rail."""
    n = f.normal
    fc = f.calc_center_median()
    if abs(n.y) >= abs(n.x) and abs(n.y) >= abs(n.z):
        horizontal = abs(fc.z) > half_h + 1e-4     # top / bottom rail or molding
        return ((co.x + ju, co.z + jv) if horizontal else (co.z + ju, co.x + jv))
    if abs(n.z) >= abs(n.x):                        # horizontal surface (top/bottom faces)
        return (co.x + ju, co.y + jv)
    return (co.z + ju, co.y + jv)                   # vertical surface (left/right faces)


def build_poster(spec):
    W = spec["img_w"]
    H = spec["img_h"]
    ox = W * 0.5 + FRAME_W
    oz = H * 0.5 + FRAME_W
    ix = W * 0.5
    iz = H * 0.5

    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")

    # 1) backing board: 12 mm thick, flush with the wall, slightly inset behind the rails
    bx = 2.0 * ox - 2.0 * BACKING_INSET
    bz = 2.0 * oz - 2.0 * BACKING_INSET
    add_box(bm, (0.0, -BACKING_T * 0.5, 0.0), (bx, BACKING_T, bz), 0)

    # 2) mitred wooden frame ring (front face at -FRAME_DEPTH, wall at 0)
    add_ring(bm, ox, oz, ix, iz, 0.0, -FRAME_DEPTH, 0)

    # 3) raised inner molding ring sunk 1 mm into the frame face (no coplanar overlap)
    oxm, ozm = ox - MOLD_INSET, oz - MOLD_INSET
    ixm, izm = ix + MOLD_INSET, iz + MOLD_INSET
    add_ring(bm, oxm, ozm, ixm, izm, -(FRAME_DEPTH - MOLD_BITE), -(FRAME_DEPTH + MOLD_PROUD), 0)

    # 4) consistent outward normals on the three closed islands
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.normal_update()

    # 5) poster print plane: 2 mm proud of the backing board, extended 4 mm under the rails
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
    # full 0..1 across the W x H inner opening; hidden 4 mm perimeter goes outside 0..1 (EXTEND)
    for l in pf.loops:
        co = l.vert.co
        l[uv_layer].uv = ((co.x + W * 0.5) / W, (co.z + H * 0.5) / H)

    # 6) wood UVs (metres along/across rails + per-poster offset so grain is not cloned)
    ju, jv = spec["uv_off"]
    for f in bm.faces:
        if f is pf:
            continue
        for l in f.loops:
            l[uv_layer].uv = wood_uv(f, l.vert.co, H * 0.5, ju, jv)

    me = bpy.data.meshes.new(spec["object"] + "_mesh")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(WOOD)
    me.materials.append(spec["material_data"])
    me.update()

    ob = bpy.data.objects.new(spec["object"], me)
    col.objects.link(ob)
    ob.location = (spec["center_x"], WALL_Y, spec["center_z"])
    ob.rotation_euler = (0.0, 0.0, 0.0)
    ob.scale = (1.0, 1.0, 1.0)

    # non-destructive finishing, matching the Mode C set-dressing convention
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

    ob["poster_key"] = spec["key"]
    ob["poster_image"] = "textures/" + spec["file"]
    ob["poster_orientation"] = spec["orientation"]
    ob["frame_material"] = "M_Frame_Wood"
    ob["poster_material"] = spec["material"]
    ob["frame_size_m"] = [round(2.0 * ox, 4), round(FRAME_DEPTH + MOLD_PROUD, 4), round(2.0 * oz, 4)]
    ob["image_area_m"] = [round(W, 4), round(H, 4)]
    return ob


# ---------------------------------------------------------------- build four poster assemblies
objects = []
for spec in SPECS:
    spec["material_data"] = make_poster_material(spec["material"], spec["image_data"], rough=0.75)
    ob = build_poster(spec)
    objects.append(ob)

bpy.context.view_layer.update()

# ---------------------------------------------------------------- verification
def wbbox(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


print("FRONT WALL SCIENCE ART — %d framed posters in %s" % (len(objects), col.name))
for spec in SPECS:
    ob = bpy.data.objects[spec["object"]]
    mn, mx = wbbox(ob)
    mat = spec["material_data"]
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    tex = next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE")
    linked = any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color"
                 for l in mat.node_tree.links)
    img = tex.image
    print("  %-26s | %-9s | image %4dx%-4d %-9s | print %.3f x %.3f m | frame %.3f x %.3f x %.3f m | "
          "centre (%.4f, %.3f, %.4f) | X %.4f..%.4f Y %.4f..%.4f Z %.4f..%.4f"
          % (ob.name, spec["orientation"], spec["px"][0], spec["px"][1], spec["file"],
             spec["img_w"], spec["img_h"], spec["outer_w"], FRAME_DEPTH + MOLD_PROUD, spec["outer_h"],
             spec["center_x"], WALL_Y, spec["center_z"], mn.x, mx.x, mn.y, mx.y, mn.z, mx.z))
    print("      material %s: TEX_IMAGE->BaseColor=%s colours=%s rough=%.2f packed=%s path=%s | "
          "backing face Y=%.4f poster face Y=%.4f (proud %.4f) | bevel=%.4f"
          % (mat.name, linked, img.colorspace_settings.name, bsdf.inputs["Roughness"].default_value,
             img.packed_file is not None, img.filepath, WALL_Y - BACKING_T, WALL_Y - BACKING_T - POSTER_PROUD,
             POSTER_PROUD, BEVEL))

for band_name, cfg in BANDS.items():
    group = sorted((s for s in SPECS if s["band"] == band_name), key=lambda s: s["order"])
    print("  BAND %-5s clear X %.3f..%.3f | used X %.4f..%.4f | outer margin %.3f m, chalkboard margin %.3f m | "
          "top %.2f m, lowest bottom %.3f m"
          % (band_name, cfg["band_left"], cfg["band_right"], cfg["used_left"], cfg["used_right"],
             cfg["margin_outer"], cfg["margin_inner"], cfg["top_z"],
             min(s["bottom_z"] for s in group)))

# hard checks: names, transforms, wall contact, band bounds, no chalkboard overlap, packed images
names = sorted(o.name for o in col.objects)
expected = sorted(s["object"] for s in SPECS)
if names != expected:
    raise RuntimeError("Unexpected collection contents: %s" % names)
for spec in SPECS:
    ob = bpy.data.objects[spec["object"]]
    if tuple(round(v, 6) for v in ob.rotation_euler) != (0.0, 0.0, 0.0) or tuple(round(v, 6) for v in ob.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError("Unapplied rotation/scale on " + ob.name)
    mn, mx = wbbox(ob)
    if abs(mx.y - WALL_Y) > 1e-4:
        raise RuntimeError("%s is not flush on the front wall (max Y %.5f)" % (ob.name, mx.y))
    cfg = BANDS[spec["band"]]
    if not (cfg["used_left"] - 1e-4 <= mn.x and mx.x <= cfg["used_right"] + 1e-4):
        raise RuntimeError("%s leaves its clear wall band" % ob.name)
    if mn.x < CHALK_X and mx.x > -CHALK_X:
        raise RuntimeError("%s overlaps the chalkboard zone" % ob.name)
    if mn.z < 1.30:
        raise RuntimeError("%s hangs too low (Z min %.3f)" % (ob.name, mn.z))
    if mx.z > 2.55:
        raise RuntimeError("%s hangs too high (Z max %.3f)" % (ob.name, mx.z))
    mat = spec["material_data"]
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    tex = next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE")
    if not any(l.from_node.name == tex.name and l.to_node.name == bsdf.name and l.to_socket.name == "Base Color"
               for l in mat.node_tree.links):
        raise RuntimeError("TEX_IMAGE not wired to Base Color on " + mat.name)
    if tex.image.colorspace_settings.name != "sRGB" or tex.image.packed_file is None:
        raise RuntimeError("Image not sRGB/packed on " + mat.name)
    if abs(bsdf.inputs["Roughness"].default_value - 0.75) > 1e-4:
        raise RuntimeError("Unexpected roughness on " + mat.name)
if scene.camera is None or scene.camera.name != "CAM_Main":
    print("WARNING: active scene camera is", scene.camera.name if scene.camera else None)

print("POSTER MATERIALS:", [m.name for m in bpy.data.materials if m.name == "M_Frame_Wood" or m.name.startswith("M_Poster_")])
print("POSTER IMAGES:", [(i.name, tuple(i.size), i.colorspace_settings.name, i.packed_file is not None, i.filepath)
                         for i in bpy.data.images if i.name.startswith("TEX_Poster_")])
print("TOTAL OBJECTS / MATERIALS:", len(bpy.data.objects), "/", len(bpy.data.materials))
