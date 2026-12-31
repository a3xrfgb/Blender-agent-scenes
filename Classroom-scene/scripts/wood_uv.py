"""wood_uv.py -- shared "WoodUV" projection helper for the 12 wood-PBR materials.

`WoodUV` stores per-face planar coordinates in METRES: U along the grain direction
(the projection of the face's longest edge onto the face plane, or a fixed local axis
where configured), V across it. The wood materials in 28_wood_pbr_textures.py map this
layer through `Mapping` (scale 1/tile) into the packed 4K Poly Haven maps.

Stage 17: 16_bookshelves.py and 24_classroom_details.py recreate their wooden meshes
from scratch, so they call `build_wood_uvs()` at the end to keep the grain projection
on the bookcase, the wall shelf, the baseboard trim infills and the coat-hook rail
even when those scripts are re-run on the finished scene (without re-running 28).
28_wood_pbr_textures.py uses the same function for its initial pass.
"""
import bpy
from mathutils import Vector

UV_LAYER = "WoodUV"

# material name -> fixed local grain axis letter (None = longest-edge heuristic)
WOOD_MATERIALS = {
    "M_ENV_OakFloor_Worn": None,
    "M_ENV_OakBeam_X": None,
    "M_ENV_OakBeam_Y": None,
    "M_ENV_OakBeam_Z": None,
    "M_Frame_Wood": None,
    "M_ENV_OakWindow_X": None,
    "M_ENV_OakWindow_Y": None,
    "M_ENV_OakWindow_Z": None,
    "M_SD_Pencil_Wood": None,
    "M_Hero_Desk_Wood_Oak": None,
    "M_Desk_Wood": "X",
    "M_Hero_TeacherDesk_Walnut": None,
}


def build_wood_uvs(meshes=None, verbose=True):
    """Add/refresh the WoodUV layer on meshes that use a wood material.

    meshes: iterable of bpy Mesh datablocks (default: all bpy.data.meshes).
    Returns stats {'meshes', 'faces', 'wood_faces', 'fixed_faces'}.
    """
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    stats = {"meshes": 0, "faces": 0, "wood_faces": 0, "fixed_faces": 0}
    source = bpy.data.meshes if meshes is None else meshes
    for me in source:
        mat_for_index = {}
        for idx, m in enumerate(me.materials):
            if m is not None and m.name in WOOD_MATERIALS:
                mat_for_index[idx] = m.name
        if not mat_for_index:
            continue
        stats["meshes"] += 1
        uvl = me.uv_layers.get(UV_LAYER)
        if uvl is None:
            uvl = me.uv_layers.new(name=UV_LAYER)
        for poly in me.polygons:
            stats["faces"] += 1
            n = poly.normal.copy()
            if n.length < 1e-9:
                n = Vector((0.0, 0.0, 1.0))
            n.normalize()
            li_list = list(poly.loop_indices)
            coords = [me.vertices[me.loops[li].vertex_index].co for li in li_list]
            mname = mat_for_index.get(poly.material_index)
            fixed = WOOD_MATERIALS.get(mname) if mname else None
            if not mname:
                fixed = None
            if fixed:
                stats["wood_faces"] += 1
                stats["fixed_faces"] += 1
                g = {"X": Vector((1.0, 0.0, 0.0)), "Y": Vector((0.0, 1.0, 0.0)),
                     "Z": Vector((0.0, 0.0, 1.0))}[fixed]
                t = g - n * g.dot(n)
            else:
                if mname:
                    stats["wood_faces"] += 1
                # longest edge of the face = piece length direction (beam/casing/stile/rail/slat)
                best_len = -1.0
                best = None
                count = len(coords)
                for k in range(count):
                    d = coords[(k + 1) % count] - coords[k]
                    L = d.length
                    if L > best_len:
                        best_len = L
                        best = d
                if best is None or best_len <= 0.0:
                    best = n.orthogonal()
                t = best - n * best.dot(n)
            if t.length < 1e-7:
                t = n.orthogonal()
            t.normalize()
            b = n.cross(t)
            if b.length < 1e-7:
                b = n.orthogonal()
            b.normalize()
            for li, co in zip(li_list, coords):
                uvl.data[li].uv = (co.dot(t), co.dot(b))
    if verbose:
        print("  WOOD UV: %(meshes)d wood meshes, %(faces)d faces (%(wood_faces)d on wood, "
              "%(fixed_faces)d fixed-axis)" % stats)
    return stats
