# Classroom Scene — QA Report

Scope: the delivered scene in `blend/classroom_scene18.blend` (Stage 18: Poly Haven 4K CC0
**"Beige Wall 001"** painted-plaster texture applied to **all four walls** — packed
`TEX_Wall_BeigeWall001_{Color,Normal,Roughness}` (the 49th–51st packed images of 51 in pack order; `bpy.data.images` list indices 30–32) + world-space planar
`WallUV` on all 17 `M_ENV_Plaster_Wall` meshes (back / front / right + 5 left piers, 4
lintels, 4 sills + the hallway diorama walls in `ENV_Door_Exterior`) and on
`ENV_Door_Cutter` + rebuilt `M_ENV_Plaster_Wall` (11 nodes: Color sRGB → HSV 0.84/1.34 →
tint → Base Color; Normal Map tangent 0.55; Roughness Map Range 0.43–0.90 → 0.62–0.90;
old procedural Noise/ColorRamp/Bump removed, Bump nodes 28 → 27); materials still 95
(56 → 55 procedural + 39 → 40 image-textured), packed images 48 → 51, geometry unchanged
93,828 / 95,155 / 173,644; on top of Stage 17: the grain-aligned `WoodUV` projection restored
on the 7 wooden meshes rebuilt by scripts 16/24 — walnut back-wall bookcase
`SM_Bookcase_BackWall`, oak right-wall shelves `SM_WallShelf_RightWall`, 4 oak baseboard trim
infills `SM_Baseboard_Trim_01..04`, oak coat-hook rail `SM_CoatHooks` — through the shared
`scripts/wood_uv.py` helper (all **127 wood meshes / 3,240 wood faces** valid, 0 missing)
and `scripts/pbr_polish.py` mirroring script 26's Stage-9 polish on the 9 rebuilt materials
(all 95 material signatures of scene17 = scene16 = clean room, 0 diffs; 0 Base Color
violations); on top of Stage 16:
four public-domain / CC0 antique bookbinder & bookseller label scans from Wikimedia Commons printed on the OUTSIDE face only of the 108
spine labels across the 222 shelf books — packed `TEX_BookLabel_{Barclay,Puvill,Petzman,
Marbled}` (images 45–48), new `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}` materials
(materials 92–95) and `LabelUV` layers on the two book meshes, book geometry unchanged —
plus the rebuilt power-strip cable `SM_PowerStrip_Cable`: strip anchor moved X −2.40 →
−2.35, smooth 24-segment Catmull-Rom cable (134 rings, 7,352 tris) looping around the
strip's left end outside the body into its strain-relief collar; on top of Stage 15: the
supplied open-notebook "PHOTOSYNTHESIS"
spread texture applied to all five open student books `SM_SD_Textbook_01..05` — packed
`TEX_OpenNotebook_Photosynthesis` (44th image), `M_SD_OpenNotebook_Pages` material (91st
material) and `OpenNotebookUV` layer — Stage 14: final render settings for all 27 cameras —
1920 × 1080 @ 100 % PNG RGB and Cycles maximum 50 samples — plus the all-camera 1080p
render pass, Stage 13: viewport passepartout enabled at opacity 1.0 on all 27 camera
datablocks, Stage 12: `CAM_Main` moved to the back-right corner as a 16 mm wide
establishing view of the whole classroom, the Stage-11 `CAM_TeacherDeskBooksPencil` feature
camera, the Stage-10 wood PBR textures and the Stage-9 Mode D lookdev; and its in-sync copy
`blend/Classroom_Scene.blend`), its build scripts, the `textures/` inputs (27 images +
`textures/HDRI/classroom_env.hdr` + 3 wall JPGs under `textures/Wall/beige_wall_001/` + 20
wood JPGs under `textures/Wood/` = 51 files), the generated manifest, `credits.md`, and the
renders and test previews under `renders/`.
`blend/classroom_scene01.blend` (pre-poster), `classroom_scene02.blend` (poster stage),
`classroom_scene03.blend` (door/solar stage), `classroom_scene04.blend` (bookshelf stage),
`classroom_scene05.blend` (world-map stage), `classroom_scene06.blend`
(back-wall-quote / chalkboard stage), `classroom_scene07.blend` (teacher-desk props stage),
`classroom_scene08.blend` (room-hardware stage, EEVEE, 290 objects),
`classroom_scene09.blend` (Stage-9 lookdev, 23 textures, 45,344,324 B),
`classroom_scene10.blend` (Stage-10 wood PBR textures, 292 objects / 26 cameras, 43
textures, 218,327,300 B), `classroom_scene11.blend` (Stage-11 teacher-desk books/pencil
camera, 293 objects / 27 cameras, 218,332,836 B — corrected snapshot with Cycles samples
192), `classroom_scene12.blend` (Stage-12 corner-wide `CAM_Main`, 293 objects / 27 cameras,
218,332,836 B, samples 192), `classroom_scene13.blend` (Stage-13 passepartout pass, 293
objects / 27 cameras, 218,333,764 B, samples 192), `classroom_scene14.blend` (Stage-14
final render settings, 293 objects / 27 cameras, 218,333,764 B, samples 50),
`classroom_scene15.blend` (Stage-15 open-notebook pass, 293 objects / 27 cameras, 91
materials, 44 packed images, 218,706,883 B, samples 50), `classroom_scene16.blend`
(Stage-16 book-label / cable pass, 293 objects / 27 cameras, 95 materials, 48 packed
images, 221,779,070 B, samples 50) and `classroom_scene17.blend` (Stage-17 wood-UV pass, 293
objects / 27 cameras, 95 materials, 48 packed images, 221,873,171 B, samples 50) are kept
as earlier snapshots.
Measurements were taken read-only from the live scene (Blender 5.3.1), from the saved
`classroom_scene12/13/14/15/16/17/18.blend` files and from `docs/scene_manifest.json`; the full
build (01–06 + 09 + 10 + 11 + 13 + 14 + 16 + 18 + 19 + 20 + 22 + 24 + 26 + 28 + 30 + 31 + 32
+ 34 + 35 + export + both Cycles stills + all 27 camera renders) was re-run from scratch in a
clean headless Blender 5.3.1 session (exit 0, **459.4 s** on the RTX 3090, run
alongside the render pass) to confirm reproducibility, and the current blend pair plus
scene12/13/14/15/16/17 were reopened headlessly and checked.

**Overall verdict: PASS** — no FAIL-level findings. WARN/INFO notes and optional improvements
are listed at the end.

## 1. Scene summary

| Check | Result | Status |
|---|---|---|
| Blender version | 5.3.1 for both the delivered scene and the clean-room rebuild (earlier 5.2.0 LTS / 5.3.1 rebuilds verified the earlier stages) | PASS |
| Units | Metric, scale 1.0, metres | PASS |
| Render engine | **`CYCLES`** (GPU via OptiX on the build machine, CUDA/CPU fallback; `device = GPU`; OpenImageDenoise denoiser; **maximum 50 samples** — Stage 14: `scene.cycles.samples = 50`; adaptive sampling 0.015, min 16; preview samples 64; bounces 12/4/4/12/2/16 total/diffuse/glossy/transmission/volume/transparent; light tree on) | PASS |
| Resolution / output | **1920 × 1080 @ 100 %** (1080p, Stage 14), pixel aspect 1.0, film opaque, PNG RGB 8-bit — scene-level settings shared by all 27 cameras | PASS |
| Colour management | AgX / `AgX - Medium High Contrast`, exposure **0.8**, gamma 1.0 | PASS |
| Objects | **293** total: 258 mesh, 8 light, **27 camera** (includes one hidden Boolean cutter); Stage 11 adds the 1 camera `CAM_TeacherDeskBooksPencil`; Stages 15, 16, 17 and 18 add no objects | PASS |
| Unique mesh datablocks | **226** (32 shared desk/chair instances + 3 pendants sharing one mesh; 4 science posters, 6 door/corner parts, 13 solar-system meshes, 4 bookshelf/book meshes, the world-map assembly, the Einstein-quote assembly, all 15 teacher-desk props, all 15 room-hardware objects, `SM_Volumetric_Domain` and `SM_DustMotes` are unique; 9 unique paper wads) | PASS |
| Geometry (base mesh, pre-modifier; object-instance sums across the 258 mesh objects — the 226 unique mesh datablocks sum to 57,656 / 61,353 / 104,160) | **93,828 verts / 95,155 polys / 173,644 tris** — Stage 9 adds `SM_Volumetric_Domain` (8 / 6 / 12) and `SM_DustMotes` (6,720 / 11,200 / 11,200); Classroom_Details adds 6,416 / 6,600 / 12,144 incl. the extinguisher label (cable now 3,728 / 3,716 / 7,352, +3,096 / +3,110 / +6,192 vs the Stage-8 632 / 606 / 1,160); the rebuilt hollow pen-cup brass ring in `SM_PenCup` adds +78 / +40 / +160 vs stage 7; Stage 10/15 add no geometry (UV layers + material slots only); **Stage 16** changes only the `SM_PowerStrip_Cable` mesh (+3,096 verts / +3,110 polys / +6,192 tris; 4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176 book-mesh counts unchanged); **Stage 17** adds only UV data (`WoodUV` on 7 rebuilt wood meshes: bookcase 534 polys, wall shelf 42, 4 trims, coat-hook rail); **Stage 18** adds only `WallUV` on 17 wall/hallway meshes (224 verts / 168 polys) + `ENV_Door_Cutter` — vertex/poly/tri totals and transforms unchanged | PASS |
| Materials | **95**, all named `M_*`: **55 procedural + 40 image-textured** (28 non-wood image-textured: 6 `M_Poster_*` + `M_ENV_Slate_Chalkboard` + 11 solar maps + 3 `M_TeacherBook_*` + `M_FireExtinguisher_Label` + **`M_SD_OpenNotebook_Pages`** (Stage 15, 5 users) + **`M_Book_Label_{Barclay,Puvill,Petzman,Marbled}`** (Stage 16, 2 users each) + **`M_ENV_Plaster_Wall`** (Stage 18, 17 users: `UVMap(WallUV)` → Mapping 1/3.0 → Color sRGB → HSV/tint → Base Color; Normal GL → Normal Map 0.55; Roughness → Map Range 0.43–0.90 → 0.62–0.90; 11 nodes, no Bump); plus the **12 wooden materials rebuilt in Stage 10** on packed 4K PBR maps: `M_ENV_OakFloor_Worn`, `M_ENV_OakBeam_X/Y/Z`, `M_ENV_OakWindow_X/Y/Z`, `M_Frame_Wood`, `M_Hero_Desk_Wood_Oak`, `M_Hero_TeacherDesk_Walnut`, `M_Desk_Wood`, `M_SD_Pencil_Wood`; the 5 room-hardware plastic/metal/LED materials, `M_Atmo_Volumetric_Haze` = Principled Volume only, `M_Atmo_DustMote` and the rest are procedural); no orphan or default materials | PASS |
| Textures / images | **51 packed image datablocks**: 28 sRGB images (4 poster PNGs + `TEX_Poster_WorldMap` + `TEX_Poster_EinsteinQuote` + 11 `TEX_Solar_*` + `TEX_Chalkboard_Photosynthesis` + `TEX_OpenNotebook_Photosynthesis` (Stage 15, 2720 × 1530 WebP, 299,064 B) + `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}` (Stage 16: 594 × 536 JPG 96,032 B; 2342 × 1215 JPG 1,469,448 B; 1619 × 772 PNG 398,157 B; 960 × 1286 JPG 541,283 B) + **`TEX_Wall_BeigeWall001_Color`** (Stage 18, 4096 × 4096 JPG, 1,103,790 B) + `TEX_TeacherBook_01..03` + `TEX_FireExtinguisher_WetChemical`) + **`TEX_HDRI_QwantaniAfternoon`** (4096 × 2048 Radiance HDR, 17,665,729 B, float, Linear Rec.709) + **20 wood PBR maps** `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}` (4096 × 4096 JPG, 172,577,904 B on disk) + **2 wall non-color maps** `TEX_Wall_BeigeWall001_{Normal,Roughness}` (4096 × 4096 JPG, Non-Color; with the wall Color listed above the wall set = 3 maps, 7,102,983 B on disk; 51 packed = 28 sRGB + 1 HDRI + 20 wood + 2 wall Non-Color); `credits.md` lists all 51 files (§8 HDRI, §9 wood sets, §11 open-notebook spread, §12 book labels, §14 wall plaster) | PASS |
| World | `World` rebuilt (5 nodes): `Texture Coordinate (Generated)` → `Mapping` (rotation Z **128.93°**) → `Environment Texture` (`TEX_HDRI_QwantaniAfternoon`, EQUIRECTANGULAR) → `Background` (strength **1.1**) → `World Output`; HDRI sun appears at azimuth 195° outside the left window wall (verified with a world-only pano probe: u = 0.209) | PASS |
| Lights | **8** in `03_Lights`: `LGT_Key_Sun` SUN 5.2 W/m², 2.0° disc, colour (1.0, 0.84, 0.66), rays (0.9077, 0.2432, −0.3420) (azimuth 195°, elevation 20°); `LGT_WinFill_01..04` 6 W each; `LGT_CeilingFill_01/02` 14 W each; `LGT_BoardWash` 14 W. Old `LGT_Sun_Key` removed by script 26 | PASS |
| Atmosphere | `05_Atmosphere` (**2 objects**): `SM_Volumetric_Domain` cube X −4.22…4.22 / Y −3.22…3.22 / Z 0.03…3.17, material `M_Atmo_Volumetric_Haze` (Principled Volume only — Volume linked, Surface unlinked — density 0.005, anisotropy 0.65, colour (1.0, 0.93, 0.84)); `SM_DustMotes` 560 low-poly icospheres (20 tris each, nominal radius 0.0015–0.0030 m before 0.80–1.20 per-axis jitter — effective ≈ 1.2–3.6 mm, measured 1.33–3.49 mm; merged mesh 6,720 verts / 11,200 tris, bbox X −4.049…2.414 / Y −2.631…3.043 / Z 0.250…2.730), `M_Atmo_DustMote` (Principled: base (0.85, 0.82, 0.74), roughness 0.50, transmission 0.25, emission 0.0) | PASS |
| Cameras | **27** = 1 + 26: **`CAM_Main`** active — **Stage 12: 16 mm**, loc **(3.75, −2.75, 2.05)** in the back-right corner, aim **(−2.90, 2.20, 1.05)**, rot X 83.12° / Z 53.34°, DOF f/5.6 @ **8.350 m**, clip 0.08–100, HFOV ≈ 96.7° / VFOV ≈ 64.7° — a wide establishing view of the **whole classroom** from the corner (was 35 mm aimed down the central aisle at (0.0, −2.95, 1.50) → (0.0, 3.25, 1.55) in Stages 9–11) — plus **26** feature cameras in `04_Cameras/CAMS_Feature` (24–85 mm), including `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`, `CAM_BackWallQuote`, `CAM_TeacherDeskProps`, **`CAM_TeacherDeskBooksPencil`** (Stage 11: 50 mm, loc (−2.50, 1.54, 1.11), aim (−3.70, 2.165, 0.750), rot X 75.10° / Z 62.49°, DOF f/6.3 @ 1.4001 m, clip 0.05–100; close-up of the teacher-desk textbooks, spiral notebook, loose pen and loose pencil), `CAM_ClassroomDetails` and the seven hardware item cameras `CAM_WallOutlets`, `CAM_ACUnit`, `CAM_LightSwitch`, `CAM_BaseboardTrim`, `CAM_FireExtinguisher`, `CAM_CoatHooks`, `CAM_PowerStrip`; **all 27 camera datablocks**: viewport passepartout enabled (`show_passepartout = True`) at opacity **1.0** (`passepartout_alpha = 1.0`) since Stage 13 — a viewport-only display property | PASS |
| Wood PBR (Stage 10) | **12 wooden materials on 5 Poly Haven CC0 4K sets** (Color sRGB → HSV → optional tint → Base Color; Normal GL Non-Color → tangent Normal Map, strength 0.15–0.55; Roughness Non-Color → Map Range → Roughness; derived Specular Non-Color → Specular IOR Level): Floor `wooden_floor_01` → `M_ENV_OakFloor_Worn`; DarkWood `dark_wood` → `M_ENV_OakBeam_X/Y/Z` + `M_Frame_Wood`; OakVeneer `oak_veneer_01` → `M_ENV_OakWindow_X/Y/Z` + `M_SD_Pencil_Wood`; Teak `teak_veneer` → `M_Hero_Desk_Wood_Oak` + `M_Desk_Wood`; Walnut `walnut_veneer` → `M_Hero_TeacherDesk_Walnut`. `WoodUV` layer (per-face planar UVs in metres, U = grain) added to **127 mesh datablocks / 3,240 wood faces**; no vertex position, topology or transform changed. Wood Bump nodes replaced by Normal Maps (Bump nodes 39 → 28; 11 wooden Bump nodes removed, `M_SD_Pencil_Wood` had none; the wall Bump is removed in Stage 18 → 27 total); blend 45,344,324 B → **218,327,300 B** at Stage 10 (**218,332,836 B** with the Stage-11 camera). **Stage 17** moves the projection into `scripts/wood_uv.py` and re-projects the 7 wood meshes that scripts 16/24 rebuild from scratch — 127 / 3,240 valid, 0 missing | PASS |
| Renders | 2 final 1920 × 1080 **Cycles** stills, re-rendered in Stage 18 at **max 50 samples** + OIDN: `main_camera_1920x1080.png` = the **16 mm corner-wide CAM_Main view of the whole classroom** (2,740,610 B; 4K plaster walls, notebook spread, printed labels, wood-grained bookcase), `teacher_desk_corner_1920x1080.png` = the 24 mm temp-camera view (2,749,047 B; plaster walls + rebuilt power-strip cable at the outlet); **27 all-camera 1080p renders** in `renders/cameras_1080p/` (`CAM_Main` + 26 feature cameras, 1920 × 1080 PNG RGB, max 50 samples + OIDN, 60,713,539 B; `CAM_BackWallQuote.png` / `CAM_Door.png` / `CAM_Blackboard.png` show the plaster walls, `CAM_Bookcase.png` / `CAM_WallShelves.png` the labels + walnut/oak grain, `CAM_PowerStrip.png` the rebuilt cable) + labelled 6 × 5 `_contact_sheet.png` (2880 × 1460, 4,453,577 B) = 28 PNGs / 65,167,116 B (Stage 18); + **91 preview PNGs** (`renders/previews/`: 81 preview renders + 10 contact sheets, all refreshed in Stage 18 except the 3 historical wastebasket checks — 9 wood PBR previews + sheet, 7 lookdev Cycles previews + sheet, 26 feature cameras + sheet, 3 wastebasket checks (EEVEE 1152×648, not re-rendered), 4 poster previews + sheet, 6 door/solar previews + sheet, 6 bookshelf/world-map previews + sheet, 3 back-wall quote previews + sheet, 4 chalkboard previews + sheet, 6 teacher-desk-prop previews + sheet, 7 room-hardware previews + sheet) = **121 rendered PNGs** under `renders/` | PASS |
| Book labels (Stage 16) | **108** printed spine-label faces across the 222 books (bookcase 4,752 / 3,564 / 7,128 + right shelves 4,784 / 3,588 / 7,176 verts/polys/tris unchanged; both meshes get `LabelUV` + 4 material slots → 16 each): only the outside +Y label face uses `M_Book_Label_*` (`TEX_BookLabel_*`, sRGB/Cubic/EXTEND, UV full 0–1 upright, never mirrored; variants Barclay 28 / Puvill 34 / Petzman 20 / Marbled 26), the 1 mm edges and hidden back keep plain pages/cream/gold; book geometry, 111 + 111 books, bboxes and the 20261230 layout stream unchanged; label RNG `SEED+16` separate; 4 labels are PD/CC0 Wikimedia Commons scans (credits §12) | PASS |
| Power-strip cable (Stage 16) | `SM_PowerStrip_Cable` rebuilt: origin (−2.35, 3.196, 0) (anchor moved from −2.40), plug local x −0.010 (world −2.36 in the outlet); cable = 17-point Catmull-Rom curve sampled 7/segment → 134 rings × 24-segment tube (radius 0.0034 m, smooth), 3,728 verts / 3,716 polys / 7,352 tris (was 632 / 606 / 1,160); route: plug bottom → wall drop in front of baseboard → floor sweep → loop around the strip's LEFT end outside the body → coaxial entry into the collar at local (−0.170, 0, 0.015), ending 14 mm inside the bore; 0 centerline samples inside the strip body box (min centreline distance 0.022 m → 0.0188 m surface clearance); bbox X −2.5638…−2.2000 / Y 3.0945…3.2395 / Z 0…0.3435; low-Z max Y 3.2240 vs baseboard 3.228; min X 0.016 m clear of desk edge −2.58; plug max Y 3.2395 vs wall 3.25 | PASS |
| Wood grain on frames & shelves (Stage 17) | **Cause:** `SM_Bookcase_BackWall`, `SM_WallShelf_RightWall`, `SM_Baseboard_Trim_01..04` and `SM_CoatHooks` are rebuilt from scratch by scripts 16/24; after a finished-scene re-run they had **no `WoodUV` layer** (7 meshes / 216 wood faces missing in scene16: bookcase 138, shelf 42, trims 24, coat-hook rail 12), so their wood-PBR materials (`M_Hero_TeacherDesk_Walnut`, `M_ENV_OakWindow_Y`, `M_ENV_OakBeam_Y`, `M_ENV_OakBeam_X`) sampled one texel and rendered flat brown. **Fix:** shared `scripts/wood_uv.py` (`build_wood_uvs()`, 12 materials, longest-face-edge grain / fixed X for `M_Desk_Wood`) and `scripts/pbr_polish.py` (`polish_materials()`: unlinked Base Color clamp 0.04–0.85, Bump cap ≤ 0.08, Noise→MapRange roughness variation, paper bump for `M_FireExtinguisher_Label`) for future finished-scene re-runs; 16/24 call both helpers. **Result:** 7 meshes re-projected; **127 wood meshes / 3,240 wood faces, 0 missing, 0 degenerate**; **0 Base Color violations** (`M_Metal_Red` blue 0.032 → 0.04, `M_Plastic_Dark` 0.035/0.037 → 0.04); 89/94 surface materials MapRange-roughness, 28 Bump nodes max 0.0800; all 95 material signatures identical to scene16 and the clean-room build (0 diffs); material/image/vertex/transform totals unchanged; clean-room manifest diff only the 9 wads. Bookcase shows vertical grain on sides and horizontal grain on shelves/crown/doors, right-wall shelf shows oak grain on boards/uprights, trims + coat-hook rail grained | PASS |
| Wall plaster texture (Stage 18) | **Selection:** found with the Chrome MCP browser on Poly Haven's Concrete/Plaster & Stucco collection; **"Beige Wall 001"** (`beige_wall_001`, Painted Plaster, 3.0 × 3.0 m tile, CC0 1.0, Dimitrios Savva / Rico Cilliers) chosen after comparing 4 thumbnails; 3 4K JPGs downloaded unmodified and MD5-checked (diff 1,103,790 B `6265…e84`, nor_gl 3,386,993 B `42c3…e84`, rough 2,612,200 B `8e35…f3f`; 7,102,983 B total). **Scope:** all 17 `M_ENV_Plaster_Wall` meshes — back, front, right + 5 left piers / 4 lintels / 4 sills (= the four sides, 16 room wall boxes) + hallway walls in `ENV_Door_Exterior` — plus `ENV_Door_Cutter`. **WallUV:** world-space planar metres, dominant world normal axis (face ±X → (Y,Z), ±Y → (X,Z), ±Z → (X,Y)); continuous across wall segments; 224 verts / 168 polys on the 17 meshes; other UV layers untouched. **Material:** `M_ENV_Plaster_Wall` rebuilt (11 nodes, one Principled BSDF): `UVMap(WallUV)` → `Mapping` 1/3.0 → Color (sRGB, Linear, Repeat) → HSV 0.84/1.34 → tint (1.00, 1.02, 1.08) → Base Color; Normal GL (Non-Color) → tangent Normal Map (`WallUV`, 0.55); Roughness (Non-Color) → Map Range 0.43–0.90 → 0.62–0.90 → Roughness; old Noise/ColorRamp/Bump removed (Bump nodes 28 → **27**, max 0.0800); Specular 0.32 / IOR 1.5 preserved. **Look:** test renders + refreshed 1080p `CAM_BackWallQuote.png` / `CAM_Door.png` / `CAM_Blackboard.png` / `CAM_Main.png`: real painted-plaster grain and soft blemishes on all four walls, warm beige palette, clean corners and door reveal. **Delta:** +3 images (48 → 51), 1 material rebuilt (55 procedural + 40 image-textured), 27 Bump nodes, geometry unchanged 93,828 / 95,155 / 173,644 | PASS |
| Open student notebooks (Stage 15) | **5** open books `SM_SD_Textbook_01..05` in `02_Set_Dressing/SD_Textbooks`: each 64 verts / 48 faces, 6 top page faces (30 total) use `M_SD_OpenNotebook_Pages` (UV layer `OpenNotebookUV`) with packed `TEX_OpenNotebook_Photosynthesis` (2720 × 1530 WebP, 299,064 B, sRGB) — aspect-preserving paper crop u 0.045–0.957 / rows 0.050–0.955 (aspect 1.7915) fitted to the 0.292 m page width → 0.1630 m deep, 0.0295 m cream bands near/far, upright from the student side; closed notebooks (`SM_SD_Notebook_01..09`, `SM_Notebook_01`) untouched | PASS |

## 2. Hierarchy

```
Scene Collection
├── 00_Environment
│   ├── ENV_Ceiling      6
│   ├── ENV_Chalkboard  12
│   ├── ENV_Doors        5   (ENV_Door_Frame, Leaf_L, Leaf_R, Exterior + hidden ENV_Door_Cutter)
│   ├── ENV_Floor        1
│   ├── ENV_Walls       24   (ENV_Wall_Right and ENV_Baseboard_Right carry Doors_Opening Booleans)
│   └── ENV_Windows     72
├── 01_Hero_Assets
│   ├── Hero_StudentDesks  32
│   └── Hero_TeacherDesk    2
├── 02_Set_Dressing      0   (102 objects live in 16 child collections)
│   ├── FrontWall_ScienceArt    4   (SM_Poster_PeriodicTable, _Planets, _AtomModel, _VolcanoDiagram)
│   ├── SD_BackWallBookcase     2   (SM_Bookcase_BackWall, SM_Bookcase_BackWall_Books)
│   ├── SD_BackWallQuote        1   (SM_Poster_EinsteinQuote — framed Einstein quote poster)
│   ├── SD_Chalk                7
│   ├── SD_DoorCorner           1   (SM_DoorCorner_Basketball)
│   ├── SD_HangingSolarSystem  13   (SM_Solar_Sun … _Neptune, _SaturnRing, _Frame, _Cords)
│   ├── SD_Notebooks            9
│   ├── SD_Pencils             13
│   ├── SD_PendantLights        3
│   ├── SD_RightWallMap         1   (SM_Poster_WorldMap — framed political world map)
│   ├── SD_RightWallShelves     2   (SM_WallShelf_RightWall, SM_WallShelf_RightWall_Books)
│   ├── SD_Textbooks            5
│   ├── SD_WallClock            1
│   ├── SD_Wastebasket         10
│   ├── TeacherDesk_Props      15   (SM_TeacherBook_01..03, SM_Notebook_01, SM_PenCup, SM_PenCup_Pen_01, SM_PenCup_Pen_02, SM_PenCup_Pencil_03, SM_Pen_Loose, SM_Pencil_Loose, SM_Sunglasses_Frame, SM_Sunglasses_Lens, SM_CoffeeMug, SM_StickyNotes, SM_DeskFigurine)
│   └── Classroom_Details      15   (SM_WallOutlet_Front_Teacher, _Front_Right, _Back_Right, _Back_Left, _Left_Window, _Right_Back, SM_AC_Unit, SM_LightSwitch, SM_Baseboard_Trim_01..04, SM_FireExtinguisher, SM_CoatHooks, SM_PowerStrip_Cable)
├── 03_Lights            8   (LGT_Key_Sun, LGT_WinFill_01..04, LGT_CeilingFill_01..02, LGT_BoardWash)
├── 04_Cameras           1   (CAM_Main — active, 16 mm back-right-corner wide whole-room view since Stage 12; 35 mm central-aisle in Stages 9–11; passepartout on, alpha 1.0 — as on all 27 cameras — since Stage 13; scene renders 1920×1080 / max 50 samples since Stage 14)
│   └── CAMS_Feature    26   (CAM_Blackboard … CAM_Windows + CAM_Door, CAM_Bookcase, CAM_WallShelves, CAM_WorldMap, CAM_BackWallQuote, CAM_TeacherDeskProps, CAM_TeacherDeskBooksPencil (Stage 11), CAM_ClassroomDetails, CAM_WallOutlets, CAM_ACUnit, CAM_LightSwitch, CAM_BaseboardTrim, CAM_FireExtinguisher, CAM_CoatHooks, CAM_PowerStrip)
└── 05_Atmosphere        2   (SM_Volumetric_Domain — bounded Principled Volume haze cube; SM_DustMotes — 560 sunlit dust-mote icospheres)
```

- All six master collections are still at the scene root. Status: **PASS**.
- `ENV_Doors` is a dedicated child of `00_Environment` (5 objects, exactly the door parts and
  its hidden cutter); `ENV_Walls` still holds the 24 original wall/baseboard objects.
  Status: **PASS**.
- `02_Set_Dressing` has 16 children: the 7 original `SD_*` collections,
  `FrontWall_ScienceArt` (poster stage), `SD_DoorCorner` (basketball),
  `SD_HangingSolarSystem` (solar mobile), `SD_BackWallBookcase` (bookcase + books),
  `SD_RightWallShelves` (wall shelves + books), `SD_RightWallMap` (framed world map),
  `SD_BackWallQuote` (framed Einstein quote poster), `TeacherDesk_Props` (15 lived-in
  teacher-desk props) and `Classroom_Details` (15 room-level hardware objects) — 102 objects
  total. Status: **PASS**.
- `04_Cameras` holds `CAM_Main` directly (still the active scene camera) and the **26**
  feature cameras only in `CAMS_Feature` (11 original + `CAM_Door` + `CAM_Bookcase` +
  `CAM_WallShelves` + `CAM_WorldMap` + `CAM_BackWallQuote` + `CAM_TeacherDeskProps` +
  `CAM_TeacherDeskBooksPencil` + `CAM_ClassroomDetails` + `CAM_WallOutlets` + `CAM_ACUnit` +
  `CAM_LightSwitch` + `CAM_BaseboardTrim` + `CAM_FireExtinguisher` + `CAM_CoatHooks` +
  `CAM_PowerStrip`). Status: **PASS**.
- `FrontWall_ScienceArt`, `SD_DoorCorner`, `SD_HangingSolarSystem`, `SD_BackWallBookcase`,
  `SD_RightWallShelves`, `SD_RightWallMap`, `SD_BackWallQuote`, `TeacherDesk_Props` and
  `Classroom_Details` each hold exactly their expected objects; re-running
  `09_set_dressing.py` removes only `SD_*` / `SM_SD_*` / `M_SD_*` items and leaves all
  later-stage assets intact (clean-room rebuild confirms). Status: **PASS**.
- `05_Atmosphere` now holds exactly the 2 Stage-9 atmosphere objects (`SM_Volumetric_Domain`,
  `SM_DustMotes`); Stage 8 it was empty. Status: **PASS**.
- `03_Lights` holds exactly 8 light objects (the Stage-9 `LGT_Key_Sun` plus 4 window fills,
  2 ceiling fills and the board wash). Status: **PASS**.

## 3. Naming and transforms

| Check | Result | Status |
|---|---|---|
| Environment prefix | `ENV_*` (floor, walls, window parts, beams, chalkboard, chalk, eraser) + `ENV_Door_*` (5 new objects) | PASS |
| Hero mesh prefix | `SM_*` (`SM_Desk_Hero`, `SM_Chair_Hero`, `SM_Desk_R1C2`…`R4C4`, `SM_TeacherDesk`, `SM_TeacherChair`) | PASS |
| Set-dressing prefix | `SM_SD_*` (48 original objects) + 15 teacher-desk props in `TeacherDesk_Props` + 15 room-hardware objects in `Classroom_Details` | PASS |
| Poster prefix / names | `SM_Poster_PeriodicTable`, `SM_Poster_Planets`, `SM_Poster_AtomModel`, `SM_Poster_VolcanoDiagram` (4, exactly as specified) in `FrontWall_ScienceArt` | PASS |
| Corner-ball name | `SM_DoorCorner_Basketball` in `SD_DoorCorner` (1 object) | PASS |
| Solar-system names | `SM_Solar_Sun`, `_Mercury`, `_Venus`, `_Earth`, `_Moon`, `_Mars`, `_Jupiter`, `_Saturn`, `_SaturnRing`, `_Uranus`, `_Neptune`, `_Frame`, `_Cords` (13) in `SD_HangingSolarSystem` | PASS |
| Bookshelf names | `SM_Bookcase_BackWall`, `SM_Bookcase_BackWall_Books` in `SD_BackWallBookcase`; `SM_WallShelf_RightWall`, `SM_WallShelf_RightWall_Books` in `SD_RightWallShelves` (4) | PASS |
| World-map name | `SM_Poster_WorldMap` in `SD_RightWallMap` (1, single-mesh framed map) | PASS |
| Einstein-quote name | `SM_Poster_EinsteinQuote` in `SD_BackWallQuote` (1, single-mesh framed portrait poster on the back wall) | PASS |
| Teacher-desk prop names | `SM_TeacherBook_01`, `SM_TeacherBook_02`, `SM_TeacherBook_03`, `SM_Notebook_01`, `SM_PenCup`, `SM_PenCup_Pen_01`, `SM_PenCup_Pen_02`, `SM_PenCup_Pencil_03`, `SM_Pen_Loose`, `SM_Pencil_Loose`, `SM_Sunglasses_Frame`, `SM_Sunglasses_Lens`, `SM_CoffeeMug`, `SM_StickyNotes`, `SM_DeskFigurine` (15) in `TeacherDesk_Props` | PASS |
| Classroom hardware names | `SM_WallOutlet_Front_Teacher`, `SM_WallOutlet_Front_Right`, `SM_WallOutlet_Back_Right`, `SM_WallOutlet_Back_Left`, `SM_WallOutlet_Left_Window`, `SM_WallOutlet_Right_Back`, `SM_AC_Unit`, `SM_LightSwitch`, `SM_Baseboard_Trim_01..04`, `SM_FireExtinguisher`, `SM_CoatHooks`, `SM_PowerStrip_Cable` (15) in `Classroom_Details` | PASS |
| Lights / cameras prefix | `LGT_*` (8: `LGT_Key_Sun`, `LGT_WinFill_01..04`, `LGT_CeilingFill_01/02`, `LGT_BoardWash`), `CAM_Main` + **26** `CAM_*` feature cameras in `CAMS_Feature` (11 original + `CAM_Door` + `CAM_Bookcase` + `CAM_WallShelves` + `CAM_WorldMap` + `CAM_BackWallQuote` + `CAM_TeacherDeskProps` + `CAM_TeacherDeskBooksPencil` (Stage 11) + `CAM_ClassroomDetails` + `CAM_WallOutlets` + `CAM_ACUnit` + `CAM_LightSwitch` + `CAM_BaseboardTrim` + `CAM_FireExtinguisher` + `CAM_CoatHooks` + `CAM_PowerStrip`) | PASS |
| Material names | `M_ENV_*` 14, `M_Hero_*` 6, `M_SD_*` 25 (incl. `M_SD_OpenNotebook_Pages`, Stage 15), `M_Frame_Wood` 1, `M_Poster_*` 6 (incl. `M_Poster_WorldMap`, `M_Poster_EinsteinQuote`), `M_Door_*` 2, `M_Solar_*` 12, `M_Book_*` 9 (5 procedural + 4 `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}`, Stage 16) + teacher-desk stage: `M_TeacherBook_01..03` (3), `M_TeacherDesk_*` (6), `M_Paper_Matte`, `M_Desk_Wood`, `M_Desk_Steel` (3) + hardware stage: `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Plastic_LightGray`, `M_Metal_Red`, `M_LED_Green` (5) + `M_FireExtinguisher_Label` (1) + atmosphere stage: `M_Atmo_Volumetric_Haze`, `M_Atmo_DustMote` (2) = **95**, all `M_*` | PASS |
| Image datablock names | `TEX_Poster_*` (6, incl. `TEX_Poster_WorldMap`, `TEX_Poster_EinsteinQuote`) + `TEX_Solar_*` (11) + `TEX_Chalkboard_Photosynthesis` (1) + `TEX_OpenNotebook_Photosynthesis` (1, Stage 15) + `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}` (4, Stage 16) + `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}` (3, Stage 18) + `TEX_TeacherBook_01..03` (3) + `TEX_FireExtinguisher_WetChemical` (1) + `TEX_HDRI_QwantaniAfternoon` (1) + `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}` (20) = **51**; no default or orphan images in the saved blends (only `Render Result` + `Viewer Node` besides the 51 `TEX_*`) | PASS |
| Wood UV layer | `WoodUV` added to the 127 mesh datablocks carrying wooden materials (3,240 wood faces use a wooden material; 13,342 faces total on those meshes); per-face planar coordinates in metres, U along the grain; existing `UVMap` layers (poster prints, label, chalkboard…) untouched; no `TMP_*`, no renamed objects | PASS |
| Wall UV layer | `WallUV` added to the 17 `M_ENV_Plaster_Wall` meshes (back/front/right + 5 left piers / 4 lintels / 4 sills + `ENV_Door_Exterior` = 224 verts / 168 polys) and to hidden `ENV_Door_Cutter`; world-space planar UVs in metres (dominant world normal axis per face), continuous across each wall; existing `UVMap`/`WoodUV` layers untouched | PASS |
| Scale applied | 258 / 258 mesh objects + 26 feature cameras at scale (1, 1, 1) (incl. 48 / 48 `SM_SD_*`, 6 `SM_Poster_*`, 5 `ENV_Door_*`, 1 ball, 13 solar, 4 bookshelf, 15 teacher-desk props, 15 room-hardware objects, 2 atmosphere objects) | PASS |
| Rotation | Original meshes yaw-only; posters and all 57 later-stage mesh objects (5 `ENV_Door_*`, 1 ball, 13 solar, 4 bookshelf, 1 world map, 1 Einstein quote, 15 teacher-desk props, 15 room-hardware objects, 2 atmosphere objects) are rotation (0, 0, 0) with tilts/orientations/yaws baked into the meshes; feature cameras yaw/pitch with roll 0; `CAM_Main` pitched 6.88° down with yaw 53.34° and roll 0 (Stage 12; was pitched 0.46° down / yaw 0 in Stages 9–11) | PASS |
| Modifiers | `BEVEL` (angle limit) + `WEIGHTED_NORMAL` on hero meshes, 34 `SM_SD_*`, 6 `SM_Poster_*` (incl. world map & Einstein quote), `ENV_Door_Frame`, both `ENV_Door_Leaf_*`, `SM_Bookcase_BackWall`, `SM_WallShelf_RightWall`, 11 of the 15 teacher-desk props and all 15 `Classroom_Details` objects; `WEIGHTED_NORMAL` only on 14 `SM_SD_*` and 4 props (mug, 2 cup pens, figurine); Boolean `Doors_Opening` on `ENV_Wall_Right` (only) and `ENV_Baseboard_Right` (after Bevel); book meshes, the slate and the 2 `05_Atmosphere` objects have no modifiers; all unapplied / non-destructive | PASS |
| Stray default data | Orphan default materials/mesh/camera/light purged; 95 materials remain, all `M_*`; no `TMP_*` objects; no `.blend1` backups | PASS |

## 4. Placement, doors, poster and solar checks

### Teacher desk and chair (unchanged from script 06)

| Object | Location | Yaw | Exact world AABB (m) |
|---|---|---|---|
| `SM_TeacherDesk` | (−3.34, 2.28, 0) | 0° | X [−4.1000, −2.5800], Y [1.9200, 2.6400], Z [0.0000, 0.7620] |
| `SM_TeacherChair` | (−3.58, 2.86, 0) | 9° | X [−3.8574, −3.3097], Y [2.6005, 3.1645], Z [0.0000, 0.9983] |

### Set dressing grounding (Mode C, script 09 — unchanged)

- 9 notebooks (8 on student desks Z 0.760, 1 on the teacher blotter Z 0.762), 5 open
  textbooks (desks 0.760), 13 pencils (12 desks 0.760, 1 blotter 0.762), 7 chalk pieces on
  the tray shelf 0.935, steel wastebasket on the floor (X 2.76–3.08, Y 2.78–3.10,
  Z 0–0.3393) with 9 crumpled paper wads filling its lower 52.8 % (top Z 0.184), wall clock
  at X ±0.186, Z 2.654–3.026, Y 3.188–3.250, and 3 pendant fixtures at (−1.90, −1.30),
  (−2.10, 0.00), (2.40, 1.30), rims at Z 2.14. All tabletop props are inside their host
  desk/blotter footprints; no overlaps. Status: **PASS**.

### Corner double doors and basketball (scripts 13)

Right wall, room face X = 4.25, by the front-right (wastebasket) corner, centred Y = 2.15.

| Check | Result | Status |
|---|---|---|
| Real wall opening | `ENV_Wall_Right` (solid box X 4.25–4.50, 0.25 m thick) has a Boolean DIFFERENCE `Doors_Opening` using hidden `ENV_Door_Cutter`; evaluated ray through hole centre (3.0, 2.15, 0.60) → +X **passes** the wall (no hit), ray beside opening at Y 1.20 is **blocked**; evaluated ray through Y 2.15, Z 0.06 passes the baseboard. Aperture Y 1.45–2.85 (1.40 m) × Z −0.02–2.42 | PASS |
| Baseboard handling | `ENV_Baseboard_Right` (Bevel + `Doors_Opening`) is cut at Y 1.45/2.85; the new oak casing spans Y 1.35–1.45 and 2.85–2.95, hiding the cut ends; remaining stubs run to the corner/along wall | PASS |
| Cutter helper | `ENV_Door_Cutter` in `ENV_Doors`: bbox X 4.20–4.56, Y 1.45–2.85, Z −0.02–2.42; `hide_render = True`, hidden from viewport, display WIRE; absent from renders (checked in previews) | PASS |
| Frame / casing | `ENV_Door_Frame` bbox X 4.203–4.500, Y 1.325–2.975, Z 0–2.550; room casing face X 4.222 (28 mm proud); oak jambs 50 mm (clear opening Y 1.50–2.80 = 1.30 m, Z 0.018–2.37), head liner Z 2.37–2.42, applied stops, centre astragal 18 mm wide, brass threshold Z 0–0.018, two pivot stops; Bevel + WeightedNormal | PASS |
| Leaves | `ENV_Door_Leaf_L` Y 1.500–2.144 and `ENV_Door_Leaf_R` Y 2.156–2.800 (0.644 × 2.340 × 0.046 m each; 12 mm meeting gap centred on Y 2.15 under the astragal; 2 mm clearance to jambs); Z 0.020–2.360 (18 mm threshold below, 10 mm gap to head liner). Each: 95 mm stiles, 3 rails, recessed/raised lower panel, 2 × 3 glazed lites, lever + rose, 3 hinges, kickplate | PASS |
| Glazing | One sheet per leaf at X 4.344–4.350 spanning Z 1.07–2.255, extended 6 mm under stiles/rails/muntins; muntins 22 mm wide × 32 mm deep; glass reuses `M_ENV_Glass_Window` (alpha 0.12, roughness 0.035, transparent shadow). Six lites visible per leaf; hallway daylight window visible through right leaf | PASS |
| Hardware | Brass (reused `M_Hero_Brass_Hardware`): levers point away from the meeting stiles (rose centres Y 2.094 / 2.206, Z 1.005; 145 mm levers ending at Y 1.949 / 2.351 with spherical tips), 3 hinges per leaf on outer edges, 3 mm-proud kickplates (Z 0.052–0.200) | PASS |
| Hallway backdrop | `ENV_Door_Exterior` bbox X 4.50–5.65, Y 0.90–3.40, Z −0.06–3.02; plaster far/side walls, ceiling, oak floor and a bright oak-framed 4-lite daylight panel at X 5.54–5.55, Y 1.72–2.86, Z 1.20–2.36 (`M_Door_Hallway_Daylight`, emission 1.35). No light objects added | PASS |
| Basketball | `SM_DoorCorner_Basketball`: bbox X 3.380–3.620, Y 2.700–2.940, Z 0.000–0.240; centre (3.50, 2.82, 0.120), radius 0.12 m; 1,382 verts / 1,408 polys / 2,760 tris; orange pebbled `M_Door_Basketball` (roughness 0.72, noise bump) + 3 graphite seam rings (outer radius 0.120 m, 3.2 mm proud). Rests on floor (Z min 0); 0.30 m clear of wastebasket (max X 3.08), 0.58–0.60 m clear of door casing (min X 4.203/4.222); no floor/wall intersection | PASS |
| Door-stage materials | `M_Door_Basketball` (5 nodes incl. Noise+Bump) and `M_Door_Hallway_Daylight` (Principled with emission 1.35); oak/glass/brass/plaster/floor reused from earlier stages | PASS |
| Verified in saved blends | `classroom_scene03.blend` and `Classroom_Scene.blend` reopened headless: 5 `ENV_Doors` objects, cutter `hide_render True`, wall/baseboard Boolean modifiers pointing to `ENV_Door_Cutter`, basketball bbox unchanged | PASS |

### Saved-round-trip checks after all stages

`classroom_scene18.blend` and `Classroom_Scene.blend` (229,006,466 B each in the repository,
identical SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`; the
numbered file is saved by `07` and the in-sync copy is a byte copy of it) were opened
headless in Blender 5.3.1. Both returned:

- `objects 293 / meshes 258 / lights 8 / cameras 27 / materials 95`, **51** `TEX_*` image
  datablocks (+ the two empty viewer images), 31 collections, root collections and 6 / 16
  child collections as above (102 objects across the `02_Set_Dressing` children, including
  15 in `TeacherDesk_Props` and 15 in `Classroom_Details`; `05_Atmosphere` with
  `SM_Volumetric_Domain` + `SM_DustMotes`), active camera `CAM_Main`, `CAMS_Feature` with
  **26** cameras (incl. `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`,
  `CAM_BackWallQuote`, `CAM_TeacherDeskProps`, **`CAM_TeacherDeskBooksPencil`**,
  `CAM_ClassroomDetails`, `CAM_WallOutlets`,
  `CAM_ACUnit`, `CAM_LightSwitch`, `CAM_BaseboardTrim`, `CAM_FireExtinguisher`,
  `CAM_CoatHooks`, `CAM_PowerStrip`), **CYCLES** (GPU, **maximum 50 samples** — Stage 14,
  OIDN, adaptive 0.015, bounces 12/4/4/12/2/16), **1920 × 1080 @ 100 %**, PNG RGB 8-bit,
  opaque film, **27/27 camera datablocks with `show_passepartout = True` and
  `passepartout_alpha = 1.0`** (Stage 13), AgX `AgX - Medium High Contrast`, exposure 0.8,
  gamma 1.0, Metric 1.0; no `TMP_*`, no stray `Plane`, no `.blend1`, empty root `Scene
  Collection`; geometry totals **93,828 verts / 95,155 polys / 173,644 tris** summed over the
  258 mesh objects/instances (226 unique mesh datablocks; instance sums include the 32
  desk/chair instances and 2 extra pendants, unique-datablock sums are 57,656 / 61,353 /
  104,160).
  `classroom_scene11.blend` reopens as the corrected stage-11 snapshot (293 objects / 258
  meshes / 27 cameras / 90 materials / 43 `TEX_*` images, engine `CYCLES`, **Cycles samples
  192**, `CAM_Main` 35 mm active, 218,332,836 B, SHA-256
  `DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`);
  `classroom_scene13.blend` reopens as the Stage-13 snapshot (293 objects / 258 meshes / 27
  cameras / 90 materials / 43 `TEX_*` images, engine `CYCLES`, samples 192, 1920 × 1080,
  `CAM_Main` 16 mm active, 27/27 cameras passepartout on / alpha 1.0, 218,333,764 B, SHA-256
  `0A2F57B61A0B0296EF0310CF3C0E851EA5C6627E3A3288441B03471490DA3F31`);
  `classroom_scene12.blend` is the unchanged Stage-12 snapshot (293 objects / 258 meshes / 27
  cameras / 90 materials / 43 `TEX_*` images, samples 192, 16 mm `CAM_Main` active, all 27
  cameras at the 0.5 passepartout default, 218,332,836 B, SHA-256 `55F9B669…04CE`);
  `classroom_scene14.blend` reopens as the Stage-14 snapshot (293 objects / 258 meshes / 27
  cameras / 90 materials / 43 `TEX_*` images, samples 50, 1920 × 1080, 16 mm `CAM_Main`
  active, 27/27 cameras passepartout on / alpha 1.0, 218,333,764 B, SHA-256
  `7CE4E8A37BDB0C67C2C9291368FC9761C67A5CB721E0C6E9CBCB2CC5A4BD226E`; no `OpenNotebookUV`
  layer and no `M_SD_OpenNotebook_Pages` material);
  `classroom_scene15.blend` reopens as the Stage-15 snapshot (293 objects / 258 meshes / 27
  cameras / 91 materials / 44 `TEX_*` images, samples 50, 1920 × 1080, 16 mm `CAM_Main`
  active, 27/27 passepartout on / alpha 1.0, 218,706,883 B, SHA-256
  `5AF0AC8D79AC379C304E3BE1CA4EC7B040773694996289BF0BFF87F46A20565B`; `OpenNotebookUV` +
  `M_SD_OpenNotebook_Pages` present; no `LabelUV` / `M_Book_Label_*`, cable still the old
  632 / 606 mesh at origin −2.40);
  `classroom_scene16.blend` reopens as the Stage-16 snapshot (293 objects / 258 meshes / 27
  cameras / 95 materials / 48 `TEX_*` images, samples 50, 1920 × 1080, 16 mm `CAM_Main`
  active, 27/27 passepartout on / alpha 1.0, 221,779,070 B, SHA-256
  `4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`; Stage-16 labels and
  rebuilt cable present; `SM_Bookcase_BackWall` and `SM_WallShelf_RightWall` have no
  `WoodUV` layer — the flat-shelf state Stage 17 fixes);
  `classroom_scene17.blend` reopens as the Stage-17 snapshot (293 objects / 258 meshes / 27
  cameras / 95 materials / 48 `TEX_*` images, samples 50, 1920 × 1080, 16 mm `CAM_Main`
  active, 27/27 passepartout on / alpha 1.0, 221,873,171 B, SHA-256
  `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0`; `WoodUV` restored on
  the 7 meshes; no `WallUV`, no `TEX_Wall_*` images, old procedural `M_ENV_Plaster_Wall`
  still in place);
  `classroom_scene10.blend` still reopens as the stage-10 snapshot (292 objects / 258
  meshes / 26 cameras / 90 materials / 43 `TEX_*` images, engine `CYCLES`, `CAM_Main`
  35 mm active, 218,327,300 B, SHA-256 `BA240DFE…E5F0`); `classroom_scene09.blend` still
  reopens as the stage-9 snapshot (292 objects / 258
  meshes / 26 cameras / 90 materials / 23 `TEX_*` images, engine `CYCLES`, `CAM_Main`
  35 mm active, 45,344,324 B, SHA-256 `48B38C73…FF46`); `classroom_scene08.blend` still
  reopens as the stage-8 snapshot (290 objects / 256 meshes
  / 26 cameras / 88 materials / 22 `TEX_*` images, engine `BLENDER_EEVEE`, `CAM_Main`
  active); `classroom_scene07.blend` with its stage-7 counts (267 objects / 18 cameras / 82
  materials / 21 `TEX_*` images), `classroom_scene06.blend` (251 objects / 17 cameras / 70
  materials / 18 `TEX_*` images) and `classroom_scene05.blend` (249 objects / 16 cameras /
  69 materials / 16 `TEX_*` images), confirming all snapshots are intact.
- **All 51 `TEX_*` images `packed = True`**: the 28 sRGB images (27 non-wood as before + the Stage-18 wall Color)
  (`TEX_Poster_WorldMap` 947,453 B 2476 × 1942, `TEX_Poster_EinsteinQuote` 82,514 B
  866 × 1300, `TEX_Chalkboard_Photosynthesis` 296,196 B 3061 × 1312, `TEX_OpenNotebook_Photosynthesis`
  299,064 B 2720 × 1530 (Stage 15, stored path `//../textures/open_notebook_photosynthesis.webp`,
  bytes equal `textures/open_notebook_photosynthesis.webp` on disk), the four Stage-16
  label scans `TEX_BookLabel_Barclay` 96,032 B 594 × 536, `TEX_BookLabel_Puvill` 1,469,448 B
  2342 × 1215, `TEX_BookLabel_Petzman` 398,157 B 1619 × 772, `TEX_BookLabel_Marbled`
  541,283 B 960 × 1286 (stored paths `//../textures/book_label_*.jpg|.png`, bytes equal the
  files on disk), `TEX_TeacherBook_*`
  625,913 / 808,466 / 164,872 B, `TEX_FireExtinguisher_WetChemical` 113,608 B 1772 × 1772,
  the Stage-18 `TEX_Wall_BeigeWall001_Color` 1,103,790 B 4096 × 4096 sRGB JPG, etc.),
  **`TEX_HDRI_QwantaniAfternoon`** = 17,665,729 B, 4096 × 2048, float, colour
  space `Linear Rec.709`, stored path `//../textures/HDRI/classroom_env.hdr` (Blender
  normalises to `//..\textures\HDRI\classroom_env.hdr` on Windows); the packed bytes
  equal `textures/HDRI/classroom_env.hdr` on disk (MD5 `a43d4ae827832848c5bbe6234741c6d6`);
  the **20 Stage-10 wood maps** `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,
  Normal,Roughness,Specular}` — each 4096 × 4096 JPG, packed bytes equal the 20 files under
  `textures/Wood/<id>/` (172,577,904 B total; see the Stage-10 subsection below) — and the
  **2 remaining Stage-18 wall non-color maps** `TEX_Wall_BeigeWall001_Normal` /
  `_Roughness` (4096 × 4096 JPG, Non-Color) — with the wall Color listed above the wall set
  is 3 maps: Color sRGB 1,103,790 B MD5 `626521ffbdb51ec8bb35b089b22d2e84`; Normal
  3,386,993 B MD5 `42c3e5549ab9abd76e2fa0351a812455`; Roughness 2,612,200 B MD5
  `8e35f796e1defb23cb471fea3c8efd3f`; 7,102,983 B total; packed bytes equal the three files
  under `textures/Wall/beige_wall_001/`; stored paths
  `//../textures/Wall/beige_wall_001/beige_wall_001_{diff,nor_gl,rough}_4k.jpg`. Packed
  arithmetic: 51 = 28 sRGB (27 as before + wall Color) + 1 HDRI + 20 wood + 2 wall Non-Color.
- **World round-trip:** `World` nodes `['OUTPUT_WORLD', 'BACKGROUND', 'TEX_ENVIRONMENT',
  'MAPPING', 'TEX_COORD']`; Background strength 1.1; Mapping rotation (0, 0, 128.93°);
  Environment Texture image `TEX_HDRI_QwantaniAfternoon`, projection EQUIRECTANGULAR,
  interpolation Linear. The old gradient ColorRamp world is gone.
- **Lights round-trip:** `LGT_Key_Sun` SUN energy 5.2, colour (1.0, 0.84, 0.66), angle 2.0°,
  rotation X 70.0° / Z −75.0°; `LGT_WinFill_01..04` AREA 6.0 W each (colour (0.68, 0.82,
  1.0)); `LGT_CeilingFill_01/02` AREA 14.0 W each (colour (1.0, 0.9, 0.8));
  `LGT_BoardWash` AREA 14.0 W (colour (1.0, 0.94, 0.86)). Exactly 8 light objects.
- **Atmosphere round-trip:** `SM_Volumetric_Domain` in `05_Atmosphere`, loc (0, 0, 0), rot
  (0, 0, 0), scale (1, 1, 1), 8 verts / 6 polys / 12 tris, bbox X −4.220…4.220 /
  Y −3.220…3.220 / Z 0.030…3.170, material `M_Atmo_Volumetric_Haze`
  (`['OUTPUT_MATERIAL', 'PRINCIPLED_VOLUME']`, 1 Volume link, 0 Surface links; density
  0.005, anisotropy 0.65, colour (1.0, 0.93, 0.84)). `SM_DustMotes` in `05_Atmosphere`,
  loc (0, 0, 0), rot (0, 0, 0), scale (1, 1, 1), 6,720 verts / 11,200 polys / 11,200 tris,
  bbox X −4.049…2.414 / Y −2.631…3.043 / Z 0.250…2.730, material `M_Atmo_DustMote`
  (Principled base (0.85, 0.82, 0.74), roughness 0.50, transmission 0.25, emission 0.0).
- **PBR polish round-trip:** 95 materials; 94 with exactly one Principled BSDF; 89 of those
  94 drive Roughness through a `MAP_RANGE` node (the 5 exceptions: the 4 emissive materials
  `M_SD_Bulb_Emissive`, `M_LED_Green`, `M_Solar_Sun`, `M_Door_Hallway_Daylight` and
  `M_Atmo_DustMote`; the 12 wooden materials drive Roughness through their
  `WoodRoughMapRange` nodes, the Stage-15 `M_SD_OpenNotebook_Pages` through `LD_RoughMap`
  0.70–0.82 and the four Stage-16 `M_Book_Label_*` through `LD_RoughMap` 0.58–0.74);
  **27** Bump nodes with max Strength **0.0800** (Stage 9 had 39; 11 wooden Bump nodes
  were removed in Stage 10 — `M_SD_Pencil_Wood` had none — and replaced by tangent Normal
  Maps; the notebook, label and wall materials have no Bump node; the Stage-17 `pbr_polish.py`
  helper mirrors these rules on the materials 16/24 rebuild, and the final repo17 material
  signatures equal scene16 and the clean room, 0 diffs); unlinked Base Color channel
  range **0.040…0.850** (0 violations; `M_Metal_Red` and `M_Plastic_Dark` clamped to 0.04;
  the notebook and label materials have linked Base Colors); `M_ENV_Glass_Window` nodes
  `['BSDF_PRINCIPLED', 'BSDF_TRANSPARENT', 'LIGHT_PATH', 'MAP_RANGE', 'MIX_SHADER',
  'OUTPUT_MATERIAL', 'TEX_COORD', 'TEX_NOISE']` with links Object→Noise→MapRange→Roughness,
  Is Shadow Ray→Mix.Factor, Principled→Mix.Shader[1], Transparent→Mix.Shader[2],
  Mix→Surface; Principled base (0.80, 0.83, 0.85), Roughness linked, Transmission Weight
  1.0, IOR 1.45, Metallic 0.
- **`CAM_Main` round-trip (Stage 12):** **16 mm**, sensor 36 mm `AUTO`, loc (3.750, −2.750,
  2.050), aim (−2.900, 2.200, 1.050) → rot X **83.12°** / Y 0° / Z **53.34°** (pitch 6.88°
  down, yaw 53.34°), DOF on **f/5.6 @ 8.350 m**, clip 0.08–100, active scene camera; camera
  0.50 m from the right wall, 0.50 m from the back wall, 2.05 m above the floor, inside room
  bounds and inside no solid mesh. HFOV ≈ 96.73°, VFOV ≈ 64.65° at 16:9.
- **Open student notebooks round-trip (Stage 15):** `SM_SD_Textbook_01..05` each keep 64
  verts / 48 faces, location / rotation (0, 0, 0) / scale (1, 1, 1) unchanged, modifiers
  `[('BEVEL', 'Bevel'), ('WEIGHTED_NORMAL', 'WeightedNormal')]`, one UV layer
  `OpenNotebookUV`, and 4 material slots (`M_SD_Textbook_Teal/Ochre/Burgundy`,
  `M_SD_Paper_Cream`, `M_SD_Notebook_Spine`, `M_SD_OpenNotebook_Pages`). Exactly **6 top
  page faces per book** (30 total; material slot 3) use `M_SD_OpenNotebook_Pages`; their
  UVs span u 0.0450–0.9570, v −0.1188…1.1138 (fitted image v 0.0450–0.9500 inside the
  page; values beyond are masked to the cream bands). `M_SD_OpenNotebook_Pages` has 12
  nodes (`OUTPUT_MATERIAL`, `BSDF_PRINCIPLED`, `UVMAP`, `TEX_IMAGE` with
  `TEX_OpenNotebook_Photosynthesis` sRGB/Cubic/EXTEND, `SEPXYZ`, 3 × `MATH`, `MIX_RGB`,
  `TEX_COORD`, `TEX_NOISE`, `MAP_RANGE`) and 5 users. The closed notebooks
  (`SM_SD_Notebook_01..09`, `SM_Notebook_01`) have no `OpenNotebookUV` and no new slot.
- **Book labels round-trip (Stage 16):** `SM_Bookcase_BackWall_Books` and
  `SM_WallShelf_RightWall_Books` keep 4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176
  verts/polys/tris, rotation (0, 0, 0), scale (1, 1, 1), no modifiers; each has one UV layer
  `LabelUV` and 16 material slots (10 covers + `M_Book_Pages` + `M_SD_Brass` + 4
  `M_Book_Label_*`). **108 label outside faces** (local +Y face of each label box, 6 faces
  per label box left otherwise: 108 × 6 = 648 label-box faces) use the label materials —
  Barclay 28, Puvill 34, Petzman 20, Marbled 26 — with UVs 0–1 upright (u = (x_hi − x) /
  (x_hi − x_lo), v = (z − z0)/(z1 − z0), no mirroring); the other 540 label-box faces (4
  edges + hidden back) keep the original plain `M_Book_Pages` / `M_Book_Cream` /
  `M_SD_Brass` slot. Each `M_Book_Label_*` has 7 nodes (`OUTPUT_MATERIAL`,
  `BSDF_PRINCIPLED`, `UVMAP` with `uv_map = LabelUV`, `TEX_IMAGE` sRGB / Cubic / EXTEND
  with its `TEX_BookLabel_*`, `TEX_COORD`, `TEX_NOISE`, `MAP_RANGE`), 2 users, roughness
  MapRange 0.35–0.65 → 0.58–0.74, no Bump; packed image bytes equal the disk files.
- **Power-strip cable round-trip (Stage 16):** `SM_PowerStrip_Cable` at origin (−2.35,
  3.196, 0), rotation (0, 0, 0), scale (1, 1, 1), Bevel + WeightedNormal modifiers, 3,728
  verts / 3,716 polys / 7,352 tris, bbox X −2.5638…−2.2000 / Y 3.0945…3.2395 / Z
  0…0.3435; plug box centred local x −0.010 (world −2.36 in the outlet); strip body
  0.30 × 0.056 × 0.030 m centred local (0, 0, 0.015); cable tube radius 0.0034 m, 134 rings
  × 24 segments; end cap at local (−0.156, 0, 0.015) (14 mm inside the collar), collar lathe
  at local x −0.170…−0.148; no cable vertex inside the strip body box; baseboard / wall /
  desk clearances as in §1.
- **Wood UV round-trip (Stage 17):** every mesh that uses one of the 12 wood-PBR materials
  carries a non-degenerate `WoodUV` layer — **127 meshes / 13,342 faces (3,240 wood faces,
  360 fixed-axis on `M_Desk_Wood`), 0 missing, 0 degenerate**. The 7 previously missing
  meshes now included: `SM_Bookcase_BackWall` (`WoodUV` u −4.376…4.376, v −4.435…4.436;
  walnut + brass face indices), `SM_WallShelf_RightWall` (42 polys, `WoodUV` −4.25…4.25),
  `SM_Baseboard_Trim_01..04` (6 polys each), `SM_CoatHooks` (oak rail/shelf lip + steel
  hooks). `WoodUV` on the six poster frames (unchanged) keeps the grain-following frame
  bars. Vertices, polys, tris, material slots, modifiers and transforms identical to
  scene16. **Stage-9 polish round-trip (Stage 17):** 89 of 94 surface materials drive
  Roughness through a `MAP_RANGE` node (5 flat exceptions: `M_Atmo_DustMote`,
  `M_Door_Hallway_Daylight`, `M_LED_Green`, `M_SD_Bulb_Emissive`, `M_Solar_Sun`); **27 Bump
  nodes**, max Strength **0.0800** (the wall material's old Bump was replaced by its scanned
  Normal Map in Stage 18); unlinked Base Color range **0.040–0.850**, **0
  violations** (`M_Metal_Red` blue 0.04, `M_Plastic_Dark` 0.04/0.04/0.042 after
  `pbr_polish.clamp_base_color`; scene16 had the same clamped values); the 9 rebuilt
  materials carry `LD_RoughCoord`/`LD_RoughNoise`/`LD_RoughMap`, and
  `M_FireExtinguisher_Label` also `LD_PaperCoord`/`LD_PaperNoise`/`LD_PaperBump` 0.03. All
  95 material signatures (node set/names, links, unlinked Principled values, Bump strengths)
  are identical between scene16, scene17 and the clean-room build (0 diffs).
- **Wall plaster round-trip (Stage 18):** `M_ENV_Plaster_Wall` (17 users) has 11 nodes —
  `OUTPUT_MATERIAL`, `BSDF_PRINCIPLED`, `UVMAP` (`uv_map = WallUV`), `MAPPING` (`WallMapping`,
  scale (0.333333, 0.333333, 1.0), rotation 0), 3 × `TEX_IMAGE` (`Tex_Color` sRGB Linear
  Repeat, `Tex_Normal` Non-Color, `Tex_Roughness` Non-Color), `HUE_SAT` (`WallHSB` sat 0.84 /
  val 1.34), `MIX` (`WallTint` multiply (1.00, 1.02, 1.08)), `NORMAL_MAP` (`WallNormalMap`,
  TANGENT, strength 0.55, uv_map WallUV), `MAP_RANGE` (`WallRoughMapRange` 0.43–0.90 →
  0.62–0.90, clamp); Principled: Base Color linked, Roughness linked, Normal linked,
  Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat Weight 0, Coat Roughness 0.03, Sheen 0.
  No Bump node. All 17 meshes carry `WallUV` with finite world-space planar UVs, including
  `ENV_Door_Exterior` (`WallUV` + its existing `WoodUV`) and `ENV_Door_Cutter` (`WallUV` +
  `WoodUV`); vertex/poly counts unchanged (6 polys per room wall box; 72 on `ENV_Door_Exterior`).
- `ENV_Wall_Right` modifiers `[('Doors_Opening', BOOLEAN, ENV_Door_Cutter)]`;
  `ENV_Baseboard_Right` `[('Bevel', BEVEL), ('Doors_Opening', BOOLEAN, ENV_Door_Cutter)]`;
  `ENV_Door_Cutter` `hide_render = True`.
- 6 `SM_Poster_*` objects, 13 `SM_Solar_*` objects, 4 bookcase/wall-shelf objects (with
  222 books), 1 `SM_DoorCorner_Basketball`, 5 `ENV_Door_*` objects and all 15
  `TeacherDesk_Props` objects intact. All 15 props round-trip with rotation (0, 0, 0),
  scale (1, 1, 1), the exact bboxes/materials/modifiers listed in §4 (e.g. `SM_CoffeeMug`
  656 / 740 / 1300, `SM_Sunglasses_Lens` 96 / 52 / 184 with roughness 0.08, `SM_TeacherBook_01..03`
  each 80 / 24 / 48 with UVMap cover `u 0…1`, `v 0…1`; `SM_PenCup` 682 / 720 / 1360 with
  the hollow brass foot ring). The three book-cover materials keep UVMap →
  TexImage(`TEX_TeacherBook_01..03`, EXTEND, Cubic) → Base Color, roughness 0.42 linked via
  `LD_RoughMap` (0.36–0.48) and `LD_PaperBump` 0.03 after Stage 9.
- `SM_Poster_WorldMap` round-trips with bbox X 4.208…4.250 / Y −0.150…1.110 /
  Z 1.243…2.257, 44 / 39 / 78, `M_Frame_Wood` + `M_Poster_WorldMap`, Bevel +
  WeightedNormal; `CAM_WorldMap` unchanged (36 mm, f/6.3 @ 2.321 m). `M_Frame_Wood` Bump
  strength is now 0.08 (was 0.22); `M_Poster_WorldMap` roughness 0.75 → `LD_RoughMap`
  0.70–0.80, plus `LD_PaperBump` 0.03.
- `SM_Poster_EinsteinQuote` round-trips with bbox X −0.4097…0.4097 / Y −3.2500…−3.2080 /
  Z 1.1650…2.3350, 44 / 39 / 78, `M_Frame_Wood` + `M_Poster_EinsteinQuote`, Bevel +
  WeightedNormal; `CAM_BackWallQuote` unchanged (40 mm, f/6.3 @ 2.924 m).
- `ENV_Chalkboard_Slate` keeps its single `UVMap` layer (front-face loops (1.0, 0.01394),
  (1.0, 0.98606), (0.0, 0.98606), (0.0, 0.01394)); `M_ENV_Slate_Chalkboard` keeps UVMap →
  TexImage(`TEX_Chalkboard_Photosynthesis`, EXTEND, Cubic) → Base Color with roughness
  MapRange 0.55–0.78 and its Bump now capped at 0.08 (was 0.10). `CAM_Blackboard` unchanged
  (28 mm, f/8.0).
- All 15 `Classroom_Details` objects round-trip with rotation (0, 0, 0), scale (1, 1, 1),
  the exact bboxes/materials/modifiers listed in §4; all carry Bevel + WeightedNormal.
  `SM_FireExtinguisher` round-trips with 1754 / 1872 / 3452 verts/polys/tris, a single
  `UVMap` layer, 66 label faces (64 texture-mapped outer loops with U 0.2929…0.7065 /
  V 0.0186…0.9819) and material slot `M_FireExtinguisher_Label` (roughness 0.42 linked via
  `LD_RoughMap`, `LD_PaperBump` 0.03 added). The five procedural hardware materials now
  also carry `LD_RoughNoise`/`LD_RoughMap` chains; `M_Plastic_Dark` base was clamped from
  0.035 to 0.040 minimum; `M_Metal_Red` base minimum from 0.032 to 0.040.
- All eight hardware cameras (`CAM_ClassroomDetails`, `CAM_WallOutlets`, `CAM_ACUnit`,
  `CAM_LightSwitch`, `CAM_BaseboardTrim`, `CAM_FireExtinguisher`, `CAM_CoatHooks`,
  `CAM_PowerStrip`) round-trip unchanged from §6/§4 specs (30 / 45 / 34 / 45 / 35 / 40 / 40
  / 34 mm; e.g. `CAM_FireExtinguisher` loc (3.75, 2.02, 1.02), rot X 87.17° / Z −13.81°,
  f/6.3 @ 1.217 m).
- After the stage-7 QA note, `SM_PenCup` was rebuilt with a hollow annular brass foot band
  (closed ring, r 0.0328…0.0358 m embedded in the wall) instead of a solid plug; nothing
  now protrudes into the cup cavity and the three inserts clear both the wall and the band
  (base still 0.8 mm above the inner floor). Status: **PASS**.

### Corner doorway, exterior and basketball geometry

| Element | Extent / count | Status |
|---|---|---|
| Wall opening | Y 1.45–2.85, Z 0–2.42 through 0.25 m right wall (Boolean) | PASS |
| Clear door opening | Y 1.50–2.80 (1.30 m) × Z 0.018–2.37 (2.352 m) | PASS |
| Door leaves | 2 closed oak leaves, each 0.644 × 2.340 × 0.046 m, 6 lites (2 × 3) | PASS |
| Casing + cap | Y 1.325–2.975, Z 0–2.55, face X 4.222; crown cap proud extra 19 mm | PASS |
| Hallway box | X 4.50–5.65 × Y 0.90–3.40 × Z −0.06–3.02; floor + ceiling + 3 walls + framed daylight panel | PASS |
| Basketball | Sphere Ø 0.240 m at (3.50, 2.82, 0.12), 3 seam rings, resting on floor | PASS |
| Wastebasket relation | Wastebasket X 2.76–3.08, Y 2.78–3.10; basketball starts X 3.38 → 0.30 m horizontal gap | PASS |

### Front-wall science posters (script 11 — unchanged, saved in scene02/03)

All four assemblies are single mesh objects (`SM_Poster_*`) carrying `M_Frame_Wood` and
their own `M_Poster_*` material. They remain inside the scene and unchanged:

| Object | Texture (px) | Orientation | Print W × H (m) | Frame outer W × H × D (m) | World centre (x, y, z) | World X (m) | World Y (m) | World Z (m) |
|---|---|---|---|---|---|---|---|---|
| `SM_Poster_PeriodicTable` | `periodic_table.png` 2000 × 1400 | landscape | 0.9143 × 0.6400 | 1.0243 × 0.7500 × 0.0410 | (−3.6378, 3.2500, 2.0450) | −4.1499 … −3.1256 | 3.2090 … 3.2500 | 1.6700 … 2.4200 |
| `SM_Poster_Planets` | `planets_chart.png` 1500 × 1078 | landscape | 0.8905 × 0.6400 | 1.0005 × 0.7500 × 0.0410 | (−2.4854, 3.2500, 2.0450) | −2.9856 … −1.9851 | 3.2090 … 3.2500 | 1.6700 … 2.4200 |
| `SM_Poster_AtomModel` | `atom_model.png` 1024 × 1536 | portrait | 0.5733 × 0.8600 | 0.6833 × 0.9700 × 0.0410 | (2.5911, 3.2500, 1.8350) | 2.2494 … 2.9327 | 3.2090 … 3.2500 | 1.3500 … 2.3200 |
| `SM_Poster_VolcanoDiagram` | `volcano_diagram.png` 2448 × 3083 | portrait | 0.6829 × 0.8600 | 0.7929 × 0.9700 × 0.0410 | (3.4892, 3.2500, 1.8350) | 3.0927 … 3.8856 | 3.2090 … 3.2500 | 1.3500 … 2.3200 |

| Check | Result | Status |
|---|---|---|
| Frame orientation | 2 landscape frames (1.024 × 0.750 m, 1.001 × 0.750 m) + 2 portrait frames (0.683 × 0.970 m, 0.793 × 0.970 m), aspect matches pixels exactly | PASS |
| Transforms / wall contact | Rotation (0, 0, 0), scale (1, 1, 1); back flush Y 3.2500; rails Y 3.2160, raised molding Y 3.2090; backing 12 mm; print proud of backing by exactly **+0.002 m** (print Y 3.2360, backing Y 3.2380) | PASS |
| Materials / images | Each `M_Poster_*`: UVMap → `ShaderNodeTexImage` (sRGB, Cubic, EXTEND) → Principled Base Color; roughness 0.75, specular 0.25, metallic 0; images packed, `has_data`, paths `//../textures/...`; 44 verts / 39 polys / 78 tris each; Bevel 2.2 mm + WeightedNormal | PASS |
| Bands | Left pair X −4.1499…−1.9851 (0.100 m to wall/chalkboard, 0.140 m gap), Z 1.67–2.42; right pair X 2.2494…3.8856 (0.364 m margins, 0.160 m gap), Z 1.35–2.32; no overlap with chalkboard, clock, beams or walls | PASS |

### Hanging solar system (script 14)

`02_Set_Dressing/SD_HangingSolarSystem` contains 13 static objects; all are at
rotation (0, 0, 0) and scale (1, 1, 1) with tilts baked into the meshes.

| Object | Radius (m) | World centre (x, y, z) | Tilt | Texture file (px) | Verts / polys / tris |
|---|---|---|---|---|---|
| `SM_Solar_Sun` | 0.190 | (−0.25, −0.60, 2.43) | 7.25° | `2k_sun.jpg` 2048 × 1024 | 781 / 800 / 1,520 |
| `SM_Solar_Mercury` | 0.032 | (0.02, −0.46, 2.30) | 0.03° | `2k_mercury.jpg` 2048 × 1024 | 379 / 392 / 728 |
| `SM_Solar_Venus` | 0.050 | (0.23, −0.74, 2.17) | 177.40° | `2k_venus_atmosphere.jpg` 2048 × 1024 | 497 / 512 / 960 |
| `SM_Solar_Earth` | 0.055 | (0.48, −0.52, 2.38) | 23.44° | `2k_earth_daymap.jpg` 2048 × 1024 | 781 / 800 / 1,520 |
| `SM_Solar_Moon` | 0.015 | (0.595, −0.56, 2.38) | 6.68° | `2k_moon.jpg` 2048 × 1024 | 277 / 288 / 528 |
| `SM_Solar_Mars` | 0.040 | (0.73, −0.70, 2.21) | 25.19° | `2k_mars.jpg` 2048 × 1024 | 497 / 512 / 960 |
| `SM_Solar_Jupiter` | 0.130 | (1.07, −0.50, 2.34) | 3.13° | `2k_jupiter.jpg` 2048 × 1024 | 1,129 / 1,152 / 2,208 |
| `SM_Solar_Saturn` | 0.108 | (1.50, −0.68, 2.12) | 26.73° | `2k_saturn.jpg` 2048 × 1024 | 947 / 968 / 1,848 |
| `SM_Solar_SaturnRing` | 0.130–0.215 | (1.50, −0.68, 2.12) | 26.73° + −18° yaw | `2k_saturn_ring_alpha.png` 2048 × 125 | 160 / 80 / 160 |
| `SM_Solar_Uranus` | 0.075 | (1.87, −0.50, 2.38) | 97.77° | `2k_uranus.jpg` 2048 × 1024 | 781 / 800 / 1,520 |
| `SM_Solar_Neptune` | 0.072 | (2.21, −0.68, 2.21) | 28.32° | `2k_neptune.jpg` 2048 × 1024 | 781 / 800 / 1,520 |
| `SM_Solar_Frame` | boom r 0.012; canopies r 0.046 | bbox X −0.489…2.419, Y −0.646…−0.554, Z 2.761…3.200 | — | brass `M_Hero_Brass_Hardware` | 572 / 474 / 1,108 |
| `SM_Solar_Cords` | strings r 0.0015; wires r 0.0022 | bbox X −0.2515…2.2115, Y −0.7415…−0.4586, Z 2.2176…3.1800 | — | `M_Solar_Cord` | 200 / 124 / 352 |

| Check | Result | Status |
|---|---|---|
| UV spheres | Smooth-shaded equirectangular spheres with duplicated seam column; UV u 0→1 around, v 0→1 south→north pole; per-globe axial tilt baked into vertices (Venus 177.4°, Earth 23.44°, Uranus 97.77°, Saturn 26.73°) | PASS |
| Sun material | `M_Solar_Sun`: UVMap → image (sRGB, Cubic, EXTEND) → Base Color **and** Emission Color; Emission Strength 1.6; roughness 0.46; emission colour matches sun texture (globe reads as glowing orange). Emission does not cast light | PASS |
| Planet materials | 9 other globes: UVMap → image → Base Color; roughness 0.55 (Earth) / 0.78–0.90; Specular 0.28; metallic 0; no texture on cord (principled dark charcoal) | PASS |
| Saturn ring | Single 80-segment annulus, radial UV u 0→1 (inner 0.130 → outer 0.215), v 0.5; alpha from PNG wired to Principled Alpha; `surface_render_method = BLENDED`; rendered ring shows translucent bands and Cassini gap; shared tilt with globe | PASS |
| Suspension / fit | 2 canopies at X 0.20 / 1.73, Y −0.60, Z 3.176–3.200 flush on ceiling slab (max Z 3.200); 2 suspension cords to brass boom (rod X −0.47…2.40, Z 2.78, collars at canopy X); 10 planet strings from boom to each globe top; no slack/negative lengths | PASS |
| Mobile extents | X −0.489…2.419, Y −0.874…−0.370, Z 2.012…3.200 (union of 13 bboxes); lowest point 2.012 m above floor (desks 0.76 m); highest 3.200 m flush with ceiling | PASS |
| Beam clearance | Beam at Y −1.30 spans Y −1.39…−1.21 → **0.336 m** clear; beam at Y 0.00 spans Y −0.09…0.09 → **0.280 m** clear; canopies sit at Y −0.60 between them | PASS |
| Pendant clearance | Pendants occupy X −2.293…−1.707 (Y −1.3), −2.293…−1.907 (Y 0) and 2.207…2.593 (Y 1.3), rims Z 2.14; mobile footprint X −0.489…2.419, Y −0.874…−0.370 — no overlap | PASS |
| Order / readability | Left-to-right Sun (−0.25), Mercury (0.02), Venus (0.23), Earth (0.48) + Moon (0.595), Mars (0.73), Jupiter (1.07), Saturn (1.50), Uranus (1.87), Neptune (2.21); distinct Y/Z staggering for 3D depth | PASS |
| Projection in `CAM_Main` (1920 × 1080) | Spheres project inside frame: Sun ≈ (712, 318) r≈48 px, Mercury (783, 348) r≈8, Venus (754, 367) r≈14, Earth (848, 307) r≈16, Mars (856, 340) r≈12, Jupiter (976, 293) r≈41, Saturn (1046, 338) r≈73, Uranus (1200, 229) r≈29, Neptune (1289, 258) r≈32; whole mobile spans approximately x 664–1330, y 175–390 — fully framed, clear of clock (1225–1283, 308–366) and adjacent pendants (centres x≈374/618/1606) | PASS |
| Textures | 11 `TEX_Solar_*` images: 10 × 2048 × 1024 JPG + 2048 × 125 RGBA PNG; sRGB; packed (`packed_file.size` = 822,427 / 872,555 / 229,696 / 463,087 / 1,053,869 / 750,547 / 498,976 / 199,916 / 12,119 / 77,751 / 241,580 bytes); paths `//../textures/<file>`; source Solar System Scope, CC BY 4.0 | PASS |
| Static state | No animation/keyframes, no physics, no scripts/drivers in either new stage; objects remain independent (not parented; world transforms baked) | PASS |

### Bookshelves and books (script 16)

`16_bookshelves.py` adds two collections under `02_Set_Dressing`:

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Bookcase_BackWall` | `SD_BackWallBookcase` | −4.104…−2.496 / −3.223…−2.8585 / 0.000…2.135 | 576 / 534 / 1,044 | `M_Hero_TeacherDesk_Walnut`, `M_Hero_Brass_Hardware` | Bevel (1.8 mm), WeightedNormal |
| `SM_Bookcase_BackWall_Books` | `SD_BackWallBookcase` | −4.033…−2.579 / −3.1346…−2.929 / 0.705…2.0454 | 4,752 / 3,564 / 7,128 | 10 cover mats + `M_Book_Pages` + `M_SD_Brass` + 4 `M_Book_Label_*` (16 slots; `LabelUV`) | none |
| `SM_WallShelf_RightWall` | `SD_RightWallShelves` | 4.010…4.250 / −2.450…−0.350 / 1.200…2.220 | 56 / 42 / 84 | `M_ENV_OakWindow_Y` | Bevel (1.8 mm), WeightedNormal |
| `SM_WallShelf_RightWall_Books` | `SD_RightWallShelves` | 4.031…4.246 / −2.398…−0.408 / 1.300…2.502 | 4,784 / 3,588 / 7,176 | same 16 slots (10 cover mats + `M_Book_Pages` + `M_SD_Brass` + 4 `M_Book_Label_*`; `LabelUV`) | none |

| Check | Result | Status |
|---|---|---|
| Back-wall placement | `SM_Bookcase_BackWall` sits on the floor against `ENV_Wall_Back` in the back-left corner: X −4.08…−2.52 (crown overhang −4.104…−2.496), front face Y −2.902, back Y −3.223 (5 mm in front of the baseboard face −3.228), height 2.135 m (crown top). Clear of the left-wall window casing by **0.128 m** (X −4.232) and of student desk `SM_Desk_R4C1` by **0.211 m** (X −2.285) | PASS |
| Bookcase construction | 35 mm sides, 14 mm back, recessed toe-kick, bottom board, fixed shelf (top Z 0.705), lower centre stile, upper divider, 3 open shelves (tops 1.065 / 1.390 / 1.710, 32 mm thick, front edge Y −2.922), 2-step crown cap to Z 2.135, 2 shaker cabinet doors (Z 0.132–0.650) with recessed panels + brass knobs; walnut `M_Hero_TeacherDesk_Walnut` (grain along X) and brass reused | PASS |
| Back bookcase books | 111 books in 2 bays × 4 rows (compartment clear heights 0.328 / 0.293 / 0.288 / 0.370 m; counts by bay `[15,13,14,15]` and `[13,14,14,13]`); bbox stays inside the case interior: X −4.033…−2.579, Y −3.1346…−2.929, Z 0.705…2.0454 (below the 2.080 underside of the crown) | PASS |
| Right-wall placement | `SM_WallShelf_RightWall` mounted on `ENV_Wall_Right` (X = 4.25), Y −2.45…−0.35, projecting 0.24 m into the room (front X 4.010), Z 1.200…2.220; 0.675 m clear of the door casing (Y ≥ 1.325), above the baseboard, below the beams (Z 2.96) | PASS |
| Right-wall shelf construction | 3 oak uprights 40 mm wide (Y −2.45…−2.41, −1.42…−1.38, −0.39…−0.35; X 4.022…4.250; Z 1.200…2.220), back rail, 3 shelf boards 45 mm thick (tops Z 1.300 / 1.740 / 2.180; X 4.010…4.250); oak `M_ENV_OakWindow_Y` (grain along Y) reused | PASS |
| Right-wall shelf books | 111 books in 2 bays × 3 shelves (clear heights 0.395 / 0.395 / open; counts by bay `[19,19,19]` and `[19,19,16]`); bbox X 4.031…4.246 (inside board depth 4.010…4.250), Y −2.398…−0.408, Z 1.300…2.502 — clear of beams/ceiling and door casing | PASS |
| Total books / style | **222 books** (111 + 111). Each book 4–6 boxes: 4 mm cover boards, cream page block recessed 6 mm top/bottom and behind spine, full-width spine board, cream/gold title label and/or thin brass bands on most spines; upright and leaning (8–14°, resting on next upright; width reserved), occasional gaps between groups. Upright ranges: width 0.024–0.064 m, depth 0.155–0.205 m (case) / 0.165–0.215 m (wall shelves), height 0.178–0.335 m | PASS |
| Materials | 5 new materials: `M_Book_Plum`, `M_Book_Slate`, `M_Book_Cream`, `M_Book_Rust` (cloth-like cover colours, roughness 0.62–0.72) and `M_Book_Pages` (cream paper, roughness 0.88); all Principled with object-space Noise 85 → Bump 0.10/0.0008 m. Reused: `M_SD_Textbook_Burgundy`, `_Teal`, `_Ochre`, `M_SD_Notebook_Blue`, `_Green`, `_Red`, `M_SD_Brass` bands. Material total 63 → **68** | PASS |
| Determinism | Book layout uses `random.Random(20261230)` with fixed weights/size ranges; clean-room rebuild produces identical book meshes, counts, transforms and bounding boxes | PASS |
| Collisions / containment | Script AABB tests: neither bookshelf frame overlaps any pre-existing mesh (excluded hidden cutter); books bboxes are fully inside their frame volumes; no contact with wall, baseboard, window casing, desks, chairs, beams or door casing | PASS |
| Left sidewall note | The left wall is occupied by four windows and ~0.35 m piers between casings, so no shelf was placed there; wall shelves are on the right sidewall and the floor bookcase is on the back wall's left corner | INFO |
| Previews | `renders/previews/bookshelves/bookcase_backwall.png`, `bookcase_detail.png`, `shelf_rightwall.png`, `shelf_detail_rightwall.png`, `world_map_rightwall.png`, `world_map_detail.png` (1280 × 720) + `_bookshelves_contact_sheet.png` (2 × 3) | PASS |

### Framed political world map (script 18)

`18_world_map.py` adds one wall-hung map assembly in `02_Set_Dressing/SD_RightWallMap`:

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Poster_WorldMap` | `SD_RightWallMap` | 4.208…4.250 / −0.150…1.110 / 1.243…2.257 | 44 / 39 / 78 | `M_Frame_Wood`, `M_Poster_WorldMap` | Bevel (2.5 mm), WeightedNormal |

| Check | Result | Status |
|---|---|---|
| Placement on right wall | Right wall face X = 4.25, room toward −X; origin at wall-plane centre (4.25, 0.48, 1.75), rotation (0, 0, 0), scale (1, 1, 1); back flush on wall (X max 4.250). Print **1.140 × 0.8941 m** (exact 2476:1942 aspect), frame outer **1.260 × 1.0141 m**, depth 0.042 m (35 mm rail + 7 mm molding) | PASS |
| Position relative to shelves / doors | Right next to the oak right-wall shelves toward the corner doors: frame spans Y −0.150…1.110; shelf frame ends at Y −0.35 → **0.200 m** gap to the shelf frame (0.2582 m to the nearest shelf books); door casing starts at Y 1.325 → **0.215 m** gap. Sits at Z 1.243…2.257 — above the baseboard, below beams (2.96), in the same visual band as the shelves (1.20…2.22 uprights) | PASS |
| Collisions | Script AABB collision test against every other mesh (shelves, shelf books, `ENV_Door_Frame`, right wall, baseboard, pendant, posters, etc.) returns no intersections; gap checks printed at build time; map is flush on the wall | PASS |
| Frame construction | Same family as the four science posters: mitred `M_Frame_Wood` ring (60 mm rails, 34 mm deep, ring UVs run wood grain along each rail + per-object offset), raised inner molding (14 mm inset, 7 mm proud, sunk 1 mm), 12 mm backing board; print plane at X 4.236 = backing front X 4.238 **− 0.002 m** (exactly +0.002 m proud toward the room); rail face X 4.216, molding front X 4.208. 44 verts / 39 polys / 78 tris (2 closed frame rings + backing box + print quad) | PASS |
| UVs / orientation | Inner clear opening W × H maps exactly to u 0…1 / v 0…1; hidden 4 mm perimeter under the rails maps outside 0…1 with texture extension `EXTEND` (no print crop); the local poster-frame geometry (x horizontal, −y toward room, z vertical) is mapped onto the right wall with a proper rotation (local +x → world −Y = screen right when looking +X) and baked into the mesh, so the map reads un-mirrored: North America on the left, Asia/Australia on the right, title "THE WORLD POLITICAL" top-left | PASS |
| Material chain | `M_Poster_WorldMap`: `ShaderNodeUVMap` → `ShaderNodeTexImage` ("World Map Image", 2476 × 1942, sRGB, Cubic, EXTEND) → Principled BSDF **Base Color**; Roughness **0.75**, Specular 0.25, Metallic 0, Coat 0; roughness matches the other poster materials | PASS |
| Image datablock | `TEX_Poster_WorldMap`: source `textures/world_map.jpg` (2476 × 1942 JPEG, 947,453 B), sRGB, `packed_file` present (947,453 packed bytes; loads from packed data on access), stored path `//../textures/world_map.jpg`; survived the saved-blend round trip | PASS |
| Source / rights | Downloaded from `https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg` (MapTrove; "The World Political" — National Geographic map). Third-party copyrighted artwork; listed in `credits.md` §3 and README Credits; not covered by MIT | INFO |
| Camera / previews | Saved `CAM_WorldMap` (36 mm, loc (1.85, 0.20, 1.62), aim (4.15, 0.48, 1.75), f/6.3 @ 2.32 m) shows the complete map centred with the door casing on the left edge and shelf books on the right edge. Previews: `renders/previews/feature_cameras/CAM_WorldMap.png` (640 × 360 from the actual camera), `renders/previews/bookshelves/world_map_rightwall.png` (1280 × 720 from `CAM_WorldMap`), `world_map_detail.png` (close temp view showing title, frame grain and map print); 2 × 3 `_bookshelves_contact_sheet.png` refreshed | PASS |

### Framed Einstein quote poster (script 19)

`19_backwall_quote.py` adds one wall-hung portrait poster assembly in
`02_Set_Dressing/SD_BackWallQuote`, centred on the BACK wall (behind the student desks):

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Poster_EinsteinQuote` | `SD_BackWallQuote` | −0.4097…0.4097 / −3.2500…−3.2080 / 1.1650…2.3350 | 44 / 39 / 78 | `M_Frame_Wood`, `M_Poster_EinsteinQuote` | Bevel (2.5 mm), WeightedNormal |

| Check | Result | Status |
|---|---|---|
| Placement on back wall | Back wall face Y = −3.25, room toward +Y; origin at wall-plane centre (0.00, −3.25, 1.75), rotation (0, 0, 0), scale (1, 1, 1); back flush on wall (Y min −3.2500, max −3.2080), centred at X = 0.00. Print **0.6995 × 1.0500 m** (exact 866:1300 portrait aspect), frame outer **0.8195 × 1.1700 m**, depth 0.042 m (35 mm rail + 7 mm molding) | PASS |
| Clearances | 1.035 m above the baseboard (top Z 0.13), 0.625 m below the ceiling beam soffit (Z 2.96), **2.0863 m** horizontal gap to the walnut back-wall bookcase (`SM_Bookcase_BackWall` ends at X −2.496) — clear of every other mesh | PASS |
| Collisions | Script AABB collision test against every other mesh in the scene returns no intersections; poster sits flush on the back wall above the student desks | PASS |
| Frame construction | Same family as the science posters / world map: mitred `M_Frame_Wood` ring (60 mm rails, 34 mm deep, per-object UV offset), raised inner molding (14 mm inset, 7 mm proud, sunk 1 mm), 12 mm backing board; print plane 2 mm proud of backing; hidden 4 mm perimeter under the rails with `EXTEND`; 44 verts / 39 polys / 78 tris | PASS |
| UVs / orientation | Inner clear opening W × H maps exactly to u 0…1 / v 0…1; local poster-frame geometry is rotated onto the back wall with a proper 180° Z rotation (local +x → world −X = screen right when looking −Y at the back wall; local +y → world −Y into the wall) and baked into the mesh; render confirms un-mirrored text and portrait | PASS |
| Material chain | `M_Poster_EinsteinQuote`: `ShaderNodeUVMap` → `ShaderNodeTexImage` ("Einstein Quote Image", 866 × 1300, sRGB, Cubic, EXTEND) → Principled BSDF **Base Color**; Roughness **0.75**, Specular 0.25, Metallic 0, Coat 0 | PASS |
| Image datablock | `TEX_Poster_EinsteinQuote`: source `textures/einstein_quote_poster.jpg` (866 × 1300 JPEG, 82,514 B), sRGB, packed (82,514 packed bytes; loads on access), stored path `//../textures/einstein_quote_poster.jpg`; survived the saved-blend round trip | PASS |
| Source / rights | Downloaded from `https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg` (Walmart Images; "The true sign of intelligence is not knowledge but imagination." — Albert Einstein). Third-party poster artwork; listed in `credits.md` §4 and README Credits; not covered by MIT | INFO |
| Camera / previews | Saved `CAM_BackWallQuote` (40 mm, loc (0.35, −0.35, 1.60), aim (0.00, −3.25, 1.74), rot X 1.619° / Z 3.021°, f/6.3 @ 2.924 m, clip 0.08–100) frames the complete poster on the back wall. Previews: `renders/previews/feature_cameras/CAM_BackWallQuote.png` (640 × 360), `renders/previews/backwall_quote/quote_backwall.png` (1280 × 720 from `CAM_BackWallQuote`), `quote_detail.png`, `quote_wide_context.png`, 2 × 2 `_backwall_quote_contact_sheet.png` | PASS |

### Chalkboard main texture (script 20)

`20_blackboard_texture.py` gives the existing chalkboard slate a `UVMap` layer and rebuilds
`M_ENV_Slate_Chalkboard` around the photosynthesis chalk-art image:

| Check | Result | Status |
|---|---|---|
| Target mesh / geometry | `ENV_Chalkboard_Slate` unchanged: 8 verts / 6 polys box, 3.6 × 0.028 × 1.5 m at (0.00, 3.236, 1.770), world bbox X −1.8…1.8 / Y 3.222…3.25 / Z 1.02…2.52; no modifiers; oak frame, tray, chalk, eraser and clock untouched | PASS |
| UVs | New `UVMap` layer (active/render). Front face (normal −Y, 1 face) spans u 0…1 across the 3.6 m width and **v 0.01394…0.98606** — centred cover fit of the 3061:1312 source (drawn 3.6 m wide it is 1.543 m tall, so 1.4 % is cropped at top and bottom; no stretching). The 5 hidden edge/back faces sample a dark corner patch (0.03, 0.04). Image left = world −X, bottom = Z 1.02, un-mirrored from the room | PASS |
| Material | `M_ENV_Slate_Chalkboard` (same datablock/name, 1 user): 10 nodes — `UVMap` → `ShaderNodeTexImage` ("Chalkboard Image", `TEX_Chalkboard_Photosynthesis`, sRGB, Cubic, EXTEND) → Principled **Base Color**; procedural slate sheen kept (TexCoord Object → Mapping → Noise → Map Range → Roughness 0.55–0.78; micro Noise scale 120 → Bump strength 0.10 / distance 0.0008 → Normal); Specular IOR Level 0.32, Metallic 0, Coat 0 | PASS |
| Image datablock | `TEX_Chalkboard_Photosynthesis`: source `textures/blackboard_photosynthesis.webp` (3061 × 1312 WebP, 296,196 B), sRGB, packed (296,196 packed bytes; loads on access), stored path `//../textures/blackboard_photosynthesis.webp`; survived the saved-blend round trip | PASS |
| Source / rights | Downloaded from the supplied Higgsfield image URL (`images.higgs.ai` WebP proxy for `d8j0ntlcm91z4.cloudfront.net/...png`); "PHOTOSYNTHESIS" chalk-art diagram. Third-party/AI-generated illustration; listed in `credits.md` §5 and README Credits; not covered by MIT | INFO |
| Visual QA / previews | `renders/previews/blackboard/blackboard_chalkboard.png` (from `CAM_Blackboard`), `blackboard_tray_detail.png` (from `CAM_BlackboardDetail`), `blackboard_main_view.png` (from `CAM_Main`), `blackboard_diagram_closeup.png` (temp close-up), 2 × 2 `_blackboard_contact_sheet.png`: title "PHOTOSYNTHESIS", plant/leaf arrows, labels, "How it works" list and the balanced equation all read sharply and correctly, fitting the oak frame with no gaps, stretching or mirroring; the textured slate also reads clearly from `CAM_Main` in the re-rendered 1920 × 1080 main still | PASS |

### Teacher-desk props (script 22)

`22_teacher_desk_props.py` adds 15 grounded props in `02_Set_Dressing/TeacherDesk_Props`,
placed on the teacher desk (`SM_TeacherDesk`) after reading its surface heights from the
mesh: **walnut top Z = 0.7550** (X −4.100…−2.580, Y 1.920…2.640) and **leather blotter top
Z = 0.7620** (X −3.700…−2.980, Y 2.220…2.580). Existing desk items `SM_SD_Notebook_09`
(red notebook, X −3.6241…−3.3759 / Y 2.299…2.5014) and `SM_SD_Pencil_13` (yellow pencil,
X −3.2188…−3.0412 / Y 2.3183…2.359) are untouched.

| Object | Location (m) / surface | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_TeacherBook_01` | (−3.955, 2.360, 0.755) wood | −4.0711…−3.8389 / 2.2246…2.4954 / 0.7550…0.7812 | 80 / 24 / 48 | `M_TeacherBook_01`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | Bevel, WeightedNormal |
| `SM_TeacherBook_02` | (−3.900, 2.075, 0.755) wood | −4.0161…−3.7839 / 1.9396…2.2104 / 0.7550…0.8098 | 80 / 24 / 48 | `M_TeacherBook_02`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | Bevel, WeightedNormal |
| `SM_TeacherBook_03` | (−3.670, 2.070, 0.755) wood | −3.7649…−3.5751 / 1.9442…2.1958 / 0.7550…0.7834 | 80 / 24 / 48 | `M_TeacherBook_03`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | Bevel, WeightedNormal |
| `SM_Notebook_01` | (−3.450, 2.085, 0.755) wood | −3.5484…−3.3530 / 1.9646…2.2054 / 0.7550…0.7702 | 1340 / 1320 / 2640 | `M_TeacherDesk_NotebookCover`, `M_Paper_Matte`, `M_SD_Notebook_Spine`, `M_Desk_Steel` | Bevel, WeightedNormal |
| `SM_Pen_Loose` | (−3.270, 2.110, 0.755) wood | −3.3024…−3.2404 / 2.0456…2.1734 / 0.7550…0.7681 | 440 / 530 / 848 | `M_SD_Notebook_Blue`, `M_SD_Brass`, `M_SD_Graphite` | Bevel, WeightedNormal |
| `SM_Pencil_Loose` | (−3.110, 2.080, 0.755) wood | −3.1362…−3.0865 / 1.9922…2.1677 / 0.7551…0.7634 | 344 / 396 / 668 | `M_SD_Eraser_Pink`, `M_Desk_Steel`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite` | Bevel, WeightedNormal |
| `SM_StickyNotes` | (−2.920, 1.985, 0.755) wood | −2.9619…−2.8762 / 1.9413…2.0270 / 0.7550…0.7639 | 16 / 12 / 24 | `M_TeacherDesk_Sticky` | Bevel, WeightedNormal |
| `SM_CoffeeMug` | (−2.720, 2.040, 0.755) wood | −2.7620…−2.6409 / 1.9980…2.0820 / 0.7550…0.8525 | 656 / 740 / 1300 | `M_TeacherDesk_MugCeramic`, `M_TeacherDesk_Coffee` | WeightedNormal |
| `SM_PenCup` | (−2.730, 2.400, 0.755) wood | −2.7703…−2.6897 / 2.3597…2.4403 / 0.7550…0.8550 | 682 / 720 / 1360 | `M_Desk_Steel`, `M_SD_Brass` | Bevel, WeightedNormal |
| `SM_PenCup_Pen_01` | (−2.730, 2.400, 0.755) in cup | −2.7512…−2.6794 / 2.4118…2.4202 / 0.7592…0.8940 | 222 / 282 / 420 | `M_Desk_Steel`, `M_SD_Notebook_Blue` | WeightedNormal |
| `SM_PenCup_Pen_02` | (−2.730, 2.400, 0.755) in cup | −2.7513…−2.6840 / 2.3799…2.3881 / 0.7592…0.8850 | 222 / 282 / 420 | `M_Desk_Steel`, `M_SD_Notebook_Red` | WeightedNormal |
| `SM_PenCup_Pencil_03` | (−2.730, 2.400, 0.755) in cup | −2.7584…−2.6611 / 2.3959…2.4041 / 0.7584…0.9136 | 344 / 396 / 668 | `M_SD_Eraser_Pink`, `M_Desk_Steel`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite` | Bevel, WeightedNormal |
| `SM_DeskFigurine` | (−2.860, 2.125, 0.755) wood | −2.8995…−2.8205 / 2.0855…2.1645 / 0.7550…0.8445 | 474 / 528 / 936 | `M_Desk_Wood`, `M_Book_Rust`, `M_SD_Notebook_Green` | WeightedNormal |
| `SM_Sunglasses_Frame` | (−3.120, 2.500, 0.762) blotter | −3.1941…−3.0456 / 2.4563…2.5288 / 0.7620…0.7685 | 308 / 294 / 588 | `M_TeacherDesk_SunglassFrame`, `M_Desk_Steel` | Bevel, WeightedNormal |
| `SM_Sunglasses_Lens` | (−3.120, 2.500, 0.762) blotter | −3.1845…−3.0555 / 2.4754…2.5246 / 0.7620…0.7641 | 96 / 52 / 184 | `M_TeacherDesk_SunglassLens` | Bevel, WeightedNormal |

| Check | Result | Status |
|---|---|---|
| Surface grounding | Every desktop prop's world min Z equals the surface it stands on: walnut top 0.7550 for 13 props (incl. all books, notebook, pen cup, mug, sticky notes, apple) and leather blotter 0.7620 for the sunglasses only; no prop straddles the blotter edge. Script asserts both surface heights from `SM_TeacherDesk` mesh polygons before placing anything | PASS |
| Desk bounds / sightline | All 15 prop bboxes lie fully inside the desk top footprint 1.520 × 0.720 m with ≥ 1.9 cm edge margin; nothing overhangs the desk front/right edge into the aisle (the Stage-9–11 35 mm `CAM_Main` aisle sightline was clear; the Stage-12 corner-wide `CAM_Main` looks from the back-right corner diagonally across the room, also unobstructed). Tallest point: pencil insert tip Z 0.9136 (0.1586 m above desk top) | PASS |
| Collisions | Script AABB tests find no unintended overlaps between any of the 15 props and any existing scene mesh (incl. existing `SM_SD_Notebook_09`, `SM_SD_Pencil_13`, chair, windows, wall). Only allowed bbox overlaps: `SM_PenCup` ↔ its 3 inserts (physically inside the cup) and `SM_Sunglasses_Frame` ↔ `SM_Sunglasses_Lens` (lenses seated in the rim groove) | PASS |
| Scattered textbooks | 3 hardcovers, 6 × 9 in (0.1524 × 0.2286 m), spine thickness from each wrap: 0.0262 / 0.0548 / 0.0284 m; yaws −24°/+24°/−10° baked into the meshes; lying flat on the left wood top in a loose fan — no book overlaps another, and all three front covers are fully visible from `CAM_TeacherDeskProps`, `CAM_TeacherDesk` and `CAM_Main` (see `desk_props_books.png`) | PASS |
| Book cover wrap + UVs | Each source wrap mapped continuously: book 01 back/spine/front `u 0…0.47292 / 0.47292…0.52708 / 0.52708…1`; book 02 `0…0.44653 / 0.44653…0.55347 / 0.55347…1`; book 03 `0…0.47071 / 0.47071…0.52929 / 0.52929…1`; `v 0…1` everywhere; cover faces 3 per book (front top, spine outer −X, back bottom); render confirms upright, un-mirrored titles ("PLANET BOUND", "EARTH EXPANDED", "MAN IN SPACE" all legible) | PASS |
| Spiral notebook | Closed 0.165 × 0.220 × 0.0144 m notebook: marbled cover boards, recessed page block, cloth spine tape, cream paper label with 5 ruled lines, 15 steel coil loops (torus R 0.0056 / r 0.0008 in XZ planes around the left edge) 2.6 mm proud of the edge; coil loops do not touch the desk (lowest Z 0.755) | PASS |
| Writing tools | Loose navy/brass pen 0.140 m and yellow hex pencil 0.1815 m rest on the wood top beside the notebook (yaws 65° / 75°); pen cup holds 3 distinct inserts (navy pen 0.150 m, burgundy pen 0.140 m, yellow pencil 0.1815 m) leaning out over the +X rim in 3 separate Y-lanes (+0.016 / −0.016 / 0.000 m → lane spacing 16 mm, > sum of radii ≈ 7.4 mm, so inserts cannot intersect). Base points sit 0.8 mm above the cup inner floor and the script samples each shaft below the rim against the inner frustum: minimum radial clearance ≈ 0.5–1.0 mm, no wall penetration. All three inserts are visibly distinct in `desk_props_pen_cup_mug.png` | PASS |
| Sunglasses | Folded pair 0.148 m wide × ~0.067 m deep on the blotter at (−3.120, 2.500), yaw 4°: two rounded-rect acetate rims (outer 0.064 × 0.050 m, inner 0.055 × 0.041 m, z 0…6 mm), arched bridge, end pieces + steel hinge screws, two stacked folded temples; separate `SM_Sunglasses_Lens` object with two rounded-rect lenses (0.056 × 0.042 m, z 2.0…4.1 mm) seated 0.5 mm into the rim aperture. Lens material `M_TeacherDesk_SunglassLens`: dark tinted (0.012, 0.017, 0.022), **roughness 0.08**, specular 0.70, coat 0.8 / coat roughness 0.03, metallic 0; frame `M_TeacherDesk_SunglassFrame`: dark charcoal, metallic 0.45, roughness 0.26, coat 0.4 (metallic/acetate look) | PASS |
| Extras | `SM_CoffeeMug` cream speckled stoneware (lathe Ø 0.084 × 0.0975 m, swept tube handle, dark coffee disc Z 0.082, roughness 0.12); `SM_StickyNotes` 0.074 × 0.074 × 0.008 m yellow pad + offset 0.076 × 0.076 top sheet; `SM_DeskFigurine` lathe-turned wooden apple Ø 0.079 m with curved brown stem and green leaf, `M_Desk_Wood` procedural wood-grain material | PASS |
| Materials | 12 new materials: `M_TeacherBook_01..03` (UVMap → TEX_IMAGE sRGB Cubic EXTEND → Base Color, roughness 0.42, coat 0.25), `M_Paper_Matte` (paper, roughness 0.86), `M_Desk_Wood` (procedural wood grain, roughness 0.42), `M_Desk_Steel` (brushed steel, metallic 0.90, roughness 0.22–0.34 + bump), `M_TeacherDesk_NotebookCover`, `M_TeacherDesk_Sticky`, `M_TeacherDesk_MugCeramic`, `M_TeacherDesk_Coffee`, `M_TeacherDesk_SunglassFrame`, `M_TeacherDesk_SunglassLens`. Existing project materials reused: `M_SD_Paper_Cream`, `M_SD_Notebook_Spine`, `M_SD_Notebook_Blue`, `M_SD_Notebook_Red`, `M_SD_Notebook_Green`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite`, `M_SD_Eraser_Pink`, `M_SD_Brass`, `M_Book_Rust`. The literal names `M_Paper_Matte`, `M_Desk_Wood` and `M_Desk_Steel` did not exist before this stage — they are created here and reused across the props | PASS |
| Image datablocks | `TEX_TeacherBook_01`: `textures/teacher_book_01_planetbound.jpg` (1920 × 1362, 625,913 B); `TEX_TeacherBook_02`: `teacher_book_02_earth_expanded.jpg` (1920 × 1286, 808,466 B); `TEX_TeacherBook_03`: `teacher_book_03_man_in_space.jpg` (956 × 675, 164,872 B) — all sRGB, packed (bytes match files), stored as `//../textures/...` | PASS |
| Source / rights | Three third-party premade book-cover mockups downloaded from the supplied URLs (ArtStation / J.L. Wilson Designs; PSDCovers; Beetiful Book Covers). Listed in `credits.md` §6 and README Credits; not covered by MIT; some carry placeholder copy ("AUTHOR NAME", example ISBN) as supplied | INFO |
| Previews | `renders/previews/feature_cameras/CAM_TeacherDeskProps.png` (640 × 360 from the saved camera); `renders/previews/teacher_desk_props/desk_props_overview.png` (from `CAM_TeacherDeskProps`), `desk_props_books.png`, `desk_props_notebook_writing.png`, `desk_props_sunglasses.png`, `desk_props_pen_cup_mug.png`, `desk_props_desk_wide.png` (from `CAM_TeacherDesk`) and `_teacher_desk_props_contact_sheet.png` (2 × 3) — all 1280 × 720 except the feature preview; renders confirm clean placement, readable covers and no clipping | PASS |

### Room-level hardware and utility props (script 24)

`24_classroom_details.py` adds 15 wall-/floor-mounted utility objects in
`02_Set_Dressing/Classroom_Details`, all with rotation (0, 0, 0), scale (1, 1, 1), baked
orientation and Bevel + WeightedNormal modifiers; every backed/floor face sits on its wall
or floor plane (no gaps, no through-wall geometry, no Z-fighting with walls or baseboards).

| Object | Location centre (m) / wall | World bbox X / Y / Z (m) | Verts / polys / tris | Materials |
|---|---|---|---|---|
| `SM_WallOutlet_Front_Teacher` | front wall (−2.36, 3.25, 0.35) | −2.3950…−2.3250 / 3.2389…3.2500 / 0.2930…0.4070 | 246 / 224 / 448 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Desk_Steel` |
| `SM_WallOutlet_Front_Right` | front wall (2.55, 3.25, 0.35) | 2.5150…2.5850 / 3.2389…3.2500 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Back_Right` | back wall (1.85, −3.25, 0.35) | 1.8150…1.8850 / −3.2500…−3.2389 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Back_Left` | back wall (−1.40, −3.25, 0.35) | −1.4350…−1.3650 / −3.2500…−3.2389 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Left_Window` | left wall (−4.25, 0.755, 0.35) | −4.2500…−4.2389 / 0.7200…0.7900 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Right_Back` | right wall (4.25, −1.55, 0.35) | 4.2389…4.2500 / −1.5850…−1.5150 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_AC_Unit` | back-right corner, origin wall/floor (4.25, −2.84, 0) | 4.0172…4.2500 / −3.2000…−2.4800 / 0.0000…0.6578 | 296 / 268 / 480 | `M_Plastic_LightGray`, `M_Plastic_Dark`, `M_LED_Green`, `M_Plastic_OffWhite`, `M_Desk_Steel` |
| `SM_LightSwitch` | right wall (4.25, 1.20, 1.20) | 4.2314…4.2500 / 1.1625…1.2375 / 1.1400…1.2600 | 180 / 154 / 332 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Desk_Steel` |
| `SM_Baseboard_Trim_01` | left wall, Y −2.84…−1.69 | −4.2500…−4.2280 / −2.8400…−1.6900 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_02` | left wall, Y −1.33…−0.18 | −4.2500…−4.2280 / −1.3300…−0.1800 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_03` | left wall, Y 0.18…1.33 | −4.2500…−4.2280 / 0.1800…1.3300 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_04` | left wall, Y 1.69…2.84 | −4.2500…−4.2280 / 1.6900…2.8400 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_FireExtinguisher` | front wall, origin (4.04, 3.25, 0) | 3.9766…4.1102 / 3.0869…3.2500 / 0.7000…1.2070 | 1754 / 1872 / 3452 | `M_Metal_Red`, `M_Desk_Steel`, `M_Plastic_Dark`, `M_Plastic_OffWhite`, `M_FireExtinguisher_Label` |
| `SM_CoatHooks` | back wall, origin (2.85, −3.25, 1.72) | 2.3800…3.3200 / −3.2500…−3.1772 / 1.6591…1.7905 | 2046 / 2332 / 3984 | `M_ENV_OakBeam_X`, `M_Desk_Steel` |
| `SM_PowerStrip_Cable` | front wall floor, origin (−2.35, 3.196, 0) | −2.5638…−2.2000 / 3.0945…3.2395 / 0.0000…0.3435 | 3,728 / 3,716 / 7,352 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_LED_Green` |

| Check | Result | Status |
|---|---|---|
| Wall/floor contact | Every outlet, switch, extinguisher and coat-hook backplate sits flush on its wall plane (bbox extreme equals the wall plane exactly); baseboard trims and the AC plinth rest on Z = 0; the power strip sits on Z = 0. No mesh crosses a wall plane | PASS |
| Outlet placement & height | 6 duplex receptacles at Z 0.293…0.407 (centre 0.35 m): front wall (one 0.22 m right of teacher desk, one between chalkboard and right poster pair), back wall (both sides of the Einstein poster / bookcase), left wall (under window 3, between baseboard trims 02/03), right wall (below wall shelves, above the AC) | PASS |
| AC unit | Floor-standing low-wall cabinet in back-right corner: light-gray housing 0.72 m wide (Y −3.20…−2.48) × 0.52 m cabinet + 0.13 m plinth (top 0.6578 m) × 0.214 m deep, front louvers (7 upper angled slats + 4 lower intake slats), top exhaust grille (7 bars), dark control bezel with label strip + green emissive LED, two steel screws. Recessed plinth (X 4.045…4.228, Z 0…0.13) stops flush against the right baseboard front (X 4.228); main cabinet (X 4.036…4.25, Z 0.13…0.65) sits back on the wall and on the baseboard/plinth top — no baseboard clipping, no floating gap. Clears shelf unit (starts Y −2.45, Z 1.20) and right-wall outlet | PASS |
| Light switch | Right wall between world-map frame (ends Y 1.11) and door casing (starts Y 1.325), centre (4.25, 1.20, 1.20): off-white plate 0.075 × 0.120 × 0.008 m, dark switch surround, tilted rocker paddle (9°), two steel screws; visible in `CAM_Door` and the light-switch preview | PASS |
| Baseboard trim infills | 4 oak runs (0.022 m thick, 0.13 m high, `M_ENV_OakBeam_Y`) under the four left-wall windows filling the gaps between the five existing left-wall pier baseboards, so the left perimeter reads as continuous baseboard; teacher desk clears trim 04 by 0.128 m; no overlap with window casings/sills | PASS |
| Fire extinguisher | Front wall right section (X 3.9766…4.1102, Y 3.0869…3.25, Z 0.70…1.207): red cylinder Ø 0.110 × 0.43 m, domed shoulder, steel valve + carry handle + squeeze lever with pivot pin, pressure gauge, dark rubber hose + steel clip band + downward nozzle, steel wall bracket with two clamp bands. **Textured sign label:** 120° front arc (Z 0.782…1.048, r 0.0548…0.0558, 16 segments, 0.266 m tall × 0.1154 m arc = exact 746:1720 sign aspect) printed with the supplied WET CHEMICAL sign from `textures/fire_extinguisher_wet_chemical.jpg` (1772 × 1772, 113,608 B): red header + extinguisher/flame pictogram, cream "WET CHEMICAL" title, two green F/A rows and four red prohibition rows, upright and un-mirrored (top Z → V 0.982), UV-cropped to the printed sign (u 0.293…0.707, v 0.019…0.982) so the white page margin is not shown on the cylinder; the steel clamp bands pass over the label. Clears Volcano poster (ends X 3.886) by ≥ 0.090 m and right wall | PASS |
| Coat hooks / cubby rail | Back wall right section (behind `CAM_Main`, clear of its sightlines): oak rail 0.94 × 0.105 × 0.022 m with projecting top shelf lip and 5 steel double hooks (ball-tipped upper horn + short lower horn) at X 2.51 / 2.68 / 2.85 / 3.02 / 3.19; Z 1.6591…1.7905; projection only 0.073 m; clear of Einstein poster and back-wall outlets | PASS |
| Power strip & cable | **Stage-16 rebuild:** off-white 5-outlet surge strip 0.30 × 0.056 × 0.030 m on the floor at (−2.35, 3.196, 0) beside the teacher desk (desk ends X −2.58; strip body starts X −2.50, collar/cable reach X −2.5638 → 0.016 m clear); dark rocker switch, green surge LED, dark strain-relief collar at local x −0.170…−0.148; off-white plug (0.024 × 0.022 × 0.032 m, local x −0.010, world X −2.36) seated in the lower socket of `SM_WallOutlet_Front_Teacher` (Z 0.3275); cable = 17-point Catmull-Rom curve (7 samples/segment → 134 rings) × 24-segment tube (R 0.0034 m, smooth, caps), 3,728 / 3,716 / 7,352; it exits the plug bottom, drapes down the wall in front of the baseboard, lands on the floor, sweeps left and **loops around the strip's left end outside the body**, entering the collar coaxially at local (−0.170, 0, 0.015) with the end cap 14 mm inside the collar bore. Checks: 0 cable centerline samples inside the strip body box x ±0.15 / y ±0.028 / z 0–0.03 (nearest approach 0.022 m → 0.0188 m surface clearance outside the collar entry); low-Z max Y 3.2240 vs baseboard front 3.228; overall min X −2.5638 vs desk edge −2.58; max floor-facing outer radius stays above Z 0 (bbox min Z 0 from the strip body, cable min Z ≈ 0.0004); plug max Y 3.2395 vs wall 3.25 | PASS |
| Collisions | Script AABB tests allow only the intentional plug ↔ outlet overlap (and two known near-wall AABB false positives — AC vs right baseboard, power strip/cable vs front baseboard — double-checked at vertex level); zero overlaps with existing furniture, windows, chalkboard, posters, shelves, doors or teacher-desk props | PASS |
| Transforms / modifiers | All 15 objects rotation (0, 0, 0), scale (1, 1, 1); non-destructive Bevel (trims 0.0025, outlets 0.0011, AC 0.0025, switch 0.0011, extinguisher 0.0018, hooks 0.0022, power strip 0.0012) + WeightedNormal | PASS |
| Materials | 5 new procedural materials: `M_Plastic_OffWhite` (0.74, 0.73, 0.68; roughness 0.55), `M_Plastic_Dark` (0.035, 0.037, 0.042; roughness 0.55), `M_Plastic_LightGray` (0.67, 0.68, 0.66; roughness 0.42), `M_Metal_Red` (0.46, 0.045, 0.032; metallic 0.25, roughness 0.32, coat 0.25) and `M_LED_Green` (emission (0.10, 0.90, 0.32), strength 4.0), plus 1 image-textured material `M_FireExtinguisher_Label` (`UVMap` → `TEX_IMAGE` `TEX_FireExtinguisher_WetChemical`, sRGB, Cubic, EXTEND → Base Color, roughness 0.42, coat 0.15; 1 user). Reused: `M_Desk_Steel`, `M_ENV_OakBeam_X` (coat rail), `M_ENV_OakBeam_Y` (baseboard infills). No new lights; the 22nd packed external texture is the extinguisher sign image | PASS |
| Previews | `renders/previews/feature_cameras/CAM_ClassroomDetails.png` + the seven hardware-item camera previews `CAM_WallOutlets.png`, `CAM_ACUnit.png`, `CAM_LightSwitch.png`, `CAM_BaseboardTrim.png`, `CAM_FireExtinguisher.png`, `CAM_CoatHooks.png`, `CAM_PowerStrip.png` (640 × 360, from the saved cameras); `renders/previews/classroom_details/details_corner_overview.png` (from `CAM_ClassroomDetails`), `details_ac_unit.png` (from `CAM_ACUnit`), `details_coat_hooks.png` (from `CAM_CoatHooks`), `details_light_switch.png` (from `CAM_LightSwitch`), `details_fire_extinguisher.png` (from `CAM_FireExtinguisher`), `details_teacher_outlet_powerstrip.png` (from `CAM_PowerStrip`), `details_baseboards_outlet.png` (from `CAM_BaseboardTrim`) and `_classroom_details_contact_sheet.png` (2 × 4) — 1280 × 720 except the feature previews; renders confirm flush wall/floor mounting, readable louvers/hooks/rocker/gauge/LEDs, a legible upright WET CHEMICAL label, and no clipping | PASS |

### Stage-9 Mode D lookdev (script 26)

`26_lookdev_cycles_mode_d.py` (part of `run_all.py` BUILD_SCRIPTS) is the final lookdev pass:
Cycles + HDRI World + golden-hour key sun + bounded volumetric haze + atmospheric dust motes
+ PBR polish + re-aimed 35 mm `CAM_Main`. It leaves all room/hero geometry untouched; it
only adds the two `05_Atmosphere` objects and replaces the old sun/light energies, world,
materials' shading tweaks and `CAM_Main` lens/pose.

| Check | Result | Status |
|---|---|---|
| HDRI input | `textures/HDRI/classroom_env.hdr` — 4096 × 2048 Radiance HDR, **17,665,729 bytes**, MD5 `a43d4ae827832848c5bbe6234741c6d6`; downloaded with the Chrome MCP browser from Poly Haven (`Qwantani Afternoon (Pure Sky)`, asset page https://polyhaven.com/a/qwantani_afternoon_puresky, file https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_afternoon_puresky_4k.hdr); license CC0 1.0 (Poly Haven) | PASS |
| Packed HDRI | `TEX_HDRI_QwantaniAfternoon`: float, Linear Rec.709, 4096 × 2048, packed 17,665,729 B, path `//../textures/HDRI/classroom_env.hdr`; custom props `source_url`, `source_page`, `source_site`, `license`; packed bytes match the disk file | PASS |
| World graph | `Texture Coordinate (Generated)` → `Mapping` (vector_type POINT, rotation Z 128.93°) → `Environment Texture` (`TEX_HDRI_QwantaniAfternoon`, EQUIRECTANGULAR, Linear) → `Background` (strength 1.1) → `World Output` | PASS |
| HDRI sun alignment | Source sun centroid measured from pixel data at u = 0.6002, v = 0.7268 (≈ 40.8° elevation). Blender appearing azimuth = (0.5 − u)·360° − MappingRot = −36.07° − 128.93° = −165° ≡ **195°** (atan2(y,x); 180° = due −X outside the left wall). A world-only temporary equirectangular pano probe (not saved) with this rotation put the sun at u = 0.2090 (≈ 195°), and the Cycles previews show the bright HDRI sky / circumsolar glow in the upper part of the left-wall windows (the 40.8° disc itself is just above the sky band visible from interior cameras, whose window-top sightline caps visible elevation at ≈ 24–34°) | PASS |
| Render engine | `CYCLES`; GPU `OPTIX` on the build machine (NVIDIA RTX 3090; script falls back to CUDA → CPU); `samples 192`, `preview_samples 64`, adaptive sampling threshold 0.015 / min 16 samples; denoiser `OPENIMAGEDENOISE` (`RGB_ALBEDO_NORMAL`, ACCURATE prefilter); bounces total/diffuse/glossy/transmission/volume/transparent = 12 / 4 / 4 / 12 / 2 / 16; volume step rate 1.0, max steps 512; light tree on; reflective/refractive caustics off; indirect clamp 10.0; resolution 1920 × 1080 @ 100 %, PNG RGB | PASS |
| Colour management | AgX view transform, look `AgX - Medium High Contrast`, exposure **0.8**, gamma 1.0 | PASS |
| `LGT_Key_Sun` | SUN, energy **5.2 W/m²**, angle **2.0°**, colour (1.0, 0.84, 0.66) (≈ 4900 K); rays travel along (0.9077, 0.2432, −0.3420) = TO-sun azimuth 195°, elevation 20° (rotation X 70.0° / Z −75.0°); at 20° elevation from the 4 left windows the mullion/sill shadows rake across the desks and floor; old `LGT_Sun_Key` removed | PASS |
| Subtle interior fills | `LGT_WinFill_01..04` 6 W each (was 16), `LGT_CeilingFill_01/02` 14 W each (was 28), `LGT_BoardWash` 14 W (was 20) — they lift the shadowed back-right corner and keep the chalkboard legible without competing with the window sun; 8 lights total | PASS |
| Haze domain | `SM_Volumetric_Domain` in `05_Atmosphere`: cube X −4.22…4.22, Y −3.22…3.22, Z 0.03…3.17 — strictly inside the room envelope (walls ±4.25 / ±3.25, floor 0, ceiling underside 3.20, beams to Y ±2.51… etc. are inside); 8 verts / 6 polys / 12 tris; no modifiers; display WIRE. Material `M_Atmo_Volumetric_Haze` has only `OUTPUT_MATERIAL` + `PRINCIPLED_VOLUME`: Color (1.0, 0.93, 0.84), Density **0.005**, Anisotropy **0.65**, emission 0, Volume output linked, Surface output **unlinked** → no solid surface is visible to camera rays, only the volume scatters | PASS |
| Dust motes | `SM_DustMotes` in `05_Atmosphere`: **560** low-poly icospheres (12 verts / 20 tris each → 6,720 verts / 11,200 tris), nominal radius **0.0015–0.0030 m** before 0.80–1.20 per-axis scale jitter + random rotation (measured vertex circumradii 1.33–3.49 mm, mean 2.39 mm; 7/560 < 1.5 mm, 68/560 > 3.0 mm — visually negligible); deterministic `random.Random(20261230)` scatter along the sun-ray direction from the four left-window openings (Y spans −2.74…−1.79, −1.22…−0.28, 0.28…1.22, 1.79…2.74; Z 0.96–2.84; 0.15–8.6 m along the ray), rejecting points outside X −4.15…3.45 / Y −3.05…3.05 / Z 0.25…3.02, within 0.80 m of `CAM_Main`, or inside any other mesh's bbox (+1.2 cm pad); 1,230 candidate tries for 560 accepted; bbox X −4.049…2.414 / Y −2.631…3.043 / Z 0.250…2.730. Material `M_Atmo_DustMote`: Principled base (0.85, 0.82, 0.74), roughness 0.50, specular 0.40, Transmission Weight 0.25, IOR 1.10, **Emission Strength 0.0** (not emissive); they read as small bright specks where sun/haze backlights them (visible in `lookdev_dust_motes_backlit.png`, `lookdev_glass_window_closeup.png`, `lookdev_teacher_desk_props.png` and the 1920 × 1080 stills) | PASS |
| PBR — Principled BSDF | All 90 materials: 89 surface materials have exactly one `BSDF_PRINCIPLED` (new `M_Atmo_DustMote` included); `M_Atmo_Volumetric_Haze` is volume-only (Principled Volume) by design | PASS |
| PBR — albedo range | Every unlinked Principled Base Color channel is clamped to **[0.04, 0.85]**; **14 existing materials were clamped** (full list in README Stage-9 section): `M_Door_Basketball` min 0.032→0.040, `M_Metal_Red` 0.032→0.040, `M_Plastic_Dark` 0.035→0.040, `M_Paper_Matte` max 0.86→0.85, `M_SD_Bulb_Emissive` 1.0→0.85 (base only), `M_SD_Cord`, `M_SD_Paper_Crumpled` 0.87→0.85, `M_SD_Pendant_Enamel` 0.035→0.040, `M_Solar_Cord`, `M_TeacherDesk_Coffee` min 0.010→0.040, `M_TeacherDesk_Sticky` 0.93→0.85, `M_TeacherDesk_SunglassFrame`, `M_TeacherDesk_SunglassLens`, `M_Door_Hallway_Daylight` max 0.9→0.85. Two other materials are not clamp operations: `M_ENV_Glass_Window` was rebuilt within range (base 0.82/0.92/0.97 → 0.80/0.83/0.85) and the new `M_Atmo_DustMote` was authored at 0.85. `M_SD_Bulb_Emissive`'s emission colour (1.0, 0.70, 0.38) × 14 is unchanged — only its base colour was clamped. Unlinked base range after: 0.040…0.850, 0 violations. Image-textured base colours follow the supplied artwork (not clamped) | PASS |
| PBR — Bump ≤ 0.08 | All 39 `BUMP` nodes in the file have Strength ≤ **0.08** (max 0.0800). 20 materials reduced: oak floor 0.30→0.08, frame wood 0.22→0.08, oak beams 0.20→0.08 (×3), oak windows 0.17→0.08 (×3), basketball 0.28→0.08, plaster ceiling 0.10→0.08, plaster wall 0.14→0.08, slate 0.10→0.08, hero oak desk 0.10→0.08, leather 0.14→0.08, walnut 0.10→0.08, 5 book materials 0.10→0.08; existing 0.02–0.08 values unchanged | PASS |
| PBR — Roughness via MapRange | 66 previously flat-roughness surface materials gained `TexCoord(Object) → Noise (LD_RoughNoise, scale 22, detail 2) → MapRange (LD_RoughMap, From 0.35–0.65, To r₀−w…r₀+w with w = 0.05 for r₀ ≥ 0.25 else max(0.004, 0.12·r₀), clamped) → Roughness`. 84 of 89 surface materials now have MapRange-driven Roughness; remaining 5 are the 4 emissive materials and the dust material | PASS |
| PBR — paper micro-bump | `M_Paper_Matte`, 6 `M_Poster_*`, 3 `M_TeacherBook_*` and `M_FireExtinguisher_Label` gained `LD_PaperNoise` (scale 110, detail 2) → `LD_PaperBump` (strength **0.03**, distance 0.0003) → Normal (11 materials) | PASS |
| Cycles glass | `M_ENV_Glass_Window` rebuilt: `TexCoord(Object) → Noise (7.0) → MapRange (0.028–0.045) → Principled.Roughness`; Principled base (0.80, 0.83, 0.85), Transmission Weight 1.0, IOR 1.45, Metallic 0; `Light Path (Is Shadow Ray) → Mix Shader.Factor`, Shader 1 = Principled, Shader 2 = Transparent BSDF (0.97, 0.985, 1.0) → Output Surface. Shadow/sun rays pass through via the transparent branch while camera/glossy rays see glass; 6 users (4 windows + 2 door leaves); `use_transparent_shadow = True`, `surface_render_method = DITHERED` | PASS |
| `CAM_Main` | 35 mm (was 20 mm), loc (0.0, −2.95, 1.50), aim (0.0, 3.25, 1.55) → rot X 90.46° / Z 0.0°; DOF on, f/5.6, focus 6.2002 m, clip 0.08–100; remains the active scene camera. Frames the chalkboard, photosynthesis art, clock, inner posters (`SM_Poster_Planets` left, `SM_Poster_AtomModel` right), front desk rows, sun patch on the left wall and dust motes; outer posters (Periodic Table left, Volcano right) are cropped at the frame edges, and the doors, right-wall shelves/world map, bookcase, back wall, teacher desk, AC unit, coat hooks, extinguisher and light switch are outside the 35 mm field of view | PASS |
| Validation / previews | Script 26 prints full settings/validation; `27_render_lookdev_previews.py` produced 7 × 1280 × 720 Cycles lookdev previews (96 samples) + 2 × 4 sheet in `renders/previews/lookdev_cycles/`; `08` re-rendered both 1920 × 1080 Cycles stills; all earlier preview scripts were re-run in the Cycles look and all nine contact sheets rebuilt. Headless reopen and clean rebuild confirm all values round-trip | PASS |


### Stage-10 wood PBR textures (script 28)

`28_wood_pbr_textures.py` (in `run_all.py` BUILD_SCRIPTS after 26) is the Stage-10 wood
pass requested in the brief ("change all the wooden materials ... grab a 4K wooden texture
from online ... apply all the textures, like bump, roughness, and specular ... use the
Chrome MCP to find free 4K textures"). Poly Haven's wood category
(https://polyhaven.com/textures/wood) was browsed with the Chrome MCP browser; five CC0 4K
sets were picked and their 4K Diffuse / Normal GL / Roughness JPGs downloaded into
`textures/Wood/<id>/`, with one derived 4K Specular JPG per set. The script packs all 20
JPGs, adds the `WoodUV` layer to the wooden meshes and rebuilds the 12 wooden materials.
No vertex, topology, transform, modifier, light, camera or non-wood material is changed.

| Check | Result | Status |
|---|---|---|
| Sources / files | 5 Poly Haven sets × 4 JPGs = **20 files, 172,577,904 B** in `textures/Wood/<id>/`, all 4096 × 4096: `wooden_floor_01` (Wooden Floor 01, Charlotte Baglioni & Rico Cilliers, 1988 mm, grain U; diff 13,881,969 B MD5 `6560909e…`, nor_gl 9,172,364 B `d3f03fdb…`, rough 6,825,579 B `0025d7b2…`, spec 1,485,097 B); `dark_wood` (Dark Wood, Dario Barresi, Dimitrios Savvas & Rico Cilliers, 2000 mm, grain U; 10,548,308 / 6,714,634 / 8,747,349 / 2,130,789 B); `oak_veneer_01` (Oak Veneer 01, Jenelle van Heerden, 1830 mm, grain V; 12,587,069 / 11,584,844 / 18,638,525 / 6,978,694 B); `teak_veneer` (Teak Veneer, Jenelle van Heerden, 1000 mm, grain U; 10,080,072 / 8,702,316 / 11,899,672 / 3,524,750 B); `walnut_veneer` (Walnut Veneer, Jenelle van Heerden, 1800 mm, grain V; 8,345,790 / 7,374,841 / 10,663,086 / 2,692,156 B). 15 downloaded files total 155,766,418 B; the 5 derived specular JPGs total 16,811,486 B. `credits.md` §9 lists every URL, byte count and MD5 | PASS |
| Derived specular maps | `spec = clamp(0.70 − 0.40 × roughness)` from each set's Roughness map, written as 4096 × 4096 8-bit grayscale JPG (`*_spec_4k.jpg`); measured grey range 0.502–0.655 (floor), 0.325–0.612 (dark wood), 0.298–0.698 (oak veneer), 0.298–0.475 (teak), 0.298–0.631 (walnut) | PASS |
| Packed images | `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}`: Color `sRGB`, Normal/Roughness/Specular `Non-Color`; 4096 × 4096; `packed_file` bytes equal disk (checked for all 20); paths `//../textures/Wood/<id>/<id>_<map>_4k.jpg`; custom properties `source_url` (15 downloaded maps only — the 5 derived `*_Specular` maps carry no `source_url`, only `source_page`/`role`), `source_page` (`https://polyhaven.com/a/<id>`), `source_site` = Poly Haven, `license` = CC0 1.0 (Poly Haven), `authors`, `role`, `texture_set` | PASS |
| `WoodUV` layer | Added/refreshed on **127 mesh datablocks** that carry wooden materials (13,342 faces; **3,240 faces use a wooden material**; apple `SM_DeskFigurine` = 360 faces on a fixed local-X grain axis, 2,880 faces on the longest-edge heuristic). Per face: `t` = longest edge projected onto the face plane, `b = n × t`, loop UV = `(p·t, p·b)` in metres. Existing `UVMap` layers untouched (framed posters keep their print UVs); vertex positions, polygons, modifiers, transforms and world bboxes byte-identical to `classroom_scene09.blend` (manifest diff: 0 geometry changes) | PASS |
| Material graph (×12) | Each wooden material: 1 Principled BSDF + 1 `UVMAP` (`WoodUV`) + 1 `MAPPING` (`WoodMapping`; scale 1/tile, rotation Z 90° for V-grain OakVeneer/Walnut) + 4 `TEX_IMAGE` (`Tex_Color`, `Tex_Normal`, `Tex_Roughness`, `Tex_Specular`) + `WoodNormalMap` (space TANGENT, `uv_map=WoodUV`, strength per table) + `WoodRoughMapRange` (LINEAR, clamp) + `WoodHSB` (Hue/Sat/Value) where sat/val ≠ 1 + `WoodTint` (Mix RGBA MULTIPLY, factor 1) where tint ≠ (1,1,1) + `Material Output`. Links: UVMap.UV→Mapping.Vector; Mapping.Vector→all 4 Tex.Vector; Tex_Color.Color→HSB.Color→(Tint.A)→Principled.Base Color; Tex_Normal.Color→NormalMap.Color→Principled.Normal; Tex_Roughness.Color→MapRange.Value→Principled.Roughness; Tex_Specular.Color→Principled.Specular IOR Level | PASS |
| Look settings | Floor: tile 1.988 m, normal 0.50, rough 0.18–0.30→0.24–0.42, HSV 0.94/0.97. Beams (X/Y/Z): 2.0 m, 0.55, 0.50–0.74→0.46–0.68, HSV 0.82/1.10, tint (1.00, 1.22, 1.30). Frames: 0.75 m, 0.40, 0.50–0.74→0.40–0.58, HSV 0.95/1.06, tint (1.00, 1.12, 1.08). Window joinery (X/Y/Z): 1.83 m, 0.38, 0.30–0.75→0.30–0.56, HSV 1.10/0.90. Pencils: 0.22 m, 0.15, 0.30–0.75→0.55–0.72, HSV 0.90/1.15. Student desks/chairs: teak 1.0 m, 0.38, 0.58–0.78→0.28–0.46, HSV 0.97/0.98. Apple: teak 0.25 m, 0.25, 0.58–0.78→0.30–0.44. Teacher desk/chair/bookcase: walnut 1.05 m, 0.38, 0.45–0.67→0.24–0.42, HSV 1.12/0.82 | PASS |
| Inherited Principled values | Metallic 0, IOR 1.5, Specular Tint (1,1,1,1), Emission 0; Coat Weight **0.0** (floor, beams, pencils) / **0.08** (windows, frames) / **0.20–0.22** (student desks 0.20, apple 0.20, teacher desk/chair/bookcase 0.22); Coat Roughness **0.03–0.30** (floor 0.03, pencils 0.12, apple 0.15, walnut 0.20, student desks 0.22, beams 0.25, windows 0.25, frames 0.30) — copied from the pre-Stage-10 Principled node before the graph rebuild | PASS |
| Bump / roughness audit | Old procedural wood Noise/ColorRamp/Bump trees removed; Bump nodes 39 → **28** (all non-wood, strength ≤ 0.08; 11 wooden Bump nodes removed — `M_SD_Pencil_Wood` had none); 12 wood materials now drive Roughness through `WoodRoughMapRange`; unlinked Base Color range on all materials 0.040–0.850, 0 violations; 89 surface materials still have exactly one Principled BSDF | PASS |
| Geometry integrity vs scene09 | No object added/removed/renamed; transforms, modifiers, material slot assignments, bboxes and mesh vertex coordinates identical to `classroom_scene09.blend`; only `uv_layers` gained `WoodUV` on 127 meshes (manifest `objects[].materials/modifiers/world_bbox/verts/polys/tris` unchanged) | PASS |
| Saved blend / size | `classroom_scene10.blend` = `Classroom_Scene.blend` = **218,327,300 B** (was 45,344,324 B; +172,577,904 B packed wood JPGs + index overhead), SHA-256 `BA240DFE66C77F0351AAA37D2D4CE76510869CB90D89299B634E63C7F882E5F0`; `classroom_scene09.blend` 45,344,324 B kept | PASS |
| Renders / previews | `08` re-rendered both 1920 × 1080 Cycles stills (2,392,424 B / 2,631,939 B); `29_render_wood_previews.py` produced 9 wood PBR previews (1280 × 720, 96 samples) + 3 × 3 sheet in `renders/previews/wood_pbr/`; `27` and all earlier preview scripts re-run (all now show the textured wood) and all 10 contact sheets rebuilt | PASS |

### Stage-11 teacher-desk books & pencil camera (script 10)

Brief: "create a new camera for the pencil and books on the teacher's table." The existing
`10_feature_cameras.py` feature-camera table gained one entry (no new script, no geometry
change); running it rebuilds `04_Cameras/CAMS_Feature` with 26 cameras and leaves `CAM_Main`
untouched and active.

| Check | Result | Status |
|---|---|---|
| New camera | `CAM_TeacherDeskBooksPencil` in `04_Cameras/CAMS_Feature`: lens 50 mm, sensor 36 mm, `sensor_fit AUTO`, loc (−2.50, 1.54, 1.11), aim target (−3.70, 2.165, 0.750), rotation X 75.10° / Z 62.49°, DOF on f/6.3 @ 1.4001 m (fixed focus distance, no focus object), clip 0.05–100; camera 1.40 m from the target, **0.35 m above the desk top** (camera Z 1.11 vs desk-top Z 0.762; 1.11 m above the floor), inside no solid mesh and inside the room bounds (`10_feature_cameras.py` placement checks report `none` in the clean-room order where 10 runs before 26 adds the atmosphere; re-running 10 on the finished scene lists the haze cube `SM_Volumetric_Domain` for every camera by design) | PASS |
| Framing | Frames the three scattered textbooks — `SM_TeacherBook_01` "Planet Bound" (back / upper centre-right, screen u 0.41–0.69, v 0.57–0.71), `SM_TeacherBook_02` "Earth Expanded" (upper left, u 0.19–0.50, v 0.50–0.70), `SM_TeacherBook_03` "Man in Space" (front / centre-left, u 0.27–0.59, v 0.40–0.59) — plus the spiral notebook `SM_Notebook_01` (grey marble, centre, u 0.37–0.74, v 0.26–0.48), the loose pen `SM_Pen_Loose` (u 0.61–0.80, v 0.20–0.33) and the loose yellow pencil `SM_Pencil_Loose` (foreground right, u 0.68–0.96, v 0.02–0.19; lowest pixel ≈ 9 % above the bottom edge at 360p) on the walnut teacher-desk top, golden-hour window light from the left; the red blotter notebook sits at right (u 0.65–0.99) and only the eraser tip of the blotter pencil `SM_SD_Pencil_13` enters at the far-right frame edge (u 0.97→1.22). Sticky notes, mug, apple, pen cup and sunglasses stay out of frame | PASS |
| Counts / manifest | 293 objects = 258 mesh + 8 lights + 27 cameras (`CAM_Main` + 26 feature); manifest `stats.objects 293`, `stats.cameras 27`, `objects[]` gains exactly one entry (`CAM_TeacherDeskBooksPencil`, type CAMERA, collection `CAMS_Feature`, `is_scene_camera false`); mesh / material / texture / vertex / polygon / triangle totals unchanged from Stage 10 | PASS |
| Geometry / scene integrity | No change to any mesh, material, light, world, atmosphere, texture or other camera vs `classroom_scene10.blend`; manifest diff vs scene10 = `stats.objects`, `stats.cameras`, one new camera object, and the collection object lists gaining `CAM_TeacherDeskBooksPencil` in `CAMS_Feature` / `04_Cameras` tree; `CAM_Main` remains the active camera (`is_scene_camera true`) | PASS |
| Saved blend | `classroom_scene11.blend` = `Classroom_Scene.blend` = **218,332,836 B** each at Stage 11 (+5,536 B vs scene10); `classroom_scene10.blend` (218,327,300 B) kept; `Classroom_Scene.blend1` deleted after the in-sync copy refresh. *(Stage-12 note: `classroom_scene11.blend` was later re-saved as a corrected snapshot with Cycles `samples = 192` and the same Stage-11 35 mm `CAM_Main` — its SHA-256 is now `DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`, see item 42; `Classroom_Scene.blend` now mirrors `classroom_scene12.blend`.)* | PASS |
| Preview / sheet | `renders/previews/feature_cameras/CAM_TeacherDeskBooksPencil.png` (640 × 360, Cycles 50 samples, from the saved camera via `21_render_stage_previews.py`): the three textbooks, spiral notebook, pen and yellow pencil are all fully in frame and clearly composed, warm window light, walnut grain visible, no clipping of the hero subjects. At 640 × 360 the two direct-sun covers ("Planet Bound", "Earth Expanded") are bright/washed so their titles are only partly legible (all three titles read in the 1280 × 720 test renders); all 26 feature previews re-rendered and `_contact_sheet.png` rebuilt as 5 columns × 6 rows (2560 × 1728, 26 labels) | PASS |
| Stage-10 QA nits | Derived specular maps: `source_url` custom property removed from the 5 `TEX_Wood_*_Specular` images in the live scene and in `28_wood_pbr_textures.py` (derived original work; `source_page`/`role` kept). Docs corrected: `M_Desk_Wood` skips `WoodHSB`/`WoodTint` (10 nodes; README says 11 of 12 share the full topology), "Inherited Principled values", Coat Weight 0.0–0.22 / Coat Roughness 0.03–0.30 exact ranges | PASS |

### Stage-12 corner-wide CAM_Main (script 30)

Brief: "But the main camera should be in the corner of the room, viewing the whole room."
`30_main_camera_corner_wide.py` (last entry of `run_all.py` BUILD_SCRIPTS, after 28)
overrides only the existing `CAM_Main` camera object in `04_Cameras`; no geometry, material,
light, world, texture or other camera changes.

| Check | Result | Status |
|---|---|---|
| New `CAM_Main` | PERSP, lens **16.0 mm** on the 36 mm sensor (`sensor_fit AUTO`; 16:9 frame → HFOV 96.73°, VFOV 64.65°), location **(3.75, −2.75, 2.05)** (back-right corner: 0.50 m from the right wall X 4.25, 0.50 m from the back wall Y −3.25, 2.05 m above the floor), aim target **(−2.90, 2.20, 1.05)** toward the front-left, rotation X **83.12°** / Y 0° / Z **53.34°**, DOF on **f/5.6** focused at **8.350 m** (fixed focus distance, no focus object), clip 0.08–100, `scene.camera = CAM_Main` active | PASS |
| Placement | Inside room bounds; inside no solid mesh (checked against every mesh bbox except the haze cube `SM_Volumetric_Domain`, which surrounds every camera by design, and the dust-mote cloud; parity ray test = not inside any solid mesh; nearest dust-mote surface ≈ 0.33 m) | PASS |
| Framing report (script 30) | 21/21 sampled subjects have geometry inside the 1920 × 1080 frame — window frames 01/04 (u 0.17–0.25 / 0.44–0.48), `SM_TeacherDesk` (u 0.45–0.53, v 0.39–0.49), `SM_TeacherChair`, `SM_Desk_Hero`, `SM_Desk_R4C4` (foreground, 2/8 corners), `SM_Chair_Hero`, `SM_Chair_R4C4`, `ENV_Chalkboard_Slate` (u 0.58–0.82, v 0.44–0.67), `SM_SD_Clock` (u 0.66–0.69), `SM_Poster_AtomModel` (u 0.86–0.96, v 0.46–0.65), `SM_Poster_Planets`, `SM_Bookcase_BackWall` (u 0.11–0.17), `SM_Poster_EinsteinQuote` (u 0.04–0.10, v 0.31–0.69), `SM_Solar_Sun`, `SM_Solar_Neptune`, `SM_SD_Pendant_01/03`, `SM_TeacherBook_01`, a paper wad (u 0.92–0.93), `SM_DoorCorner_Basketball` (u 0.99–1.04, v 0.14–0.22 — edge at bottom right) | PASS |
| What the frame shows | Whole classroom from the back-right corner: Einstein quote poster + walnut bookcase at the left edge; four left-wall windows with HDRI sky; teacher desk/chair with props by the windows; all 16 student desks + chairs; photosynthesis chalkboard + wall clock; Planets, Periodic Table (partly behind the board edge), Atoms + Volcano posters; solar-system mobile; 3 pendant lamps; 5 ceiling beams; oak floor with sun patches; wastebasket (lower right); basketball at the bottom-right corner | PASS |
| What stays out of frame | Right-wall world map, oak wall shelves, corner doors/glazing, light switch, fire extinguisher, AC unit, coat-hook rail, power strip — behind/below the camera or just outside the right/front-right frame edge; covered by the 26 feature cameras and previews | PASS |
| Scene diff vs scene11 | Only `CAM_Main` camera data changed (lens 35 → 16, location, rotation, focus 6.2002 → 8.350; f-stop/clip unchanged 5.6 / 0.08–100); 293 objects (258 mesh + 8 light + 27 camera), 26 feature cameras, 90 materials, 43 packed `TEX_*` images, geometry totals 90,732 / 92,045 / 167,452 all unchanged; manifest `stats` identical to scene11 (293/258/8/27/226/90); Cycles `samples = 192` (same as scene10) | PASS |
| Camera candidates | 11 corner viewpoints tested (16–18 mm, back-right / back-left / front-right / front-left, Z 1.75–2.05); the chosen 16 mm back-right corner view was selected because it frames windows + teacher desk + all desks + chalkboard + posters + solar mobile + quote/bookcase in one shot | PASS |
| Saved blend | `classroom_scene12.blend` = `Classroom_Scene.blend` = **218,332,836 B** each, SHA-256 `55F9B6697D740D8021B3330F63F78F5F6357F5DA085A7A9A811B20457FB204CE`; `classroom_scene11.blend` (corrected snapshot, 218,332,836 B, SHA-256 `DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`), `classroom_scene10.blend` (218,327,300 B) and 01–09 kept; `.blend1` backups deleted | PASS |
| Render-state correction | The live session's Cycles `samples` had drifted 192 → 50 before the Stage-11 save; all listed Cycles settings matched scene10 (preview samples 64, adaptive 0.015 / min 16, OIDN RGB_ALBEDO_NORMAL / ACCURATE, bounces 12/4/4/12/2/16, volume step rate 1.0 / max 512, light tree on, caustics off, indirect clamp 10, GPU); only `denoising_use_gpu` differs (`true` in scene11/12, `false` in scene10/clean-room; no visual effect). Both `classroom_scene11.blend` (re-saved with the Stage-11 35 mm `CAM_Main`) and `classroom_scene12.blend` now carry `samples = 192`; the two stills were then re-rendered with 192 samples + OIDN (46.9 s on the RTX 3090) | PASS |
| Refreshed outputs | `08`: `main_camera_1920x1080.png` 2,743,115 B (new corner wide view) / `teacher_desk_corner_1920x1080.png` 2,637,073 B (unchanged view); `27`: `lookdev_main_cam.png` = corner wide; `29`: `wood_main_cam.png` = corner wide; `21`: `blackboard_main_view.png` = corner wide + 26 feature previews re-rendered; lookdev/wood/blackboard/feature contact sheets rebuilt; totals still 91 preview PNGs + 2 stills = 93 PNGs | PASS |

### Stage-13 passepartout on all 27 cameras (script 31)

Brief: "for all cameras enable passpartout and set it to 1." `31_camera_passepartout.py`
(21st `BUILD_SCRIPTS` entry, after 30) sets `show_passepartout = True` and
`passepartout_alpha = 1.0` on every camera datablock.

| Check | Result | Status |
|---|---|---|
| Camera states | Scene 12 reopened: all **27** cameras at `show_passepartout = True`, `passepartout_alpha = 0.5`. Scene 13 reopened: **27/27** at `show_passepartout = True`, `passepartout_alpha = 1.0` (`CAM_Main` + 26 feature cameras; script log: 27 camera objects / 27 datablocks, 26 updated in the live session — one camera was already at 1.0 there — and 27 updated in the clean-room rebuild) | PASS |
| Scope | Display-property-only change: no object transforms, camera data, materials, lights, world, collections, packed images or render settings altered; engine/render settings in scene13 identical to scene12 (Cycles, samples 192, 1920 × 1080) | PASS |
| Manifest | `07` records `"passepartout": {"enabled": true, "alpha": 1.0}` on every camera object; all 27 entries verified | PASS |
| Saved blend | `classroom_scene13.blend` = `Classroom_Scene.blend` = **218,333,764 B** (+928 B vs scene12), SHA-256 `0A2F57B61A0B0296EF0310CF3C0E851EA5C6627E3A3288441B03471490DA3F31`; kept as the Stage-13 snapshot | PASS |
| Clean-room (Stage 13) | `run_all -- --all` in a clean folder before scripts 32/33 existed: exit 0 in 59.6 s, blends 218,252,980 B, stills 2,739,426 B / 2,631,665 B at 192 samples, log `PASSEPARTOUT done: all 27 cameras enabled with alpha 1.0 -> True` | PASS |

### Stage-14 final render settings and all 27 camera renders (scripts 32–33)

Brief: "Make sure all the camera resolution final render is 1080p and render all current
cameras and save them under my renders folder, project directory. And for all the final
cycles render maximum samples: use 50." `32_final_render_settings.py` is the 22nd and last
`BUILD_SCRIPTS` entry; `33_render_all_cameras_1080p.py` is run by `run_all.py --render/--all`
after `08`.

| Check | Result | Status |
|---|---|---|
| Final render settings | `CYCLES`; **1920 × 1080 @ 100 %** (pixel aspect 1.0); PNG RGB 8-bit; `film_transparent = False`; **`scene.cycles.samples = 50`** (maximum samples; adaptive sampling on, threshold 0.015, min 16; OIDN denoise on; preview samples 64) — all scene-level settings shared by the 27 cameras (Blender camera datablocks carry no per-camera resolution/sample override) | PASS |
| Unchanged render state | Engine, AgX / `AgX - Medium High Contrast` / exposure 0.8 / gamma 1.0, bounces 12/4/4/12/2/16, volume step rate 1.0 / max 512, light tree on, caustics off, indirect clamp 10, GPU device, OIDN configuration — identical to scene13 apart from `samples` 192 → 50 | PASS |
| Manifest | `docs/scene_manifest.json` `render.cycles_samples = 50`, `resolution_x 1920`, `resolution_y 1080`, `resolution_percentage 100`, `film_transparent false`; `docs/scene_manifest.md` adds a `Cycles max samples = 50` row | PASS |
| Camera renders | `renders/cameras_1080p/`: **27 PNGs** — `CAM_Main.png` (16 mm) + 26 `CAMS_Feature` cameras in alphabetical order (`CAM_ACUnit.png` … `CAM_WorldMap.png`), each rendered by `33` with `scene.camera` set to that camera at 1920 × 1080 / max 50 samples / OIDN PNG RGB; **58,905,765 B** total (1,785,843 B `CAM_CoatHooks.png` – 2,733,706 B `CAM_Main.png`), 170.9 s on the RTX 3090 | PASS |
| Camera renders validation | All 27 opened: 1920 × 1080, mode RGB, valid PNG (IEND), no blank/clipped frames — mean pixel brightness 44.0 (`CAM_LampDetail`) … 142.3 (`CAM_PowerStrip`); the 26 feature frames match their 640 × 360 previews' framing (same saved cameras) | PASS |
| Contact sheet | `renders/cameras_1080p/_contact_sheet.png` — 6 × 5 grid, 2880 × 1460, 4,151,656 B, all 27 labels legible (assembled with PIL outside Blender, like the other contact sheets); folder total **28 PNGs / 63,057,421 B** | PASS |
| Stills re-render | `08_render_stills.py` re-ran on the scene14 settings (17.5 s): `main_camera_1920x1080.png` = **2,733,969 B**, `teacher_desk_corner_1920x1080.png` = **2,656,663 B** (50 samples + OIDN, replacing the 192-sample 2,743,115 / 2,637,073 B Stage-12 stills) | PASS |
| Script restore behaviour | `33` restores camera, filepath, image format/colour mode, resolution, percentage and samples in a `finally` block and leaves `CAM_Main` active; `08` removes its temporary camera and restores `CAM_Main` (log: active camera CAM_Main, temp objects left []) | PASS |
| Saved blend | `classroom_scene14.blend` = `Classroom_Scene.blend` = **218,333,764 B**, SHA-256 `7CE4E8A37BDB0C67C2C9291368FC9761C67A5CB721E0C6E9CBCB2CC5A4BD226E`; scene13 kept as the Stage-13 snapshot; `.blend1` deleted after the copy refresh | PASS |
| Previews | Not re-rendered in Stage 13/14 (Stage-12 preview set unchanged, 91 preview PNGs); lookdev/wood previews remain 96-sample renders and are separate from the 50-sample final renders | PASS |

### Stage-15 open-notebook texture (script 34)

Brief: "Apply this texture for all the open student notebooks." + the supplied
`images.higgs.ai` URL. The open student notebooks are the five open books
`SM_SD_Textbook_01..05` on the student desks; the closed notebooks are untouched.

| Check | Result | Status |
|---|---|---|
| Texture | `textures/open_notebook_photosynthesis.webp` — 2720 × 1530 WebP, 299,064 B, loaded sRGB and packed as `TEX_OpenNotebook_Photosynthesis` (44th packed image, relative path `//../textures/open_notebook_photosynthesis.webp`, packed bytes equal the file on disk) — an open two-page notebook spread titled "PHOTOSYNTHESIS" (leaf anatomy, chloroplast, light-dependent reactions, Calvin cycle, rate graphs, summary box) | PASS |
| Material | `M_SD_OpenNotebook_Pages` — 91st material, 5 users; 12 nodes: `UVMAP` (`OpenNotebookUV`) → `TEX_IMAGE` (sRGB, Cubic, EXTEND) → `MIX_RGB` → Base Color; `SEPXYZ` + `GREATER_THAN` (v > 0.045) + `LESS_THAN` (v < 0.950) + `MULTIPLY` → Mix factor (Color1 cream (0.886, 0.869, 0.764), Color2 image); `LD_RoughCoord` → `LD_RoughNoise` (scale 22, detail 2) → `LD_RoughMap` (0.35–0.65 → 0.70–0.82) → Roughness; Specular IOR Level 0.5, Metallic 0, Coat 0; one Principled BSDF; no Bump node | PASS |
| UV + material assignment | Each textbook mesh has `OpenNotebookUV` and a 4th material slot; its **6 top page faces** (the +Z tops of the 3 left + 3 right page-stack boxes, paper material before reassignment) use `M_SD_OpenNotebook_Pages` → **30 faces** total; UVs computed from each mesh's page frame (u = left→right page, v = toward +y / chalkboard) so they follow the baked per-book yaw (−8.36° … +8.46°); u range 0.045–0.957, fitted v range 0.045–0.950, page 0.2920 × 0.2220 m, image 0.1630 m deep centered → 0.0295 m cream bands near/far | PASS |
| Framing / look | `CAM_Book` 1080p render (`renders/cameras_1080p/CAM_Book.png`): the full spread reads upright across the open pages (title "PHOTOSYNTHESIS", both pages, centre binding under the dark gutter strip), cream bands blend into the page stacks; the other 4 books show the same material (identical UV ranges, same material slot 3) | PASS |
| Scene diff vs scene14 | Only the 5 textbook meshes gain a UV layer + 4th slot, and `TEX_OpenNotebook_Photosynthesis` / `M_SD_OpenNotebook_Pages` are added; objects 293 (258 / 8 / 27), 226 unique meshes, geometry 90,732 / 92,045 / 167,452, transforms, modifiers, 26 feature cameras, 27 passepartout states, render settings (1920 × 1080, samples 50) and all other 90 materials / 43 images unchanged; closed notebooks untouched | PASS |
| Saved blend | `classroom_scene15.blend` = `Classroom_Scene.blend` = **218,706,883 B** (+373,119 B vs scene14), SHA-256 `5AF0AC8D79AC379C304E3BE1CA4EC7B040773694996289BF0BFF87F46A20565B`; scene14 kept as the Stage-14 snapshot; manifest regenerated (materials 91) | PASS |
| Refreshed renders | `08` (both stills, 18.2 s), `33` (27 camera PNGs, 192.9 s), previews via the OptiX wrapper (scripts 12, 15, 17, 21, 23, 25, 27, 29; 487.2 s) + all 10 preview sheets and the camera contact sheet rebuilt | PASS |

### Stage-16 book-label textures and power-strip cable rebuild (scripts 16 and 24)

Brief: "Okay now use the Chrome MCP and find free textures online for the Book cover labels
and apply them. Only the outside part. Their resolution doesn't matter but make sure it's a
decent resolution. also The power strip cables are not correct right now. They're passing
inside the main power supply so fix that. Fix the cables and they look very low
resolution."

**A. Book cover labels — `16_bookshelves.py` (Stage-16 update).** The book cover labels are
the 108 spine-label boxes on the 222 shelf books. Four public-domain / CC0 scans of antique
binder / bookseller labels and marbled paper were found with the Chrome browser on Wikimedia
Commons:

| Check | Result | Status |
|---|---|---|
| Sources / files | `textures/book_label_barclay.jpg` (594 × 536 JPG, 96,032 B, "Andrew Barclay bookbinding label 3", PD); `book_label_puvill.jpg` (2342 × 1215 JPG, 1,469,448 B, "Bookseller's label of Librería Puvill, Barcelona", CC0); `book_label_petzman.png` (1619 × 772 PNG, 398,157 B, "Label of A. P. Petzman bookbinding workshop", PD); `book_label_marbled.jpg` (960 × 1286 JPG, 541,283 B, 960 px thumb of "Marbled-paper-1869.jpg", PD) — credits.md §12; downloaded unmodified, saved in `textures/` | PASS |
| Packing | each loaded sRGB, size-checked and packed as `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}` (images 45–48 of 48; relative paths `//../textures/book_label_*.jpg|.png`), packed bytes equal the files on disk; stale label images removed on re-run | PASS |
| Materials | `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}` (materials 92–95; 2 users each): 7 nodes — `UVMAP` (uv_map `LabelUV`) → `TEX_IMAGE` (sRGB, Cubic, EXTEND) → `BSDF_PRINCIPLED` Base Color; `TEX_COORD` Object → `TEX_NOISE` (scale 22, detail 2) → `MAP_RANGE` (0.35–0.65 → 0.58–0.74) → Roughness; Specular IOR Level 0.5, Metallic 0, Coat 0; one Principled BSDF; no Bump | PASS |
| UV / faces — outside only | on `SM_Bookcase_BackWall_Books` and `SM_WallShelf_RightWall_Books`: new UV layer `LabelUV` + 4 material slots (12 → 16); **108 label outside faces** (local +Y face of each label box) reassigned to the label material — Barclay 28, Puvill 34, Petzman 20, Marbled 26 — with UVs spanning 0–1 upright (u = (x_hi − x)/(x_hi − x_lo) as seen from the room, v = (z − z0)/(z1 − z0); no mirroring/flip); the other 540 label-box faces (4 × 1 mm edges + hidden back per label) keep the plain `M_Book_Pages` / `M_Book_Cream` / `M_SD_Brass` material | PASS |
| Geometry / layout | book meshes unchanged: 4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176 verts/polys/tris, 111 + 111 books, bboxes, modifiers (none), vertices; a separate RNG stream `random.Random(SEED + 16)` picks only the label variant; main `20261230` layout identical to scene15; `M_Book_Rust` reused (no `.001` duplicate) | PASS |
| Framing / look | close-up test render + `CAM_Bookcase.png` / `CAM_WallShelves.png` (1080p) and `bookshelves/` previews: the printed labels show clearly (engraved Barclay label, red Puvill border, black/white Petzman lettering, purple/gold marbled paper), upright and un-mirrored; readable at close-up, tiny coloured marks at `CAM_Main` distance | PASS |
| Scene diff vs scene15 | only the 2 book meshes (material slots, `LabelUV`, 108 face material indices), `SM_PowerStrip_Cable`, 4 new materials + 4 new images differ; objects 293 (258 / 8 / 27), 226 unique meshes, 26 feature cameras, 27 passepartout states, render settings (1920 × 1080, samples 50) and all other 91 materials / 44 images unchanged | PASS |

**B. Power-strip cable — `24_classroom_details.py` (Stage-16 update).**

| Check | Result | Status |
|---|---|---|
| Problem fixed | old cable (10 radial segments, 12 rings, 632 / 606 / 1,160) left the plug and passed **inside the strip body / across the outlet modules** before reaching the collar; now routed outside the body | PASS |
| Strip anchor / plug | `SM_PowerStrip_Cable` origin moved X −2.40 → **−2.35** (Y 3.196, Z 0); plug local x −0.010 → world X −2.36, still centred in the lower socket of `SM_WallOutlet_Front_Teacher`; strip body and outlets otherwise unchanged | PASS |
| Cable mesh | 17 Catmull-Rom control points × 7 samples/segment → 134 rings; tube 24 radial segments, radius 0.0034 m, smooth, caps; `SM_PowerStrip_Cable` 3,728 verts / 3,716 polys / 7,352 tris; bbox X −2.5638…−2.2000 / Y 3.0945…3.2395 / Z 0…0.3435 | PASS |
| Route | plug bottom (local −0.010, 0.026, 0.311) → wall drop in front of the baseboard → floor landing → floor sweep to the left → loop around the strip's **left end outside the body** (min local x −0.2104, z ≥ 0.0036) → coaxial entry into the collar mouth at local (−0.170, 0, 0.015), end cap at (−0.156, 0, 0.015) 14 mm inside the collar bore | PASS |
| Clearances / no intersection | 0 cable centerline samples inside the strip body box (x ±0.15, y ±0.028, z 0–0.03); min centreline distance 0.022 m → 0.0188 m surface clearance (excluding the intended collar entry); world-space earcut check of the 134-ring path against the body: all points ≥ 0.0188 m away; baseboard: low-Z max Y 3.2240 < 3.228; desk: min X −2.5638 > −2.58 (0.016 m); wall: max Y 3.2395 < 3.25; floor: cable min Z > 0.0002; Bevel + WeightedNormal kept; script validation passed (AABB checks ignore the Stage-9 atmosphere cube on re-run) | PASS |
| Saved blend | `classroom_scene16.blend` = `Classroom_Scene.blend` = **221,779,070 B** (+3,072,187 B vs scene15 218,706,883 B: four label JPG/PNG scans ≈2.5 MB packed + material/UV data + cable geometry), SHA-256 `4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`; scene15 kept as the Stage-15 snapshot; manifest regenerated (materials 95, geometry 93,828 / 95,155 / 173,644) | PASS |
| Refreshed renders / clean-room | `08` 17.9 s (both stills 2,739,858 / 2,654,825 B), `33` 190.4 s (27 camera PNGs), previews via OptiX wrapper (scripts 12, 15, 17, 21, 23, 25, 27, 29) + 10 preview sheets + camera sheet (all superseded by the Stage-17 refresh); clean-room (test17): exit 0 in 472.2 s, blends 221,780,675 B, stills 2,736,137 / 2,652,253 B, 27 camera PNGs 58,908,185 B | PASS |

### Stage-17 wood-grain restoration on the shelf frames, shelves and trims + Stage-9 polish kept on rebuilt materials (scripts 16 / 24 / 28 + `wood_uv.py` / `pbr_polish.py`)

Brief: "Apply the wooden material for the wall frames and shelves too"

| Check | Result | Status |
|---|---|---|
| Root cause | `16_bookshelves.py` rebuilds `SM_Bookcase_BackWall` + `SM_WallShelf_RightWall` and `24_classroom_details.py` rebuilds `SM_Baseboard_Trim_01..04` + `SM_CoatHooks` from scratch; re-running them on the finished scene (Stage 16 did) replaced the Stage-10 meshes with fresh ones that had **no `WoodUV` layer** (script 28 had already run), so the 4K wood maps sampled UV (0,0) and these surfaces rendered flat brown (visible in Stage-16 `CAM_Bookcase.png`, `CAM_WallShelves.png`, `CAM_WorldMap.png`) | PASS |
| Shared helpers | new `scripts/wood_uv.py`: `WOOD_MATERIALS` (12 names; fixed local X grain only for `M_Desk_Wood`), `build_wood_uvs(meshes=None)` — per-face planar UVs in metres, U along the projected longest face edge (grain), V across; same algorithm as the former Stage-10 function; 28 imports it and asserts its `MATERIALS` keys match; 16 and 24 import it (script dir added to `sys.path`) and call `build_wood_uvs()` at the end after building/validating. Second helper `scripts/pbr_polish.py`: `polish_materials(rough_names=(), paper_names=())` mirrors script 26's Stage-9 polish — `clamp_base_color` (0.04–0.85), `cap_bumps` (≤ 0.08), `LD_RoughCoord`/`LD_RoughNoise`/`LD_RoughMap` roughness variation, `LD_PaperCoord`/`LD_PaperNoise`/`LD_PaperBump` (0.03) paper bump — called at the end of 16 (5 `M_Book_*`) and 24 (4 plastic/metal + `M_FireExtinguisher_Label` + paper bump); 26 later skips existing nodes | PASS |
| Repaired meshes | 7 meshes / 216 wood faces re-projected (scene16 missing WoodUV: bookcase 138 faces, shelf 42, 4 trims × 6, coat-hook rail 12): `SM_Bookcase_BackWall` (walnut, 534 polys incl. brass), `SM_WallShelf_RightWall` (oak, 42 polys), `SM_Baseboard_Trim_01..04` (oak, 4 × 6 polys), `SM_CoatHooks` (oak rail + shelf lip, steel hooks); total **127 wood meshes / 3,240 wood faces, 0 missing, 0 degenerate** (13,342 faces on those meshes, 360 apple fixed-axis faces) | PASS |
| Material / geometry invariance | material count still 95, 48 packed images, 293 objects / 226 unique meshes, **93,828 / 95,155 / 173,644** verts/polys/tris, all material slots (incl. book-label 16-slot layouts), `LabelUV`, `OpenNotebookUV`, modifiers, transforms and render settings identical to scene16; vertex coordinates and face cycles unchanged (raw polygon array order differs on the two rebuilt frame meshes); **all 95 material signatures (nodes, names, links, unlinked input values, bumps) identical between scene16, scene17 and the clean-room build — 0 diffs** | PASS |
| Visual check | test renders (`test17_bookcase.png`, `test17_wallshelves.png`): walnut grain on bookcase side panels/doors/shelves and oak grain on right-wall shelf boards/uprights; refreshed 1080p renders `CAM_Bookcase.png`, `CAM_WallShelves.png`, `CAM_WorldMap.png`, `wood_bookcase_shelves.png`, `bookshelves/` previews show the same | PASS |
| Stage-9 polish kept (`pbr_polish.py`) | a finished-scene re-run without this helper would keep authored, unclamped Base Colors (`M_Metal_Red` blue 0.032, `M_Plastic_Dark` 0.035/0.037) and could lose 26's nodes. `pbr_polish.py` now applies 26's rules at the end of 16/24: clamp unlinked Base Color to 0.04–0.85, cap Bump ≤ 0.08, `LD_Rough*` on the 9 rebuilt materials, `LD_PaperBump` 0.03 on `M_FireExtinguisher_Label`; 26 skips existing nodes. **Final result: 0 Base Color violations; 89/94 MapRange roughness; 28 Bump nodes max 0.0800; 95/95 material signatures identical to scene16 and the clean room (0 diffs)** | PASS |
| Saved blend | `classroom_scene17.blend` = `Classroom_Scene.blend` = **221,873,171 B**, SHA-256 `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0`; scene16 (221,779,070 B, SHA-256 `4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`) kept as the Stage-16 snapshot; +94,101 B vs scene16 = the restored `WoodUV` arrays on 7 meshes / 216 wood faces (no texture content changed); manifest regenerated (same stats) and differs from the clean-room manifest only in the 9 wads (0 material/signature diffs) | PASS |
| Refreshed renders / clean-room | `08` 18.0 s (both stills 2,740,818 / 2,656,461 B), `33` 169.6 s (27 camera PNGs 59,107,140 B + sheet 4,167,001 B = 63,274,141 B), previews via OptiX wrapper 213.3 s (scripts 12, 15, 17, 21, 23, 25, 27, 29) + 10 preview sheets + camera sheet; clean-room (test18): exit 0 in 469.0 s, blends 221,780,675 B, stills 2,735,410 / 2,650,845 B, 27 camera PNGs 58,906,196 B | PASS |

### Stage-18 4K painted-plaster wall texture on all four sides (script 35, Poly Haven CC0)

Brief: "Okay work on the wall textures now. It looks generic. Can you use the Chrome MCP
server to find a free 4K texture and apply it to the walls for all four sides?"

| Check | Result | Status |
|---|---|---|
| Source / provenance | Chrome MCP browser opened Poly Haven Concrete/Plaster & Stucco (https://polyhaven.com/textures/concrete/plaster-stucco), queried `https://api.polyhaven.com/assets?t=textures&c=plaster` and compared 4 thumbnails in the browser; **Beige Wall 001** (`beige_wall_001`, Painted Plaster, 3.0 × 3.0 m tile, 16K max, CC0 1.0, photography Dimitrios Savva, processing Rico Cilliers) was chosen. 3 × 4K JPGs downloaded unmodified from `dl.polyhaven.org`; MD5s match the API; credits §14 | PASS |
| Files / packing | `textures/Wall/beige_wall_001/beige_wall_001_diff_4k.jpg` (1,103,790 B, MD5 `626521ffbdb51ec8bb35b089b22d2e84`), `_nor_gl_4k.jpg` (3,386,993 B, `42c3e5549ab9abd76e2fa0351a812455`), `_rough_4k.jpg` (2,612,200 B, `8e35f796e1defb23cb471fea3c8efd3f`); 4096 × 4096; 7,102,983 B total. Loaded sRGB (Color) / Non-Color (Normal, Roughness), packed as `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}` (images 49–51 of 51; relative paths `//../textures/Wall/beige_wall_001/...`; packed bytes equal disk) | PASS |
| Scope — all four sides | 17 `M_ENV_Plaster_Wall` meshes: `ENV_Wall_Back`, `ENV_Wall_Front`, `ENV_Wall_Right`, 5 left piers `ENV_Wall_Left_Pier_01..05`, 4 lintels `ENV_Wall_Left_Lintel_01..04`, 4 sills `ENV_Wall_Left_Sill_01..04` (16 room wall boxes covering back/front/right/left) + hallway walls in `ENV_Door_Exterior` (= 17 users, 224 verts / 168 polys) | PASS |
| `WallUV` | new world-space planar UV layer in metres on all 17 meshes + hidden `ENV_Door_Cutter` (for Boolean door-reveal faces): dominant world face normal picks projection (face ±X → (Y, Z), ±Y → (X, Z), ±Z → (X, Y)); UV ranges finite, continuous across wall segments; other layers (`WoodUV` on `ENV_Door_Exterior`, `WoodUV` on cutter) preserved; no vertex/poly/transform changes | PASS |
| Material rebuild | `M_ENV_Plaster_Wall` (same datablock, 17 users, 11 nodes, one Principled BSDF): `UVMAP(WallUV)` → `MAPPING` (`WallMapping`, scale 1/3.0) → `TEX_IMAGE` (`Tex_Color`, sRGB/Linear/Repeat) → `HUE_SAT` (`WallHSB` sat 0.84, val 1.34) → `MIX` (`WallTint` multiply 1.00/1.02/1.08) → Base Color; `TEX_IMAGE` (`Tex_Normal`, Non-Color) → `NORMAL_MAP` (tangent, `WallUV`, strength 0.55) → Normal; `TEX_IMAGE` (`Tex_Roughness`, Non-Color) → `MAP_RANGE` (`WallRoughMapRange` 0.43–0.90 → 0.62–0.90, clamp) → Roughness; Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat 0, Coat Roughness 0.03, Sheen 0 preserved. Old 2 Noise + ColorRamp + MapRange + Bump nodes removed; **Bump nodes 28 → 27** (max 0.0800); 89/94 surface materials still MapRange-roughness; material still counts as image-textured now (55 procedural + 40 image-textured) | PASS |
| Visual check | temporary session test renders (`test18_main.png`, `test18_backwall.png`, `test18_blackboard.png`, `test18_wallshelves.png`, `test18_door.png`, `test18_details.png`; not stored in repo) and refreshed 1080p `CAM_Main.png`, `CAM_BackWallQuote.png`, `CAM_Blackboard.png`, `CAM_Door.png`, `CAM_WallShelves.png`, `CAM_WorldMap.png`: real painted-plaster grain, soft color variation and blemishes read on all four walls; warm beige palette close to old plaster; no seams along walls, corners or the door reveal; no clipping | PASS |
| Scene delta vs scene17 | only `M_ENV_Plaster_Wall` node tree rebuilt, `WallUV` added on 17 wall/hallway meshes + `ENV_Door_Cutter`, and 3 new `TEX_Wall_BeigeWall001_*` images: 293 objects, 226 unique meshes, **93,828 / 95,155 / 173,644** verts/polys/tris, 95 materials (55 procedural + 40 image-textured), **51 packed images**, 27 cameras, 8 lights, render settings and the other 94 materials unchanged | PASS |
| Saved blend | `classroom_scene18.blend` = `Classroom_Scene.blend` = **229,006,466 B**, SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`; scene17 kept as the Stage-17 snapshot (221,873,171 B); +7,133,295 B vs scene17 = 3 wall JPGs 7,102,983 B + WallUV arrays + wall material nodes; manifest regenerated (95 materials incl. rebuilt `M_ENV_Plaster_Wall` node list + 17 wall rows; the manifest has no packed-image or Bump tally) | PASS |
| Refreshed renders / clean-room | `08` 18.2 s (stills 2,740,610 / 2,749,047 B), `33` 319.9 s (27 camera PNGs 60,713,539 B; 1,831,139–2,741,005 B each), previews via OptiX wrapper 275.6 s (scripts 12, 15, 17, 21, 23, 25, 27, 29) + 10 preview sheets + camera sheet; clean-room rebuild (test19): exit 0 in 459.4 s, blends 228,911,890 B, stills 2,735,571 / 2,743,505 B, 27 camera PNGs 60,549,736 B | PASS |

## 5. Environment geometry

| Element | Extent / count | Status |
|---|---|---|
| Room interior | 8.50 m (X −4.25…4.25) × 6.50 m (Y −3.25…3.25) × 3.20 m high | PASS |
| Walls | 3 solid walls + 5 left-wall piers with true window openings; right wall now opened at Y 1.45–2.85, Z 0–2.42 for the doors; all wall faces carry the Stage-18 4K plaster texture via `M_ENV_Plaster_Wall` + `WallUV` | PASS |
| Windows | 4, each 1.15 m wide × 2.10 m tall (sill 0.85, head 2.95), centred at Y = ±0.755, ±2.265, recessed 0.35 m with linings, casings, sash, mullion, 2 transoms and glass | PASS |
| Ceiling | Slab Z 3.20–3.32 + 5 oak beams (Z 2.96–3.21) at Y = 0, ±1.3, ±2.6; solar canopies hang on the slab at Y −0.60 | PASS |
| Chalkboard | 3.60 m × 1.50 m slate (Z 1.02–2.52, X ±1.80) with frame, tray (shelf top Z 0.935), 3 original chalk sticks and a 2-part eraser; slate front face UV-mapped + textured with the photosynthesis chalk art (script 20) | PASS |
| Baseboards | Dark oak, 0.13 m high, on back, front, right and all 5 left piers; right baseboard interrupted cleanly at the door casing | PASS |
| Wall clock | Dia ≈ 0.37 m (X ±0.186), rim + face + hands, mounted on the front wall above the board at Z 2.654–3.026 | PASS |
| Pendant fixtures | 3 identical fixtures (canopy, cord, lamp holder, enamel shade, reflector, bulb); rim Ø ≈ 0.386 m, rim Z 2.14 | PASS |
| Wastebasket | Tapered steel bin, outer X 2.76–3.08, Y 2.78–3.10, Z 0–0.3393; holds 9 wads in lower half | PASS |
| Science posters | 4 framed assemblies on the front wall (Y 3.209–3.250): 2 landscape in X −4.150…−1.985, 2 portrait in X 2.249…3.886 | PASS |
| Corner double doors | Real opening Y 1.45–2.85 × Z 0–2.42 in right wall; oak casing/liners/astragal, brass threshold, two 6-lite glazed leaves, hardware, hallway box + daylight panel | PASS |
| Basketball | Ø 0.24 m orange ball in front-right corner, X 3.38–3.62, Y 2.70–2.94, Z 0–0.24 | PASS |
| Hanging solar system | 13-object mobile, X −0.489…2.419, Y −0.874…−0.370, Z 2.012…3.200; 10 textured globes + alpha ring + brass frame + cords | PASS |
| Back-wall bookcase | Walnut case in back-left corner, bbox X −4.104…−2.496, Y −3.223…−2.8585, Z 0…2.135; 8 open book compartments + 2 cabinet doors; 111 books | PASS |
| Right-sidewall shelves | Oak 2-bay × 3-tier wall shelf, bbox X 4.010…4.250, Y −2.450…−0.350, Z 1.200…2.220; 111 books; clear of corner door casing | PASS |
| Framed world map | `SM_Poster_WorldMap` on right wall, bbox X 4.208…4.250, Y −0.150…1.110, Z 1.243…2.257; 1.26 × 1.014 m outer frame; between shelves (0.200 m gap) and door casing (0.215 m gap) | PASS |
| Framed Einstein quote poster | `SM_Poster_EinsteinQuote` centred on back wall, bbox X −0.4097…0.4097, Y −3.250…−3.208, Z 1.165…2.335; 0.8195 × 1.170 m outer frame; 1.035 m above baseboard, 0.625 m below beams, 2.086 m from the bookcase | PASS |
| Teacher-desk props | 15 props on the teacher desk top (walnut Z 0.755, blotter Z 0.762), bbox union X −4.0711…−2.6409, Y 1.9396…2.5288, Z 0.7550…0.9136; all inside the 1.52 × 0.72 m desk footprint; tallest point is the cup pencil insert | PASS |
| Room-level hardware (`Classroom_Details`, 15 objects) | 6 duplex outlets (Z 0.293…0.407) on front/back/left/right walls; floor-standing AC cabinet in the back-right corner (X 4.0172…4.25, Y −3.20…−2.48, Z 0…0.6578); rocker light switch on the right wall by the corner doors (Y 1.1625…1.2375, Z 1.14…1.26); 4 left-wall baseboard trim infills (X −4.25…−4.228, Z 0…0.13) under the windows; fire extinguisher on the front wall right section (X 3.9766…4.1102, Z 0.70…1.207); coat-hook rail on the back wall right (X 2.38…3.32, Z 1.6591…1.7905); floor surge strip + cable at the teacher-area outlet (X −2.57…−2.25, Y 3.168…3.2395, Z 0…0.3435); all flush on wall/floor planes, clear of furniture/windows/chalkboard | PASS |
| Wood texturing (Stage 10; Stage 17 restores `WoodUV` on the 7 rebuilt wood meshes) | Wooden surfaces stay geometrically unchanged; `WoodUV` (per-face planar, metres) on the 127 wooden mesh datablocks (Stage 17: 16/24 re-project via `wood_uv.build_wood_uvs()`, 127/127 valid): floor + hallway door exterior (1), 5 ceiling beams + front/back baseboards + chalk tray + board frame top/bottom + coat-hook rail (12), left/right baseboards + trim infills (10), board frame L/R (2), eraser back (1), 41 window parts + oak wall shelf (41+1), 33 door/window parts incl. hidden cutter (33), 6 poster frames, SM_Desk_Hero / SM_Chair_Hero (shared by 16+16 instances), bookcase / teacher desk / teacher chair, wooden apple, 15 pencils; 3,240 wood faces total | PASS |
| Wall texturing (Stage 18) | `M_ENV_Plaster_Wall` rebuilt on Poly Haven's 4K CC0 "Beige Wall 001" (Color/Normal/Roughness 4096² JPGs, 3.0 m tile, 7,102,983 B): 17 meshes = 16 room wall boxes (back/front/right + 5 left piers / 4 lintels / 4 sills) + hallway walls in `ENV_Door_Exterior`, 224 verts / 168 polys; world-space planar `WallUV` (metres, dominant world normal axis) on those 17 + `ENV_Door_Cutter`; 0 missing/empty UV layers; geometry unchanged (6 polys per room wall box, 72 on `ENV_Door_Exterior`) | PASS |
| Atmosphere (`05_Atmosphere`, 2 objects, Stage 9) | `SM_Volumetric_Domain`: cube X −4.22…4.22, Y −3.22…3.22, Z 0.03…3.17 strictly inside the room shell (walls ±4.25 / ±3.25, floor 0, ceiling 3.20; does not intersect walls/floor/ceiling), Principled Volume only (density 0.005, anisotropy 0.65, warm tint, no surface); `SM_DustMotes`: 560 icospheres (nominal r 0.0015–0.0030 m before 0.80–1.20 per-axis jitter; effective ≈ 1.2–3.6 mm) inside the left-window sun shafts, bbox X −4.049…2.414, Y −2.631…3.043, Z 0.250…2.730; neither moves room/hero geometry | PASS |

## 6. Materials, lighting, cameras

- **Materials (95; Stage-10 wood state + Stage-15 open-notebook material + Stage-16 book-label materials — §4 "Stage-9 Mode D lookdev", "Stage-10 wood PBR textures", "Stage-15 open-notebook texture" and "Stage-16 book-label textures" are authoritative for the current shader graphs; the per-stage notes below record the build history and are superseded where Stage 9/10/15/16 adjusted values):**
  - **Stage-10 wood rebuild (script 28):** the 12 wooden materials listed under "Wood PBR (Stage 10)" in §1 are rebuilt around one Principled BSDF each with 4 packed 4K image textures (Color sRGB → `WoodHSB` Hue/Saturation/Value → `WoodTint` multiply (where sat/val ≠ 1 or tint ≠ 1; `M_Desk_Wood` skips both and has 10 nodes) → Base Color; Normal GL Non-Color → `WoodNormalMap` tangent Normal Map (strength 0.15–0.55, `uv_map = WoodUV`); Roughness Non-Color → `WoodRoughMapRange` Map Range (clamped) → Roughness; Specular Non-Color → Specular IOR Level). A `UVMap_Wood` (`WoodUV`) node feeds `WoodMapping` (scale 1/tile; rotation Z +90° for the V-grain OakVeneer/Walnut images). Old procedural Noise/ColorRamp/Bump trees are removed; all 12 wood materials are now roughness-MapRange-driven and image-textured, with inherited Coat Weight/Roughness/IOR preserved. Bump nodes: 39 → **28** (all ≤ 0.08; 11 wooden Bump nodes removed — `M_SD_Pencil_Wood` had none — remaining Bump nodes are on non-wood materials only). See §4 "Stage-10 wood PBR textures (script 28)" for the full table. Status: **PASS**.
  - **Stage-9 material additions & polish (script 26):** +2 procedural materials — `M_Atmo_Volumetric_Haze` (Principled Volume only: warm tint (1.0, 0.93, 0.84), density 0.005, anisotropy 0.65; no surface shader) and `M_Atmo_DustMote` (Principled: base (0.85, 0.82, 0.74), roughness 0.50, specular 0.40, transmission 0.25, IOR 1.10, emission 0.0) — bringing the total to **90** (68 procedural + 22 image-textured at Stage 9; after Stage 10: 56 procedural + 34 image-textured, as the 12 wood materials joined the image-textured group; after Stage 15: 56 procedural + **35** image-textured with `M_SD_OpenNotebook_Pages`; after Stage 16: 56 procedural + **39** image-textured with the 4 `M_Book_Label_*` materials). All 94 surface materials keep exactly one Principled BSDF; 66 flat-roughness materials gained `LD_RoughCoord → LD_RoughNoise → LD_RoughMap → Roughness` (89 of 94 surface materials now MapRange-driven; `M_SD_OpenNotebook_Pages` uses the same chain at 0.70–0.82 and the 4 `M_Book_Label_*` at 0.58–0.74); 11 print/paper materials gained `LD_PaperBump` (0.03, distance 0.0003 m); all 39 Bump nodes are capped at ≤ **0.08** (20 materials lowered from 0.10–0.30); unlinked Base Colors are clamped to **0.04–0.85** (14 existing materials clamped, incl. `M_Paper_Matte` 0.86→0.85, `M_Plastic_Dark` 0.035→0.040, `M_Metal_Red` 0.032→0.040, `M_Door_Basketball` 0.032→0.040, `M_TeacherDesk_Sticky` 0.93→0.85); `M_ENV_Glass_Window` rebuilt as Cycles transmission glass + Light Path transparent-shadow mix (Noise→MapRange roughness 0.028–0.045, IOR 1.45, 8 nodes). Status: **PASS**.
  - 20 base materials — `M_ENV_Chalk_White`, `M_ENV_Chalk_Yellow`, `M_ENV_Felt_Eraser`,
    `M_ENV_Glass_Window`, `M_ENV_OakBeam_X/Y/Z`, `M_ENV_OakFloor_Worn`,
    `M_ENV_OakWindow_X/Y/Z`, `M_ENV_Plaster_Ceiling`, `M_ENV_Plaster_Wall`,
    `M_ENV_Slate_Chalkboard`, `M_Hero_Brass_Hardware`, `M_Hero_Desk_Wood_Oak`,
    `M_Hero_Rubber_Foot`, `M_Hero_Steel_Painted`, `M_Hero_TeacherDesk_Leather`,
    `M_Hero_TeacherDesk_Walnut`. *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)*
  - 24 Mode C/D dressing materials — `M_SD_Accent_Red`, `M_SD_Brass`, `M_SD_Bulb_Emissive`,
    `M_SD_Chalk_Pink`, `M_SD_Clock_Face`, `M_SD_Clock_Frame`, `M_SD_Cord`,
    `M_SD_Eraser_Pink`, `M_SD_Graphite`, `M_SD_Ink`, `M_SD_Notebook_Blue`,
    `M_SD_Notebook_Green`, `M_SD_Notebook_Red`, `M_SD_Notebook_Spine`, `M_SD_Paper_Cream`,
    `M_SD_Paper_Crumpled`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Pendant_Enamel`,
    `M_SD_Pendant_Reflector`, `M_SD_Textbook_Burgundy`, `M_SD_Textbook_Ochre`,
    `M_SD_Textbook_Teal`, `M_SD_Wastebasket_Steel` (all procedural Principled BSDF; wads
    shared; chalk reuses the 2 `M_ENV_Chalk_*` materials). Status: **PASS**.
  - 5 poster-stage materials — `M_Frame_Wood` (procedural UV-grain walnut/honey, 6 users:
    4 science posters + world map + Einstein quote; nodes `BSDF_PRINCIPLED`, `BUMP`,
    `MAPPING`, `MAP_RANGE`, `MIX_RGB`, `OUTPUT_MATERIAL`, `TEX_NOISE`, `UVMAP`,
    `VALTORGB`; ramp 0.055 / 0.205 / 0.455, roughness 0.42–0.60) and
    `M_Poster_PeriodicTable`, `M_Poster_Planets`, `M_Poster_AtomModel`,
    `M_Poster_VolcanoDiagram` (UVMAP + TEX_IMAGE sRGB → Base Color, roughness 0.75,
    specular 0.25). Status: **PASS**.
  - **2 new door-stage materials** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_Door_Basketball` (Principled orange
    (0.52, 0.155, 0.032), roughness 0.72, specular 0.32; Object-space Noise 190 + Bump
    0.28/0.0012; 5 nodes incl. `TEX_COORD`, `TEX_NOISE`, `BUMP`) and
    `M_Door_Hallway_Daylight` (pale blue base, roughness 0.45, emission colour
    (0.72, 0.84, 1.0) strength 1.35). Oak, glass, brass, plaster, ceiling and floor
    materials are reused. Status: **PASS**.
  - **12 new solar-system materials** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_Solar_Sun`, `M_Solar_Mercury`, `M_Solar_Venus`,
    `M_Solar_Earth`, `M_Solar_Moon`, `M_Solar_Mars`, `M_Solar_Jupiter`, `M_Solar_Saturn`,
    `M_Solar_SaturnRing`, `M_Solar_Uranus`, `M_Solar_Neptune`, `M_Solar_Cord`. The 11
    textured materials each use `UVMAP` + `TEX_IMAGE` (`Planet Map`/`Ring Map`, sRGB,
    Cubic, EXTEND) → Principled Base Color; roughness 0.46–0.90, specular 0.28 (Sun 0.15,
    ring 0.18), metallic 0, coat 0. Sun also links the map to Emission Color (strength
    1.6). Ring links map Alpha → Principled Alpha and uses BLENDED surface rendering.
    `M_Solar_Cord` is a dark charcoal Principled material (roughness 0.84). Status: **PASS**.
  - **5 new book materials** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_Book_Plum` (0.17, 0.055, 0.15), `M_Book_Slate`
    (0.10, 0.13, 0.17), `M_Book_Cream` (0.60, 0.53, 0.41), `M_Book_Rust` (0.36, 0.12, 0.045)
    (roughness 0.62–0.72) and `M_Book_Pages` (0.78, 0.74, 0.64, roughness 0.88). Each is a
    Principled BSDF with Object-space Noise (scale 85) → Bump (0.10 / 0.0008 m). Six other
    cover colours + bands reuse existing materials (`M_SD_Textbook_Burgundy/Teal/Ochre`,
    `M_SD_Notebook_Blue/Green/Red`, `M_SD_Brass`). Total 69 with the world-map material
    below. Status: **PASS**.
  - **World-map material** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_Poster_WorldMap`: `ShaderNodeUVMap` → `ShaderNodeTexImage`
    ("World Map Image", `TEX_Poster_WorldMap`, 2476 × 1942 JPG, sRGB, Cubic, EXTEND) →
    Principled Base Color; Roughness 0.75, Specular 0.25, Metallic 0, Coat 0. Same finish
    and node chain as the four science posters. The frame reuses `M_Frame_Wood`.
    Status: **PASS**.
  - **Einstein quote-poster material** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_Poster_EinsteinQuote`: `ShaderNodeUVMap` →
    `ShaderNodeTexImage` ("Einstein Quote Image", `TEX_Poster_EinsteinQuote`, 866 × 1300
    JPG, sRGB, Cubic, EXTEND) → Principled Base Color; Roughness 0.75, Specular 0.25,
    Metallic 0, Coat 0. The frame reuses `M_Frame_Wood`. Status: **PASS**.
  - **Chalkboard re-texture** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — `M_ENV_Slate_Chalkboard` (same datablock/name) rebuilt as
    `UVMap` → `TEX_IMAGE` ("Chalkboard Image", `TEX_Chalkboard_Photosynthesis`, 3061 × 1312
    WebP, sRGB, Cubic, EXTEND) → Base Color, plus Object-space Noise roughness Map Range
    0.55–0.78 and a micro Noise → Bump (0.10 / 0.0008) → Normal, Specular IOR Level 0.32,
    Metallic 0, Coat 0 (10 nodes). Status: **PASS**.
  - **Teacher-desk prop materials (12 new, 82 total)** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — 3 image-textured cover materials
    `M_TeacherBook_01..03` (`UVMap` → `TEX_IMAGE`, cubic, EXTEND → Base Color, Roughness
    0.42, Specular 0.40, Coat 0.25 / coat roughness 0.12) and 9 procedural:
    `M_Paper_Matte` (roughness 0.86), `M_Desk_Wood` (TexCoord → Mapping scale (7,7,0.55) →
    Noise → 3-stop wood ColorRamp → Base Color, Bump 0.08 / 0.0004, coat 0.20),
    `M_Desk_Steel` (base 0.56/0.575/0.60, metallic 0.90, Noise → MapRange roughness
    0.22–0.34, Bump 0.05 / 0.0003, 6 nodes), `M_TeacherDesk_NotebookCover` (marbled flecks,
    roughness 0.62, coat 0.15), `M_TeacherDesk_Sticky` (yellow, roughness 0.78),
    `M_TeacherDesk_MugCeramic` (speckled cream stoneware, roughness 0.20, coat 0.40,
    noise ramp + bump), `M_TeacherDesk_Coffee` (dark brown, roughness 0.12, coat 0.5),
    `M_TeacherDesk_SunglassFrame` (dark charcoal, metallic 0.45, roughness 0.26, coat 0.40)
    and `M_TeacherDesk_SunglassLens` (dark tinted, **roughness 0.08**, specular 0.70,
    coat 0.80 / coat roughness 0.03). The literal shared names `M_Paper_Matte`,
    `M_Desk_Wood` and `M_Desk_Steel` did not exist previously; they were created and reused
    across the props. Status: **PASS**.
  - **Room-hardware materials (6 new, 88 total)** *(historical build record — where Stage 9 capped bump/roughness/albedo, the Stage-9 values in §4 apply)* — 5 procedural + 1 image-textured:
    `M_Plastic_OffWhite` (base 0.74, 0.73, 0.68; roughness 0.55 — outlets, switch plate,
    label strip, plug, power strip), `M_Plastic_Dark` (0.035, 0.037, 0.042; roughness 0.55
    — receptacle slots, switch surround/paddle, AC bezel/louvers/exhaust, hose, cable,
    strip modules/collar), `M_Plastic_LightGray` (0.67, 0.68, 0.66; roughness 0.42 — AC
    housing/plinth), `M_Metal_Red` (0.46, 0.045, 0.032; metallic 0.25, roughness 0.32,
    coat 0.25 — extinguisher cylinder/handle), `M_LED_Green` (base dark, emission
    (0.10, 0.90, 0.32) strength 4.0 — AC and power-strip status LEDs) and
    `M_FireExtinguisher_Label` (`ShaderNodeUVMap` → `ShaderNodeTexImage`
    ("Wet Chemical Label", `TEX_FireExtinguisher_WetChemical`, sRGB, Cubic, EXTEND) →
    Base Color, roughness 0.42, specular 0.42, coat 0.15 / coat roughness 0.10; 4 nodes,
    1 user — the extinguisher's 120° front label). Reused: `M_Desk_Steel` (screws, AC
    screws, hooks, extinguisher valve/bracket/clamps/gauge bezel/nozzle clip),
    `M_ENV_OakBeam_X` (coat rail shelf), `M_ENV_OakBeam_Y` (baseboard trim infills). All
    albedos non-extreme, roughness AgX-safe (0.32–0.55). Status: **PASS**. Stage-8 total
    was **88** (66 procedural + 22 image-textured); Stage 9 adds `M_Atmo_Volumetric_Haze`
    and `M_Atmo_DustMote` → **90** materials (68 procedural + 22 image-textured) and packs
    the HDRI → **23** image datablocks (22 sRGB + 1 float HDR). Status: **PASS**.
- **Texture licence / attribution:** the 11 solar maps originate from
  `https://www.solarsystemscope.com/textures/` (Solar System Scope, "Solar Textures",
  based on NASA elevation/imagery, colour-tuned from Messenger/Viking/Cassini/Hubble) and
  the site states: *"Distributed under Attribution 4.0 International license: You may use,
  adapt, and share these textures for any purpose, even commercially."* Attribution is in
  `credits.md` (canonical link ledger for all 23 external texture files), README Credits,
  script docstring, and object custom properties (`texture_source`, `texture_license`,
  `texture_file`). The 22nd texture — the room-hardware "WET CHEMICAL" fire-extinguisher
  sign `fire_extinguisher_wet_chemical.jpg` from lindensigns.org — is listed in
  `credits.md` §7 (third-party sign artwork, not MIT) and credited in README Credits;
  the image datablock carries `source_url` / `source_site` custom properties. The 23rd —
  the Stage-9 HDRI `HDRI/classroom_env.hdr` ("Qwantani Afternoon (Pure Sky)" by Greg Zaal
  & Jarod Guest, Poly Haven, **CC0 1.0**) — is listed in `credits.md` §8 and credited in
  README License/Credits; `TEX_HDRI_QwantaniAfternoon` carries `source_url`, `source_page`,
  `source_site` and `license` custom properties. Status: **PASS**.
- **Reuse / efficiency:** wood grain for beams/panes/desks stays object-space; oak doors
  and frame reuse `M_ENV_OakWindow_Z`; the right-wall shelves reuse `M_ENV_OakWindow_Y`
  (grain along Y); the bookcase reuses `M_Hero_TeacherDesk_Walnut` (grain along X); door
  glass reuses `M_ENV_Glass_Window`; brass hardware/boom/threshold/knobs/spine bands reuse
  `M_Hero_Brass_Hardware` / `M_SD_Brass`; solar cords and ball share `M_SD_Graphite` for
  black seams; teacher-desk props reuse `M_SD_Paper_Cream`, `M_SD_Notebook_Spine`,
  `M_SD_Notebook_Blue/Red/Green`, `M_SD_Pencil_Paint/Wood`, `M_SD_Graphite`,
  `M_SD_Eraser_Pink`, `M_SD_Brass`, `M_Book_Rust` and `M_Desk_Steel` where appropriate; the
  room hardware reuses `M_Desk_Steel`, `M_ENV_OakBeam_X`/`Y` alongside the five new
  plastic/metal/LED materials and the single external label material. Stage 9 keeps the
  8-light count (replaces the sun with `LGT_Key_Sun`, retunes fills) and adds no external
  PBR roughness/bump maps — the polish is procedural. Status: **PASS**.
- **Lights (8 — Stage-9 final rig, script 26):** `LGT_Key_Sun` SUN **5.2 W/m²**, angle
  **2.0°**, colour (1.0, 0.84, 0.66) ≈ 4900 K, rays (0.9077, 0.2432, −0.3420) (TO-sun
  azimuth 195°, elevation 20°; rot X 70.0° / Z −75.0°, location (−6.0, +1.6077, 6.0));
  AREA `LGT_WinFill_01..04` **6 W** each, 0.95 × 1.8 m (cool (0.68, 0.82, 1.0));
  AREA `LGT_CeilingFill_01/02` **14 W** each, 2.2 m disk (1.0, 0.9, 0.8); AREA
  `LGT_BoardWash` **14 W**, 1.7 × 0.25 m (1.0, 0.94, 0.86). Total area power 88 W.
  Scripts 09, 10, 11, 13, 14, 16, 18, 19, 20, 22 and 24 did not touch `03_Lights`; Stage 9
  (script 26) removed `LGT_Sun_Key` and created `LGT_Key_Sun`, and retuned the fills.
  Status: **PASS**.
- **Emissive materials (not lights):** pendant bulbs `M_SD_Bulb_Emissive` (strength 14.0),
  hallway daylight panel `M_Door_Hallway_Daylight` (1.35), Sun globe `M_Solar_Sun`
  (1.6) and the room-hardware status LEDs `M_LED_Green` (4.0). They glow visually but do
  not cast light; the lighting rig remains the 8 lights. `M_Atmo_DustMote` is explicitly
  non-emissive (Emission Strength 0.0); it only scatters sun/haze light.
  Status: **PASS**.
- **World (Stage 9):** `World` rebuilt as `Texture Coordinate (Generated)` → `Mapping`
  (rotation Z 128.93°) → `Environment Texture` (`TEX_HDRI_QwantaniAfternoon`, 4096 × 2048
  HDR, packed 17,665,729 B, Linear Rec.709, EQUIRECTANGULAR) → `Background` (strength
  **1.1**) → `World Output`. HDRI sun at azimuth 195° (outside the left window wall); the
  old gradient-ramp world was removed. Status: **PASS**.
- **Stage-15 open-notebook material `M_SD_OpenNotebook_Pages`:** 12 nodes — `OUTPUT_MATERIAL`,
  `BSDF_PRINCIPLED` (Base Color linked from `MIX_RGB`, Roughness linked from `MAP_RANGE`,
  Specular IOR Level 0.5, Metallic 0, Coat 0), `UVMAP` (`OpenNotebookUV`), `TEX_IMAGE`
  (`TEX_OpenNotebook_Photosynthesis`, sRGB, Cubic, EXTEND), `SEPXYZ` + `GREATER_THAN` +
  `LESS_THAN` + `MULTIPLY` → `MIX_RGB` Fac (Color1 cream (0.886, 0.869, 0.764), Color2
  image Color) → Base Color, and `LD_RoughCoord` (TEX_COORD Object) → `LD_RoughNoise`
  (TEX_NOISE scale 22, detail 2) → `LD_RoughMap` (MAP_RANGE 0.35–0.65 → 0.70–0.82) →
  Roughness. No Bump node (28 Bump nodes at Stage 15; 27 since Stage 18); 5 users (the five open textbooks).
  Status: **PASS**.
- **Stage-16 book-label materials `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}`:** 7 nodes
  each — `OUTPUT_MATERIAL`, `BSDF_PRINCIPLED` (Base Color linked from `TEX_IMAGE`, Roughness
  linked from `MAP_RANGE`, Specular IOR Level 0.5, Metallic 0, Coat 0), `UVMAP`
  (`uv_map = LabelUV`), `TEX_IMAGE` (sRGB, Cubic, EXTEND; `TEX_BookLabel_*`), `TEX_COORD`
  (Object), `TEX_NOISE` (scale 22, detail 2) → `MAP_RANGE` (0.35–0.65 → 0.58–0.74) →
  Roughness. No Bump node (28 Bump nodes at Stage 16; 27 since Stage 18); 2 users each (bookcase + right-shelf
  book meshes). Status: **PASS**.
- **Stage-17 note:** no material, node graph, image or texture link changed; only the
  `WoodUV` layer on 7 rebuilt meshes was restored (see §4 Stage-17 subsection). Status:
  **PASS**.
- **Stage-18 wall note:** `M_ENV_Plaster_Wall` (only material changed) is now image-driven:
  11 nodes — `UVMAP` (`WallUV`) → `MAPPING` (scale 1/3.0) → `TEX_IMAGE` Color
  (`TEX_Wall_BeigeWall001_Color`, sRGB, Linear, Repeat) → `HUE_SAT` (0.84 / 1.34) → `MIX`
  (multiply 1.00, 1.02, 1.08) → Base Color; `TEX_IMAGE` Normal (`TEX_Wall_BeigeWall001_Normal`,
  Non-Color) → `NORMAL_MAP` (tangent, `WallUV`, 0.55) → Normal; `TEX_IMAGE` Roughness
  (`TEX_Wall_BeigeWall001_Roughness`, Non-Color) → `MAP_RANGE` (0.43–0.90 → 0.62–0.90) →
  Roughness; Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat 0, Coat Roughness 0.03,
  Sheen 0 unchanged; no Bump node (the old Bump is gone: total 28 → 27, max 0.0800). Material
  totals: 95 = 55 procedural + 40 image-textured; 89/94 MapRange-roughness; 0 Base Color
  violations. Status: **PASS**.
- **Cameras (27 total):** all use a 36 mm sensor, `sensor_fit = AUTO`, clip end 100 m and
  DOF focused on their aim target. `CAM_Main` remains the active scene camera — **Stage 12:
  16 mm**, location **(3.75, −2.75, 2.05)** in the back-right corner, aim (−2.90, 2.20,
  1.05), rotation X/Z 83.12° / 53.34°, f/5.6 @ **8.350 m**, clip start 0.08 — a wide
  whole-room view (Stages 9–11: 35 mm at (0, −2.95, 1.50) → (0, 3.25, 1.55); Stage 8: 20 mm
  at the back-right corner). **All 27 cameras** have `show_passepartout = True` and
  `passepartout_alpha = 1.0` (Stage 13; viewport-only), and the scene-level final render
  settings are 1920 × 1080 @ 100 % PNG RGB with Cycles `samples = 50` (Stage 14), shared by
  every camera.
  The **26 feature cameras** live in `CAMS_Feature`:
  - the 11 original cameras (unchanged specs, see table in README);
  - **`CAM_Door`** — 24 mm, location (2.20, −0.50, 1.30), aim (4.15, 2.15, 1.30), rotation
    X/Z 90.00° / −36.35°, DOF f/6.3 @ 3.29 m, clip 0.08–100. Its view covers the whole
    corner door casing, both right-wall posters, the hallway daylight window through the
    glass, basketball and wastebasket, with no foreground desk/chair occluding the door.
  - **`CAM_Bookcase`** — 29 mm, location (−2.85, 0.45, 1.50), aim (−3.30, −3.08, 1.15),
    rotation X/Z 84.38° / 172.74°, DOF f/6.3 @ 3.58 m, clip 0.08–100. Frames the full
    walnut back-wall bookcase (crown to floor), its 8 book compartments, cabinet doors and
    crown with neighboring desk/windows for context.
  - **`CAM_WallShelves`** — 27 mm, location (1.55, −1.45, 1.58), aim (4.12, −1.40, 1.74),
    rotation X/Z 93.56° / −88.89°, DOF f/6.3 @ 2.58 m, clip 0.08–100. Frames the complete
    oak right-sidewall shelf unit with all 6 book bays.
  - **`CAM_WorldMap`** — 36 mm, location (1.85, 0.20, 1.62), aim (4.15, 0.48, 1.75),
    rotation X/Z 93.21° / −83.06°, DOF f/6.3 @ 2.32 m, clip 0.08–100. Frames the complete
    framed world map on the right wall, with the corner door casing on the left and the
    shelf books on the right.
  - **`CAM_BackWallQuote`** — 40 mm, location (0.35, −0.35, 1.60), aim (0.00, −3.25, 1.74),
    rotation X/Z 92.74° / 173.12°, DOF f/6.3 @ 2.924 m, clip 0.08–100. Frames the complete
    framed Einstein quote poster centred on the back wall, with blank plaster around it
    (no desk or furniture occluding the poster).
  - **`CAM_TeacherDeskProps`** — 34 mm, location (−1.80, 1.30, 1.56), aim (−3.42, 2.28,
    0.775), rotation X/Z 67.48° / 58.83°, DOF f/5.6 @ 2.05 m, clip 0.08–100. Frames the
    whole dressed teacher-desk top from the front-right, showing all 15 props together.
  - **`CAM_TeacherDeskBooksPencil`** (Stage 11) — 50 mm, location (−2.50, 1.54, 1.11), aim
    (−3.70, 2.165, 0.750), rotation X/Z 75.10° / 62.49°, DOF f/6.3 @ 1.4001 m, clip 0.05–100.
    Close-up of the three textbooks ("Planet Bound", "Earth Expanded", "Man in Space"),
    spiral notebook, loose pen and loose yellow pencil on the walnut teacher desk top in
    window light; red blotter notebook at right; only the eraser tip of the blotter pencil
    touches the far-right frame edge.
  - **`CAM_ClassroomDetails`** — 30 mm, location (0.95, −0.45, 1.52), aim (3.75, −2.95,
    0.95), rotation X/Z 81.37° / −131.76°, DOF f/6.3 @ 3.80 m (3.797), clip 0.08–100.
    Frames the back-right room-hardware corner: floor-standing AC cabinet, coat-hook cubby
    rail on the back wall and the wall outlets (the right-wall outlet is in view; the
    back-wall outlet sits at the frame edge behind the desk row; plus part of the wall
    shelves).
  - **`CAM_WallOutlets`** — 45 mm, location (−3.42, 0.755, 0.68), aim (−4.25, 0.755, 0.29),
    rotation X/Z 64.83° / 90.00°, DOF f/5.6 @ 0.92 m (0.917), clip 0.05–100. Close-up of
    the duplex wall outlet on the left wall under window 3, with the top of the oak
    baseboard trim and the floor seam along the bottom of the frame.
  - **`CAM_ACUnit`** — 34 mm, location (2.95, −1.88, 0.70), aim (4.08, −2.83, 0.31),
    rotation X/Z 75.20° / −130.05°, DOF f/5.6 @ 1.53 m (1.527), clip 0.08–100. Frames the
    full floor-standing AC cabinet in the back-right corner (plinth with floor/baseboard
    context fully inside frame, louvers, top grille, control bezel/LED).
  - **`CAM_LightSwitch`** — 45 mm, location (3.05, 0.55, 1.35), aim (4.25, 1.20, 1.20),
    rotation X/Z 83.73° / −61.56°, DOF f/5.6 @ 1.37 m (1.373), clip 0.05–100. Shows the
    rocker switch plate on the right wall between the world-map frame edge (left) and the
    corner door casing (right).
  - **`CAM_BaseboardTrim`** — 35 mm, location (−3.45, −0.55, 0.34), aim (−4.25, 0.45, 0.10),
    rotation X/Z 79.39° / 38.66°, DOF f/5.6 @ 1.30 m (1.303), clip 0.05–100. Low view along
    the left wall: oak trim infill under window 3 meeting the pier baseboards, the floor
    seam and the outlet above.
  - **`CAM_FireExtinguisher`** — 40 mm, location (3.75, 2.02, 1.02), aim (4.04, 3.20, 0.96),
    rotation X/Z 87.17° / −13.81°, DOF f/6.3 @ 1.22 m (1.217), clip 0.08–100. Near-frontal
    (≈14° off the wall normal) view of the front-wall right section: the red cylinder
    wrapped in the full textured WET CHEMICAL sign label (all rows read upright and
    un-mirrored) plus valve, gauge, handles, hose, nozzle and bracket.
  - **`CAM_CoatHooks`** — 40 mm, location (2.55, −2.05, 1.62), aim (2.85, −3.25, 1.72),
    rotation X/Z 94.62° / −165.96°, DOF f/5.6 @ 1.24 m (1.241), clip 0.08–100. Oak cubby
    rail with its shelf lip and five steel double hooks on the back wall right section.
  - **`CAM_PowerStrip`** — 34 mm, location (−1.75, 2.45, 0.55), aim (−2.42, 3.20, 0.19),
    rotation X/Z 70.30° / 41.78°, DOF f/6.3 @ 1.07 m (1.068), clip 0.08–100. Floor surge
    strip beside the teacher desk with the curved cable rising past the baseboard to the
    plug in the teacher-area front-wall outlet.
  - Previews: `renders/previews/feature_cameras/CAM_Door.png`, `CAM_Bookcase.png`,
    `CAM_WallShelves.png`, `CAM_WorldMap.png`, `CAM_BackWallQuote.png`,
    `CAM_TeacherDeskProps.png`, `CAM_TeacherDeskBooksPencil.png`, `CAM_ClassroomDetails.png`
    and the seven hardware item previews `CAM_WallOutlets.png`, `CAM_ACUnit.png`,
    `CAM_LightSwitch.png`, `CAM_BaseboardTrim.png`, `CAM_FireExtinguisher.png`,
    `CAM_CoatHooks.png`, `CAM_PowerStrip.png` are 640 × 360 renders from the actual saved
    camera objects in the Stage-11 Cycles wood look (50 samples); the refreshed 5 × 6
    `_contact_sheet.png` labels all 26. The overview previews in
    `renders/previews/bookshelves/`, `backwall_quote/`, `blackboard/`, `teacher_desk_props/`
    and `classroom_details/` (`bookcase_backwall.png`, `shelf_rightwall.png`,
    `world_map_rightwall.png`, `quote_backwall.png`, `blackboard_chalkboard.png`,
    `desk_props_overview.png`, `desk_props_desk_wide.png`, `details_corner_overview.png`
    plus `details_ac_unit.png`, `details_coat_hooks.png`, `details_light_switch.png`,
    `details_fire_extinguisher.png`, `details_teacher_outlet_powerstrip.png`,
    `details_baseboards_outlet.png`) are also rendered directly from the saved
    `CAM_Bookcase` / `CAM_WallShelves` / `CAM_WorldMap` / `CAM_BackWallQuote` /
    `CAM_Blackboard` / `CAM_TeacherDeskProps` / `CAM_TeacherDesk` / `CAM_ClassroomDetails` /
    `CAM_ACUnit` / `CAM_CoatHooks` / `CAM_LightSwitch` / `CAM_FireExtinguisher` /
    `CAM_PowerStrip` / `CAM_BaseboardTrim` cameras at 1280 × 720, not from temporary
    cameras. `CAM_Main` remains the active camera and all camera datablocks are unique
    (no orphans). Status: **PASS**.

## 7. Renders and previews

All render files live inside `renders/`. Final stills and camera renders (Cycles, **max 50 samples** + OIDN, GPU, Stage 18 refresh):

| File | Settings | Status |
|---|---|---|
| `renders/main_camera_1920x1080.png` | `CAM_Main` (**Stage-12 16 mm back-right-corner wide view**), CYCLES scene settings (**max 50 samples** + OIDN, Stage 18), 1920 × 1080 PNG RGB, **2,740,610 B** | PASS — whole classroom in golden-hour Cycles light: 4K painted-plaster walls on all four sides, Einstein quote + walnut bookcase with visible walnut grain at left, four left windows with bright HDRI sky, teacher desk/chair, all 16 student desks + chairs, photosynthesis chalkboard + clock + science posters, solar-system mobile, pendant lamps, dark beams, worn oak floor with sun patches, wastebasket at lower right, Stage-15 notebook spread on the five open student books, Stage-16 printed labels on the shelf books, Stage-17 wood grain on the bookcase; no clipping, no blown plaster; rectilinear 16 mm edge stretch visible on the left/right walls and outer posters as expected |
| `renders/teacher_desk_corner_1920x1080.png` | Temporary 24 mm camera at (0.35, 0.35, 1.62) aimed at (−3.15, 2.45, 0.95); removed after rendering; CYCLES (max 50 samples + OIDN, Stage 18), **2,749,047 B** | PASS — plaster-textured corner walls, walnut teacher desk/chair with props sun-warmed from the left windows, grained oak-veneer window joinery, the left poster pair (Periodic Table + Planets) in their dark-wood frames, power strip/outlet and the rebuilt cable looping into the strip's left end, windows with HDRI sky and dust motes; no clipping or floating props |

Both final stills and all 27 camera renders were re-rendered in Stage 18 with the 4K plaster
walls, at **50 maximum samples** + OpenImageDenoise on the OptiX GPU (run concurrently with
clean-room test19). `08_render_stills.py` took 18.2 s for the two stills:
`main_camera_1920x1080.png` = **2,740,610 B** (16 mm corner-wide `CAM_Main` view —
plaster walls, notebook spread on the five open books, printed labels and grained walnut
bookcase) and `teacher_desk_corner_1920x1080.png` = **2,749,047 B** (temporary 24 mm
corner camera, plaster walls + rebuilt strip/cable visible). `33_render_all_cameras_1080p.py`
took 319.9 s for the 27 camera PNGs (table below; `CAM_BackWallQuote.png` /
`CAM_Door.png` / `CAM_Blackboard.png` show the plaster walls, `CAM_Bookcase.png` /
`CAM_WallShelves.png` the labels and walnut/oak grain, `CAM_PowerStrip.png` the rebuilt
cable). Stage-17 sizes before the wall pass: 2,740,818 B / 2,656,461 B (stills; 18.0 s) and
59,107,140 B (27 cameras, 169.6 s); Stage 15: 2,740,875 B / 2,656,509 B and 59,034,455 B
(192.9 s); Stage 14: 2,733,969 B / 2,656,663 B and 58,905,765 B (170.9 s). `08` enables
OptiX/CUDA in-process for clean rebuilds, removes its temporary camera afterwards (no `TMP_*`
objects remain) and restores `CAM_Main` as the active camera. The right-wall doors/shelves/
world map, AC unit and coat-hook rail sit behind/below the corner `CAM_Main` and appear in
their dedicated feature-camera renders/previews.

### All-camera 1080p renders (`renders/cameras_1080p/`, script 33; refreshed in Stage 18)

| Files | What was checked | Status |
|---|---|---|
| `CAM_Main.png` (16 mm) | Saved active camera `CAM_Main`, 1920 × 1080 PNG RGB, Cycles max 50 samples + OIDN, 2,741,005 B | PASS — the corner-wide whole-room view (same framing as `main_camera_1920x1080.png`), with the 4K plaster walls, notebook spread on the student books, printed labels and grained bookcase, clean, no clipping artifacts |
| 26 feature-camera PNGs: `CAM_ACUnit`, `CAM_BackWallQuote`, `CAM_BaseboardTrim`, `CAM_Blackboard`, `CAM_BlackboardDetail`, `CAM_Book`, `CAM_Bookcase`, `CAM_ClassroomDetails`, `CAM_Clock`, `CAM_CoatHooks`, `CAM_DeskRow`, `CAM_Door`, `CAM_FireExtinguisher`, `CAM_LampDetail`, `CAM_Lamps`, `CAM_LightSwitch`, `CAM_PowerStrip`, `CAM_StudentDesks`, `CAM_TeacherDesk`, `CAM_TeacherDeskBooksPencil`, `CAM_TeacherDeskDetail`, `CAM_TeacherDeskProps`, `CAM_WallOutlets`, `CAM_WallShelves`, `CAM_Windows`, `CAM_WorldMap` | 1920 × 1080 PNG RGB, Cycles max 50 samples + OIDN, 1,831,139 B (`CAM_CoatHooks.png`) – 2,741,005 B (`CAM_Main.png`), total 60,713,539 B with `CAM_Main.png` | PASS — all 27 open as valid 1920 × 1080 RGB PNGs, mean brightness 37.8–136.1 (none blank); `CAM_BackWallQuote.png` / `CAM_Door.png` / `CAM_Blackboard.png` / `CAM_TeacherDesk.png` show the 4K painted-plaster walls; `CAM_Book.png` shows the open-notebook spread; `CAM_Bookcase.png` / `CAM_WallShelves.png` show the antique printed spine labels and the Stage-17 walnut / oak grain; `CAM_PowerStrip.png` shows the rebuilt cable entering the strip's left-end collar without crossing the body |
| `_contact_sheet.png` | Labelled 6 × 5 grid of the 27 renders, 2880 × 1460, 4,453,577 B (PIL, outside Blender) | PASS — all 27 labels legible; 3 spare cells in the last row; folder = 28 PNGs / 65,167,116 B |



### Stage-9 lookdev previews (Cycles, 96 samples, 1280 × 720, script 27)

| Files | What was checked | Status |
|---|---|---|
| `renders/previews/lookdev_cycles/lookdev_main_cam.png` | From saved `CAM_Main` (Stage-12 16 mm back-right-corner wide view of the whole classroom) | PASS — whole room in golden-hour light: windows, teacher desk, 16 desks, chalkboard + clock, solar mobile, bookcase, Einstein poster, pendant lamps, beams, oak floor; chalkboard/photosynthesis art legible, subtle dust specks, clean AgX exposure |
| `renders/previews/lookdev_cycles/lookdev_golden_hour_wide.png` | Temp 24 mm camera (3.55, 2.55, 1.58) → (−3.2, −0.8, 1.20) | PASS — whole-room golden-hour rake: HDRI sky in all four windows, warm sun patches across the desk grid and oak floor, solar mobile, Einstein poster and back-wall bookcase |
| `renders/previews/lookdev_cycles/lookdev_windows_sky.png` | Temp 28 mm camera (2.2, −2.3, 1.55) → (−4.25, 0.3, 1.55) | PASS — four left-wall windows with HDRI sky, light patches on floor/desks, teacher desk, wall outlets/trim, bookshelves; glass is bright without darkening the room |
| `renders/previews/lookdev_cycles/lookdev_sun_shafts_desks.png` | Temp 24 mm camera (2.90, 2.10, 1.55) → (−2.6, −1.2, 1.15) | PASS — golden-hour shafts across the desk grid and floor, solar mobile overhead, back-wall Einstein poster and bookcase; warm/cool balance reads cleanly |
| `renders/previews/lookdev_cycles/lookdev_dust_motes_backlit.png` | Temp 45 mm camera (−0.5, 0.75, 1.32) → (−4.25, 0.15, 2.05) | PASS — backlit dust motes as small bright specks, haze glow near the windows, bright HDRI sky / circumsolar glare in the upper window (the 40.8° disc itself sits above the interior sightline); glass highlights no artifacts |
| `renders/previews/lookdev_cycles/lookdev_glass_window_closeup.png` | Temp 40 mm camera (−2.55, 0.755, 1.50) → (−4.55, 0.755, 1.85) | PASS — Cycles transmission glass + transparent-shadow mix: mullions crisp, bright HDRI sky / circumsolar glow, dust motes, no black glass |
| `renders/previews/lookdev_cycles/lookdev_teacher_desk_props.png` | From saved `CAM_TeacherDeskProps` (34 mm) | PASS — sun-warmed desk top, wood grain/leather/textbook covers/mug/sunglasses/pen cup; dust specks in the light; polished PBR materials read well |
| `renders/previews/lookdev_cycles/_lookdev_cycles_contact_sheet.png` | Labelled 2 × 4 contact sheet of the seven lookdev previews (one spare cell) | PASS |

### Stage-10 wood PBR previews (Cycles, 96 samples, 1280 × 720, script 29)

| Files | What was checked | Status |
|---|---|---|
| `renders/previews/wood_pbr/wood_main_cam.png` | From saved `CAM_Main` (Stage-12 16 mm corner-wide view) | PASS — whole classroom with oak plank floor, teak student desk tops/chairs, oak window joinery, dark beams, walnut bookcase, dark frames and oak-veneer poster frames reading clearly at room scale |
| `renders/previews/wood_pbr/wood_floor_desks.png` | Temp 28 mm camera (2.6, −2.2, 1.35) → (−1.2, 0.8, 0.55) | PASS — worn oak plank floor (glossy worn varnish, planks run along X), teak student desk tops/chairs with visible grain, oak window joinery |
| `renders/previews/wood_pbr/wood_windows_beams.png` | Temp 24 mm camera (2.3, 0.2, 1.55) → (−4.25, 0.1, 1.9) | PASS — golden-oak window sashes/casings with grain along each member, dark-wood ceiling beams with lengthwise grain, walnut bookcase, oak wall shelf |
| `renders/previews/wood_pbr/wood_teacher_desk.png` | Temp 24 mm camera (0.35, 0.35, 1.62) → (−3.15, 2.45, 0.95) | PASS — walnut teacher desk/chair, honey-oak window joinery, teak student desks, floor |
| `renders/previews/wood_pbr/wood_door_corner.png` | Temp 24 mm camera (−1.8, 1.9, 1.5) → (4.25, 2.15, 1.25) | PASS — oak-veneer glazed doors/frame with stile/rail grain, walnut bookcase, dark baseboards and picture frames, oak floor |
| `renders/previews/wood_pbr/wood_bookcase_shelves.png` | Temp 24 mm camera (0.9, 0.4, 1.5) → (−3.3, −3.0, 1.15) | PASS — walnut bookcase with vertical grain on side panels and horizontal grain on shelves, dark Einstein frame, oak windows, teak chair backs |
| `renders/previews/wood_pbr/wood_poster_frame_atoms.png` | Temp 45 mm camera (1.55, 2.45, 1.85) → (2.59, 3.23, 1.84) | PASS — close-up of the dark-wood Atoms poster frame: grain follows every bar, bevels clean, print unaffected |
| `renders/previews/wood_pbr/wood_apple_pencils.png` | Temp 45 mm camera (−2.15, 1.85, 0.98) → (−2.90, 2.14, 0.80) | PASS — teak wooden apple with coherent grain, golden-oak pencils, walnut desk top with grain and sheen, sticky notes/mug unaffected |
| `renders/previews/wood_pbr/wood_frame_worldmap.png` | From saved `CAM_WorldMap` (36 mm) | PASS — world map in its dark-wood frame (grain along each bar), oak-veneer door casing at left, oak wall shelf at right |
| `renders/previews/wood_pbr/_wood_pbr_contact_sheet.png` | Labelled 3 × 3 contact sheet of the nine wood previews | PASS |

### Stage-11 camera preview (Cycles, 640 × 360, script 21)

| Files | What was checked | Status |
|---|---|---|
| `renders/previews/feature_cameras/CAM_TeacherDeskBooksPencil.png` | Saved camera `CAM_TeacherDeskBooksPencil` (50 mm, 640 × 360, 50 samples) | PASS — the three textbooks ("Planet Bound", "Earth Expanded", "Man in Space"), spiral notebook, loose pen and loose yellow pencil are all fully in frame and readable, warm window light from the left, walnut grain/sheen visible, focus on the books/pencil group, tiny eraser tip of the blotter pencil at the far-right edge only |
| `renders/previews/feature_cameras/_contact_sheet.png` | Labelled **5 × 6** contact sheet of all 26 feature-camera previews (2560 × 1728) | PASS — 26 previews incl. `CAM_TeacherDeskBooksPencil`, all labels legible |

### Earlier-stage previews (re-rendered in the Stage-10 Cycles wood look, feature cameras / back-wall quote / blackboard again in Stage 11/12, all except the historical wastebasket checks in Stage 15/16/17, and again in Stage 18)

| Files | What was checked | Status |
|---|---|---|
| `renders/previews/feature_cameras/CAM_*.png` (**26**, incl. `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`, `CAM_BackWallQuote`, `CAM_TeacherDeskProps`, **`CAM_TeacherDeskBooksPencil`**, `CAM_ClassroomDetails` and the 7 hardware cameras) + `_contact_sheet.png` | 11 original feature cameras + door, bookcase, wall shelves, world map, back-wall quote, teacher-desk props, the Stage-11 books + pencil close-up, hardware overview and per-item hardware cameras, each rendered from the actual saved camera | PASS — all 26 render in the golden-hour Cycles wood look; sheet **5 × 6** labelled; back-right hardware views (AC unit, coat hooks) are moodier but readable; `CAM_Clock`, `CAM_Blackboard`, `CAM_Windows`, `CAM_Door`, `CAM_TeacherDeskBooksPencil` etc. read correctly in the lighting |
| `renders/previews/wastebasket/bin_preview*.png` (3, 1152 × 648, EEVEE from Stage 1) | Wastebasket before/after + high-angle wad check | PASS (historical) — not re-rendered |
| `renders/previews/posters/*.png` (4) + `_poster_contact_sheet.png` | Poster pairs, wood-grain/print close-up, whole front wall | PASS — posters upright/uncropped, wood frames and prints read in the warm light |
| `renders/previews/doors_solar/*.png` (6) + `_door_solar_contact_sheet.png` | Corner doors wide/close-up, basketball, solar system full/inner/outer | PASS — door glazing + hall daylight, brass levers, basketball, solar globes intact under the new HDRI world |
| `renders/previews/bookshelves/*.png` (6) + `_bookshelves_contact_sheet.png` | Bookcase + detail, wall shelves + detail, world map + detail | PASS — 8 compartments/6 bays filled, spine labels and map print sharp; Stage-17 refresh shows walnut grain on the bookcase panels/doors and oak grain on the right-wall shelf boards (also visible beside the world map); the world-map detail stays readable under the warm light |
| `renders/previews/backwall_quote/*.png` (3) + `_backwall_quote_contact_sheet.png` | Back-wall quote from saved `CAM_BackWallQuote`, close-up, wide context | PASS — poster text/portrait crisp and un-mirrored, centred on the back wall; softer lighting |
| `renders/previews/blackboard/*.png` (4) + `_blackboard_contact_sheet.png` | Chalkboard from saved `CAM_Blackboard` / `CAM_BlackboardDetail`, main view from the Stage-12 16 mm corner-wide `CAM_Main` (whole room with the board in view), diagram close-up | PASS — photosynthesis diagram fully legible in the close-ups under Cycles; `blackboard_main_view.png` now matches the Stage-12 delivery framing (chalkboard at u 0.58–0.82 of the frame) |
| `renders/previews/teacher_desk_props/*.png` (6) + `_teacher_desk_props_contact_sheet.png` | Overview from `CAM_TeacherDeskProps`, books, notebook/writing, sunglasses, pen cup/mug, desk wide (`CAM_TeacherDesk`) | PASS — warm sunlit desk props, covers/mug/steel cup read; dust motes visible; no clipping |
| `renders/previews/classroom_details/*.png` (7) + `_classroom_details_contact_sheet.png` | 7 hardware previews rendered directly from the saved hardware cameras (AC unit, coat hooks, light switch, fire extinguisher, power strip, baseboard/outlet, corner overview) | PASS — fire extinguisher label, power strip sun patch and baseboard/outlet are crisp; the shadowed back-right corner views (AC unit, coat hooks, corner overview) are dimmer than Stage 8 but still legible |

These previews are QA aids produced during development, not final graded stills. Totals:
**91 preview PNGs** under `renders/previews/` (81 preview renders + 10 contact sheets: 9 wood
PBR + sheet, 7 lookdev + sheet, 26 feature + sheet, 3 wastebasket, 4 posters + sheet, 6
door/solar + sheet, 6 bookshelves + sheet, 3 back-wall quote + sheet, 4 blackboard + sheet,
6 teacher-desk props + sheet, 7 room-hardware + sheet), **2 delivery stills** and — added in
Stage 14 — **27 camera 1080p renders + 1 camera contact sheet** in `renders/cameras_1080p/`
= **121 rendered PNGs** under `renders/` in total. The preview folders were not re-rendered
in Stages 13–14; in Stage 15 all preview folders except the 3 historical wastebasket checks
were refreshed with the notebook texture, in Stage 16 with the printed labels + cable, and
in Stage 17 with the restored wood grain, and in **Stage 18 all of them (91 PNGs incl. the
10 rebuilt contact sheets) were refreshed again** with the 4K plaster walls via the OptiX
wrapper (scripts 12, 15, 17, 21, 23, 25, 27, 29; 275.6 s): lookdev/wood previews
are rendered at 96 samples (scripts force 96), the other preview scripts use the saved
50-sample scene setting; the three wastebasket checks remain the historical Stage-1 EEVEE
renders.

## 8. Reproducibility

A clean-room rebuild was executed outside this repository into an empty temporary folder
with headless **Blender 5.3.1** (same version as the delivered scene):

```
blender --background --factory-startup --python scripts/run_all.py -- --all
```

- Exit code 0 in **459.4 s** on the RTX 3090 (run concurrently with the Stage-18
  render pass, so both shared the GPU); the **24** build steps (01–06 + 09 + 10 + 11 +
  13 + 14 + 16 + 18 + 19 + 20 + 22 + 24 + 26 + 28 + 30 + 31 + 32 + 34 + 35), export (07),
  both Cycles stills (08) and all 27 camera renders (33) completed with no errors. `12`,
  `15`, `17`, `21`, `23`, `25`, `27` and `29` are separate QA-only preview scripts and are
  not needed for the rebuild (`scripts/` holds **38** top-level `.py` files: `run_all.py` +
  01–35 + the Stage-17 shared helpers `wood_uv.py` and `pbr_polish.py`, plus 5 in
  `dev_history/`). `08_render_stills.py` enabled OptiX in the background process and
  rendered both stills at the saved 50-sample setting + OIDN: **2,735,571 B** (main,
  corner-wide `CAM_Main`) and **2,743,505 B** (teacher corner) in the clean room; the
  repository has 2,740,610 B / 2,749,047 B (small noise/dither byte differences,
  same content). `33_render_all_cameras_1080p.py` rendered **27 camera PNGs** in the clean
  room (60,549,736 B total; repository 27 PNGs = 60,713,539 B) at 1920 × 1080 / max
  50 samples. The clean-room log confirms `WALL PLASTER (Stage 18): Beige Wall 001
  beige_wall_001 packed (4096 x 4096, 3.00 m tile) -> M_ENV_Plaster_Wall`, `TOTALS: 17 wall
  objects, 224 verts / 168 polys, cutter WallUV added: True`, `WALL PLASTER DONE: 17 wall
  objects textured with WallUV (back/front/right + left piers/lintels/sills + hallway
  walls)`, `WOOD UV: 127 wood meshes, 13342 faces (3240 on wood, 360 fixed-axis)`,
  `BOOK LABELS (Stage 16): 108 printed outside faces on 222 books | LabelUV layers: 2/2 |
  variants {'M_Book_Label_Barclay': 28, 'M_Book_Label_Puvill': 34, 'M_Book_Label_Petzman':
  20, 'M_Book_Label_Marbled': 26}`, `OPEN NOTEBOOK TEXTURE DONE: 5 open student notebooks
  textured, 30 top page faces assigned`, `PASSEPARTOUT done: all 27 cameras enabled with
  alpha 1.0 -> True`, `FINAL RENDER SETTINGS: 1920x1080 @ 100% ... Cycles max samples = 50`,
  `CAM_MAIN framing: 21/21 sampled subjects have geometry inside the frame`, `CAMERA RENDERS
  DONE: 27 files ... active camera restored: CAM_Main` and `STATS objects 293 / cameras 27`.
- Output manifest compared against `docs/scene_manifest.json`: **identical** statistics
  (**293 objects = 258 mesh + 8 lights + 27 cameras, 258 meshes, 226 unique meshes, 95
  materials, 8 lights, 27 cameras, 93,828 verts / 95,155 polys / 173,644 tris**), units,
  colour management (AgX / `AgX - Medium High Contrast`, exposure 0.8, gamma 1), render
  settings (`CYCLES`, 1920 × 1080 @ 100 %, samples 50), world node list (`TEX_COORD` →
  `MAPPING` → `TEX_ENVIRONMENT` → `BACKGROUND` → `OUTPUT_WORLD`; HDRI image
  `TEX_HDRI_QwantaniAfternoon` 4096 × 2048, 17,665,729 B; Mapping rotation Z 128.93°;
  Background 1.1), collection tree (31 rows incl. `ENV_Doors`, the 16 `02_Set_Dressing`
  children, `05_Atmosphere` and the 26 feature cameras), an **identical material list**
  (all 95 materials and node-type lists equal: the Stage-18 `M_ENV_Plaster_Wall` with
  `UVMAP`/`MAPPING`/`TEX_IMAGE` × 3/`HUE_SAT`/`MIX`/`NORMAL_MAP`/`MAP_RANGE`/`BSDF_PRINCIPLED`/
  `OUTPUT_MATERIAL`, the 12 Stage-10 wood graphs, Stage-15 `M_SD_OpenNotebook_Pages`, the 4
  Stage-16 `M_Book_Label_*`, teacher-desk / room-hardware materials, `M_Atmo_*`, and every
  Stage-9 PBR-polish node/level), identical camera `passepartout` blocks (27 × enabled
  true / alpha 1.0), and every object's name, type, collection, transform, modifiers,
  material slots and world bbox — **except** the 9 crumpled paper wads, whose
  dimensions/world bbox differ by at most ~4 mm between runs (bmesh icosphere vertex order
  varies, so seeded per-vertex fold/dent jitter lands on slightly different vertices). Wad
  counts, placement, bin containment and half-full depth are identical. All door parts,
  cutter, basketball, 13 solar objects, 4 bookcase/wall-shelf objects (book meshes: same
  4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176 verts/polys/tris, 16-slot material lists,
  `LabelUV`, 108 label UVs in the same 28 / 34 / 20 / 26 assignment), 222 books, all six
  framed print assemblies, the chalkboard UVs/material, the 17 wall/hallway meshes with
  identical per-face `WallUV` coordinates and `ENV_Door_Cutter` with `WallUV`, all 15
  teacher-desk props (incl. textbook wrap UVs), all 15 `Classroom_Details` objects (incl. the
  extinguisher label UVs and rebuilt `SM_PowerStrip_Cable`: origin (−2.35, 3.196, 0),
  3,728 / 3,716 / 7,352, bbox X −2.5638…−2.2000 / Y 3.0945…3.2395 / Z 0…0.3435),
  `SM_Volumetric_Domain` (8 / 6 / 12, bbox X ±4.22 / Y ±3.22 / Z 0.03–3.17),
  `SM_DustMotes` (560 motes, 6,720 / 11,200 / 11,200, identical seeded positions),
  `M_ENV_Plaster_Wall` nodes/values, all 26 feature cameras, the HDRI world, the 8 lights,
  `CAM_Main` (**Stage 12**: 16 mm, loc (3.75, −2.75, 2.05), aim (−2.90, 2.20, 1.05),
  rot X 83.12° / Z 53.34°, f/5.6, focus 8.350 m), every textbook's `OpenNotebookUV`
  layer / 4-slot material list / 6 top page faces with identical UVs, all 95 material
  signatures (nodes/names, links, unlinked input values, Bump strengths — 0 diffs vs
  repo18; Base Color violations 0; 27 Bump nodes ≤ 0.08; 89/94 MapRange-roughness) match
  exactly at manifest/material-signature level. At manifest/object level the 9 wads are the
  only differences. Pre-existing raw-mesh caveat (not a Stage-18 change): polygon array order
  can differ between the live-saved scene and a fresh rebuild, and `WoodUV`'s longest-edge
  choice can then resolve equal-length ties differently on 6 wooden meshes
  (`ENV_Door_Leaf_L/R`, `SM_Bookcase_BackWall`, `SM_Chair_Hero`, `SM_CoatHooks`,
  `SM_DeskFigurine`, `SM_Desk_Hero`) — same vertex coordinates (≤1e-7) and face sets, only
  equivalent grain-axis UV values differ. The Stage-18 `WallUV` projection has no tie-break
  and matches exactly on all 17 wall/hallway meshes + `ENV_Door_Cutter`.
- The clean-room `blend/classroom_scene18.blend` was reopened headlessly: **293 objects /
  258 meshes / 27 cameras / 95 materials / 51 `TEX_*` images** (28 sRGB incl. wall Color, 1
  HDRI, 20 wood maps + 2 wall Normal/Roughness maps = 3 wall maps overall, all wood/wall
  maps 4096 × 4096 and packed), `TEX_OpenNotebook_Photosynthesis` 2720 × 1530 packed
  299,064 B, the 4 `TEX_BookLabel_*` and 3 `TEX_Wall_BeigeWall001_*` images packed with bytes
  equal to disk, `WoodUV` on **127 meshes / 3,240 wood faces** (0 missing), `WallUV` on
  **17 wall/hallway meshes + `ENV_Door_Cutter`** (0 missing), `OpenNotebookUV` on the 5 open
  textbooks (30 faces using `M_SD_OpenNotebook_Pages`), `LabelUV` on the 2 book meshes (108
  faces using `M_Book_Label_*`), **27 Bump nodes** (0 in wood materials, none on the wall;
  max 0.0800, 0 > 0.08), all 12 wood materials with 4 image textures + linked Base Color /
  Roughness / Normal / Specular IOR Level, `M_ENV_Plaster_Wall` with 3 image textures +
  linked Base Color / Normal / Roughness, Cycles `samples = 50`, 27/27 cameras passepartout
  on / alpha 1.0, 26 feature cameras, `CAM_Main` active (16 mm corner wide), engine
  `CYCLES`.
- `blend/classroom_scene18.blend`, `blend/Classroom_Scene.blend`,
  `docs/scene_manifest.json/.md`, both 1920 × 1080 **Cycles** PNG stills and the 27 camera
  PNGs were regenerated by the same scripts (blends **228,911,890 B** in the clean-room
  folder; identical datablock counts — 293 objects / 226 meshes / 95 materials / 51 packed
  `TEX_*` images + 2 viewer images — and identical manifest statistics to the repository
  scene). The live-saved repository pair is **229,006,466 B** each (94,576 B larger from
  Blender's file layout in a scene saved repeatedly in a live session; no manifest/material/
  signature difference — only the pre-existing raw-mesh polygon-order caveat above;
  SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`;
  `Classroom_Scene.blend` is refreshed as a byte copy of `classroom_scene18.blend`). A fresh folder
  has no earlier snapshots; in this repository `classroom_scene01.blend` (4,361,551 B) …
  `classroom_scene10.blend` (218,327,300 B), `classroom_scene11.blend` (218,332,836 B, SHA-256
  `DBC61AE4…5EB9`), `classroom_scene12.blend` (218,332,836 B, `55F9B669…04CE`),
  `classroom_scene13.blend` (218,333,764 B, `0A2F57B6…3F31`), `classroom_scene14.blend`
  (218,333,764 B, `7CE4E8A3…226E`), `classroom_scene15.blend` (218,706,883 B,
  `5AF0AC8D…65B`), `classroom_scene16.blend` (221,779,070 B, `4E7289EC…61759`) and
  `classroom_scene17.blend` (221,873,171 B,
  `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0`) are kept and `07`
  never overwrites them.
- The **51 images** are packed into the clean-room blends; relative paths
  (`//../textures/<file>`, `//../textures/HDRI/classroom_env.hdr`,
  `//../textures/Wood/<id>/<file>`, `//../textures/Wall/beige_wall_001/<file>`) resolve from
  `blend/` and packed data makes the files self-contained. The books use a fixed RNG seed and
  reproduce byte-for-byte in geometry; the world-map JPEG, Einstein poster JPEG, chalkboard
  WebP, open-notebook spread WebP (299,064 B), four Wikimedia book-label scans, three
  book-cover JPEGs, wet-chemical extinguisher sign JPEG, the 4K HDRI (17,665,729 B, MD5
  `a43d4ae827832848c5bbe6234741c6d6`), the 20 wood JPGs (15 Poly Haven maps + 5 derived
  specular maps, 172,577,904 B) and the 3 wall JPGs (7,102,983 B, MD5s in `credits.md` §14)
  are embedded bit-for-bit as packed data (all 20 wood maps, the four label scans and the three
  wall maps verified MD5/bytes equal to disk). The dust-mote scatter uses the fixed seed
  20261230 and reproduces identically; `WallUV`, `OpenNotebookUV` and `LabelUV` coordinates
  are computed deterministically from vertices/constants and match between repo and clean
  room. `WoodUV` is deterministic for a given mesh, but its longest-edge tie-break follows
  polygon loop order: on 6 pre-existing rebuilt wooden meshes whose raw polygon order differs
  between live-save and clean rebuild the grain-axis UV values are equivalent but not
  byte-identical (same vertex coordinates/face sets; geometry and material signatures match).
- Earlier clean-room builds also exited `0` (all stages): Stage 17 (test18, wood-UV pass):
  469.0 s, blends 221,780,675 B, stills 2,735,410 / 2,650,845 B, 27 camera PNGs 58,906,196 B;
  Stage 16 (test17, labels + cable): 472.2 s, blends 221,780,675 B, stills 2,736,137 /
  2,652,253 B, 27 camera PNGs 58,908,185 B; Stage 15 (test16): 350.9 s, blends 218,626,019 B,
  stills 2,735,315 / 2,651,427 B, 27 camera PNGs 58,829,960 B; Stage 13/14: 285.3 s (blends
  218,252,980 B). `@blender-qa` is run once at the end of each stage (the Stage-17 audit's
  findings were fixed and re-verified; the Stage-18 report is the gate for this delivery).


## 9. Warnings and recommendations

| # | Severity | Finding | Recommendation |
|---|---|---|---|
| 1 | WARN | Third-party artwork/textures carry third-party rights: 4 science poster PNGs, world map (`world_map.jpg`, National Geographic via MapTrove), Einstein quote poster (`einstein_quote_poster.jpg`, Walmart Images), chalkboard illustration (`blackboard_photosynthesis.webp`, Higgsfield image URL), open-notebook spread, label scans, 3 teacher-desk book covers (ArtStation/J.L. Wilson Designs, PSDCovers, Beetiful Book Covers) and the "WET CHEMICAL" fire-extinguisher sign (`fire_extinguisher_wet_chemical.jpg`, lindensigns.org). The 11 Solar System Scope maps are CC BY 4.0; the Poly Haven HDRI, the five Stage-10 Poly Haven wood PBR sets (`textures/Wood/`, 20 files incl. 5 derived specular maps) and the Stage-18 Poly Haven wall plaster set (`textures/Wall/beige_wall_001/`, 3 files) are CC0. `credits.md` is the canonical ledger for all **51** files (posters §1, solar maps §2, world map §3, Einstein quote §4, chalkboard §5, book covers §6, extinguisher sign §7, HDRI §8, wood §9, open-notebook spread §11, book labels §12, wall plaster §14). | Keep `credits.md`/README credits with any redistribution (especially the CC BY 4.0 solar maps); replace poster/world-map/quote/chalkboard/book-cover/extinguisher-sign art with owned or higher-res files if large-format print is needed, and verify each third party's terms before publishing. |
| 2 | INFO | HDRI licence/credit: `textures/HDRI/classroom_env.hdr` ("Qwantani Afternoon (Pure Sky)", Greg Zaal & Jarod Guest, Poly Haven) is **CC0 1.0** — no attribution required; credited in `credits.md` §8, README License/Credits and image custom properties. | None required; keep the credit as good practice. |
| 3 | WARN | Doors are static closed leaves in a Boolean-cut opening: no rig/constraints; opening depends on hidden `ENV_Door_Cutter` + its two `Doors_Opening` modifiers. The hallway is a small unlit diorama lit visually by its emissive daylight panel; the Stage-9 haze cube stops at the room shell and does not fill the hallway. | Add an armature/rotation rig if the doors must open, keep the cutter when editing the wall, and build a real corridor if seen through opened doors. |
| 4 | WARN | Solar-system mobile is static (no orbit/rotation), sizes/distances are compressed/exaggerated for readability (not true scale); the glowing Sun uses emission only (no cast light). | Add a slow rotation/orbit animation or a point light at the Sun for an illuminated orrery; scale radii for scientific accuracy. |
| 5 | WARN | The bookcase and wall shelves are static furniture (no rigged doors, shelves or physics). The 222 books are stylized box-built hardbacks with gold bands plus, on 108 books, the Stage-16 printed antique label faces (the other 114 have no label box); titles/designs are bitmap textures, not text objects, spines/pages stay straight boxes without curved edges, and each shelf unit is merged into one mesh — not individually selectable. | Acceptable as classroom set dressing; edit `16_bookshelves.py` (seed 20261230) for different fills/labels, or split/rig individual books if close-up typography or interaction is needed. |
| 6 | WARN | Pendant light fixtures are static emissive meshes in `02_Set_Dressing` (`SD_PendantLights`), not light objects; they do not cast light or shadows. The Stage-9 rig's 8 lights do the lighting. | Add small point/area lights inside the shades if they should illuminate. |
| 7 | INFO | Cycles renders depend on a GPU for good iteration speed: on the RTX 3090 (OptiX) the two 1920 × 1080 stills take ≈18.2 s at 50 samples (OIDN; Stage 17: 18.0 s; Stage 16: 17.9 s; Stage 15: 18.2 s; Stage 14: 17.5 s; Stage 12: 46.9 s at 192 samples), all 27 cameras at 1920 × 1080 / 50 samples take 319.9 s (Stage 17: 169.6 s; Stage 16: 190.4 s; Stage 15: 192.9 s; Stage 14: 170.9 s), the Stage-18 preview refresh (8 scripts incl. the 96-sample lookdev/wood previews) took 275.6 s via the wrapper that enables OptiX in-process, and the full Stage-18 clean-room rebuild (24 build steps + save + 2 stills + 27 camera renders, run concurrently with the Stage-18 render pass) took 459.4 s (Stage-17 clean room: 469.0 s; Stage-16 clean room: 472.2 s; Stage-15 clean room: 350.9 s; Stage-14: 285.3 s / 22 steps; Stage 13: 59.6 s; Stage 12 without camera renders: 60.8 s); 1280 × 720 / 96-sample previews take ≈6–10 s each on GPU. Note: a fresh headless Blender process starts with no Cycles compute device selected (`prefs.compute_device_type = NONE`), so preview scripts that do not enable OptiX/CUDA themselves run on CPU — the first run of `29_render_wood_previews.py` (before its in-process GPU helper was added) took 514 s for 9 previews on CPU, and preview refreshes are run through a small wrapper that enables OptiX in-process (`08`, `29` and `33` now do this themselves; `12/15/17/21/23/25/27` rely on the environment). | Keep OptiX/CUDA enabled when re-rendering stills or previews (or wrap preview scripts as `08`/`29` do); use lower `cycles.samples` for quick drafts. |
| 8 | INFO | Two sun angles: the HDRI's own sun disc sits at ≈40.8° elevation (source u 0.6002, v 0.7268) while `LGT_Key_Sun` rakes in at 20° elevation (azimuth aligned at 195° via Mapping rot Z 128.93°). What shows at the top of the left windows from interior views is the HDRI's bright sky / circumsolar glow (window-top sightlines cap visible elevation at ≈ 24–34°, just under the 40.8° disc), and the HDRI adds direct light through the panes; the key light motivates the lower golden-hour shadows. | If a single physically consistent sun angle is needed, either pick an HDRI with a lower sun or raise `LGT_Key_Sun` elevation to ≈41° and re-tune fills; current look is intentionally hybrid. |
| 9 | INFO | Volumetric haze is a static bounded cube (`SM_Volumetric_Domain`, density 0.005 at the top of the requested 0.003–0.005 range, anisotropy 0.65, warm tint), material with Volume output only (no surface). No animation or turbulence; it slightly veils far surfaces, though the chalkboard stays crisp. The haze exists only inside the room shell (not in the exterior hallway box). | Lower `VOL_DENSITY` to ~0.003 for a fainter effect, or add noise-driven density/velocity if animated fog is wanted. |
| 10 | INFO | Dust motes (`SM_DustMotes`) are a static merged mesh of 560 low-poly icosahedra (12 verts / 20 tris each; 6,720 verts / 11,200 tris; nominal radius 0.0015–0.0030 m before 0.80–1.20 per-axis jitter — measured vertex circumradii 1.33–3.49 mm, mean 2.39 mm, 68/560 slightly over 3.0 mm) seeded inside the left-window sun shafts — not a live particle system; no drifting or turbulence. They are non-emissive (`M_Atmo_DustMote` transmission 0.25, emission 0) and read as small bright specks mainly where backlit; some are dim or invisible in shadowed regions. | Acceptable as static atmosphere; convert to a Geometry Nodes/particle scatter with slow noise drift if animated dust is needed. |
| 11 | INFO | Stage-9 PBR polish is procedural and now applies to the non-wood materials: 39 Bump nodes capped at 0.08 (20 materials reduced from 0.10–0.30), unlinked Base Colors clamped to 0.04–0.85 (14 existing materials clamped; `M_ENV_Glass_Window` rebuilt within range and `M_Atmo_DustMote` authored within range; image textures keep their artwork whites/darks), 66 flat-roughness materials vary Roughness via Noise → MapRange (84/89 surface materials MapRange-driven; 4 emissive + the dust material remain flat), 11 paper/print materials gained a subtle 0.03 paper-grain bump. **Stage 10 superseded the wood part:** the 12 wooden materials no longer use procedural wood noise/Bump/MapRange-noise — they use real 4K Color/Normal/Roughness + derived Specular maps. **Stage 18 superseded the wall part:** `M_ENV_Plaster_Wall` now uses a 4K scanned Color/Normal/Roughness set (no Bump node), so **27** non-wood Bump nodes remain, all ≤ 0.08. | Fine-tune the remaining procedural cap/roughness spread in `26_lookdev_cycles_mode_d.py` if a different balance is preferred; wood look is tuned in `28_wood_pbr_textures.py` (see items 31–37). |
| 12 | INFO | `M_ENV_Glass_Window` is now a Cycles glass graph (Principled transmission 1.0 + IOR 1.45 + Light Path `Is Shadow Ray` transparent-shadow mix, roughness 0.028–0.045 via Noise→MapRange). It is tuned for Cycles; the legacy EEVEE look is superseded, and all earlier EEVEE preview renders were replaced with Cycles ones except the three Stage-1 wastebasket checks. | Use Cycles for evaluation; if EEVEE previews are needed the glass needs a separate EEVEE material setup. |
| 13 | INFO | **Superseded by Stage 12 — see item 41.** *(Stages 9–11 state:)* `CAM_Main` was 35 mm at (0.0, −2.95, 1.50) → (0.0, 3.25, 1.55) down the central aisle. It framed the chalkboard, clock, inner posters (`SM_Poster_Planets`, `SM_Poster_AtomModel`), front desk rows, sun patch and dust motes; the outer posters (`SM_Poster_PeriodicTable` left, `SM_Poster_VolcanoDiagram` right) were cropped at the frame edges, and the right-wall doors/basketball, world map, wall shelves, bookcase, back-wall Einstein poster (behind camera), teacher desk, AC unit, coat-hook rail, fire extinguisher and light switch are outside the field of view. The solar mobile and pendants sit above the frame. | Use `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`, `CAM_BackWallQuote`, `CAM_TeacherDeskProps`, `CAM_ClassroomDetails` and the seven per-item hardware cameras or `renders/previews/` for those areas; a wider interior establishing shot would need an additional camera (e.g. a 20–24 mm corner cam). |
| 14 | WARN | The golden-hour rig leaves the back-right corner (AC unit, coat-hook rail, right/back outlets) and a few edge features in soft shadow: `CeilingFill` 14 W ×2 and `WinFill` 6 W ×4 lift it modestly, but the Cycles hardware previews are darker/moodier than the Stage-8 EEVEE versions. Measured mean / p95 luminance (0–1): `details_ac_unit` 0.158 / 0.263, `details_coat_hooks` 0.172 / 0.253, `details_fire_extinguisher` 0.182 / 0.289, `details_corner_overview` 0.184 / 0.284, `details_baseboards_outlet` 0.169 / 0.279 (matching `CAM_ACUnit`, `CAM_CoatHooks`, `CAM_FireExtinguisher`, `CAM_BaseboardTrim` are similar), `shelf_detail_rightwall` 0.114 and `CAM_LampDetail` 0.144. All remain legible, and the delivery stills and lookdev set are unaffected. | QA-only exposure lift (e.g. `+0.7` to `+1.0` EV for those preview renders, not the saved scene) or a subtle local fill would brighten them; the dedicated hardware cameras already frame them cleanly. |
| 15 | INFO | 26 feature cameras (11 original + `CAM_Door` + `CAM_Bookcase` + `CAM_WallShelves` + `CAM_WorldMap` + `CAM_BackWallQuote` + `CAM_TeacherDeskProps` + `CAM_TeacherDeskBooksPencil` (Stage 11) + `CAM_ClassroomDetails` + `CAM_WallOutlets` + `CAM_ACUnit` + `CAM_LightSwitch` + `CAM_BaseboardTrim` + `CAM_FireExtinguisher` + `CAM_CoatHooks` + `CAM_PowerStrip`) are static alternates; only `CAM_Main` is active. `CAM_BlackboardDetail` deliberately crops the outermost chalk at the frame edge; `CAM_TeacherDeskBooksPencil` crops all but the eraser tip of the blotter pencil at the far-right edge. | Set `scene.camera` to a feature camera for a one-off still, or keep as guides. |
| 16 | INFO | Preview sizes/engines: **10 of the 11 preview folders were refreshed in Stage 18** (all except the 3 unchanged historical wastebasket checks) with the 4K plaster walls (91 preview PNGs total: 81 refreshed preview renders + 3 unchanged wastebasket checks + 10 refreshed contact sheets; the `wastebasket/` checks remain Stage-1 EEVEE renders at 1152 × 648) — scripts 27 (lookdev) and 29 (wood) force 96 samples; scripts 12/15/17/21/23/25 use the saved 50-sample scene setting (1280 × 720; feature cameras 640 × 360 at 50 samples). **91 preview PNGs + 2 delivery stills + 27 camera 1080p renders + 1 camera contact sheet = 121 PNGs under `renders/`.** Contact sheets are assembled separately with PIL (not part of the Blender scripts; the `cameras_1080p/_contact_sheet.png` is 6 × 5). | Promote selected views to 1920 × 1080 Cycles if needed; re-render wastebasket checks only if their old look matters. |
| 17 | INFO | All chalk sticks/eraser and door hardware are static separate or merged mesh geometry, not parented/rigged. | Parent/rig if parts need to move independently. |
| 18 | INFO | Windows glass objects have `visible_shadow = False` from earlier builds; door glass shares `M_ENV_Glass_Window`. Stage 9 adds the Light Path transparent-shadow branch inside the material, so sun/shadow rays pass through even if object flags are changed; the two mechanisms are redundant but harmless. | Keep the material graph when changing shadows; both window and door panes use the same glass. |
| 19 | INFO | No basketball existed in the earlier saved scene; the 0.24 m corner ball was added with the doors at (3.50, 2.82) as a static prop (no physics). | Acceptable as static set dressing; add rigid-body/animation only if the ball must move. |
| 20 | INFO | Each framed poster is one mesh object carrying wood + print materials; the solar maps are 2K sRGB JPGs (banding/compression only at extreme close-up, plus the tiny σ ring strip). | Split frames/prints or swap in 8K maps if hero close-ups or independent print swaps are needed. |
| 21 | INFO | The left sidewall is occupied by the four windows (only ~0.35 m piers), so no wall shelves were placed there; wall shelves are on the right sidewall and the bookcase is in the back-wall left corner. | Add narrow window-bay shelves only if covering part of the glazing/casing is acceptable. |
| 22 | INFO | `CAM_Bookcase` (29 mm), `CAM_WallShelves` (27 mm), `CAM_WorldMap` (36 mm), `CAM_BackWallQuote` (40 mm), `CAM_TeacherDeskProps` (34 mm), `CAM_ClassroomDetails` (30 mm) and the seven hardware item cameras (`CAM_WallOutlets` 45 mm, `CAM_ACUnit` 34 mm, `CAM_LightSwitch` 45 mm, `CAM_BaseboardTrim` 35 mm, `CAM_FireExtinguisher` 40 mm, `CAM_CoatHooks` 40 mm, `CAM_PowerStrip` 34 mm) are fixed saved cameras; several other close-up previews use temporary cameras and are not saved as feature cameras. | Add further feature cameras (or duplicate/edit those in `10_feature_cameras.py`) if dedicated close-up cameras are wanted. |
| 23 | INFO | The world map is a flat 2D image (2476 × 1942 JPEG) on a static single-mesh frame assembly: labels are not live text, the map cannot be panned/zoomed as a globe, and it carries third-party National Geographic/MapTrove rights. | Acceptable as framed classroom wall art; swap in a different map file via `18_world_map.py` or add a higher-resolution source for macro close-ups. |
| 24 | INFO | The Einstein quote poster is a flat 2D image (866 × 1300 JPEG, 82,514 B ≈ 1,238 px/m at the 0.6995 × 1.050 m print size) on a static single-mesh frame assembly on the back wall: text is not live/editable, no anti-glare glass, and it carries third-party Walmart Images rights. | Swap in a higher-resolution text-based poster via `19_backwall_quote.py` if extreme close-ups or editable text are needed. |
| 25 | INFO | The chalkboard's "PHOTOSYNTHESIS" art is a fixed bitmap (`blackboard_photosynthesis.webp`, 3061 × 1312) with a 1.4 % top/bottom cover crop; its UV layer covers the slate's front face only (hidden edge/back faces sample a dark patch); chalk text cannot be edited/erased in-scene. | Swap the source image or replace the material via `20_blackboard_texture.py` if different board content is wanted. |
| 26 | INFO | Teacher-desk props are static, non-rigged meshes (no physics); the three book covers are supplied 6 × 9 wrap mockups (some carry placeholder back-cover copy, "AUTHOR NAME" or an example ISBN); the pen-cup inserts lean at fixed angles in three separate Y-lanes (min ≈ 0.5 mm rim clearance, base 0.8 mm above the cup floor); the sunglasses lenses are opaque dark low-roughness (0.08) surfaces, not refractive glass; the apple leaf/stem are simple ellipsoid/tube shapes. | Acceptable as lived-in set dressing; replace covers via `22_teacher_desk_props.py` if different titles are wanted, or rig/animate individual props only if interaction is required. |
| 27 | INFO | `M_Paper_Matte`, `M_Desk_Wood` and `M_Desk_Steel` did not exist before the teacher-desk stage; they are shared materials (notebook/sticky paper, wooden apple, pen cup/clips/ferrules/coils) now with Stage-9 roughness MapRange/bump caps. | Keep them as shared materials for future desk props. |
| 28 | INFO | The 15 `Classroom_Details` objects are static, non-functional set dressing: outlets, switch and power strip have no live wiring (the plug/cable are decorative geometry ending at the strip collar); the AC has no airflow/fan/duct and its LED is emissive only; the extinguisher has no spray mechanics; the coat hooks are unloaded; the four baseboard trim infills are separate butt-jointed oak runs under the left-wall windows only (existing `ENV_Baseboard_*` runs remain elsewhere; the right-wall baseboard is hidden behind the AC plinth notch, not cut); the power strip/cable sit 4 mm in front of the front baseboard. | Acceptable as room dressing; add rigs/animation or real lights only if the hardware must function. |
| 29 | INFO | The extinguisher's "WET CHEMICAL" sign label is a 1772 × 1772 JPEG (≈ 292 px across the visible front arc for a 0.115 m-wide wrap), so the smallest red/green instruction lines are soft at close-up; the sign is mapped onto a 120° front arc (0.266 × 0.1154 m) and the steel clamp bands pass over it. It is third-party sign artwork (not MIT) — see `credits.md` §7. | Replace with a higher-resolution or vector-derived label if macro close-ups of the small print are needed; keep the §7 attribution. |
| 30 | INFO | `05_Atmosphere` objects are visible in the viewport as a wire cube and a cloud of 6,720 tiny vertices; Cycles treats the domain as pure volume (Volume output only, camera rays pass through), and `M_Atmo_DustMote` is a normal surface material on 560 tiny spheres. In EEVEE the volume domain would not render as haze. | Keep Cycles for lookdev; hide the domain from the viewport (monitor icon) if it distracts while modelling. |
| 31 | WARN | The 20 packed 4K wood JPGs add **172,577,904 B** and the 3 packed 4K wall JPGs add **7,102,983 B** to the file: `classroom_scene18.blend` = `Classroom_Scene.blend` = **229,006,466 B** (Stage 17: 221,873,171 B; Stage 16: 221,779,070 B; Stage 15: 218,706,883 B; Stage 14: 218,333,764 B; Stage 12: 218,332,836 B; Stage 10: 218,327,300 B; ≈ 5.0× the 45.3 MB Stage-9 scene; clean-room rebuild of scene18: 228,911,890 B; Stage 18 adds 7,133,295 B = 3 wall JPGs 7,102,983 B + WallUV arrays + wall material nodes; Stage 17 added 94,101 B of WoodUV arrays). Startup/texture load and memory use grow accordingly (each of the 5 wood sets has 4 × 4096 × 4096 images and the wall set 3 × 4096 × 4096 images decoded to float buffers on demand; the blend is slow to copy/upload). | Acceptable for a 4K-textured hero scene; if size matters, downscale the JPGs to 2K in `textures/Wood/` or `textures/Wall/` and re-run 28 / 35, drop the derived Specular maps (wire roughness-derived specular in-shader), or unpack/relink the maps as external files. |
| 32 | INFO | The **Specular** maps are derived from the Roughness maps (`spec = clamp(0.70 − 0.40 × roughness)`), because Poly Haven publishes Diffuse/Normal/Roughness/ARM (metal/rough), not specular maps; they feed Principled `Specular IOR Level` (0.30–0.70 range) on top of the preserved Coat layer. No AO, displacement/height, metalness or glossiness maps are wired; bump/detail comes from the Normal GL maps through tangent Normal Map nodes (strength 0.15–0.55), and the old wood Bump nodes were removed (Bump nodes 39 → 28, all non-wood ≤ 0.08). No displacement silhouette change. | Acceptable PBR metal/rough workflow; add ambientCG/Poly Haven displacement + AO or a true specular source only if close-up macro realism needs it. |
| 33 | INFO | Wood mapping is procedural UV generation, not artist UVs (since Stage 17 the projection lives in the shared `scripts/wood_uv.py` helper, imported by 28 and called by 16/24 after they rebuild wooden meshes): `WoodUV` stores per-face planar coordinates in metres with U along the face's projected **longest edge** (grain heuristic); grain follows beams, casings, stiles, rails, shelves, desk tops, chair slats/legs, frame bars and pencil shafts, but **UV seams exist at every hard edge/bevel** (no continuous wrap around rounded corners or moldings) and small end-grain faces can show cross grain. The organic wooden apple uses a fixed local-X grain axis instead of the longest-edge heuristic. Material names are historical: `M_Hero_Desk_Wood_Oak` uses **Teak Veneer**, `M_ENV_OakBeam_X/Y/Z` + `M_Frame_Wood` use **Dark Wood**, `M_ENV_OakWindow_X/Y/Z` + `M_SD_Pencil_Wood` use **Oak Veneer 01**, `M_Hero_TeacherDesk_Walnut` uses **Walnut Veneer** at a 1.05 m tile, `M_ENV_OakFloor_Worn` uses **Wooden Floor 01**. | If a larger production needs cleaner UVs, unwrap the wooden meshes manually or add per-panel UV islands; rename the materials only together with all referencing scripts/manifest if naming accuracy matters. |
| 34 | INFO | Wood colour was matched to the Stage-9 palette with per-material Hue/Saturation/Value and multiply tint on the Color texture: beams HSV 0.82/1.10 + tint (1.00, 1.22, 1.30); frames HSV 0.95/1.06 + tint (1.00, 1.12, 1.08); windows HSV 1.10/0.90; pencils HSV 0.90/1.15; floor HSV 0.94/0.97; teak desks HSV 0.97/0.98; walnut HSV 1.12/0.82; apple teak at 0.25 m tile. Warm golden-hour light + AgX still shifts the sunlit walnut/teak towards light tan in direct sun. | Adjust `sat`/`val`/`tint` in `MATERIALS` of `28_wood_pbr_textures.py` if a darker or cooler wood tone is preferred. |
| 35 | INFO | Geometry integrity and UV scope: `WoodUV` is on **127 mesh datablocks** (13,342 faces; 3,240 faces use a wooden material; 360 apple faces on the fixed axis; Stage 17 re-projected the 7 rebuilt wood meshes, 0 missing / 0 degenerate); non-wood faces on those meshes also receive unused `WoodUV` coordinates. Poster frames keep their original `UVMap` for the print and add `WoodUV` for the frame wood. Vertex positions, topology, modifiers, transforms, material slots and world bounding boxes are identical to `classroom_scene09.blend`. | None needed; ignore `WoodUV` on non-wood faces. |
| 36 | INFO | Stage-10 Poly Haven sets are CC0 1.0 (no attribution required; authors credited in `credits.md` §9, README Credits and image custom properties). 15 downloaded JPGs (155,766,418 B) + 5 derived specular JPGs (16,811,486 B) = 172,577,904 B; all 20 are packed bit-for-bit (MD5 verified against disk). | Keep `credits.md` §9 with any redistribution as good practice. |
| 37 | INFO | The 20 wood maps and their previews were added after the Stage-9 QA; the Stage-10 preview refreshes (`12/15/17/21/23/25/27`) were executed through a wrapper that enables OptiX in-process, while `29` now enables OptiX itself (the first `29` run rendered on CPU at 96 samples in 514 s and its output is the delivered `wood_pbr/` set; `08` stills rendered on GPU in 53.6 s). Preview images from CPU vs GPU Cycles can differ by tiny noise residue only. | Re-run `29` (now GPU-enabled) only if a faster, GPU-rendered preview set is wanted. |
| 38 | INFO | Stage-11 camera `CAM_TeacherDeskBooksPencil` (50 mm, loc (−2.50, 1.54, 1.11) → target (−3.70, 2.165, 0.750), rot X 75.10° / Z 62.49°, DOF f/6.3 @ 1.4001 m, clip 0.05–100) is a static alternate in `CAMS_Feature`; the framing is a tight close-up — the far-right frame edge clips all but the eraser tip of the blotter pencil, while the three textbooks, spiral notebook, loose pen and loose yellow pencil are fully in frame. Sticky notes, mug, apple, pen cup and sunglasses stay out of frame. At the 640 × 360 preview size the two direct-sun covers ("Planet Bound", "Earth Expanded") are bright/washed so their titles are only partly legible (the titles read at 1280 × 720 test renders). | Acceptable composition for a books + pencil close-up; widen to ~45 mm or shift the aim target right if the whole blotter pencil or the other props should be included, and render this feature preview at ≥ 960 × 540 (or −0.3 EV) if title legibility at preview size matters. |
| 39 | INFO | Stage 11 adds the camera by extending `10_feature_cameras.py` (26 entries) rather than a new script, so at Stage 11 the build had 19 `BUILD_SCRIPTS` and 30 `.py` files (Stage 12 adds script 30 → 20 / 31 — see item 43); a clean rebuild now produces **293 objects / 27 cameras** (scene10 and earlier snapshots keep their counts: scene10 = 292 / 26 cameras). | None needed; `10_feature_cameras.py` remains idempotent (re-running rebuilds all 26 cameras). |
| 40 | INFO | Stage-10 QA wording/provenance nits are resolved in scene11: the 5 derived `TEX_Wood_*_Specular` images no longer carry a `source_url` property (removed from the packed images and from `28_wood_pbr_textures.py`; `source_page`/`role`/`license` kept), README/QA now say `M_Desk_Wood` skips `WoodHSB`/`WoodTint` (10 nodes; 11 of 12 wood materials share the full topology), "Inherited Principled values", and the exact Coat ranges (Weight 0.0–0.22, Roughness 0.03–0.30). The `SM_Poster_WorldMap_mesh` `UVMap` storage change noted by the Stage-10 audit is value-preserving (print UVs identical in the render). | None. |
| 41 | INFO | **Stage-12 `CAM_Main`** is a 16 mm wide establishing view (36 mm sensor, HFOV ≈ 96.73°, VFOV ≈ 64.65°) at **(3.75, −2.75, 2.05)** in the back-right corner (0.50 m from the right wall, 0.50 m from the back wall, 2.05 m up), aimed at **(−2.90, 2.20, 1.05)** → rot X 83.12° / Z 53.34°, DOF f/5.6 @ 8.350 m, clip 0.08–100, active. It frames the whole room from the corner (Einstein quote + bookcase at left edge, 4 left windows, teacher desk/chair, 16 desks + chairs, chalkboard + clock, Planets/Periodic-Table/Atoms/Volcano posters, solar mobile, 3 pendants, 5 beams, oak floor, wastebasket, basketball at bottom-right corner); 21/21 sampled subjects have geometry in frame. **Not in frame:** right-wall world map, oak wall shelves, corner doors/glazing, AC unit, coat-hook rail, light switch, fire extinguisher, power strip (behind/below the camera or outside the right/front-right edge) — those remain covered by the 26 feature cameras. Edge stretch (rectilinear 16 mm) is visible on the side walls/outer posters and the chalkboard/teacher desk read small at 8–10 m. | Acceptable as a whole-room establishing main camera; for detail use the feature cameras. If edge distortion is unwanted, 18 mm from the same corner still fits the board + windows + most desks but crops the outer posters; 16 mm was chosen for maximum room coverage. |
| 42 | INFO | **Render-state correction (Stage 12):** before the Stage-11 save the live Blender session's `scene.cycles.samples` had drifted from 192 to 50 (all listed render settings matched scene10; only `denoising_use_gpu` differs — `true` here, `false` in scene10/clean-room — with no visual effect). `classroom_scene11.blend` was re-saved with `samples = 192` and its Stage-11 35 mm `CAM_Main` (same 218,332,836 B; SHA-256 changed from `156DB6E6…4812` to `DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`), and `classroom_scene12.blend` was saved with `samples = 192` and the Stage-12 camera. Both 1920 × 1080 stills were then re-rendered at 192 samples + OIDN (46.9 s; `main_camera_1920x1080.png` 2,743,115 B, `teacher_desk_corner_1920x1080.png` 2,637,073 B) — the earlier 50-sample stills (2,733,972 B / 2,657,103 B from the first, pre-correction Stage-12 render) were overwritten. | None. |
| 43 | INFO | Stage-12 build bookkeeping: `30_main_camera_corner_wide.py` is the 20th `BUILD_SCRIPTS` entry (last, after 28), so `run_all` now runs 20 build steps and `scripts/` holds 31 `.py` files (`run_all.py` + 01–30); `07` saves `classroom_scene12.blend` + `Classroom_Scene.blend` and keeps 01–11; `08`, `21`, `27`, `29` docstrings/notes updated to the Stage-12 camera. Preview refreshes after the change: `lookdev_main_cam.png`, `wood_main_cam.png`, `blackboard_main_view.png` now show the corner-wide view; the 26 feature previews, 3 quote previews and 4 blackboard previews were re-rendered too; lookdev/wood/blackboard/feature sheets rebuilt (totals unchanged: 91 preview PNGs + 2 stills = 93 PNGs). | None. |
| 44 | INFO | `CAM_Main` stills vs corner position: the camera is 0.50 m in from the right and back walls, so the right-wall world map, wall shelves and corner doors are behind/beside the lens; the AC unit and coat hooks sit directly below/behind it. The 26 feature cameras (`CAM_WorldMap`, `CAM_WallShelves`, `CAM_Door`, `CAM_ClassroomDetails`, `CAM_ACUnit`, `CAM_CoatHooks`, `CAM_LightSwitch`, `CAM_FireExtinguisher`, `CAM_PowerStrip`, …) and their previews cover those. The camera's placement check in script 30 ignores the atmospheric haze cube `SM_Volumetric_Domain`, which encloses every camera; re-running script 10 on the finished scene reports `SM_Volumetric_Domain` for every camera by design. | None. |
| 45 | INFO | **Stage-13 passepartout:** all 27 camera datablocks now have `show_passepartout = True` and `passepartout_alpha = 1.0` (scene12 had all 27 at the 0.5 default; script 31 reported 26 changed in the live session — one camera had been set to 1.0 there — and 27 changed in a clean rebuild, both ending at 27/27 = 1.0). This is a viewport-only display property (looking through a camera hides everything outside the frame); renders, camera data and the active camera are unchanged, and the manifest records `passepartout: {enabled: true, alpha: 1.0}` per camera. | None. |
| 46 | INFO | **Stage-14 final render settings are scene-level:** 1920 × 1080 @ 100 %, pixel aspect 1.0, PNG RGB 8-bit, opaque film, `scene.cycles.samples = 50` (maximum samples; adaptive sampling 0.015 / min 16, OIDN denoise, preview samples 64 unchanged); all other render settings identical to scene13. Blender camera datablocks cannot store a per-camera output resolution or sample limit, so these values apply to whichever of the 27 cameras is active — script 32 sets them once and `33_render_all_cameras_1080p.py` renders each camera under them. | Use `33_render_all_cameras_1080p.py` (or `run_all.py --render/--all`) to re-render the full 27-camera set; change 32 for a different global resolution/sample cap. |
| 47 | INFO | **Camera renders + stills (refreshed in Stage 18):** `renders/cameras_1080p/` holds 27 camera PNGs at 1920 × 1080 / max 50 samples + OIDN (60,713,539 B; 1,831,139–2,741,005 B each) plus a PIL-built 6 × 5 contact sheet (4,453,577 B) = 28 PNGs / 65,167,116 B; 319.9 s on the RTX 3090 (run concurrently with clean-room test19). All 27 open as 1920 × 1080 RGB PNGs with mean brightness 37.8–136.1 (no blanks); `CAM_BackWallQuote.png` / `CAM_Door.png` / `CAM_Blackboard.png` show the 4K plaster walls, `CAM_Book.png` the open-notebook spread, `CAM_Bookcase.png` / `CAM_WallShelves.png` / `CAM_WorldMap.png` the printed spine labels and restored wood grain, `CAM_PowerStrip.png` the rebuilt cable. Both delivery stills were re-rendered at 50 samples in 18.2 s (2,740,610 B / 2,749,047 B). At 50 samples with adaptive sampling + OIDN the dimmest close-ups (`CAM_LampDetail`, `CAM_CoatHooks`, `CAM_WallOutlets`, `CAM_FireExtinguisher`) show slightly more noise than the 192-sample lookdev previews. | Acceptable for 1080p delivery; raise `scene.cycles.samples` above 50 temporarily if cleaner dim-corner stills are needed. |
| 48 | INFO | **Stage-14 build bookkeeping:** `31_camera_passepartout.py` and `32_final_render_settings.py` are the 21st and 22nd `BUILD_SCRIPTS` entries; `33_render_all_cameras_1080p.py` is a render step run by `run_all.py --render/--all` after `08` (not in `BUILD_SCRIPTS`). `scripts/` now holds 34 `.py` files (`run_all.py` + 01–33); `07` saves `classroom_scene14.blend` + `Classroom_Scene.blend` and keeps 01–13; the manifest adds `render.cycles_samples` and per-camera `passepartout`; docstrings of `run_all.py` and `07` updated and `31`/`32`/`33` added. | None. |
| 49 | INFO | **Stage-15 texture/provenance:** `textures/open_notebook_photosynthesis.webp` (2720 × 1530 WebP, 299,064 B) was supplied in the Stage-15 brief via an `images.higgs.ai` URL (Higgsfield proxy of a generated image on `d8j0ntlcm91z4.cloudfront.net`); it is an open two-page notebook spread titled "PHOTOSYNTHESIS" (same diagram content as the chalkboard texture) and is packed as `TEX_OpenNotebook_Photosynthesis` (44th packed image). The artwork is AI-generated/third-party material, not covered by the MIT license — credited in `credits.md` §11 and README; confirm service/content terms before publication. | None required; keep the §11 credit. |
| 50 | INFO | **Stage-15 mapping design:** the 16:9 texture is fitted to the 0.31 × 0.23 m open textbook **aspect-preserving** (crop u 0.045–0.957, rows 0.050–0.955 = 2481 × 1385 px, aspect 1.7915) across the 0.292 m page width → the printed spread occupies the middle 0.1630 m of the 0.222 m page depth, with 0.0295 m cream `(0.886, 0.869, 0.764)` bands near/far matched to the texture paper (MixRGB mask on the image v range) instead of cropping the artwork or stretching the text. The crop sits inside the photographed pages' rounded corners; u runs left→right page, v toward the chalkboard (+y) so the spread reads upright from the student side; the page frame is derived per mesh from its two topmost page faces, following each book's baked yaw. Only the 5 open `SM_SD_Textbook_*` books are textured; the closed notebooks are untouched. | If full-bleed pages are preferred, change the crop / band constants in `34_open_notebook_texture.py` (crop or stretch instead of bands) and re-run 34; the texture is a fixed bitmap (not editable text). |
| 51 | INFO | **Stage-15 integrity:** the pass adds only `OpenNotebookUV` + a 4th material slot on the 5 open-textbook meshes (64 verts / 48 faces each, transforms and Bevel/WeightedNormal modifiers unchanged); 6 top page faces per book → 30 faces use `M_SD_OpenNotebook_Pages`; material count 90 → **91** (56 procedural + 35 image-textured), packed images 43 → **44**, Bump nodes stay **28** (new material has none), 12 wood materials / `WoodUV` 127 meshes unchanged; scene grows 218,333,764 → **218,706,883 B** (+373,119 B: 299,064 B WebP + material/UV data + index overhead). Scene diff vs scene14 is limited to the 5 textbook meshes, the new material and the new image; manifest stats materials = 91. | None. |
| 52 | INFO | **Stage-15 build/renders bookkeeping:** `34_open_notebook_texture.py` is the 23rd and last `BUILD_SCRIPTS` entry (after 32); `scripts/` now holds 35 `.py` files (`run_all.py` + 01–34); `07` saves `classroom_scene15.blend` + `Classroom_Scene.blend` and keeps 01–14. All outputs showing the desks were refreshed on scene15: 2 stills (`08`, 18.2 s), 27 camera renders (`33`, 192.9 s), 8 preview scripts via the OptiX wrapper (487.2 s) plus all 10 preview contact sheets and the camera contact sheet (PIL). Totals stay **121 PNGs** under `renders/` (91 previews + 2 stills + 27 camera renders + 1 camera sheet). | None. |
| 53 | INFO | **Stage-16 book-label sources/provenance:** four public-domain / CC0 historical scans found with the Chrome browser on Wikimedia Commons — `book_label_barclay.jpg` (594 × 536, 96,032 B, "Andrew Barclay bookbinding label 3", PD), `book_label_puvill.jpg` (2342 × 1215, 1,469,448 B, "Bookseller's label of Librería Puvill, Barcelona", CC0), `book_label_petzman.png` (1619 × 772, 398,157 B, "Label of A. P. Petzman bookbinding workshop", PD), `book_label_marbled.jpg` (960 × 1286, 541,283 B, 960 px thumb of "Marbled-paper-1869.jpg", PD) — downloaded unmodified, stored in `textures/`, packed as `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}` (sRGB, bytes equal disk) and credited in `credits.md` §12 and README. No attribution required; historical lettering (Russian on Petzman, Spanish on Puvill) is part of the original labels. | None required; keep the §12 credit. |
| 54 | INFO | **Stage-16 label mapping (outside face only):** of each label box only the outside +Y (room-facing) face is printed — 108 faces across 222 books (28 Barclay / 34 Puvill / 20 Petzman / 26 Marbled); the four 1 mm edges + hidden back (540 faces) keep the original plain `M_Book_Pages` / `M_Book_Cream` / `M_SD_Brass`. `LabelUV` (new layer on both book meshes) maps each label 0–1 upright (u = (x_hi − x)/(x_hi − x_lo), v = (z − z0)/(z1 − z0)), never mirrored/flipped; variants are chosen by a separate RNG stream `SEED + 16`, so the 20261230 layout and all book geometry (4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176) are unchanged. Labels are flat 1 mm sticker boxes (no curved spine wrap, no separate bevelled paper edge); label art is a fixed bitmap (not editable text) and fills the whole label face. | Acceptable; edit `16_bookshelves.py` (`LABEL_TEXTURES`) to swap/add scans or adjust weights; labels read clearly at `CAM_Bookcase`/`CAM_WallShelves`/close-up and as small coloured marks at `CAM_Main` distance. |
| 55 | INFO | **Stage-16 power-strip cable rebuild:** `SM_PowerStrip_Cable` anchor moved X −2.40 → −2.35 (plug local x −0.010, still in the outlet at world X −2.36); old 10-segment cable passed through the strip body and outlets — new cable is a 134-ring × 24-segment smooth Catmull-Rom tube (radius 0.0034 m, 3,728 / 3,716 / 7,352 verts/polys/tris vs 632 / 606 / 1,160) that drops from the plug in front of the baseboard, sweeps across the floor, loops around the strip's left end **outside the body** and enters the dark collar coaxially at local (−0.170, 0, 0.015), ending 14 mm inside the collar bore. Verified 0 centerline samples inside the strip body box (min centreline distance 0.022 m → 0.0188 m surface clearance outside the collar entry), low-Z max Y 3.2240 < baseboard 3.228, min X −2.5638 > desk edge −2.58 (0.016 m), plug max Y 3.2395 < wall 3.25; static mesh (no physics/animation); strip body/outlets unchanged; scripts 16 and 24 also ignore the Stage-9 atmosphere cube in collision checks so they can be re-run on the finished scene. | None. |
| 56 | INFO | **Stage-16 build/renders bookkeeping:** no new script — scripts `16_bookshelves.py` and `24_classroom_details.py` were updated; `BUILD_SCRIPTS` stays 23 entries, `scripts/` held 35 top-level `.py` files (40 incl. `dev_history/`); `07` saved `classroom_scene16.blend` + `Classroom_Scene.blend` and kept 01–15; manifest records 95 materials, geometry 93,828 / 95,155 / 173,644 and the new cable bbox/counts. Outputs were refreshed on scene16 (2 stills in 17.9 s, 27 camera renders in 190.4 s) and were then refreshed again in Stage 17. Totals stay **121 PNGs** under `renders/` (91 previews + 2 stills + 27 camera renders + 1 camera sheet). | None. |
| 57 | INFO | **Stage-17 root cause & fix (wood grain + polish helper):** `SM_Bookcase_BackWall` (walnut, `M_Hero_TeacherDesk_Walnut`), `SM_WallShelf_RightWall` (oak, `M_ENV_OakWindow_Y`), `SM_Baseboard_Trim_01..04` (oak, `M_ENV_OakBeam_Y`) and `SM_CoatHooks` (oak, `M_ENV_OakBeam_X`) are rebuilt from scratch by scripts 16/24. Finished-scene re-runs replaced the Stage-10 meshes with fresh ones lacking the `WoodUV` layer (scene16: 7 meshes / 216 wood faces missing), so the 4K maps sampled one texel and those surfaces rendered flat brown. Stage 17 adds `scripts/wood_uv.py` (`build_wood_uvs()`, same algorithm as the former Stage-10 function: 12 wood materials, fixed local X for `M_Desk_Wood`, longest-face-edge grain otherwise) and a second helper `scripts/pbr_polish.py` (`polish_materials()`: unlinked Base Color clamp 0.04–0.85, Bump cap 0.08, `LD_Rough*` roughness variation, `LD_PaperBump` 0.03 paper bump — mirroring script 26 so future finished-scene re-runs stay clean-room-identical; 26 skips existing nodes), imported/called at the end of 16 and 24 (28 imports `wood_uv`). Result: 7 meshes re-projected (**127 wood meshes / 3,240 wood faces, 0 missing, 0 degenerate**); 0 Base Color violations (`M_Metal_Red` blue 0.032 → 0.04, `M_Plastic_Dark` 0.035/0.037 → 0.04); 89/94 surface materials MapRange roughness; 28 Bump nodes max 0.0800; all 95 material signatures identical between scene16, scene17 and the clean room (0 diffs); geometry, images and transforms unchanged. | None; keep the helper calls at the end of 16/24 (or re-run 26 after them). |
| 58 | INFO | **Stage-17 build/renders bookkeeping:** no new build step; `BUILD_SCRIPTS` stays 23 entries; `scripts/` now holds **37** top-level `.py` files (`run_all.py` + 01–34 + shared helpers `wood_uv.py` and `pbr_polish.py`, 42 incl. `dev_history/`). `07` saves `classroom_scene17.blend` + `Classroom_Scene.blend` and keeps 01–16. Scene17 = 221,873,171 B, SHA-256 `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0`; scene16 kept at 221,779,070 B, SHA-256 `4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`. Manifest diff vs the clean-room build is limited to the 9 crumpled paper wads (0 material/signature diffs); final build-only clean-room re-check with the finished scripts exited 0 in 11.2 s (blends 221,780,675 B). Clean-room test18 exit 0 in 469.0 s. All outputs refreshed on scene17 (see item 47); totals stay **121 PNGs** under `renders/`. | None. |
| 59 | INFO | **Stage-17 selection for "wall frames and shelves":** the wooden wall frames that already carried `WoodUV` (the 6 objects using `M_Frame_Wood`: 4 science posters + Einstein quote + world map; window/door joinery using `M_ENV_OakWindow_*` Oak Veneer; chalkboard frame/beams using `M_ENV_OakBeam_*`) were verified unchanged and correctly grained; the meshes that actually lacked grain were the rebuilt shelf frames/boards and wood trims listed in item 57. The new `wood_uv.py` and `pbr_polish.py` helpers are original project code (no new external assets; 48 images at that stage). | None. |
| 60 | INFO | **Stage-18 wall texture sourcing/provenance:** using the Chrome MCP browser, Poly Haven's Concrete/Plaster & Stucco page was opened, its public asset API queried (`api.polyhaven.com/assets?t=textures&c=plaster`), 4 candidate thumbnails compared in the browser and **"Beige Wall 001"** (`beige_wall_001`; Painted Plaster category; 3.0 × 3.0 m physical tile, 16K max; CC0 1.0; photography Dimitrios Savva, processing Rico Cilliers) selected. Three 4K JPGs downloaded unmodified (diff 1,103,790 B MD5 `626521ffbdb51ec8bb35b089b22d2e84`; nor_gl 3,386,993 B MD5 `42c3e5549ab9abd76e2fa0351a812455`; rough 2,612,200 B MD5 `8e35f796e1defb23cb471fea3c8efd3f`; 7,102,983 B total) and packed as `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}` (the 49th–51st packed images of 51; `bpy.data.images` list indices 30–32; sRGB Color, Non-Color Normal/Roughness; relative paths `//../textures/Wall/beige_wall_001/...`; bytes equal disk). No wall texture, normal or roughness map existed before Stage 18; credits `§14`, README `Stage 18`, and image custom properties record source URLs/authors/licence. | None required; keep the §14 credit (CC0). |
| 61 | INFO | **Stage-18 UV + material design:** `WallUV` is a world-space planar projection in metres on all 17 `M_ENV_Plaster_Wall` meshes (16 room wall boxes: back, front, right + 5 left piers / 4 lintels / 4 sills; plus `ENV_Door_Exterior` hallway walls) and on the hidden `ENV_Door_Cutter` (so the Boolean door opening's reveal faces inherit UVs); dominant world face normal selects the plane (face ±X → (Y,Z), ±Y → (X,Z), ±Z → (X,Y)), giving a continuous pattern over every flat wall and all four sides with a single shared 3.0 m tile (1365 px/m at 4K). `M_ENV_Plaster_Wall` is rebuilt with 11 nodes (Color sRGB → HSV 0.84/1.34 → tint 1.00/1.02/1.08 → Base Color; Normal GL → tangent Normal Map 0.55; Roughness → Map Range 0.43–0.90 → 0.62–0.90; Specular IOR Level 0.32 / IOR 1.5 / Metallic 0 / Coat 0 preserved); the old procedural Noise/ColorRamp/Bump tree is removed (Bump nodes 28 → 27, max 0.0800). Geometry, vertices and transforms unchanged; 95 materials (55 procedural + 40 image-textured), 51 packed images; 89/94 surface materials MapRange-roughness; 0 Base Color violations. Limits: fixed bitmap, no per-face painting, planar rather than unwrapped-cube projection, no AO/displacement map wired, same material/tile on the small hallway diorama. | Acceptable for painted classroom walls; adjust HSV/tint/normal/roughness constants or swap the three JPGs in `35_wall_plaster_texture.py` for a different plaster; re-run 35 (and 07) if changed. |
| 62 | INFO | **Stage-18 build/renders bookkeeping:** `35_wall_plaster_texture.py` is the new 24th and last `BUILD_SCRIPTS` entry (after 34); `scripts/` now holds **38** top-level `.py` files (`run_all.py` + 01–35 + shared helpers `wood_uv.py` / `pbr_polish.py`), 43 incl. `dev_history/` (5). `07` saves `classroom_scene18.blend` + `Classroom_Scene.blend` and keeps 01–17; manifest regenerated (95 materials incl. rebuilt wall material node list + 17 wall rows; the manifest does not tally packed images or Bump nodes). Scene18 = 229,006,466 B, SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`; scene17 kept at 221,873,171 B. All outputs refreshed on scene18: 2 stills (`08`, 18.2 s), 27 camera renders (`33`, 319.9 s), 8 preview scripts via the OptiX wrapper (275.6 s) + 10 preview contact sheets + camera contact sheet (PIL); clean-room test19 exit 0 in 459.4 s (blends 228,911,890 B). Totals stay **121 PNGs** under `renders/`. | None. |

No FAIL-level issues were found.

## 10. Not covered by this report

- Photometric accuracy / radiometric calibration: no light-metering; the HDRI sky, the
  4.2–5.2 W/m² key sun and the interior fills are tuned by eye for the AgX golden-hour
  look, not physically matched spectrally or in absolute units. The two sun elevations
  (HDRI ≈40.8° vs key 20°) are intentionally hybrid.
- Animation, physics, rigging or interactive doors; the scene is a static interior set
  (the Stage-9 haze and dust motes are static too — no drifting dust or animated fog).
- Texture baking, LOD/game-engine export, USD/glTF interchange, motion blur, light groups,
  arbitrary AOV render passes or EXR/OCIO delivery; deeper Cycles kernel/perf profiling
  beyond the RTX 3090 timings noted in §9.
- Real scale for the solar-system bodies (intentionally stylized classroom model).
- Earlier limitation lifted in Stage 14: 1920 × 1080 stills are now rendered from **all 27
  cameras** (`renders/cameras_1080p/`: `CAM_Main`, the temporary corner view via `08`, and
  all 26 `CAMS_Feature` cameras, incl. `CAM_TeacherDeskBooksPencil.png`), each at Cycles max
  50 samples + OIDN, RGB PNG. Not covered: 4K/2K output, per-camera resolution or sample
  overrides (the settings are scene-level), animation, camera-switch timeline markers or a
  batch-render operator inside the `.blend` (use `33_render_all_cameras_1080p.py`). The
  preview folders under `renders/previews/` remain previews — refreshed in Stage 18 (scripts
  27/29 force 96 samples for lookdev/wood; scripts 12/15/17/21/23/25 render at the saved
  50-sample setting; feature-camera previews are 640 × 360; the three wastebasket checks
  remain the historical 1152 × 648 EEVEE renders).
- Print-resolution, colour-calibration or licensing review of the four science poster
  images, the world-map image, the Einstein quote-poster image, the chalkboard image, the
  open-notebook photosynthesis spread image, the four antique book-label scans, the three
  teacher-desk book-cover images, the wet-chemical extinguisher sign image and the three
  Stage-18 Poly Haven wall maps; legal review of the CC0 HDRI, wood-texture and wall-texture
  licences is limited to the Poly Haven license and source pages (Poly Haven, CC0 1.0), and
  the four label scans to their Wikimedia Commons file pages (Public domain / CC0 1.0).
- No external PBR roughness/bump/normal textures are used for the 55 procedural materials —
  their Stage-9 polish is entirely procedural. The Stage-10 wood textures and the Stage-18
  wall textures are audited for file integrity (MD5, byte count, 4096 × 4096, packed),
  colour space and render look, but not for photogrammetry accuracy, seam-free UV layout or
  physical roughness values beyond the Map Range targets chosen for AgX. The Stage-18 wall
  set uses a world-space planar `WallUV` projection and a single 3.0 m tile (no artist
  unwrap, no AO or displacement map wired); its grain is subtle painted plaster and its
  colour is tuned with HSV/tint rather than a measured albedo match. The Stage-15 notebook spread is a single 2720 × 1530
  WebP bitmap on the 5 open student books: audited for file integrity (WebP bytes equal
  disk, packed), UV ranges/material links and render look, but not for typographic accuracy
  of the supplied illustration; its text is not editable and the pages do not turn. The
  Stage-16 label scans are audited for file integrity (bytes equal disk, sRGB, packed),
  UV upright mapping/material links and render look, not for typographic/historical accuracy
  of the source labels; the rebuilt power-strip cable is audited for geometry, path
  clearances and render look, not for physical cable dynamics; the Stage-17 wood-grain fix
  is audited for `WoodUV` presence/validity on the 7 rebuilt meshes, preservation of the
  Stage-9 polish (Bump cap, Base Color clamp, roughness, paper bump) on the materials 16/24
  rebuild, geometry invariance and render look (grain direction still follows the Stage-10
  longest-edge heuristic, not hand-authored per-plank UVs). The Stage-18 wall maps are
  audited for file integrity (MD5/bytes equal disk, 4096², packed), sRGB/Non-Color colour
  spaces, `WallUV` coverage on all 17 wall/hallway meshes + cutter, rebuilt `M_ENV_Plaster_Wall`
  values/links, geometry invariance and render look on all four sides.
- No ambient-occlusion, displacement/height, metalness, glossiness or true measured
  specular maps were downloaded or wired for wood (specular is derived from roughness) or
  for the wall plaster (only Color/Normal/Roughness maps); no 8K maps, texture baking, LODs or
  external-map (unpacked) variants were produced.
- No performance profiling of the 229.0 MB blend beyond load/render timings
  (459.4 s for the full Stage-18 clean-room rebuild incl. 2 stills + 27 camera
  renders; 18.2 s for the two 1920 × 1080 stills at 50 samples, 319.9 s for
  the 27 camera renders at 1920 × 1080 / 50 samples and 275.6 s for the 8-script
  preview refresh on the RTX 3090 in Stage 18 — run concurrently with clean-room test19;
  Stage 17: 469.0 s / 18.0 s / 169.6 s / 213.3 s; Stage 16: 472.2 s / 17.9 s / 190.4 s;
  Stage 15: 350.9 s / 18.2 s / 192.9 s / 487.2 s; Stage 14: 17.5 s / 170.9 s; Stage 12:
  46.9 s at 192 samples; 514 s for 9 previews on CPU once, ≈5–10 s each on GPU); no VRAM
  measurement for the 4K texture decode.
- Lens modelling / distortion correction: `CAM_Main` is a Blender pinhole camera with a
  16 mm rectilinear lens — no lens-distortion profile, chromatic aberration or vignetting is
  modelled; the edge stretching on the side walls and outer posters is expected rectilinear
  wide-angle perspective. Depth of field at 16 mm f/5.6 focused at 8.35 m keeps essentially
  the whole room sharp, so the wide view does not isolate subjects with blur.
- Full exterior architecture or day/night cycles beyond the single golden-hour HDRI set-up
  and the small hallway diorama behind the door lites.
- Book typography beyond the bitmap label scans (no live/editable titles; 114 books have no
  label box), individual-book editing (each shelf unit is one merged mesh), curved
  spines/pages, or rigging of the bookshelves / cabinet doors / wall shelves.
- GIS/geographic accuracy or typography review of the world-map artwork, the Einstein quote
  artwork, the chalkboard diagram or the textbook cover mockups (all used as supplied;
  spelling/accuracy and placeholder copy of the supplied artwork are not audited here).
- Electrical/mechanical function of the room hardware (no wiring, current, switching, AC
  airflow, extinguisher discharge or coat loads — all static geometry; LEDs are emissive
  material only).

