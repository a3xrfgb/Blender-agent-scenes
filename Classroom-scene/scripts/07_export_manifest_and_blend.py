"""
Classroom Scene — 07: export the scene manifest and save a copy of the .blend.

Read-only with respect to scene content: it inspects the current file, writes
docs/scene_manifest.json and docs/scene_manifest.md, then saves a copy of the
current scene to blend/classroom_scene18.blend (current numbered scene, Stage 18: Poly Haven
4K CC0 "Beige Wall 001" painted-plaster texture applied to all four walls — packed
TEX_Wall_BeigeWall001_Color / _Normal / _Roughness (images 49-51 of 51) + world-space planar
"WallUV" layer on all 17 M_ENV_Plaster_Wall users (back/front/right walls, 5 left piers,
4 lintels, 4 sills = 16 room wall meshes, plus the hallway diorama's wall faces;
ENV_Door_Cutter also gets WallUV for Boolean reveal faces) + rebuilt M_ENV_Plaster_Wall
(11 nodes: WallUV -> Mapping 1/3.0 -> Color sRGB -> HSV/tint -> Base Color; Normal GL ->
Normal Map 0.55; Roughness -> Map Range 0.43-0.90 -> 0.62-0.90 -> Roughness; old procedural
Noise/ColorRamp/Bump removed, Bump nodes 28 -> 27); 95 materials unchanged, geometry
unchanged 93,828 / 95,155 / 173,644. On top of Stage 17: WoodUV restored on the 7 wooden
meshes rebuilt by 16/24 (127 wood meshes / 3,240 wood faces) + pbr_polish.py keeping the
Stage-9 polish on rebuilt materials (all 95 material signatures matched scene16 / clean
room). On top of Stage 16: four public-domain / CC0 antique bookbinder and bookseller labels from Wikimedia Commons printed
on the OUTSIDE face only of the 108 spine labels across the 222 books — packed
TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled} (images 45-48), new M_Book_Label_{...}
materials (91-94 -> 95 total),
LabelUV layers on the two book meshes, book geometry unchanged; plus the Stage-16 power-strip
cable rebuild: smooth 24-segment Catmull-Rom cable (7,352 tris) looping around the strip's
LEFT end into its strain-relief collar, strip anchor moved X -2.40 → -2.35 so it clears the
teacher desk; geometry totals 93,828 / 95,155 / 173,644 — on top of the Stage-15
open-notebook "PHOTOSYNTHESIS" spread texture applied to all five open student notebooks
SM_SD_Textbook_01..05 — packed TEX_OpenNotebook_Photosynthesis + M_SD_OpenNotebook_Pages
material + OpenNotebookUV UV layer — and the Stage-14 final render settings for all 27 cameras — 1920x1080 @ 100 % PNG RGB opaque with
Cycles maximum samples = 50 — the Stage-13 viewport passepartout enabled on all 27 camera
datablocks with alpha 1.0, the Stage-12 active `CAM_Main` in the back-right corner as a 16 mm
wide establishing shot viewing the whole classroom — loc (3.75, -2.75, 2.05) → aim (-2.90,
2.20, 1.05), f/5.6 @ 8.35 m — the Stage-11 `CAM_TeacherDeskBooksPencil` feature camera, the
Stage-10 wood PBR textures
(the 12 wooden materials rebuilt with packed Poly Haven 4K Color/Normal/Roughness maps +
derived 4K Specular maps and a per-face grain-aligned "WoodUV" UV layer) and the Stage-9
Mode D lookdev: Cycles + HDRI world + golden-hour key sun + volumetric haze + dust motes +
PBR polish + Cycles glass — and the full classroom built in stages 1-8: room shell, hero furniture, Mode C/D set dressing, the FrontWall_ScienceArt posters, glazed
corner doors + basketball, hanging solar system, walnut bookcase and oak wall shelves with
222 books, framed world map, framed Einstein quote poster, photosynthesis chalkboard
texture, lived-in teacher-desk props, room-level hardware in 02_Set_Dressing/Classroom_Details
with the packed wet-chemical fire-extinguisher sign label, 26 feature cameras including one
per hardware item and the CAM_TeacherDeskBooksPencil close-up, and the packed 4K Poly Haven
HDRI textures/HDRI/classroom_env.hdr + 20 wood PBR maps) and an identical copy to
blend/Classroom_Scene.blend.
The earlier snapshots blend/classroom_scene01.blend (before the posters),
blend/classroom_scene02.blend (before the doors/basketball/solar system),
blend/classroom_scene03.blend (before the bookcase/shelves),
blend/classroom_scene04.blend (before the world map),
blend/classroom_scene05.blend (before the back-wall quote and chalkboard texture),
blend/classroom_scene06.blend (before the teacher-desk props),
blend/classroom_scene07.blend (before the room-level hardware details),
blend/classroom_scene08.blend (before the stage-9 Cycles/HDRI lookdev, 290 objects,
EEVEE), blend/classroom_scene09.blend (before the stage-10 4K wood PBR textures,
45,344,324 B), blend/classroom_scene10.blend (before the stage-11
CAM_TeacherDeskBooksPencil camera, 292 objects / 26 cameras, 218,327,300 B),
blend/classroom_scene11.blend (before the stage-12 corner-wide CAM_Main, 293 objects / 27
cameras, 218,332,836 B, corrected snapshot with Cycles samples 192),
blend/classroom_scene12.blend (before the stage-13 passepartout pass, 293 objects / 27
cameras, 218,332,836 B), blend/classroom_scene13.blend (before the stage-14 1080p /
max-samples-50 render settings, passepartout enabled, 293 objects / 27 cameras, 218,333,764 B),
blend/classroom_scene14.blend (before the stage-15 open-notebook texture pass, 293 objects /
27 cameras, 218,333,764 B), blend/classroom_scene15.blend (before the stage-16 book-label
/ power-strip cable pass, 293 objects / 27 cameras, 91 materials, 44 images, 218,706,883 B) and blend/classroom_scene16.blend (before the stage-17 wood-UV pass, 293
objects / 27 cameras / 95 materials / 48 images, 221,779,070 B) and
blend/classroom_scene17.blend (before the stage-18 wall-texture pass, 293 objects / 27
cameras / 95 materials / 48 images, 221,873,171 B) are left untouched.
Saving with copy=True keeps the currently open file path in Blender unchanged.

Usage (inside Blender, from the live scene or after run_all.py):
    blender --background --python scripts/run_all.py -- --save
    blender --background --python scripts/07_export_manifest_and_blend.py

Run this only after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24, 26, 28, 30,
31, 32, 34 and 35 have been applied (or from a file that was built from them).
"""
import bpy
import json
import math
import os
from mathutils import Vector

ROOT = os.environ.get("CLASSROOM_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scene = bpy.context.scene
os.makedirs(os.path.join(ROOT, "blend"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)

before_fp = bpy.data.filepath
# Make sure object matrices and modified (evaluated) bounds are current before measuring.
bpy.context.view_layer.update()


def wbbox(ob):
    if ob.type != 'MESH':
        return None
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = [min(p[i] for p in pts) for i in range(3)]
    mx = [max(p[i] for p in pts) for i in range(3)]
    return [[round(v, 5) for v in mn], [round(v, 5) for v in mx]]


def tree(c):
    return {
        "name": c.name,
        "objects": sorted(o.name for o in c.objects),
        "children": [tree(ch) for ch in sorted(c.children, key=lambda x: x.name)],
    }


tree_root = {
    "name": "Scene Collection",
    "objects": sorted(o.name for o in scene.collection.objects),
    "children": [tree(ch) for ch in sorted(scene.collection.children, key=lambda x: x.name)],
}


def flatten(t, prefix=""):
    rows = []
    p = (prefix + "/" + t["name"]) if prefix else t["name"]
    if t["name"] != "Scene Collection":
        rows.append((p, len(t["objects"])))
    for ch in t["children"]:
        rows += flatten(ch, p)
    return rows


coll_flat = flatten(tree_root)

# ---------- Objects ----------
objs = []
total_verts = total_polys = total_tris = 0
for ob in sorted(bpy.data.objects, key=lambda o: o.name):
    rec = {
        "name": ob.name,
        "type": ob.type,
        "collections": sorted(c.name for c in ob.users_collection),
        "location": [round(v, 4) for v in ob.location],
        "rotation_deg": [round(math.degrees(v), 3) for v in ob.rotation_euler],
        "scale": [round(v, 4) for v in ob.scale],
        "dimensions": [round(v, 4) for v in ob.dimensions],
        "world_bbox": wbbox(ob),
    }
    if ob.type == 'MESH':
        me = ob.data
        tris = sum(len(p.vertices) - 2 for p in me.polygons)
        rec.update({
            "mesh": me.name,
            "verts": len(me.vertices),
            "polys": len(me.polygons),
            "tris": tris,
            "materials": [m.name if m else None for m in me.materials],
            "modifiers": [{"name": m.name, "type": m.type} for m in ob.modifiers],
        })
        total_verts += len(me.vertices)
        total_polys += len(me.polygons)
        total_tris += tris
    elif ob.type == 'LIGHT':
        ld = ob.data
        rec.update({
            "light_name": ld.name,
            "light_type": ld.type,
            "energy": round(ld.energy, 4),
            "color": [round(v, 4) for v in ld.color],
            "angle_deg": round(math.degrees(ld.angle), 3) if ld.type == 'SUN' else None,
            "size": round(ld.size, 4) if ld.type == 'AREA' else None,
            "size_y": round(ld.size_y, 4) if ld.type == 'AREA' and ld.shape == 'RECTANGLE' else None,
            "shape": ld.shape if ld.type == 'AREA' else None,
        })
    elif ob.type == 'CAMERA':
        cd = ob.data
        rec.update({
            "camera_name": cd.name,
            "lens_mm": round(cd.lens, 3),
            "sensor_width_mm": round(cd.sensor_width, 3),
            "clip_start": cd.clip_start,
            "clip_end": cd.clip_end,
            "dof": {
                "use_dof": cd.dof.use_dof,
                "focus_distance": round(cd.dof.focus_distance, 3),
                "aperture_fstop": round(cd.dof.aperture_fstop, 2),
            },
            "passepartout": {
                "enabled": bool(cd.show_passepartout),
                "alpha": round(cd.passepartout_alpha, 3),
            },
            "is_scene_camera": scene.camera == ob,
        })
    objs.append(rec)

# ---------- Materials ----------
mats = []
for m in sorted(bpy.data.materials, key=lambda x: x.name):
    node_types = []
    if m.node_tree:
        node_types = sorted(set(n.type for n in m.node_tree.nodes))
    mats.append({"name": m.name, "users": m.users, "use_nodes": m.use_nodes, "node_types": node_types})

# ---------- World ----------
wt = scene.world.node_tree if scene.world and scene.world.use_nodes else None
world_info = {"name": scene.world.name if scene.world else None, "nodes": []}
if wt:
    for n in wt.nodes:
        d = {"name": n.name, "type": n.type}
        if n.type == 'BACKGROUND':
            d["color"] = [round(v, 4) for v in n.inputs["Color"].default_value]
            d["strength"] = round(n.inputs["Strength"].default_value, 4)
        if n.type == 'VALTORGB':
            d["ramp"] = [
                {"pos": round(e.position, 3), "color": [round(v, 4) for v in e.color]}
                for e in n.color_ramp.elements
            ]
        world_info["nodes"].append(d)

# ---------- Manifest ----------
r = scene.render
manifest = {
    "generated_by": "Blender " + bpy.app.version_string,
    "blender_version": bpy.app.version_string,
    "scene_name": scene.name,
    "units": {
        "system": scene.unit_settings.system,
        "scale_length": scene.unit_settings.scale_length,
        "length_unit": scene.unit_settings.length_unit,
    },
    "color_management": {
        "view_transform": scene.view_settings.view_transform,
        "look": scene.view_settings.look,
        "exposure": round(scene.view_settings.exposure, 4),
        "gamma": round(scene.view_settings.gamma, 4),
    },
    "render": {
        "engine": r.engine,
        "cycles_samples": int(scene.cycles.samples),
        "resolution_x": r.resolution_x,
        "resolution_y": r.resolution_y,
        "resolution_percentage": r.resolution_percentage,
        "film_transparent": r.film_transparent,
        "fps": r.fps,
    },
    "world": world_info,
    "collections": [{"path": p, "object_count": n} for p, n in coll_flat],
    "collection_tree": tree_root,
    "stats": {
        "objects": len(bpy.data.objects),
        "meshes": sum(1 for o in bpy.data.objects if o.type == 'MESH'),
        "lights": sum(1 for o in bpy.data.objects if o.type == 'LIGHT'),
        "cameras": sum(1 for o in bpy.data.objects if o.type == 'CAMERA'),
        "unique_mesh_datablocks": len(set(o.data.name for o in bpy.data.objects if o.type == 'MESH')),
        "materials": len(mats),
        "verts": total_verts,
        "polys": total_polys,
        "tris": total_tris,
    },
    "objects": objs,
    "materials": mats,
}
with open(os.path.join(ROOT, "docs", "scene_manifest.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(manifest, f, indent=2)

# ---------- Markdown manifest ----------
TICK = chr(96) * 3
L = []
L.append("# Scene Manifest — Classroom Scene")
L.append("")
L.append("Generated from the live scene in Blender " + bpy.app.version_string + " (read-only inspection).")
L.append("")
L.append("## Summary")
L.append("")
L.append("| Property | Value |")
L.append("|---|---|")
L.append("| Scene | " + str(scene.name) + " |")
L.append("| Units | " + scene.unit_settings.system + ", scale " + str(scene.unit_settings.scale_length) + ", " + scene.unit_settings.length_unit + " |")
L.append("| Color management | " + scene.view_settings.view_transform + " / " + scene.view_settings.look + " |")
L.append("| Render engine | " + r.engine + " |")
L.append("| Cycles max samples | " + str(scene.cycles.samples) + " |")
L.append("| Resolution | " + str(r.resolution_x) + " x " + str(r.resolution_y) + " @ " + str(r.resolution_percentage) + "% |")
L.append("| Objects | " + str(manifest["stats"]["objects"]) + " (" + str(manifest["stats"]["meshes"]) + " meshes, " + str(manifest["stats"]["lights"]) + " lights, " + str(manifest["stats"]["cameras"]) + " cameras) |")
L.append("| Unique mesh datablocks | " + str(manifest["stats"]["unique_mesh_datablocks"]) + " |")
L.append("| Geometry (base mesh) | " + str(total_verts) + " verts / " + str(total_polys) + " polys / " + str(total_tris) + " tris |")
L.append("| Materials | " + str(len(mats)) + " |")
L.append("")
L.append("## Collections")
L.append("")
L.append("| Collection path | Direct objects |")
L.append("|---|---|")
for p, n in coll_flat:
    L.append("| " + p + " | " + str(n) + " |")
L.append("")
L.append("## Materials")
L.append("")
L.append("| Material | Users | Description |")
L.append("|---|---|---|")
for m in mats:
    L.append("| " + m["name"] + " | " + str(m["users"]) + " | nodes: " + ", ".join(m["node_types"]) + " |")
L.append("")
L.append("## Lights")
L.append("")
L.append("| Light | Type | Energy (W) | Color (RGB) | Size / Angle | Location |")
L.append("|---|---|---|---|---|---|")
for o in objs:
    if o["type"] == 'LIGHT':
        if o["light_type"] == 'AREA':
            sz = str(o.get("size")) + (" x " + str(o.get("size_y")) if o.get("size_y") else "")
        else:
            sz = str(o.get("angle_deg")) + " deg"
        L.append("| " + o["name"] + " | " + o["light_type"] + " | " + str(o["energy"]) + " | " + str(o["color"]) + " | " + sz + " | " + str(o["location"]) + " |")
L.append("")
L.append("## Cameras")
L.append("")
active_cam = scene.camera.name if scene.camera else None
for o in objs:
    if o["type"] == 'CAMERA':
        tag = " — **active scene camera**" if o["name"] == active_cam else ""
        L.append("- **" + o["name"] + "**" + tag + " — lens " + str(o["lens_mm"]) + " mm, sensor " + str(o["sensor_width_mm"]) + " mm, location " + str(o["location"]) + ", rotation " + str(o["rotation_deg"]) + " deg, DOF " + str(o["dof"]) + ", passepartout " + str(o["passepartout"]["enabled"]) + " alpha " + str(o["passepartout"]["alpha"]))
L.append("")
L.append("## World")
L.append("")
L.append(TICK + "json")
L.append(json.dumps(world_info, indent=2))
L.append(TICK)
L.append("")
L.append("## Mesh objects")
L.append("")
L.append("| Object | Collection | Mesh | Verts | Polys | Tris | World bbox X / Y / Z (m) | Materials | Modifiers |")
L.append("|---|---|---|---|---|---|---|---|---|")
for o in objs:
    if o["type"] == 'MESH':
        bb = o["world_bbox"]
        L.append(
            "| " + o["name"] + " | " + ", ".join(o["collections"]) + " | " + o["mesh"] + " | "
            + str(o["verts"]) + " | " + str(o["polys"]) + " | " + str(o["tris"])
            + " | X " + str(bb[0][0]) + ".." + str(bb[1][0]) + "; Y " + str(bb[0][1]) + ".." + str(bb[1][1]) + "; Z " + str(bb[0][2]) + ".." + str(bb[1][2])
            + " | " + ", ".join(str(x) for x in o["materials"])
            + " | " + ", ".join(m["type"] for m in o["modifiers"]) + " |"
        )
L.append("")
with open(os.path.join(ROOT, "docs", "scene_manifest.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L))

# ---------- Save a copy of the live scene ----------
# classroom_scene01.blend stays as the earlier pre-poster snapshot (Mode C + Mode D).
# classroom_scene02.blend stays as the poster-stage snapshot (adds FrontWall_ScienceArt).
# classroom_scene03.blend stays as the door/solar stage snapshot.
# classroom_scene04.blend stays as the bookshelves-stage snapshot.
# classroom_scene05.blend stays as the world-map-stage snapshot (SD_RightWallMap + CAM_WorldMap).
# classroom_scene06.blend stays as the back-wall-quote / chalkboard-texture snapshot.
# classroom_scene07.blend stays as the teacher-desk-props snapshot (TeacherDesk_Props + CAM_TeacherDeskProps).
# classroom_scene08.blend stays as the stage-8 room-hardware snapshot (290 objects, EEVEE).
# classroom_scene09.blend stays as the stage-9 snapshot (Mode D lookdev: CYCLES + packed
# HDRI World + LGT_Key_Sun + SM_Volumetric_Domain/SM_DustMotes + PBR polish + 35 mm CAM_Main,
# 45,344,324 B). classroom_scene10.blend stays as the stage-10 snapshot (wood PBR textures:
# packed Poly Haven 4K wood Color/Normal/Roughness/Specular maps + WoodUV layers on the 12
# wooden materials; 292 objects / 26 cameras, 218,327,300 B). classroom_scene11.blend stays
# as the stage-11 snapshot (adds CAM_TeacherDeskBooksPencil; 293 objects / 27 cameras =
# 8 lights + 26 feature cameras + CAM_Main, 218,332,836 B, corrected samples 192).
# classroom_scene12.blend stays as the stage-12 snapshot (CAM_Main moved to the back-right
# corner, 16 mm wide whole-room view; 293 objects / 27 cameras, 218,332,836 B).
# classroom_scene13.blend stays as the stage-13 snapshot (viewport passepartout enabled on
# all 27 cameras with alpha 1.0; samples 192; 293 objects / 27 cameras, 218,333,764 B).
# classroom_scene14.blend stays as the stage-14 snapshot (1920x1080 / max samples 50 final
# render settings for all 27 cameras; 293 objects / 27 cameras, 218,333,764 B).
# classroom_scene15.blend stays as the stage-15 snapshot (open-notebook texture on the 5
# open student books; 293 objects / 27 cameras / 91 materials / 44 packed images,
# 218,706,883 B). classroom_scene16.blend stays as the stage-16 snapshot (label textures on
# the outside faces of 108 spine labels + rebuilt high-res power-strip cable; 293 objects /
# 27 cameras / 95 materials / 48 packed images, 221,779,070 B). classroom_scene17.blend stays
# as the stage-17 snapshot (WoodUV restored on the 7 wood meshes rebuilt by 16/24; 293 objects
# / 27 cameras / 95 materials / 48 packed images, 221,873,171 B). classroom_scene18.blend is
# the current numbered scene (Stage 18: 4K Poly Haven "Beige Wall 001" texture + WallUV on
# the 17 wall/hallway meshes, rebuilt M_ENV_Plaster_Wall; 293 objects / 27 cameras / 95
# materials / 51 packed images, 93,828 / 95,155 / 173,644 geometry); Classroom_Scene.blend
# is an identical in-sync copy.
blend_path = os.path.join(ROOT, "blend", "Classroom_Scene.blend")
numbered_path = os.path.join(ROOT, "blend", "classroom_scene18.blend")
previous_paths = [os.path.join(ROOT, "blend", "classroom_scene01.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene02.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene03.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene04.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene05.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene06.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene07.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene08.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene09.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene10.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene11.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene12.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene13.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene14.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene15.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene16.blend"),
                  os.path.join(ROOT, "blend", "classroom_scene17.blend")]
bpy.ops.wm.save_as_mainfile(filepath=numbered_path, copy=True, compress=False)
bpy.ops.wm.save_as_mainfile(filepath=blend_path, copy=True, compress=False)
after_fp = bpy.data.filepath

print("BLEND SAVED:", os.path.exists(blend_path), os.path.getsize(blend_path), "bytes")
print("CURRENT NUMBERED BLEND SAVED (classroom_scene18):", os.path.exists(numbered_path), os.path.getsize(numbered_path), "bytes")
for pp in previous_paths:
    print("PREVIOUS SNAPSHOT KEPT (%s):" % os.path.basename(pp), os.path.exists(pp),
          os.path.getsize(pp) if os.path.exists(pp) else 0, "bytes")
print("LIVE FILEPATH before/after:", repr(before_fp), "->", repr(after_fp))
print("STATS:", json.dumps(manifest["stats"]))
