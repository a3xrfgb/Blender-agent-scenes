"""
17_render_shelf_previews.py — QA preview renders for the new bookcase and wall shelves.

Renders six 1280 x 720 PNGs into renders/previews/bookshelves/ : the overviews use the
saved CAM_Bookcase / CAM_WallShelves / CAM_WorldMap feature cameras, detail views use
temporary cameras (removed afterwards; CAM_Main stays active and render settings restored):
  bookcase_backwall.png        — rendered from the saved CAM_Bookcase: walnut bookcase in the
                                 back-left corner with the glazed cabinet doors, open shelves
                                 and all 8 book compartments
  bookcase_detail.png          — close oblique view of the upper bookcase shelves/books/crown
  shelf_rightwall.png          — rendered from the saved CAM_WallShelves: oak wall shelves on
                                 the right sidewall, all 2 x 3 book bays
  shelf_detail_rightwall.png   — close view of the right-wall shelf books, oak shelf boards
                                 and brass/cream spine labels
  world_map_rightwall.png      — rendered from the saved CAM_WorldMap: framed political world
                                 map on the right sidewall between the shelves and corner doors
  world_map_detail.png         — close oblique view of the world-map frame, print and trim

Usage:
    blender --background --python scripts/17_render_shelf_previews.py
"""
import os
import bpy
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "renders", "previews", "bookshelves")
scene = bpy.context.scene
os.makedirs(OUT_DIR, exist_ok=True)

required = ["SM_Bookcase_BackWall", "SM_Bookcase_BackWall_Books",
            "SM_WallShelf_RightWall", "SM_WallShelf_RightWall_Books"]
missing = [n for n in required if bpy.data.objects.get(n) is None]
if missing:
    raise RuntimeError("Run 16_bookshelves.py first; missing " + ", ".join(missing))

VIEWS = [
    dict(name="bookcase_backwall", cam="CAM_Bookcase",
         note="walnut back-wall bookcase, cabinet doors, open shelves + books (saved CAM_Bookcase)"),
    dict(name="bookcase_detail", loc=(-2.45, -1.25, 1.74), target=(-3.42, -2.92, 1.60), lens=42.0, fstop=5.6,
         note="upper bookcase shelves, book spines and crown"),
    dict(name="shelf_rightwall", cam="CAM_WallShelves",
         note="right sidewall oak shelves, three tiers + books (saved CAM_WallShelves)"),
    dict(name="shelf_detail_rightwall", loc=(3.28, -1.75, 1.87), target=(4.19, -1.20, 1.86), lens=45.0, fstop=5.6,
         note="close view of right-wall books, oak boards and spine labels"),
    dict(name="world_map_rightwall", cam="CAM_WorldMap",
         note="framed political world map next to the oak wall shelves (saved CAM_WorldMap)"),
    dict(name="world_map_detail", loc=(2.95, 0.30, 1.98), target=(4.20, 0.50, 1.90), lens=33.0, fstop=5.6,
         note="close oblique view of the world-map frame, title and print"),
]
for v in VIEWS:
    if "cam" in v and bpy.data.objects.get(v["cam"]) is None:
        raise RuntimeError("Saved camera missing: " + v["cam"] + " (run 10_feature_cameras.py)")

old_cam = scene.camera
old_fp = scene.render.filepath
old_fmt = scene.render.image_settings.file_format
old_mode = scene.render.image_settings.color_mode
old_rx, old_ry, old_pct = scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage
temp = []
try:
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    for v in VIEWS:
        if "cam" in v:
            ob = bpy.data.objects[v["cam"]]
        else:
            cd = bpy.data.cameras.new("TMP_ShelfCam_" + v["name"])
            cd.lens = v["lens"]
            cd.sensor_width = 36.0
            cd.sensor_fit = "AUTO"
            cd.clip_start = 0.04
            cd.clip_end = 100.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = v["fstop"]
            ob = bpy.data.objects.new("TMP_ShelfCam_" + v["name"], cd)
            scene.collection.objects.link(ob)
            temp.append((ob, cd))
            ob.location = Vector(v["loc"])
            ob.rotation_euler = (Vector(v["target"]) - Vector(v["loc"])).to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = (Vector(v["target"]) - Vector(v["loc"])).length
        scene.camera = ob
        out_path = os.path.join(OUT_DIR, v["name"] + ".png")
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("SHELF PREVIEW %-24s -> %s (%d bytes) | %s"
              % (v["name"], os.path.relpath(out_path, ROOT), os.path.getsize(out_path), v["note"]))
finally:
    scene.camera = old_cam
    scene.render.filepath = old_fp
    scene.render.image_settings.file_format = old_fmt
    scene.render.image_settings.color_mode = old_mode
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = old_rx, old_ry, old_pct
    for ob, cd in temp:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.cameras.remove(cd)

print("SHELF PREVIEWS DONE | active camera:", scene.camera.name if scene.camera else None,
      "| temp objects left:", [o.name for o in bpy.data.objects if o.name.startswith("TMP_")])
