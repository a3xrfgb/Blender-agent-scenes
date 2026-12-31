"""
30_main_camera_corner_wide.py -- Stage 12: put CAM_Main in the back-right corner of the
classroom and frame the whole room as a wide establishing shot.

Supersedes the Stage-9 35 mm central-aisle framing of CAM_Main at the user's request
("the main camera should be in the corner of the room, viewing the whole room"). Script 26
still built the 35 mm aisle camera during the pipeline; this script runs after it (last
entry of run_all.py BUILD_SCRIPTS) and overrides only the existing CAM_Main camera object
in 04_Cameras (no geometry, lights, materials, world, textures or other cameras are
changed; nothing is added or removed).

CAM_Main (final, Stage 12):
  lens 16.0 mm on the 36 mm sensor (sensor_fit AUTO, 16:9 frame -> ~96.7 deg horizontal,
  ~64.7 deg vertical FOV), PERSP; location (3.75, -2.75, 2.05) -- the back-right corner of
  the room (room interior X -4.25..4.25, Y -3.25..3.25, Z 0..3.20), 0.50 m in from the
  right wall and 0.50 m in from the back wall, 2.05 m above the floor; aim target
  (-2.90, 2.20, 1.05) toward the front-left (teacher-desk / chalkboard side) ->
  rotation X 83.12 deg / Z 53.34 deg (Y 0); DOF on, f/5.6 focused at 8.350 m (=
  |target - location|, fixed focus distance, no focus object; at 16 mm f/5.6 the depth of
  field is effectively the whole room); clip 0.08..100 m.
  Framed from the corner: the four left-wall windows with the HDRI sky, the walnut
  teacher desk/chair with props, all 16 student desks + chairs, the photosynthesis
  chalkboard with the clock, solar-system mobile, pendant lamps, ceiling beams and oak
  floor, the back-wall Einstein quote poster and walnut bookcase at the left edge, the
  front-wall science posters (inner pair + Atoms poster fully, Periodic Table partly
  behind the board edge/Volcano at the right edge), the wastebasket and the corner-door /
  basketball side wall at the right edge. The right-wall world map, oak wall shelves, the
  coat-hook rail and the AC unit sit behind/below the camera and are not in frame.
  Stays the active scene camera (scene.camera = CAM_Main).

Usage: run after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24, 26 and 28
(or via run_all.py, where 30 runs after 28 and before 31/32/34); safe to re-run.
"""
import bpy
import math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

scene = bpy.context.scene

LENS_MM = 16.0
SENSOR_MM = 36.0
LOC = Vector((3.75, -2.75, 2.05))
TARGET = Vector((-2.90, 2.20, 1.05))
FSTOP = 5.6
CLIP_START = 0.08
CLIP_END = 100.0

# ---------------------------------------------------------------- CAM_Main
cam = bpy.data.objects.get("CAM_Main")
if cam is None or cam.type != 'CAMERA':
    raise RuntimeError("CAM_Main camera object not found; run 02_world_lights_camera.py first")
cam_col = bpy.data.collections.get("04_Cameras")
if cam_col is None:
    cam_col = bpy.data.collections.new("04_Cameras")
    scene.collection.children.link(cam_col)
if cam.name not in cam_col.objects:
    for c in list(cam.users_collection):
        c.objects.unlink(cam)
    cam_col.objects.link(cam)

cd = cam.data
cd.type = 'PERSP'
cd.lens = LENS_MM
cd.sensor_width = SENSOR_MM
cd.sensor_fit = 'AUTO'
cd.clip_start = CLIP_START
cd.clip_end = CLIP_END
cam.location = LOC
cam.rotation_euler = (TARGET - LOC).to_track_quat('-Z', 'Y').to_euler()
focus = (TARGET - LOC).length
cd.dof.use_dof = True
cd.dof.focus_distance = round(focus, 4)
cd.dof.aperture_fstop = FSTOP
scene.camera = cam
bpy.context.view_layer.update()

# ---------------------------------------------------------------- report
rot_deg = [round(math.degrees(v), 2) for v in cam.rotation_euler]
h_fov = 2.0 * math.atan(SENSOR_MM / (2.0 * LENS_MM))
v_fov = 2.0 * math.atan((SENSOR_MM * scene.render.resolution_y / scene.render.resolution_x) / (2.0 * LENS_MM))
print("CAM_MAIN (Stage 12 corner wide): lens %.1f mm | sensor %.0f mm AUTO | loc (%.2f, %.2f, %.2f) | target (%.2f, %.2f, %.2f) | rot %s | DOF f/%.1f @ %.3f m | clip %.2f-%.0f | HFOV %.2f deg / VFOV %.2f deg"
      % (cd.lens, cd.sensor_width, cam.location.x, cam.location.y, cam.location.z,
         TARGET.x, TARGET.y, TARGET.z, rot_deg, cd.dof.aperture_fstop, cd.dof.focus_distance,
         cd.clip_start, cd.clip_end, math.degrees(h_fov), math.degrees(v_fov)))
print("CAM_MAIN active scene camera:", scene.camera == cam, "| collections:", [c.name for c in cam.users_collection])

# ---------------------------------------------------------------- validation
# inside-mesh + room-bounds check
hits = []
p = cam.location
for o in bpy.data.objects:
    if o.type != 'MESH' or o.name in ('SM_DustMotes', 'SM_Volumetric_Domain'):
        continue
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = [min(q[i] for q in pts) for i in range(3)]
    mx = [max(q[i] for q in pts) for i in range(3)]
    if all(mn[i] + 0.01 < p[i] < mx[i] - 0.01 for i in range(3)):
        hits.append(o.name)
room_ok = (-4.25 < p.x < 4.25 and -3.25 < p.y < 3.25 and 0.0 < p.z < 3.20)
print("CAM_MAIN placement: inside room bounds=%s | inside solid mesh hits=%s | distance to right wall %.2f m / back wall %.2f m / floor %.2f m"
      % (room_ok, hits if hits else "none", 4.25 - p.x, p.y + 3.25, p.z))

# subject framing check: project the bbox corners of key subjects, report screen-space bounds
W = scene.render.resolution_x
H = scene.render.resolution_y
subjects = ["ENV_Win01_Frame_Bottom", "ENV_Win04_Frame_Bottom", "SM_TeacherDesk", "SM_TeacherChair",
            "SM_Desk_Hero", "SM_Desk_R4C4", "SM_Chair_Hero", "SM_Chair_R4C4",
            "ENV_Chalkboard_Slate", "SM_SD_Clock", "SM_Poster_AtomModel", "SM_Poster_Planets",
            "SM_Bookcase_BackWall", "SM_Poster_EinsteinQuote", "SM_Solar_Sun", "SM_Solar_Neptune",
            "SM_SD_Pendant_01", "SM_SD_Pendant_03", "SM_TeacherBook_01", "SM_SD_CrumpledPaper_01",
            "SM_DoorCorner_Basketball"]
inside_n = 0
for name in subjects:
    o = bpy.data.objects.get(name)
    if o is None:
        print("  framing %-26s : MISSING OBJECT" % name)
        continue
    us, vs, ds = [], [], []
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        co = world_to_camera_view(scene, cam, w)
        us.append(co.x); vs.append(co.y); ds.append(co.z)
    vis = sum(1 for u, v, d in zip(us, vs, ds) if 0 <= u <= 1 and 0 <= v <= 1 and d > 0)
    if vis > 0:
        inside_n += 1
    print("  framing %-26s : u %5.2f..%5.2f  v %5.2f..%5.2f  depth %.1f..%.1f m  corners in frame %d/8"
          % (name, min(us), max(us), min(vs), max(vs), min(ds), max(ds), vis))
print("CAM_MAIN framing: %d/%d sampled subjects have geometry inside the frame" % (inside_n, len(subjects)))
