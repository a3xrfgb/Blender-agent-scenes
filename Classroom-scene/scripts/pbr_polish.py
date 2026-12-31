"""pbr_polish.py -- Stage-17 shared helper for the Stage-9 material-polish rules
that 16_bookshelves.py and 24_classroom_details.py must keep when they rebuild their
materials on a finished scene.

Script 26 (_lookdev_cycles_mode_d) polishes every existing material on its Stage-9 pass:
  * Bump strengths capped at 0.08 (the 4 M_Book_* grain bumps start at 0.10)
  * unlinked Base Color clamped to 0.04..0.85 (M_Metal_Red blue 0.032 -> 0.04,
    M_Plastic_Dark 0.035/0.037 -> 0.04)
  * flat-roughness surface materials get Object -> Noise (scale 22) -> Map Range
    (0.35-0.65 -> rough +/- 0.05, or +/- 12 % below 0.25) -> Roughness
    (nodes "LD_RoughCoord" / "LD_RoughNoise" / "LD_RoughMap")
  * paper/print materials without a Bump node get a paper-grain micro-bump
    (Object -> Noise (scale 110) -> Bump 0.03 / distance 0.0003, "LD_PaperCoord" /
    "LD_PaperNoise" / "LD_PaperBump").

In the clean build 26 runs after 16/24, so the book/hardware materials receive these
rules. Re-running 16 or 24 on a finished scene recreates the materials from scratch; without
this helper the authored, unclamped Base Colors and missing nodes would diverge from the
clean-room build (scene16 already had the clamped/polished values). Calling
`polish_materials(...)` at the end of 16/24 keeps the rebuilt materials identical to the
clean room; when 26 runs later it finds the nodes and skips (idempotent). Node names,
locations and values mirror script 26.
"""
import bpy

ROUGH_COORD_NAME = "LD_RoughCoord"
ROUGH_NOISE_NAME = "LD_RoughNoise"
ROUGH_MAP_NAME = "LD_RoughMap"
PAPER_COORD_NAME = "LD_PaperCoord"
PAPER_NOISE_NAME = "LD_PaperNoise"
PAPER_BUMP_NAME = "LD_PaperBump"


def _bsdf(m):
    if m is None or m.node_tree is None:
        return None
    bs = [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"]
    return bs[0] if len(bs) == 1 else None


def add_roughness_variation(m):
    """Mirror of script 26's add_roughness_variation(); returns True if nodes were added."""
    bs = _bsdf(m)
    if bs is None:
        return False
    r = bs.inputs["Roughness"]
    if r.is_linked:
        return False
    nt = m.node_tree
    if nt.nodes.get(ROUGH_MAP_NAME) is not None:
        return False
    r0 = float(r.default_value)
    w = 0.05 if r0 >= 0.25 else max(0.004, 0.12 * r0)
    tmin, tmax = max(0.01, r0 - w), min(1.0, r0 + w)
    co = nt.nodes.new("ShaderNodeTexCoord"); co.name = ROUGH_COORD_NAME; co.location = (-960, -420)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.name = ROUGH_NOISE_NAME; nz.location = (-760, -420)
    nz.inputs["Scale"].default_value = 22.0
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.5
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.name = ROUGH_MAP_NAME; mr.location = (-520, -420)
    mr.clamp = True
    mr.inputs["From Min"].default_value = 0.35
    mr.inputs["From Max"].default_value = 0.65
    mr.inputs["To Min"].default_value = round(tmin, 4)
    mr.inputs["To Max"].default_value = round(tmax, 4)
    nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], r)
    return True


def ensure_paper_bump(m):
    """Mirror of script 26's ensure_paper_bump(); returns True if nodes were added."""
    bs = _bsdf(m)
    if bs is None or m.node_tree is None:
        return False
    nt = m.node_tree
    if any(n.type == "BUMP" for n in nt.nodes) or nt.nodes.get(PAPER_BUMP_NAME) is not None:
        return False
    co = nt.nodes.new("ShaderNodeTexCoord"); co.name = PAPER_COORD_NAME; co.location = (-760, -520)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.name = PAPER_NOISE_NAME; nz.location = (-560, -520)
    nz.inputs["Scale"].default_value = 110.0
    nz.inputs["Detail"].default_value = 2.0
    nz.inputs["Roughness"].default_value = 0.55
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.name = PAPER_BUMP_NAME; bmp.location = (-320, -520)
    bmp.inputs["Strength"].default_value = 0.03
    bmp.inputs["Distance"].default_value = 0.0003
    nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bs.inputs["Normal"])
    return True


def cap_bumps(m, cap=0.08):
    """Mirror of script 26's Bump-strength cap (<= 0.08); returns [(material, old_strength)]."""
    capped = []
    if m is None or m.node_tree is None:
        return capped
    for n in m.node_tree.nodes:
        if n.type == "BUMP" and n.inputs["Strength"].default_value > cap + 1e-6:
            old = n.inputs["Strength"].default_value
            n.inputs["Strength"].default_value = cap
            capped.append((m.name, round(old, 3)))
    return capped


def clamp_base_color(m, lo=0.04, hi=0.85):
    """Mirror of script 26's unlinked Base Color clamp (0.04..0.85); returns old RGB if clamped."""
    bs = _bsdf(m)
    if m is None or bs is None:
        return None
    bc = bs.inputs["Base Color"]
    if bc.is_linked:
        return None
    v = list(bc.default_value)
    nv = [min(hi, max(lo, float(c))) for c in v[:3]] + [v[3]]
    if any(abs(nv[i] - v[i]) > 1e-6 for i in range(3)):
        bc.default_value = tuple(nv)
        return tuple(round(float(c), 3) for c in v[:3])
    return None


def polish_materials(rough_names=(), paper_names=()):
    """Apply the Stage-9 Base Color clamp, Bump cap, roughness variation and paper-grain bump."""
    done = {"clamped": [], "capped": [], "rough": [], "paper": []}
    for name in tuple(rough_names) + tuple(paper_names):
        m = bpy.data.materials.get(name)
        if m is not None:
            old = clamp_base_color(m)
            if old is not None:
                done["clamped"].append((name, old))
            done["capped"].extend(cap_bumps(m))
    for name in rough_names:
        m = bpy.data.materials.get(name)
        if m is not None and add_roughness_variation(m):
            done["rough"].append(name)
    for name in paper_names:
        m = bpy.data.materials.get(name)
        if m is not None and ensure_paper_bump(m):
            done["paper"].append(name)
    return done
