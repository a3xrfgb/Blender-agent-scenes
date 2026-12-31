"""
Classroom Scene — one-shot build pipeline.

Runs the build scripts in order in the current Blender session, starting from a
clean data state. Scripts 01-05 are the exact code that built the delivered base scene;
06 moves the teacher desk and chair into the front-left corner and verifies clearances;
09_set_dressing.py adds the Mode C set dressing under 02_Set_Dressing (notebooks, open
textbooks, pencils, a wastebasket half-filled with 9 crumpled paper wads, chalk pieces,
a wall clock and pendant lights); 10_feature_cameras.py builds the 26 feature cameras
in 04_Cameras/CAMS_Feature (the 11 originals + door, bookcase, wall-shelves, world-map,
back-wall-quote, teacher-desk-props, Stage-11 teacher-desk books + pencil close-up
CAM_TeacherDeskBooksPencil, room-hardware overview and one dedicated camera per
room-hardware item: CAM_WallOutlets, CAM_ACUnit, CAM_LightSwitch, CAM_BaseboardTrim,
CAM_FireExtinguisher, CAM_CoatHooks, CAM_PowerStrip; CAM_Main stays the active camera);
11_science_posters.py mounts the four framed science posters in the dedicated
02_Set_Dressing/FrontWall_ScienceArt collection; 13_doors_and_corner_ball.py opens a real
double doorway with glazed oak doors in the right wall by the front-right corner and adds
the basketball there; 14_hanging_solar_system.py hangs the textured 3D solar-system mobile
under SD_HangingSolarSystem; 16_bookshelves.py builds the walnut back-wall bookcase and the
oak right-sidewall shelves, filling both with books (two dedicated collections under
02_Set_Dressing); 18_world_map.py hangs the framed political world map on the right
sidewall between those shelves and the corner doors (SD_RightWallMap, packed world_map.jpg);
19_backwall_quote.py hangs the framed Albert Einstein quote poster centred on the back wall
(SD_BackWallQuote, packed einstein_quote_poster.jpg); 20_blackboard_texture.py swaps the
chalkboard main texture to the packed photosynthesis chalk-art image (UV-mapped slate,
M_ENV_Slate_Chalkboard rebuilt around TEX_Chalkboard_Photosynthesis); 22_teacher_desk_props.py
dresses the teacher desk with TeacherDesk_Props (scattered textured textbooks, spiral
notebook, pen cup + 3 writing tools, loose pen/pencil, folded sunglasses, coffee mug,
sticky notes, wooden apple figurine; packs the 3 book-cover textures); 24_classroom_details.py
adds room-level hardware in Classroom_Details (6 wall outlets, floor-standing AC unit, light
switch, 4 baseboard trim infills, fire extinguisher with the packed wet-chemical sign label
texture, coat-hook cubby rail, floor surge strip with cable); 26_lookdev_cycles_mode_d.py is
the Mode D final lookdev pass: Cycles (GPU/OptiX, OIDN, AgX Medium High Contrast, exposure
0.8) + World HDRI (textures/HDRI/classroom_env.hdr, packed) + LGT_Key_Sun golden-hour sun
(low raking through the left windows; fills turned down) + bounded volumetric haze
(SM_Volumetric_Domain) + dust motes (SM_DustMotes) in 05_Atmosphere + PBR polish (albedo
clamped 0.04..0.85, Bump strength <= 0.08, Noise -> MapRange roughness variation, paper
micro-bump, Cycles glass with transparent-shadow light path) + CAM_Main re-aimed as a 35 mm
central-aisle view toward the chalkboard/front-wall science art (f/5.6; superseded by 30).
28_wood_pbr_textures.py is the Stage-10 wood pass: every wooden material (12 materials) is
rebuilt on packed Poly Haven 4K CC0 maps (Color, Normal GL, Roughness, derived Specular;
5 sets in textures/Wood: wooden_floor_01, dark_wood, oak_veneer_01, teak_veneer,
walnut_veneer) with a per-face grain-aligned "WoodUV" UV layer added to the wooden meshes
(shared helper scripts/wood_uv.py, also called by 16 and 24); object transforms and vertex
positions are untouched. Stage 11 adds no new build script:
10_feature_cameras.py gains the CAM_TeacherDeskBooksPencil 50 mm close-up of the teacher-desk
textbooks, spiral notebook, loose pen and pencil (293 objects, 27 cameras: 26 feature + CAM_Main).
30_main_camera_corner_wide.py is the Stage-12 camera pass: it overrides CAM_Main (last build
step after 26/28, followed by 31, 32 and 34) to a 16 mm wide establishing shot from the back-right corner — loc
(3.75, -2.75, 2.05), aim (-2.90, 2.20, 1.05), rot X 83.12 deg / Z 53.34 deg, DOF f/5.6 @
8.350 m, clip 0.08-100 — viewing the whole classroom; CAM_Main stays the active scene camera.
31_camera_passepartout.py is the Stage-13 pass: sets show_passepartout = True and
passepartout_alpha = 1.0 on every camera datablock (CAM_Main + 26 feature cameras = 27);
viewport-only display properties, render output is unchanged.
32_final_render_settings.py is the Stage-14 settings pass: sets 1920x1080 @ 100 % PNG RGB
opaque for all 27 cameras and scene.cycles.samples = 50 as the MAXIMUM samples for final
Cycles renders (adaptive 0.015 / min 16 and OIDN denoise unchanged). 33_render_all_cameras_1080p.py
renders every current camera (CAM_Main + 26 feature cameras) at 1920x1080 with max samples 50
into renders/cameras_1080p/<CAMERA>.png (27 files).
16_bookshelves.py (Stage 16 update) loads/packs four public-domain / CC0 antique bookbinder
and bookseller labels from Wikimedia Commons (textures/book_label_{barclay.jpg,puvill.jpg,
petzman.png,marbled.jpg}) as TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled} and maps them on
the OUTSIDE face only of the 108 spine labels across the 222 books (new M_Book_Label_*
materials + LabelUV layer on the two book meshes; book geometry and the 20261230 layout
unchanged).
24_classroom_details.py (Stage 16 update) rebuilds SM_PowerStrip_Cable with a smooth
24-segment Catmull-Rom cable (134 rings, 7,352 tris) that hangs from the wall plug, sweeps
around the strip's LEFT end outside the body and enters the strain-relief collar; the strip
anchor moved X -2.40 -> -2.35 (plug local x -0.010, still in the outlet at X -2.36).
Stage 17 adds no new build step: 16_bookshelves.py and 24_classroom_details.py now import
the shared scripts/wood_uv.py helper and call build_wood_uvs() at the end (28 uses the same
function), so re-running either on the finished scene keeps the grain-aligned WoodUV layer
on the walnut bookcase, oak right-wall shelves, 4 oak baseboard trim infills and oak
coat-hook rail (7 meshes that previously lost WoodUV on a live re-run and rendered as flat
brown). The 4K Poly Haven wood maps now show grain on the shelf frames and shelves again.
They also call the shared scripts/pbr_polish.py helper (polish_materials: Bump cap 0.08,
Noise->MapRange roughness variation, paper micro-bump), restoring the Stage-9 polish on the
9 rebuilt materials (4 M_Book_* + M_FireExtinguisher_Label, M_Metal_Red, M_Plastic_Dark,
M_Plastic_LightGray, M_Plastic_OffWhite) so the material graphs match a clean-room rebuild;
26 finds the nodes and skips them.
34_open_notebook_texture.py is the Stage-15 material pass: loads/packs
textures/open_notebook_photosynthesis.webp (2720x1530 WebP) as TEX_OpenNotebook_Photosynthesis,
adds the OpenNotebookUV layer to the five open student books SM_SD_Textbook_01..05 and maps
their 6 top page faces each (30 faces) to the new M_SD_OpenNotebook_Pages material -- the
open-notebook PHOTOSYNTHESIS spread fitted aspect-preserving across the page width with
cream paper bands near/far; 48 faces / 64 verts / transforms per book unchanged, the closed
notebooks are untouched.
35_wall_plaster_texture.py is the Stage-18 wall pass: loads/packs Poly Haven's free 4K CC0
painted-plaster set "Beige Wall 001" (beige_wall_001; diff sRGB, nor_gl, rough; 4096x4096,
3.0 m tile) as TEX_Wall_BeigeWall001_{Color,Normal,Roughness} (packed images 49-51 of 51),
adds the world-space planar "WallUV" layer (metres) to all 17 objects using
M_ENV_Plaster_Wall (back/front/right walls + 5 left piers / 4 lintels / 4 sills = the four
sides, plus the hallway diorama's wall faces; ENV_Door_Cutter gets WallUV too so Boolean
door reveals inherit the projection) and rebuilds M_ENV_Plaster_Wall around one Principled
BSDF: WallUV -> Mapping (1/3.0) -> Color sRGB -> HSV/tint -> Base Color; Normal GL -> Normal
Map (tangent, 0.55); Roughness -> Map Range (0.43-0.90 -> 0.62-0.90) -> Roughness; the old
procedural Noise/ColorRamp/Bump tree is removed (11 nodes; Bump nodes 28 -> 27). Geometry,
object/material counts (95) and the Stage-9/10/15/16/17 results are unchanged.
BUILD_SCRIPTS now has 24 entries (35 last); 07 saves classroom_scene18.blend +
Classroom_Scene.blend and keeps 01-17.
07 exports the manifest + .blend, 08 renders the two 1920x1080 delivery stills and 33 renders
all 27 cameras at 1080p (max samples 50); 12, 15, 17, 21, 23, 25, 27 and 29 render QA
previews separately (27 = Cycles lookdev previews, 29 = wood PBR previews).

Usage (from the "Classroom Scene" folder):

    # Validate / build only (no files written), safe in background:
    blender --background --factory-startup --python scripts/run_all.py

    # Rebuild, export manifest + .blend, then render stills:
    blender --background --factory-startup --python scripts/run_all.py -- --all

    # Options after "--":
    #   --reset   allow wiping the current file's data when Blender is NOT in background mode
    #   --save    run 07 (writes docs/scene_manifest.*, blend/classroom_scene18.blend,
    #             blend/Classroom_Scene.blend; classroom_scene01..17.blend stay untouched)
    #   --render  run 08 (two 1920x1080 stills) and 33 (all 27 cameras at 1920x1080 into
    #             renders/cameras_1080p/, max samples 50)

WARNING: the build starts by removing all objects and collections from the CURRENT
Blender file. In foreground mode it refuses to run unless "--reset" is passed. It never
saves over the currently open file; only "--save" writes blend/Classroom_Scene.blend
(via save_as_mainfile(copy=True)). Requires Blender 5.x (tested on 5.3.1).
"""
import os
import sys
import bpy

BUILD_SCRIPTS = [
    "01_environment.py",
    "02_world_lights_camera.py",
    "03_materials_world_lights_retune.py",
    "04_student_desks.py",
    "05_teacher_desk.py",
    "06_move_teacher_desk_to_corner.py",
    "09_set_dressing.py",
    "10_feature_cameras.py",
    "11_science_posters.py",
    "13_doors_and_corner_ball.py",
    "14_hanging_solar_system.py",
    "16_bookshelves.py",
    "18_world_map.py",
    "19_backwall_quote.py",
    "20_blackboard_texture.py",
    "22_teacher_desk_props.py",
    "24_classroom_details.py",
    "26_lookdev_cycles_mode_d.py",
    "28_wood_pbr_textures.py",
    "30_main_camera_corner_wide.py",
    "31_camera_passepartout.py",
    "32_final_render_settings.py",
    "34_open_notebook_texture.py",
    "35_wall_plaster_texture.py",
]


def _here():
    try:
        return os.path.dirname(os.path.abspath(__file__))
    except NameError:
        # Running from Blender's Text Editor: assume blend/Classroom_Scene.blend was opened.
        cand = os.path.join(os.path.dirname(os.path.abspath(bpy.data.filepath)), "..", "scripts")
        return os.path.abspath(cand)


HERE = _here()
ROOT = os.path.dirname(HERE)


def _args():
    argv = sys.argv
    return argv[argv.index("--") + 1:] if "--" in argv else []


def _parse(args):
    return {
        "reset": "--reset" in args,
        "save": "--save" in args or "--all" in args,
        "render": "--render" in args or "--all" in args,
    }


def reset_scene_data():
    """Remove all objects/collections and stray datablocks; keep the scene, world and settings."""
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    for coll in list(bpy.data.collections):
        bpy.data.collections.remove(coll)
    for blocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras,
                   bpy.data.lights, bpy.data.images, bpy.data.node_groups):
        for block in list(blocks):
            if block.users == 0:
                blocks.remove(block)
    try:
        bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    except Exception as exc:
        print("orphans_purge skipped:", exc)


def run_script(filename):
    path = os.path.join(HERE, filename)
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    ns = {"__name__": "__main__", "__file__": path, "CLASSROOM_ROOT": ROOT}
    print("\n" + "=" * 72)
    print("RUN", filename)
    print("=" * 72)
    exec(compile(source, path, "exec"), ns)
    return ns


def main():
    opts = _parse(_args())
    if not bpy.app.background and not opts["reset"]:
        print("Refusing to build in the foreground without --reset: this wipes all objects in")
        print("the current file. Open a fresh Blender file and re-run with: -- --reset")
        return
    reset_scene_data()
    for name in BUILD_SCRIPTS:
        run_script(name)
    if opts["save"]:
        run_script("07_export_manifest_and_blend.py")
    if opts["render"]:
        run_script("08_render_stills.py")
        run_script("33_render_all_cameras_1080p.py")
    print("\nRUN_ALL COMPLETE | objects:", len(bpy.data.objects),
          "| meshes:", sum(1 for o in bpy.data.objects if o.type == 'MESH'),
          "| save:", opts["save"], "| render:", opts["render"])


if __name__ == "__main__":
    main()
