"""
26_lookdev_cycles_mode_d.py -- Mode D final lookdev pass (Cycles + HDRI + golden-hour sun +
bounded volumetric haze + atmospheric dust motes + PBR polish + CAM_Main aisle framing).

Does NOT move room/hero geometry. What it does (idempotent; only removes/rebuilds its own
lights/atmosphere objects/materials/world nodes):

1. Render / colour: CYCLES, GPU (OptiX -> CUDA -> CPU fallback), OpenImageDenoise,
   adaptive sampling (samples 192, preview 64), AgX view transform, 'AgX - Medium High
   Contrast' look, exposure 0.8. Volume bounces enabled for the haze.
2. World: loads textures/HDRI/classroom_env.hdr (Poly Haven "Qwantani Afternoon (Pure Sky)",
   4K 4096 x 2048 Radiance HDR, 17,665,729 B, CC0), packs it as TEX_HDRI_QwantaniAfternoon
   (path //../textures/HDRI/classroom_env.hdr), and rebuilds the World as
   Texture Coordinate (Generated) -> Mapping (rotation Z = 128.93 deg) -> Environment Texture
   -> Background (strength 1.1) -> World Output. The Mapping rotation places the HDRI's
   bright afternoon sun / sky (source image u = 0.6002, v = 0.7268) at azimuth 195 deg
   (outside the left window wall, slightly toward the back of the room); the HDRI sun disc
   is visible in the upper part of the left-wall windows.
3. Lights (03_Lights): replaces the old sun with LGT_Key_Sun (SUN, 5.2 W/m^2, disc 2.0 deg,
   ~4900 K colour (1.0, 0.84, 0.66)) entering through the left windows from azimuth 195 deg
   at 20 deg elevation (low golden-hour rake, window-mullion shadows across desks/floor).
   Interior fills are kept subtle so window sunlight dominates: LGT_WinFill_01..04 6 W each,
   LGT_CeilingFill_01/02 14 W each, LGT_BoardWash 14 W. Light count stays 8.
4. Atmosphere (05_Atmosphere):
   - SM_Volumetric_Domain: cube X -4.22..4.22, Y -3.22..3.22, Z 0.03..3.17 strictly inside
     the room envelope, material M_Atmo_Volumetric_Haze = Principled Volume (warm dust tint
     (1.0, 0.93, 0.84), density 0.005, anisotropy 0.65) wired ONLY to Volume output -> no
     surface shader, so it is a pure bounded haze volume (no solid shell visible to camera).
   - SM_DustMotes: 560 low-poly icosphere dust motes (subdivisions 1 = 20 tris each,
     radius 0.0015..0.0030 m, slight random anisotropy/rotation) scattered inside the sunlit
     window shafts (rays entering the four left-wall windows along the sun direction),
     material M_Atmo_DustMote = warm bright Principled BSDF (base (0.85, 0.82, 0.74),
     roughness 0.50, transmission 0.25, no emission). Deterministic seed 20261230.
5. PBR polish (all existing materials; geometry untouched):
   - M_ENV_Glass_Window rebuilt as Cycles architectural glass: Principled BSDF Transmission
     Weight 1.0, IOR 1.45, base (0.80, 0.83, 0.85), roughness driven by Noise -> MapRange
     (0.028..0.045), mixed (Light Path 'Is Shadow Ray') with a Transparent BSDF so sun/shadow
     rays pass cleanly through the panes while camera/glossy rays see glass.
   - Every material keeps exactly one Principled BSDF; unlinked Base Color channels are
     clamped into 0.04..0.85 (albedo extremes stay gentle for AgX).
   - Every Bump node strength is capped at <= 0.08.
   - Any surface material whose Roughness was a flat value gets a subtle Noise -> MapRange
     roughness variation (nodes LD_RoughCoord / LD_RoughNoise / LD_RoughMap); emissive
     materials and the glass are left on their own values.
   - M_Paper_Matte and the print materials (posters, world map, Einstein quote, textbook
     covers, extinguisher label) get a subtle paper-grain micro-bump (strength 0.03).
6. Camera: CAM_Main -> 35 mm, sensor 36 mm, location (0.0, -2.95, 1.50) in the central desk
   aisle, aimed at (0.0, 3.25, 1.55) toward the chalkboard and front-wall science art,
   DOF on, f/5.6, focus 6.20 m, clip 0.08-100. Stays the active scene camera.

Usage: run after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24 (or via run_all.py).
"""
import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Matrix, Euler

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scene = bpy.context.scene

# ---------------------------------------------------------------- constants
HDRI_FILE = os.path.join(ROOT, "textures", "HDRI", "classroom_env.hdr")
HDRI_NAME = "TEX_HDRI_QwantaniAfternoon"
HDRI_REL = "//../textures/HDRI/classroom_env.hdr"
HDRI_URL = "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_afternoon_puresky_4k.hdr"
HDRI_PAGE = "https://polyhaven.com/a/qwantani_afternoon_puresky"
HDRI_EXPECT_SIZE = (4096, 2048)
HDRI_EXPECT_BYTES = 17665729
HDRI_ROT_Z_DEG = 128.93          # places the HDRI sun (source u=0.6002, v=0.7268) at azimuth 195 deg
WORLD_STRENGTH = 1.1

SUN_AZ_DEG = 195.0               # direction TO the sun (atan2(y,x)); 180 = due -X (outside left wall)
SUN_EL_DEG = 20.0                # low golden-hour elevation
SUN_ENERGY = 5.2                 # W/m^2
SUN_ANGLE_DEG = 2.0
SUN_COLOR = (1.0, 0.84, 0.66)    # ~4900 K warm golden-hour white
FILL_WIN_ENERGY = 6.0
FILL_CEIL_ENERGY = 14.0
BOARD_WASH_ENERGY = 14.0

EXPOSURE = 0.8
SAMPLES = 192
PREVIEW_SAMPLES = 64
ADAPTIVE_THRESHOLD = 0.015

DOMAIN_MIN = Vector((-4.22, -3.22, 0.03))
DOMAIN_MAX = Vector((4.22, 3.22, 3.17))
VOL_DENSITY = 0.005
VOL_ANISO = 0.65
VOL_COLOR = (1.0, 0.93, 0.84, 1.0)

MOTE_COUNT = 560
MOTE_RMIN, MOTE_RMAX = 0.0015, 0.0030
MOTE_SEED = 20261230
WINDOW_GLASS_SPANS_Y = [(-2.74, -1.79), (-1.22, -0.28), (0.28, 1.22), (1.79, 2.74)]
WINDOW_Z = (0.96, 2.84)

CAM_LOC = Vector((0.0, -2.95, 1.50))
CAM_AIM = Vector((0.0, 3.25, 1.55))
CAM_LENS = 35.0
CAM_FSTOP = 5.6

PAPER_MATS = ["M_Paper_Matte", "M_Poster_PeriodicTable", "M_Poster_Planets", "M_Poster_AtomModel",
              "M_Poster_VolcanoDiagram", "M_Poster_WorldMap", "M_Poster_EinsteinQuote",
              "M_TeacherBook_01", "M_TeacherBook_02", "M_TeacherBook_03", "M_FireExtinguisher_Label"]
GLASS_MAT = "M_ENV_Glass_Window"
HAZE_MAT = "M_Atmo_Volumetric_Haze"
DUST_MAT = "M_Atmo_DustMote"

print("LOOKDEV 26: Cycles + HDRI + golden-hour sun + volumetric haze + dust motes + PBR polish ...")

# ---------------------------------------------------------------- validate HDRI input
if not os.path.isfile(HDRI_FILE):
    raise FileNotFoundError("HDRI missing: " + HDRI_FILE)
_hsize = os.path.getsize(HDRI_FILE)
if _hsize != HDRI_EXPECT_BYTES:
    raise RuntimeError("HDRI size %d != expected %d bytes" % (_hsize, HDRI_EXPECT_BYTES))

# ---------------------------------------------------------------- collections
col_lights = bpy.data.collections.get("03_Lights")
if col_lights is None:
    col_lights = bpy.data.collections.new("03_Lights")
    scene.collection.children.link(col_lights)
col_atm = bpy.data.collections.get("05_Atmosphere")
if col_atm is None:
    col_atm = bpy.data.collections.new("05_Atmosphere")
    scene.collection.children.link(col_atm)
col_cam = bpy.data.collections.get("04_Cameras")
if col_cam is None:
    col_cam = bpy.data.collections.new("04_Cameras")
    scene.collection.children.link(col_cam)

# ---------------------------------------------------------------- idempotent cleanup of own items
for nm in ("SM_Volumetric_Domain", "SM_DustMotes"):
    for o in list(bpy.data.objects):
        if o.name == nm or o.name.startswith(nm + "."):
            bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    if me.users == 0 and me.name in ("SM_Volumetric_Domain_mesh", "SM_DustMotes_mesh"):
        bpy.data.meshes.remove(me)
for mname in (HAZE_MAT, DUST_MAT):
    m = bpy.data.materials.get(mname)
    if m is not None:
        bpy.data.materials.remove(m, do_unlink=True)
for ln in ("LGT_Key_Sun", "LGT_Sun_Key"):
    for o in list(bpy.data.objects):
        if o.name == ln:
            ld = o.data
            bpy.data.objects.remove(o, do_unlink=True)
            if ld is not None and ld.users == 0 and ld.name in bpy.data.lights:
                bpy.data.lights.remove(ld)
for ld in list(bpy.data.lights):
    if ld.users == 0 and (ld.name == "LGT_Key_Sun" or ld.name.startswith("LGT_Key_Sun.") or ld.name == "LGT_Sun_Key"):
        bpy.data.lights.remove(ld)

# World / HDRI image rebuild
world = scene.world
if world is None:
    world = bpy.data.worlds.new("World")
    scene.world = world
world.use_nodes = True
world.node_tree.nodes.clear()
for im in list(bpy.data.images):
    if im.name == HDRI_NAME or im.name.startswith(HDRI_NAME + "."):
        bpy.data.images.remove(im)


# ================================================================ 1) render / colour management
def enable_cycles_gpu():
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except Exception as exc:
        scene.cycles.device = "CPU"
        return "CPU (no cycles prefs: %s)" % exc, []
    for backend in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
        except Exception:
            continue
        gpus = [d for d in prefs.devices if d.type == backend]
        if gpus:
            for d in prefs.devices:
                d.use = (d.type == backend)
            scene.cycles.device = "GPU"
            return backend, [d.name for d in gpus]
    try:
        prefs.compute_device_type = "NONE"
        for d in prefs.devices:
            d.use = (d.type == "CPU")
    except Exception:
        pass
    scene.cycles.device = "CPU"
    return "CPU", []


BACKEND, GPU_NAMES = enable_cycles_gpu()
scene.render.engine = "CYCLES"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.image_settings.color_depth = "8"
try:
    scene.render.use_persistent_data = True
except Exception:
    pass

cy = scene.cycles
cy.samples = SAMPLES
cy.preview_samples = PREVIEW_SAMPLES
cy.use_adaptive_sampling = True
cy.adaptive_threshold = ADAPTIVE_THRESHOLD
if hasattr(cy, "adaptive_min_samples"):
    cy.adaptive_min_samples = 16
cy.use_denoising = True
cy.denoiser = "OPENIMAGEDENOISE"
for attr, val in (("denoising_input_passes", "RGB_ALBEDO_NORMAL"), ("denoising_prefilter", "ACCURATE")):
    if hasattr(cy, attr):
        try:
            setattr(cy, attr, val)
        except Exception:
            pass
for attr, val in (("max_bounces", 12), ("diffuse_bounces", 4), ("glossy_bounces", 4),
                  ("transmission_bounces", 12), ("volume_bounces", 2), ("transparent_max_bounces", 16),
                  ("volume_step_rate", 1.0), ("volume_max_steps", 512), ("use_light_tree", True),
                  ("caustics_reflective", False), ("caustics_refractive", False),
                  ("sample_clamp_indirect", 10.0), ("sample_clamp_direct", 0.0), ("use_fast_gi", False)):
    if hasattr(cy, attr):
        try:
            setattr(cy, attr, val)
        except Exception:
            pass

vs = scene.view_settings
vs.view_transform = "AgX"
vs.look = "AgX - Medium High Contrast"
vs.exposure = EXPOSURE
vs.gamma = 1.0
scene.display_settings.display_device = "sRGB"

# ================================================================ 2) HDRI world + key sun
hdr = bpy.data.images.load(HDRI_FILE, check_existing=False)
hdr.name = HDRI_NAME
if tuple(int(v) for v in hdr.size) != HDRI_EXPECT_SIZE:
    raise RuntimeError("HDRI size %s != expected %s" % (tuple(hdr.size), HDRI_EXPECT_SIZE))
HDR_COLORSPACE = hdr.colorspace_settings.name
if not hdr.is_float:
    raise RuntimeError("HDRI image did not load as float")
hdr.pack()
hdr.filepath = HDRI_REL
hdr.filepath_raw = HDRI_REL
if hdr.packed_file is None or len(hdr.packed_file.data) != HDRI_EXPECT_BYTES:
    raise RuntimeError("HDRI failed to pack (%s bytes)" % (len(hdr.packed_file.data) if hdr.packed_file else None))
hdr["source_url"] = HDRI_URL
hdr["source_page"] = HDRI_PAGE
hdr["source_site"] = "Poly Haven (polyhaven.com) - 'Qwantani Afternoon (Pure Sky)' by Greg Zaal & Jarod Guest"
hdr["license"] = "CC0 (Poly Haven)"

wnt = world.node_tree
w_out = wnt.nodes.new("ShaderNodeOutputWorld"); w_out.location = (440, 0)
w_bg = wnt.nodes.new("ShaderNodeBackground"); w_bg.location = (180, 0)
w_bg.inputs["Strength"].default_value = WORLD_STRENGTH
w_env = wnt.nodes.new("ShaderNodeTexEnvironment"); w_env.location = (-130, 0)
w_env.image = hdr
w_env.projection = "EQUIRECTANGULAR"
w_env.interpolation = "Linear"
w_map = wnt.nodes.new("ShaderNodeMapping"); w_map.location = (-440, 0)
w_map.vector_type = "POINT"
w_map.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(HDRI_ROT_Z_DEG))
w_tc = wnt.nodes.new("ShaderNodeTexCoord"); w_tc.location = (-680, 0)
wnt.links.new(w_tc.outputs["Generated"], w_map.inputs["Vector"])
wnt.links.new(w_map.outputs["Vector"], w_env.inputs["Vector"])
wnt.links.new(w_env.outputs["Color"], w_bg.inputs["Color"])
wnt.links.new(w_bg.outputs["Background"], w_out.inputs["Surface"])
world["lookdev_hdri"] = "Qwantani Afternoon (Pure Sky) 4K HDR, packed; Mapping rot Z %.2f deg -> sun azimuth %.0f deg" % (HDRI_ROT_Z_DEG, SUN_AZ_DEG)


def sun_ray_dir(az_deg, el_deg):
    """Unit direction in which light travels: TO-sun az/el -> ray = -to_sun."""
    az, el = math.radians(az_deg), math.radians(el_deg)
    to_sun = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
    return -to_sun


SUN_RAY = sun_ray_dir(SUN_AZ_DEG, SUN_EL_DEG)
_sun_data = bpy.data.lights.new("LGT_Key_Sun", type="SUN")
_sun_data.energy = SUN_ENERGY
_sun_data.color = SUN_COLOR
_sun_data.angle = math.radians(SUN_ANGLE_DEG)
_sun_ob = bpy.data.objects.new("LGT_Key_Sun", _sun_data)
col_lights.objects.link(_sun_ob)
_sun_ob.location = Vector((-6.0, SUN_RAY.y / SUN_RAY.x * 6.0 if abs(SUN_RAY.x) > 1e-6 else 0.0, 6.0))
_sun_ob.rotation_euler = SUN_RAY.to_track_quat("-Z", "Y").to_euler()
_sun_ob["lookdev_role"] = "golden-hour key sun, azimuth %.1f deg, elevation %.1f deg" % (SUN_AZ_DEG, SUN_EL_DEG)

for i in range(1, 5):
    ob = bpy.data.objects.get("LGT_WinFill_%02d" % i)
    if ob is not None:
        ob.data.energy = FILL_WIN_ENERGY
for nm in ("LGT_CeilingFill_01", "LGT_CeilingFill_02"):
    ob = bpy.data.objects.get(nm)
    if ob is not None:
        ob.data.energy = FILL_CEIL_ENERGY
ob = bpy.data.objects.get("LGT_BoardWash")
if ob is not None:
    ob.data.energy = BOARD_WASH_ENERGY

# ================================================================ 3) volumetric haze domain + dust motes
def principled(name, color, rough=0.5, metal=0.0, spec=0.5, coat=0.0, coat_rough=0.03,
               emission=None, emission_strength=0.0, transmission=0.0, ior=1.45):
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
    if "IOR" in bs.inputs:
        bs.inputs["IOR"].default_value = ior
    if "Transmission Weight" in bs.inputs:
        bs.inputs["Transmission Weight"].default_value = transmission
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


def world_bbox(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))


# ---- volumetric haze material (Principled Volume only, no surface -> no solid shell)
M_HAZE, hnt, _ = principled(HAZE_MAT, (0.9, 0.86, 0.78), rough=0.5)
hnt.nodes.clear()
h_out = hnt.nodes.new("ShaderNodeOutputMaterial"); h_out.location = (320, 0)
h_pv = hnt.nodes.new("ShaderNodeVolumePrincipled"); h_pv.location = (0, 0); h_pv.name = "Haze Volume"
if "Color" in h_pv.inputs:
    h_pv.inputs["Color"].default_value = VOL_COLOR
if "Density" in h_pv.inputs:
    h_pv.inputs["Density"].default_value = VOL_DENSITY
if "Anisotropy" in h_pv.inputs:
    h_pv.inputs["Anisotropy"].default_value = VOL_ANISO
if "Emission Strength" in h_pv.inputs:
    h_pv.inputs["Emission Strength"].default_value = 0.0
hnt.links.new(h_pv.outputs[0], h_out.inputs["Volume"])
M_HAZE.diffuse_color = (0.9, 0.86, 0.78, 0.25)

# ---- domain mesh (axis-aligned interior cube)
_dmin, _dmax = DOMAIN_MIN, DOMAIN_MAX
_dsize = _dmax - _dmin
_dcen = (_dmax + _dmin) * 0.5
_bm = bmesh.new()
bmesh.ops.create_cube(_bm, size=1.0, matrix=Matrix.Translation(_dcen) @ Matrix.Diagonal((_dsize.x, _dsize.y, _dsize.z, 1.0)))
_dme = bpy.data.meshes.new("SM_Volumetric_Domain_mesh")
_bm.to_mesh(_dme); _bm.free()
_dme.materials.append(M_HAZE)
_dme.update()
DOMAIN = bpy.data.objects.new("SM_Volumetric_Domain", _dme)
col_atm.objects.link(DOMAIN)
DOMAIN.location = (0.0, 0.0, 0.0)
DOMAIN.rotation_euler = (0.0, 0.0, 0.0)
DOMAIN.scale = (1.0, 1.0, 1.0)
DOMAIN.display_type = "WIRE"
DOMAIN["lookdev_role"] = "bounded volumetric haze domain (Principled Volume only; no surface shader)"
DOMAIN["density"] = VOL_DENSITY
DOMAIN["anisotropy"] = VOL_ANISO

# ---- dust motes scattered inside the sunlit window shafts
_cam_box = CAM_LOC
_solid = []
for o in bpy.data.objects:
    if o.type != "MESH":
        continue
    if o.name in ("SM_Volumetric_Domain", "SM_DustMotes"):
        continue
    if o.name.startswith("ENV_Win") and ("Glass" in o.name or "Frame" in o.name or "Casing" in o.name):
        continue
    mn, mx = world_bbox(o)
    _solid.append((mn, mx))


def inside_solid(p, pad=0.012):
    for mn, mx in _solid:
        if (mn.x - pad < p.x < mx.x + pad) and (mn.y - pad < p.y < mx.y + pad) and (mn.z - pad < p.z < mx.z + pad):
            return True
    return False


_rng = random.Random(MOTE_SEED)
_mote_pts = []
_tries = 0
while len(_mote_pts) < MOTE_COUNT and _tries < MOTE_COUNT * 400:
    _tries += 1
    y0, y1 = WINDOW_GLASS_SPANS_Y[_rng.randrange(len(WINDOW_GLASS_SPANS_Y))]
    yw = _rng.uniform(y0, y1)
    zw = _rng.uniform(WINDOW_Z[0], WINDOW_Z[1])
    t = _rng.uniform(0.15, 8.6)
    p = Vector((-4.20 + t * SUN_RAY.x, yw + t * SUN_RAY.y, zw + t * SUN_RAY.z))
    if not (-4.15 < p.x < 3.45 and -3.05 < p.y < 3.05 and 0.25 < p.z < 3.02):
        continue
    if (p - _cam_box).length < 0.80:
        continue
    if inside_solid(p):
        continue
    _mote_pts.append(p)
if len(_mote_pts) < MOTE_COUNT:
    raise RuntimeError("Dust scatter placed only %d / %d motes" % (len(_mote_pts), MOTE_COUNT))

# canonical unit icosahedron (12 verts / 20 tris), outward winding enforced below
_phi = (1.0 + math.sqrt(5.0)) / 2.0
_ICO_V = [(-1, _phi, 0), (1, _phi, 0), (-1, -_phi, 0), (1, -_phi, 0),
          (0, -1, _phi), (0, 1, _phi), (0, -1, -_phi), (0, 1, -_phi),
          (_phi, 0, -1), (_phi, 0, 1), (-_phi, 0, -1), (-_phi, 0, 1)]
_inv = 1.0 / math.sqrt(1.0 + _phi * _phi)
_ICO_V = [Vector((v[0] * _inv, v[1] * _inv, v[2] * _inv)) for v in _ICO_V]
_ICO_F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
          (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
          (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
          (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
_fixed = []
for a, b, c in _ICO_F:
    va, vb, vc = _ICO_V[a], _ICO_V[b], _ICO_V[c]
    n = (vb - va).cross(vc - va)
    if n.dot(va + vb + vc) < 0.0:
        b, c = c, b
    _fixed.append((a, b, c))
_ICO_F = _fixed

_verts = []
_faces = []
for p in _mote_pts:
    rr = _rng.uniform(MOTE_RMIN, MOTE_RMAX)
    rot = Euler((_rng.uniform(0, 2 * math.pi), _rng.uniform(0, 2 * math.pi), _rng.uniform(0, 2 * math.pi)), "XYZ").to_matrix()
    sc = Vector((rr * _rng.uniform(0.80, 1.20), rr * _rng.uniform(0.80, 1.20), rr * _rng.uniform(0.80, 1.20)))
    off = len(_verts)
    for v in _ICO_V:
        w = rot @ Vector((v.x * sc.x, v.y * sc.y, v.z * sc.z)) + p
        _verts.append((w.x, w.y, w.z))
    for a, b, c in _ICO_F:
        _faces.append((off + a, off + b, off + c))
_mote_me = bpy.data.meshes.new("SM_DustMotes_mesh")
_mote_me.from_pydata(_verts, [], _faces)
_mote_me.update()
for _pl in _mote_me.polygons:
    _pl.use_smooth = True

M_DUST, _, _dbs = principled(DUST_MAT, (0.85, 0.82, 0.74), rough=0.50, spec=0.40, transmission=0.25, ior=1.10)
_mote_me.materials.append(M_DUST)
MOTES = bpy.data.objects.new("SM_DustMotes", _mote_me)
col_atm.objects.link(MOTES)
MOTES.location = (0.0, 0.0, 0.0)
MOTES.rotation_euler = (0.0, 0.0, 0.0)
MOTES.scale = (1.0, 1.0, 1.0)
MOTES["lookdev_role"] = "atmospheric dust motes in the sunlit window shafts (low-poly icospheres, no emission)"
MOTES["mote_count"] = MOTE_COUNT
MOTES["radius_min"] = MOTE_RMIN
MOTES["radius_max"] = MOTE_RMAX


# ================================================================ 4) PBR polish
def set_input(node, name, value, required=False):
    if name in node.inputs:
        node.inputs[name].default_value = value
        return True
    if required:
        raise RuntimeError("Principled input missing: %s" % name)
    return False


# ---- glass: Cycles transmission + light-path transparent-shadow trick
def rebuild_glass():
    m = bpy.data.materials.get(GLASS_MAT)
    if m is None:
        raise RuntimeError("Missing glass material " + GLASS_MAT)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (560, 0); out.name = "Glass Output"
    mix = nt.nodes.new("ShaderNodeMixShader"); mix.location = (300, 0); mix.name = "Glass Shadow Mix"
    bs = nt.nodes.new("ShaderNodeBsdfPrincipled"); bs.location = (-90, 90); bs.name = "Glass Principled"
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); tr.location = (-90, -220); tr.name = "Glass Shadow Transparent"
    lp = nt.nodes.new("ShaderNodeLightPath"); lp.location = (-350, 180); lp.name = "Glass LightPath"
    co = nt.nodes.new("ShaderNodeTexCoord"); co.location = (-800, -90); co.name = "Glass Coords"
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = (-590, -90); nz.name = "Glass Rough Noise"
    nz.inputs["Scale"].default_value = 7.0
    nz.inputs["Detail"].default_value = 1.5
    nz.inputs["Roughness"].default_value = 0.45
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.location = (-350, -90); mr.name = "Glass Rough Map"
    mr.clamp = True
    mr.inputs["From Min"].default_value = 0.35
    mr.inputs["From Max"].default_value = 0.65
    mr.inputs["To Min"].default_value = 0.028
    mr.inputs["To Max"].default_value = 0.045
    set_input(bs, "Base Color", (0.80, 0.83, 0.85, 1.0), True)
    set_input(bs, "Metallic", 0.0, True)
    set_input(bs, "Roughness", 0.035, True)
    set_input(bs, "IOR", 1.45, True)
    set_input(bs, "Alpha", 1.0, True)
    if not set_input(bs, "Transmission Weight", 1.0):
        raise RuntimeError("Principled BSDF has no Transmission Weight input in this Blender build")
    set_input(bs, "Specular IOR Level", 0.5)
    set_input(bs, "Coat Weight", 0.0)
    set_input(bs, "Emission Strength", 0.0)
    tr.inputs["Color"].default_value = (0.97, 0.985, 1.0, 1.0)
    nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bs.inputs["Roughness"])
    nt.links.new(lp.outputs["Is Shadow Ray"], mix.inputs[0])
    nt.links.new(bs.outputs["BSDF"], mix.inputs[1])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    m.diffuse_color = (0.80, 0.86, 0.92, 0.45)
    m.roughness = 0.035
    for attr, val in (("use_transparent_shadow", True), ("surface_render_method", "DITHERED")):
        if hasattr(m, attr):
            try:
                setattr(m, attr, val)
            except Exception:
                pass
    return m


GLASS = rebuild_glass()

BUMP_CAP = 0.08
_base_clamped = []
_rough_added = []
_bump_capped = []
_bump_added = []
_emissive_skipped = []
SURFACE_SKIP_ROUGH = {GLASS_MAT, HAZE_MAT, DUST_MAT}


def principled_of(m):
    if m is None or m.node_tree is None:
        return None
    bs = [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"]
    return bs[0] if len(bs) == 1 else None


def add_roughness_variation(m, bs):
    r = bs.inputs["Roughness"]
    if r.is_linked:
        return False
    nt = m.node_tree
    if nt.nodes.get("LD_RoughMap") is not None:
        return False
    r0 = float(r.default_value)
    w = 0.05 if r0 >= 0.25 else max(0.004, 0.12 * r0)
    tmin, tmax = max(0.01, r0 - w), min(1.0, r0 + w)
    co = nt.nodes.new("ShaderNodeTexCoord"); co.name = "LD_RoughCoord"; co.location = (-960, -420)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.name = "LD_RoughNoise"; nz.location = (-760, -420)
    nz.inputs["Scale"].default_value = 22.0
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.5
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.name = "LD_RoughMap"; mr.location = (-520, -420)
    mr.clamp = True
    mr.inputs["From Min"].default_value = 0.35
    mr.inputs["From Max"].default_value = 0.65
    mr.inputs["To Min"].default_value = round(tmin, 4)
    mr.inputs["To Max"].default_value = round(tmax, 4)
    nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], r)
    return True


def ensure_paper_bump(m, bs):
    nt = m.node_tree
    if any(n.type == "BUMP" for n in nt.nodes) or nt.nodes.get("LD_PaperBump") is not None:
        return False
    co = nt.nodes.new("ShaderNodeTexCoord"); co.name = "LD_PaperCoord"; co.location = (-760, -520)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.name = "LD_PaperNoise"; nz.location = (-560, -520)
    nz.inputs["Scale"].default_value = 110.0
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.55
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.name = "LD_PaperBump"; bmp.location = (-320, -520)
    bmp.inputs["Strength"].default_value = 0.03
    bmp.inputs["Distance"].default_value = 0.0003
    nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bs.inputs["Normal"])
    return True


for m in sorted(bpy.data.materials, key=lambda x: x.name):
    if m.node_tree is None:
        continue
    nt = m.node_tree
    bs = principled_of(m)
    # (a) cap all Bump strengths at 0.08
    for n in nt.nodes:
        if n.type == "BUMP" and n.inputs["Strength"].default_value > BUMP_CAP + 1e-6:
            old = n.inputs["Strength"].default_value
            n.inputs["Strength"].default_value = BUMP_CAP
            _bump_capped.append((m.name, round(old, 3)))
    if bs is None:
        continue
    # (b) clamp unlinked base colour channels into 0.04..0.85
    bc = bs.inputs["Base Color"]
    if not bc.is_linked and m.name != HAZE_MAT:
        v = list(bc.default_value)
        nv = [min(0.85, max(0.04, float(c))) for c in v[:3]] + [v[3]]
        if any(abs(nv[i] - v[i]) > 1e-6 for i in range(3)):
            bc.default_value = tuple(nv)
            _base_clamped.append((m.name, tuple(round(float(c), 3) for c in v[:3])))
    # (c) subtle Noise -> MapRange roughness variation where Roughness was flat
    em = bs.inputs.get("Emission Strength")
    em_val = float(em.default_value) if em is not None else 0.0
    if m.name in SURFACE_SKIP_ROUGH or em_val > 0.01:
        if em_val > 0.01:
            _emissive_skipped.append(m.name)
    else:
        if add_roughness_variation(m, bs):
            _rough_added.append(m.name)
    # (d) paper-grain micro-bump for paper / print materials that have no bump yet
    if m.name in PAPER_MATS and ensure_paper_bump(m, bs):
        _bump_added.append(m.name)

# ================================================================ 5) CAM_Main (35 mm aisle view)
cam = bpy.data.objects.get("CAM_Main")
if cam is None or cam.type != "CAMERA":
    raise RuntimeError("CAM_Main camera object missing")
cam.data.type = "PERSP"
cam.data.lens = CAM_LENS
cam.data.sensor_width = 36.0
cam.data.sensor_fit = "AUTO"
cam.data.clip_start = 0.08
cam.data.clip_end = 100.0
cam.location = CAM_LOC
cam.rotation_euler = (CAM_AIM - CAM_LOC).to_track_quat("-Z", "Y").to_euler()
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = round((CAM_AIM - CAM_LOC).length, 4)
cam.data.dof.aperture_fstop = CAM_FSTOP
scene.camera = cam

# ================================================================ 6) report / validation
bpy.context.view_layer.update()
print("CYCLES: engine=%s device=%s backend=%s gpus=%s samples=%d preview=%d denoiser=%s adaptive=%s@%.3f bounces(total/diff/gloss/trans/vol/transp)=%d/%d/%d/%d/%d/%d" % (
    scene.render.engine, cy.device, BACKEND, GPU_NAMES, cy.samples, cy.preview_samples, cy.denoiser,
    cy.use_adaptive_sampling, cy.adaptive_threshold, cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces,
    cy.transmission_bounces, cy.volume_bounces, cy.transparent_max_bounces))
print("COLOR: view=%s look=%s exposure=%.3f gamma=%.2f" % (vs.view_transform, vs.look, vs.exposure, vs.gamma))
print("HDRI: %s size=%s cs=%s float=%s packed=%s bytes=%d path=%s | Mapping rot Z=%.2f deg -> sun azimuth %.1f deg, elevation %.1f deg" % (
    hdr.name, tuple(int(v) for v in hdr.size), HDR_COLORSPACE, hdr.is_float, hdr.packed_file is not None,
    len(hdr.packed_file.data), hdr.filepath, HDRI_ROT_Z_DEG, SUN_AZ_DEG, (0.7268 - 0.5) * 180.0))
print("LIGHTS:")
for o in sorted([x for x in bpy.data.objects if x.type == "LIGHT"], key=lambda x: x.name):
    d = o.data
    print("  %-18s %-4s energy=%7.3f color=%s angle=%s rot_deg=%s" % (
        o.name, d.type, d.energy, tuple(round(x, 3) for x in d.color),
        ("%.2f deg" % math.degrees(d.angle)) if d.type == "SUN" else "-",
        [round(v * 57.2957795, 2) for v in o.rotation_euler]))
print("ATMOSPHERE domain: %s bbox X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f | density=%.4f anisotropy=%.2f color=%s | nodes=%s" % (
    DOMAIN.name, DOMAIN_MIN.x, DOMAIN_MAX.x, DOMAIN_MIN.y, DOMAIN_MAX.y, DOMAIN_MIN.z, DOMAIN_MAX.z,
    VOL_DENSITY, VOL_ANISO, VOL_COLOR[:3], [n.type for n in M_HAZE.node_tree.nodes]))
print("ATMOSPHERE dust: %s motes=%d verts=%d polys=%d radius=%.4f..%.4f m material=%s (transmission=%.2f, emission=%.2f) seed=%d tried=%d" % (
    MOTES.name, MOTE_COUNT, len(_mote_me.vertices), len(_mote_me.polygons), MOTE_RMIN, MOTE_RMAX, DUST_MAT,
    _dbs.inputs["Transmission Weight"].default_value if "Transmission Weight" in _dbs.inputs else 0.0,
    _dbs.inputs["Emission Strength"].default_value if "Emission Strength" in _dbs.inputs else 0.0, MOTE_SEED, _tries))
# dust bbox
_pts = [Vector(v.co) for v in _mote_me.vertices]
print("  dust bbox X %.3f..%.3f Y %.3f..%.3f Z %.3f..%.3f" % (
    min(p.x for p in _pts), max(p.x for p in _pts), min(p.y for p in _pts), max(p.y for p in _pts),
    min(p.z for p in _pts), max(p.z for p in _pts)))
print("MATERIALS: total=%d bump_capped=%d (%s) base_clamped=%d rough_variation_added=%d paper_bump_added=%d emissive_skipped=%s" % (
    len(bpy.data.materials), len(_bump_capped), _bump_capped, len(_base_clamped), len(_rough_added), len(_bump_added), _emissive_skipped))
print("  base_clamped:", _base_clamped)
print("  rough_variation_added:", _rough_added)
print("  paper_bump_added:", _bump_added)
print("GLASS %s nodes=%s" % (GLASS.name, sorted(n.type for n in GLASS.node_tree.nodes)))
print("CAM_Main: lens=%.1f mm sensor=%.1f loc=(%.3f, %.3f, %.3f) aim=(%.3f, %.3f, %.3f) rot_deg=%s fstop=%.2f focus=%.4f dof=%s clip=%.2f-%.0f active=%s" % (
    cam.data.lens, cam.data.sensor_width, cam.location.x, cam.location.y, cam.location.z,
    CAM_AIM.x, CAM_AIM.y, CAM_AIM.z, [round(v * 57.2957795, 2) for v in cam.rotation_euler],
    cam.data.dof.aperture_fstop, cam.data.dof.focus_distance, cam.data.dof.use_dof, cam.data.clip_start, cam.data.clip_end,
    scene.camera == cam))
print("LOOKDEV 26 COMPLETE | objects=%d meshes=%d lights=%d cameras=%d materials=%d world_nodes=%s" % (
    len(bpy.data.objects), sum(1 for o in bpy.data.objects if o.type == "MESH"),
    sum(1 for o in bpy.data.objects if o.type == "LIGHT"), sum(1 for o in bpy.data.objects if o.type == "CAMERA"),
    len(bpy.data.materials), [n.type for n in world.node_tree.nodes]))
