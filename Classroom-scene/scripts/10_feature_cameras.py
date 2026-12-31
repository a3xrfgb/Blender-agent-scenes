"""
10_feature_cameras.py — Mode D feature cameras for the classroom scene.

Adds 26 named feature cameras under the dedicated collection 04_Cameras/CAMS_Feature:
  CAM_TeacherDesk, CAM_TeacherDeskDetail, CAM_TeacherDeskProps, CAM_TeacherDeskBooksPencil,
  CAM_Blackboard, CAM_BlackboardDetail,
  CAM_Book, CAM_Lamps, CAM_LampDetail, CAM_Windows, CAM_StudentDesks, CAM_Clock,
  CAM_DeskRow, CAM_Door, CAM_Bookcase, CAM_WallShelves, CAM_WorldMap,
  CAM_BackWallQuote,
  CAM_ClassroomDetails (overview) plus one dedicated camera per room-hardware item:
  CAM_WallOutlets, CAM_ACUnit, CAM_LightSwitch, CAM_BaseboardTrim,
  CAM_FireExtinguisher, CAM_CoatHooks, CAM_PowerStrip.

Self-contained and idempotent: removes only the objects inside CAMS_Feature and any
orphaned CAM_* camera datablocks, then rebuilds every feature camera from scratch.
CAM_Main (directly in 04_Cameras) is never modified and stays the active scene camera.
All cameras are real-world scaled, 36 mm sensor, 16:9 friendly framing, clip 0.08-100 m
(0.05-100 m on the eight close-up cameras) and DOF enabled with focus on the shot's subject.
"""
import bpy, math
from mathutils import Vector

scene = bpy.context.scene

# ---------------------------------------------------------------- collections
cam_parent = bpy.data.collections.get("04_Cameras")
if cam_parent is None:
    cam_parent = bpy.data.collections.new("04_Cameras")
    scene.collection.children.link(cam_parent)

feat_col = bpy.data.collections.get("CAMS_Feature")
if feat_col is None:
    feat_col = bpy.data.collections.new("CAMS_Feature")
if feat_col.name not in cam_parent.children:
    cam_parent.children.link(feat_col)

# ---------------------------------------------------------------- idempotent cleanup
for o in list(feat_col.objects):
    if o.name == "CAM_Main":
        # Never delete CAM_Main; only make sure it lives directly in 04_Cameras.
        feat_col.objects.unlink(o)
        if o.name not in cam_parent.objects:
            cam_parent.objects.link(o)
        continue
    data = o.data
    bpy.data.objects.remove(o, do_unlink=True)
    if data is not None and data.users == 0 and data.name in bpy.data.cameras:
        bpy.data.cameras.remove(data)
for cd in list(bpy.data.cameras):
    if cd.name.startswith("CAM_") and cd.name != "CAM_Main" and cd.users == 0:
        bpy.data.cameras.remove(cd)

# ---------------------------------------------------------------- camera table
# (name, lens mm, location, aim target, f-stop, clip start, shot description)
CAMERAS = [
    ("CAM_TeacherDesk", 32.0, (-0.25, 0.95, 1.32), (-3.42, 2.36, 0.70), 4.0, 0.08,
     "Teacher desk and chair in the front-left corner, window light behind"),
    ("CAM_TeacherDeskDetail", 50.0, (-2.52, 1.60, 1.16), (-3.36, 2.42, 0.775), 6.3, 0.05,
     "Teacher notebook and pencil on the leather blotter"),
    ("CAM_TeacherDeskProps", 34.0, (-1.80, 1.30, 1.56), (-3.42, 2.28, 0.775), 5.6, 0.08,
     "Teacher desk props: scattered textbooks, spiral notebook, pen cup, mug, sunglasses, sticky notes and wooden apple figurine"),
    ("CAM_TeacherDeskBooksPencil", 50.0, (-2.50, 1.54, 1.11), (-3.70, 2.165, 0.750), 6.3, 0.05,
     "Close-up of the scattered textbooks, spiral notebook, loose pen and pencil on the walnut teacher desk top, sunlit from the left windows"),
    ("CAM_Blackboard", 28.0, (0.20, -0.48, 1.76), (0.00, 3.24, 1.93), 8.0, 0.08,
     "Chalkboard slate, oak frame and tray, wall clock above"),
    ("CAM_BlackboardDetail", 40.0, (0.30, 2.52, 1.55), (-0.28, 3.15, 0.955), 5.6, 0.05,
     "Chalk tray close-up: eraser and coloured chalk sticks against the slate"),
    ("CAM_Book", 50.0, (0.44, 0.58, 1.12), (0.615, 1.375, 0.78), 7.1, 0.05,
     "Open textbook and pencil on student desk R1C3"),
    ("CAM_Lamps", 28.0, (0.55, 1.50, 1.60), (-2.05, -0.55, 2.56), 4.0, 0.08,
     "Two pendant ceiling lamps glowing under the oak beams"),
    ("CAM_LampDetail", 32.0, (0.85, 2.45, 1.55), (2.40, 1.30, 2.48), 4.0, 0.05,
     "Single pendant lamp close-up: enamel shade, cream reflector, bulb"),
    ("CAM_Windows", 32.0, (3.35, 0.05, 1.55), (-4.25, 0.00, 1.74), 8.0, 0.08,
     "Left wall with the four recessed oak windows and sunlit piers"),
    ("CAM_StudentDesks", 26.0, (0.30, 2.72, 1.72), (0.15, -1.60, 0.72), 5.6, 0.08,
     "Reverse angle from the teacher's end over the student desk grid"),
    ("CAM_Clock", 85.0, (0.55, 0.90, 1.95), (0.00, 3.21, 2.84), 4.0, 0.08,
     "Wall clock above the chalkboard, board top and beams"),
    ("CAM_DeskRow", 32.0, (1.28, -3.04, 1.16), (0.55, 0.40, 0.88), 4.0, 0.08,
     "Low aisle view along the student desks toward the chalkboard"),
    ("CAM_Door", 24.0, (2.20, -0.50, 1.30), (4.15, 2.15, 1.30), 6.3, 0.08,
     "Corner double doors with glazed lites, brass hardware, hallway daylight window, both right-wall posters, basketball and wastebasket"),
    ("CAM_Bookcase", 29.0, (-2.85, 0.45, 1.50), (-3.30, -3.08, 1.15), 6.3, 0.08,
     "Walnut bookcase on the back wall in the back-left corner: 8 book compartments, cabinet doors, brass knobs and crown"),
    ("CAM_WallShelves", 27.0, (1.55, -1.45, 1.58), (4.12, -1.40, 1.74), 6.3, 0.08,
     "Oak wall bookshelves on the right sidewall: 2 bays x 3 shelves filled with books"),
    ("CAM_WorldMap", 36.0, (1.85, 0.20, 1.62), (4.15, 0.48, 1.75), 6.3, 0.08,
     "Framed political world map on the right sidewall between the oak wall shelves and the corner doors"),
    ("CAM_BackWallQuote", 40.0, (0.35, -0.35, 1.60), (0.00, -3.25, 1.74), 6.3, 0.08,
     "Framed Albert Einstein quote poster centred on the back wall behind the student desks"),
    ("CAM_WallOutlets", 45.0, (-3.42, 0.755, 0.68), (-4.25, 0.755, 0.29), 5.6, 0.05,
     "Wall outlet close-up: matte off-white duplex receptacle on the left wall under window 3, oak baseboard trim below"),
    ("CAM_ACUnit", 34.0, (2.95, -1.88, 0.70), (4.08, -2.83, 0.31), 5.6, 0.08,
     "AC unit in the back-right corner: light-gray louvered cabinet, top exhaust grille, control bezel with green LED, plinth on the floor"),
    ("CAM_LightSwitch", 45.0, (3.05, 0.55, 1.35), (4.25, 1.20, 1.20), 5.6, 0.05,
     "Rocker light switch on the right wall at 1.2 m between the framed world map and the corner door casing"),
    ("CAM_BaseboardTrim", 35.0, (-3.45, -0.55, 0.34), (-4.25, 0.45, 0.10), 5.6, 0.05,
     "Left-wall oak baseboard trim infill under window 3 meeting the pier baseboards and floor along the perimeter"),
    ("CAM_FireExtinguisher", 40.0, (3.75, 2.02, 1.02), (4.04, 3.20, 0.96), 6.3, 0.08,
     "Wet-chemical fire extinguisher on the front wall right section: textured WET CHEMICAL sign label, red cylinder, steel valve/gauge/hose and wall bracket"),
    ("CAM_CoatHooks", 40.0, (2.55, -2.05, 1.62), (2.85, -3.25, 1.72), 5.6, 0.08,
     "Oak coat-hook cubby rail with five steel double hooks on the back wall right section, clear of CAM_Main sightlines"),
    ("CAM_PowerStrip", 34.0, (-1.75, 2.45, 0.55), (-2.42, 3.20, 0.19), 6.3, 0.08,
     "Floor surge strip and curved cable beside the teacher desk, rising to the plug in the teacher-area front-wall outlet"),
    ("CAM_ClassroomDetails", 30.0, (0.95, -0.45, 1.52), (3.75, -2.95, 0.95), 6.3, 0.08,
     "Room-level hardware overview: low-wall AC unit, coat-hook cubby rail and wall outlets in the back-right corner (right-wall outlet in view, back-wall outlet at the frame edge behind the desk row)"),
]

# ---------------------------------------------------------------- helpers
def aim(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def mesh_world_bbox(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = Vector((min(p[i] for p in pts) for i in range(3)))
    mx = Vector((max(p[i] for p in pts) for i in range(3)))
    return mn, mx

# ---------------------------------------------------------------- build cameras
bpy.context.view_layer.update()
mesh_boxes = []
for o in bpy.data.objects:
    if o.type == 'MESH':
        mesh_boxes.append((o.name, mesh_world_bbox(o)))

made = []
for name, lens, loc, target, fstop, clip_start, notes in CAMERAS:
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_width = 36.0
    cd.sensor_fit = 'AUTO'
    cd.clip_start = clip_start
    cd.clip_end = 100.0
    focus = (Vector(target) - Vector(loc)).length
    cd.dof.use_dof = True
    cd.dof.focus_distance = round(focus, 4)
    cd.dof.aperture_fstop = fstop
    ob = bpy.data.objects.new(name, cd)
    ob.location = loc
    feat_col.objects.link(ob)
    aim(ob, target)
    made.append((ob, target, notes))

bpy.context.view_layer.update()

# ---------------------------------------------------------------- safety checks
inside_hits = []
for ob, target, notes in made:
    p = Vector(ob.location)
    for nm, (mn, mx) in mesh_boxes:
        if all(mn[i] + 1e-4 < p[i] < mx[i] - 1e-4 for i in range(3)):
            inside_hits.append((ob.name, nm))
    if not (-4.25 < p.x < 4.25 and -3.25 < p.y < 3.25 and 0.0 < p.z < 3.20):
        inside_hits.append((ob.name, "outside room interior bounds"))

# ---------------------------------------------------------------- keep CAM_Main active
main_cam = bpy.data.objects.get("CAM_Main")
if main_cam is not None and scene.camera is None:
    scene.camera = main_cam

# ---------------------------------------------------------------- report
print("FEATURE CAMERAS (%d) in %s / %s:" % (len(feat_col.objects), cam_parent.name, feat_col.name))
for ob, target, notes in made:
    rot = [round(math.degrees(v), 2) for v in ob.rotation_euler]
    cd = ob.data
    print("  %-22s lens %5.1f mm | loc (%6.2f, %6.2f, %5.2f) | target (%6.2f, %6.2f, %5.2f) | rot %s | DOF f/%-4.1f @ %.2f m | clip %.2f-%.0f | %s"
          % (ob.name, cd.lens, ob.location.x, ob.location.y, ob.location.z,
             target[0], target[1], target[2], rot, cd.dof.aperture_fstop,
             cd.dof.focus_distance, cd.clip_start, cd.clip_end, notes))
print("CAMERA COLLECTION:", cam_parent.name, "-> direct:", sorted(o.name for o in cam_parent.objects),
      "| child", feat_col.name + ":", sorted(o.name for o in feat_col.objects))
print("ACTIVE SCENE CAMERA:", scene.camera.name if scene.camera else None,
      "| CAM_Main in 04_Cameras:", main_cam is not None and main_cam.name in cam_parent.objects,
      "| CAM_Main in CAMS_Feature:", main_cam is not None and main_cam.name in feat_col.objects)
print("ORPHAN CAMERA DATABLOCKS:", sorted(c.name for c in bpy.data.cameras if c.users == 0))
print("CAMERA PLACEMENT WARNINGS:", inside_hits if inside_hits else "none")
print("TOTAL CAMERA OBJECTS IN SCENE:", sum(1 for o in bpy.data.objects if o.type == 'CAMERA'))
