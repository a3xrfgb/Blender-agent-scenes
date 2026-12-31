import bpy, math
from mathutils import Vector

scene = bpy.context.scene
COL_LIGHTS = bpy.data.collections["03_Lights"]
COL_CAMS = bpy.data.collections["04_Cameras"]

# ---------- World ----------
world = scene.world or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
wt = world.node_tree
for n in list(wt.nodes): wt.nodes.remove(n)
wout = wt.nodes.new("ShaderNodeOutputWorld")
wbg = wt.nodes.new("ShaderNodeBackground")
wbg.inputs["Color"].default_value = (0.40, 0.56, 0.82, 1.0)
wbg.inputs["Strength"].default_value = 1.6
wt.links.new(wbg.outputs["Background"], wout.inputs["Surface"])

# ---------- Light helpers ----------
def aim(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def add_sun(name, travel_dir, energy, color, angle_deg):
    ld = bpy.data.lights.new(name, type='SUN')
    ld.energy = energy; ld.color = color; ld.angle = math.radians(angle_deg)
    ob = bpy.data.objects.new(name, ld)
    COL_LIGHTS.objects.link(ob)
    ob.location = (-6.0, -1.0, 6.0)
    ob.rotation_euler = Vector(travel_dir).normalized().to_track_quat('-Z', 'Y').to_euler()
    return ob

def add_area(name, loc, target, energy, color, size, size_y=None, spread_deg=None):
    ld = bpy.data.lights.new(name, type='AREA')
    ld.energy = energy; ld.color = color
    if size_y is not None:
        ld.shape = 'RECTANGLE'; ld.size = size; ld.size_y = size_y
    else:
        ld.shape = 'DISK'; ld.size = size
    if spread_deg is not None and hasattr(ld, 'spread'):
        try: ld.spread = math.radians(spread_deg)
        except Exception: pass
    ob = bpy.data.objects.new(name, ld)
    ob.location = loc
    COL_LIGHTS.objects.link(ob)
    aim(ob, target)
    return ob

# ---------- Sun through the left-wall windows ----------
sun = add_sun("LGT_Sun_Key", (0.66, 0.30, -0.69), 5.0, (1.0, 0.90, 0.78), 1.8)
try: sun.data.use_shadow = True
except Exception: pass

# ---------- Cool sky fill from each window ----------
WIN_C = [-2.265, -0.755, 0.755, 2.265]
for i, yc in enumerate(WIN_C):
    add_area(f"LGT_WinFill_{i+1:02d}", (-4.08, yc, 1.90), (0.0, yc, 1.55),
             48.0, (0.72, 0.84, 1.0), 0.95, 1.80)

# ---------- Soft warm bounce fill from ceiling ----------
add_area("LGT_CeilingFill_01", (0.2, -1.55, 2.90), (0.2, -1.55, 0.0), 85.0, (1.0, 0.93, 0.85), 2.2)
add_area("LGT_CeilingFill_02", (0.2, 1.55, 2.90), (0.2, 1.55, 0.0), 85.0, (1.0, 0.93, 0.85), 2.2)

# ---------- Chalkboard wash light ----------
add_area("LGT_BoardWash", (0.0, 1.35, 2.86), (0.0, 3.25, 1.72), 38.0, (1.0, 0.95, 0.88), 1.7, 0.25)

# ---------- Camera ----------
cam_data = bpy.data.cameras.new("CAM_Main")
cam_data.lens = 20.0
cam_data.sensor_width = 36.0
cam_data.clip_start = 0.08
cam_data.clip_end = 100.0
cam_data.dof.use_dof = True
cam_data.dof.focus_distance = 6.4
cam_data.dof.aperture_fstop = 5.6
cam = bpy.data.objects.new("CAM_Main", cam_data)
cam.location = (3.35, -2.95, 1.58)
COL_CAMS.objects.link(cam)
aim(cam, (-1.25, 1.85, 1.55))
scene.camera = cam

# ---------- Render settings ----------
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
for attr, val in (("taa_render_samples", 64), ("use_raytracing", True), ("use_shadows", True),
                  ("shadow_ray_count", 2), ("shadow_step_count", 8), ("use_volumetric_shadows", True)):
    try:
        if hasattr(scene.eevee, attr):
            setattr(scene.eevee, attr, val)
    except Exception as e:
        print("eevee attr skip", attr, e)
print("engine:", scene.render.engine, "| eevee attrs:", [a for a in dir(scene.eevee) if 'ray' in a or 'shadow' in a or 'sample' in a][:20])

# ---------- Colour management: AgX view transform + Medium High Contrast look ----------
try:
    scene.display_settings.display_device = 'sRGB'
except Exception as e:
    print("display_device skip", e)
scene.view_settings.view_transform = 'AgX'
for _lk in ('AgX - Medium High Contrast', 'Medium High Contrast'):
    try:
        scene.view_settings.look = _lk
        break
    except Exception as e:
        print("look skip", _lk, e)
scene.view_settings.exposure = 0.0
scene.view_settings.gamma = 1.0
print("color management:", scene.view_settings.view_transform, "/", scene.view_settings.look)
print("lights:", len(COL_LIGHTS.objects), "| cameras:", len(COL_CAMS.objects), "| active cam:", scene.camera.name if scene.camera else None)
