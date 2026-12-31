# Classroom Scene

A classroom interior for **Blender 5.3** — geometry, build scripts, lighting, cameras and
renders are generated from Python, with no add-ons. The Stage-10 material pass dresses
every wooden surface with real 4K wood scans, the **Stage-15** pass prints the five open
student books on the desks with a supplied open-notebook "PHOTOSYNTHESIS" spread texture,
the **Stage-16** pass prints four public-domain / CC0 antique bookbinder & bookseller labels
on the outside faces of the 108 spine labels across the 222 shelf books and rebuilds the
power-strip cable as a smooth 24-segment curve looping around the strip's left end (outside
the strip body) into its strain relief, the **Stage-17** pass restores the grain-aligned
`WoodUV` projection on the wooden frames and shelves rebuilt by the scripts (walnut
back-wall bookcase, oak right-wall shelves, 4 oak baseboard trim infills, oak coat-hook rail)
through the shared `scripts/wood_uv.py` helper so the Stage-10 4K Poly Haven maps show real
wood grain on them again; a second shared helper `scripts/pbr_polish.py` mirrors the Stage-9
material polish (Bump cap, unlinked Base Color clamp 0.04–0.85, roughness variation, paper
micro-bump) on the materials 16/24 rebuild so finished-scene re-runs stay identical to a clean
build, the **Stage-18** pass replaces the procedural wall plaster with Poly Haven's free 4K CC0
scanned texture **"Beige Wall 001"** (4K Color/Normal/Roughness maps, world-space `WallUV`,
3.0 m tile) on all four walls (back, front, left piers/lintels/sills, right, plus the hallway
box walls), and the **Stage-14 final render settings** render
1920 × 1080 (1080p) PNGs from **all 27 cameras** in **Cycles** with a maximum of
**50 samples** + OpenImageDenoise on the OptiX GPU (AgX `Medium High Contrast`) under a
real HDRI sky: a 4K Poly Haven environment map (`Qwantani Afternoon (Pure Sky)`) drives the
World, a low warm golden-hour sun (`LGT_Key_Sun`) rakes through the left windows, a bounded
Principled-Volume haze and 560 sunlit dust motes fill `05_Atmosphere`, and every surface
material is polished for Cycles (capped Bump detail on non-wood surfaces, MapRange
roughness variation, Cycles glass with a transparent-shadow light path). In **Stage 10**
all **12 wooden materials** were rebuilt on five free **Poly Haven 4K CC0 wood PBR sets**
(`wooden_floor_01`, `dark_wood`, `oak_veneer_01`, `teak_veneer`, `walnut_veneer`): every
wooden surface gets a 4K Color map, a 4K Normal (OpenGL) map → tangent Normal Map, a 4K
Roughness map → Map Range, and a derived 4K Specular map → Specular IOR Level, mapped with
a new per-face grain-aligned `WoodUV` layer (no vertex was moved). The only external
assets are the images in `textures/`: four educational science poster PNGs, a political
world-map JPEG, an Albert Einstein quote-poster JPEG, a photosynthesis chalk-art
chalkboard WebP, an open-notebook photosynthesis spread WebP (Stage 15), four
public-domain / CC0 antique bookbinder & bookseller label scans (Stage 16), three book-cover
JPEGs, a wet-chemical fire-extinguisher sign JPEG, eleven CC BY 4.0 solar-system maps from
Solar System Scope, the 4K HDRI environment in `textures/HDRI/classroom_env.hdr`, the
20 wood PBR maps (15 Poly Haven 4K JPGs + 5 derived 4K specular JPGs) under `textures/Wood/`
and the 3 wall plaster PBR maps (4K Poly Haven JPGs) under `textures/Wall/beige_wall_001/`
(all 51 packed into the `.blend`).
The classroom includes a real double doorway with glazed oak doors and a corner
basketball, a 3D hanging solar-system mobile, a walnut bookcase filled with books on the
back wall, oak bookshelves filled with books on the right sidewall, a framed National
Geographic political world map right next to those shelves, a framed Albert Einstein quote
poster centred on the back wall (behind the student desks), a photoreal chalk-art
"PHOTOSYNTHESIS" texture across the chalkboard, the five open student books on the desks
printed with the matching "PHOTOSYNTHESIS" notebook spread (Stage 15), antique printed
labels on the book spines (Stage 16), lived-in props on the teacher's desk
(three scattered hardcover textbooks with the supplied covers, a spiral notebook, a pen cup
with three writing tools, a loose pen and pencil, folded sunglasses, a coffee mug, a
sticky-note pad and a wooden apple figurine), and room-level hardware around the walls
(wall outlets, a floor-standing AC cabinet in the back-right corner, a rocker light switch
by the corner doors, complete left-wall baseboard trim infills, a red fire extinguisher
wrapped in the supplied "WET CHEMICAL" sign label, a coat-hook cubby rail and a surge strip
with cable by the teacher's desk). The delivery camera `CAM_Main` sits in the back-right
corner of the room and looks diagonally across it with a 16 mm wide lens, framing the whole
classroom (four left windows, teacher desk, all 16 student desks, chalkboard and clock,
solar-system mobile, bookcase, Einstein poster and front-wall science art). Open the
`.blend` to explore, or rebuild the entire scene from scratch with one command. Full
source/credit links for every external texture (including the CC0 HDRI) are in
[credits.md](credits.md).

![Main camera — classroom interior](renders/main_camera_1920x1080.png)

*Second still: [teacher desk in the front-left corner](renders/teacher_desk_corner_1920x1080.png).
Stage-9 lookdev previews: [Cycles lookdev set](renders/previews/lookdev_cycles/).*
QA previews: [posters](renders/previews/posters/), [corner doors and solar system](renders/previews/doors_solar/),
[bookcase and wall shelves](renders/previews/bookshelves/), [back-wall quote poster](renders/previews/backwall_quote/),
[re-textured chalkboard](renders/previews/blackboard/), [teacher desk props](renders/previews/teacher_desk_props/),
[room hardware & utilities](renders/previews/classroom_details/).*

## At a glance

| | |
|---|---|
| **Scene** | 8.5 m × 6.5 m × 3.2 m classroom: 4 recessed oak windows on the left wall, 16 student desks + chairs in a 4 × 4 grid, teacher desk + chair in the front-left corner (topped with lived-in props: 3 scattered hardcover textbooks, a spiral notebook, a pen cup with 3 writing tools, a loose pen, a loose pencil, folded sunglasses on the blotter, a coffee mug, sticky notes and a wooden apple figurine), chalkboard with tray and eraser (slate textured with the chalk-art "PHOTOSYNTHESIS" illustration), 5 ceiling beams — dressed with 9 closed notebooks, 5 open textbooks (the five open student notebooks — their pages carry the photosynthesis notebook spread, Stage 15), 13 pencils, 7 chalk pieces on the tray, a steel wastebasket half-filled with 9 crumpled paper wads, a wall clock above the chalkboard, 3 pendant ceiling lights and 4 framed science posters on the front wall; plus a **real double doorway with glazed oak doors** in the right wall by the front-right corner (with a corner basketball), a **textured 3D hanging solar-system mobile** (Sun, 8 planets with Saturn's rings, Earth's Moon) over the central desks, a **walnut bookcase filled with 111 books** in the back-left corner, **oak wall bookshelves filled with 111 books** on the right sidewall (222 books total), a **framed political world map** on the right sidewall between those shelves and the corner doors, a **framed Albert Einstein quote poster centred on the back wall** behind the student desks, and **room-level hardware** (6 duplex wall outlets, floor-standing AC unit in the back-right corner, rocker light switch by the corner doors, 4 left-wall baseboard trim infills, fire extinguisher wrapped in the supplied "WET CHEMICAL" sign label, coat-hook cubby rail and a floor surge strip + cable by the teacher's desk) |
| **Geometry** | 258 mesh objects (226 unique meshes: the 16 desks and 16 chairs are instances of `SM_Desk_Hero` / `SM_Chair_Hero`, the 3 pendants share one mesh; the 4 science-poster assemblies, 6 door/corner meshes, 13 solar-system meshes, 4 bookshelf/books meshes, the world-map assembly, the Einstein-quote assembly, all 15 teacher-desk props, all 15 room-hardware objects, the volumetric domain cube and the merged dust-mote icospheres are unique — includes the hidden `ENV_Door_Cutter` Boolean helper). Pre-modifier totals: **93,828 verts / 95,155 polys / 173,644 tris** — summed across the 258 mesh objects, instances included (the 226 unique mesh datablocks sum to 57,656 / 61,353 / 104,160). Stage 10 adds no geometry: a `WoodUV` UV layer (per-face planar UVs in metres, U along the grain) was added to the 127 mesh datablocks that carry wooden materials (3,240 wood faces); vertex positions, topology and transforms are untouched; Stage 15 likewise adds only an `OpenNotebookUV` layer + 4th material slot on the 5 open-textbook meshes (48 faces / 64 verts each unchanged); **Stage 16** only rebuilds the `SM_PowerStrip_Cable` strength mesh (632 → 3,728 verts, 606 → 3,716 polys, 1,160 → 7,352 tris; +3,096 / +3,110 / +6,192) and adds a `LabelUV` layer + 4 label slots on the two book meshes (book verts/polys unchanged; edges/back of labels keep plain material); **Stage 17** adds no geometry — it restores the `WoodUV` layer (127 mesh datablocks / 3,240 wood faces) on the 7 wooden meshes rebuilt by scripts 16/24 (back-wall walnut bookcase, right-wall oak shelves, 4 oak baseboard trim infills, oak coat-hook rail; face counts and transforms unchanged); **Stage 18** adds only the `WallUV` layer (world-space planar UVs in metres) on the 17 `M_ENV_Plaster_Wall` meshes plus `ENV_Door_Cutter`; no vertex, face or transform change |
| **Set dressing** | 48 `SM_SD_*` objects in 7 `SD_*` sub-collections + 4 framed `SM_Poster_*` assemblies in `FrontWall_ScienceArt` + `SM_DoorCorner_Basketball` in `SD_DoorCorner` + 13 `SM_Solar_*` objects in `SD_HangingSolarSystem` + 4 objects in `SD_BackWallBookcase` / `SD_RightWallShelves` + `SM_Poster_WorldMap` in `SD_RightWallMap` + `SM_Poster_EinsteinQuote` in `SD_BackWallQuote` + **15 teacher-desk props** in `TeacherDesk_Props` + **15 room-hardware objects** in `Classroom_Details` (16 child collections under `02_Set_Dressing`, 102 objects) + **2 atmosphere objects** in `05_Atmosphere` (Stage 9: `SM_Volumetric_Domain`, `SM_DustMotes`); doors are architecture in `00_Environment/ENV_Doors` (5 objects including the hidden cutter); 88 materials carried from earlier stages + `M_Atmo_Volumetric_Haze`, `M_Atmo_DustMote` = 90 + `M_SD_OpenNotebook_Pages` (Stage 15) = 91 + `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}` (Stage 16) = 95 |
| **Look** | **95 materials** = **55 procedural** (`M_ENV_*` except the slate, the 8 oak materials and `M_ENV_Plaster_Wall`, `M_Hero_*` except the 2 wooden ones, `M_SD_*` except the 3 wooden ones, `M_Door_*`, `M_Solar_Cord`, the procedural `M_Book_*` materials, the remaining teacher-desk materials, the five room-hardware plastic/metal/LED materials, `M_Atmo_Volumetric_Haze` = Principled Volume, `M_Atmo_DustMote`) + **40 image-textured** (28 non-wood: 6 `M_Poster_*` + `M_ENV_Slate_Chalkboard` + 11 `M_Solar_*` + 3 `M_TeacherBook_*` + `M_FireExtinguisher_Label` + **`M_SD_OpenNotebook_Pages`** (Stage 15 open-notebook spread) + **4 `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}`** (Stage 16 spine labels) + **`M_ENV_Plaster_Wall`** (Stage 18 Poly Haven plaster); plus **12 wooden materials** rebuilt in Stage 10 on packed 4K wood PBR maps: `M_ENV_OakFloor_Worn`, `M_ENV_OakBeam_X/Y/Z`, `M_ENV_OakWindow_X/Y/Z`, `M_Frame_Wood`, `M_Hero_Desk_Wood_Oak`, `M_Hero_TeacherDesk_Walnut`, `M_Desk_Wood`, `M_SD_Pencil_Wood`). **Stage-9 PBR polish (still applied to all non-wood materials):** every surface material keeps one Principled BSDF; unlinked Base Color clamped to 0.04–0.85 (14 existing materials clamped; `M_ENV_Glass_Window` rebuilt within range; new `M_Atmo_DustMote` authored within range); the **27 remaining Bump nodes** are capped at ≤ 0.08 (11 wood Bump nodes were removed with the old procedural wood trees in Stage 10 — `M_SD_Pencil_Wood` had none — and replaced by tangent Normal Maps; the old wall Bump node was replaced by the scanned wall Normal Map in Stage 18); non-wood flat-roughness materials gained Noise → MapRange roughness variation (all 12 wood materials also drive Roughness through a MapRange, now from their 4K Roughness maps; the wall uses its scanned wall Roughness → Map Range); 11 paper/print materials gained a 0.03 paper-grain bump; `M_ENV_Glass_Window` rebuilt as Cycles glass (Principled transmission 1.0 + Light Path `Is Shadow Ray` transparent-shadow mix). **51 packed image datablocks:** 28 sRGB images (incl. `TEX_OpenNotebook_Photosynthesis`, 2720 × 1530 WebP, 299,064 B, the four Stage-16 label scans `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}`, and the Stage-18 `TEX_Wall_BeigeWall001_Color`) + `TEX_HDRI_QwantaniAfternoon` (4096 × 2048 Radiance HDR, 17,665,729 B, Linear Rec.709) + **20 wood maps** (5 sets × 4 maps, 4096 × 4096 JPG: Color sRGB, Normal Non-Color, Roughness Non-Color, derived Specular Non-Color) = `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}` + **2 wall non-color maps** (`TEX_Wall_BeigeWall001_{Normal,Roughness}`, 4096 × 4096 JPG, Non-Color) — 51 packed = 28 sRGB (incl. the wall Color) + 1 HDRI + 20 wood + 2 wall Non-Color |
| **World & Lights** | **World:** HDRI environment texture (Mapping rot Z 128.93° → bright sky/HDRI sun at azimuth 195° outside the left windows) → Background strength 1.1. **Lights (8):** `LGT_Key_Sun` SUN 5.2 W/m², 2.0° disc, colour (1.0, 0.84, 0.66) ≈ 4900 K, 20° elevation from azimuth 195°, + `LGT_WinFill_01..04` 6 W + `LGT_CeilingFill_01/02` 14 W + `LGT_BoardWash` 14 W. Pendant bulbs, the sun globe, hallway daylight panel and AC/power-strip LEDs are emissive mesh materials, not lights |
| **Wood PBR (Stage 10)** | 12 wooden materials on 5 Poly Haven CC0 4K sets: **Floor** `wooden_floor_01` → `M_ENV_OakFloor_Worn` (tile 1.988 m); **DarkWood** `dark_wood` → `M_ENV_OakBeam_X/Y/Z` (2.0 m), `M_Frame_Wood` (0.75 m); **OakVeneer** `oak_veneer_01` → `M_ENV_OakWindow_X/Y/Z` (1.83 m), `M_SD_Pencil_Wood` (0.22 m); **Teak** `teak_veneer` → `M_Hero_Desk_Wood_Oak` (1.0 m), `M_Desk_Wood` (0.25 m); **Walnut** `walnut_veneer` → `M_Hero_TeacherDesk_Walnut` (1.05 m). Each material: Color → Hue/Saturation/Value → optional multiply tint → Base Color (`M_Desk_Wood` skips HSV/tint because its sat/val = 1.00 and it has no tint); Normal GL → Normal Map (strength 0.15–0.55) → Normal; Roughness → Map Range → Roughness; derived Specular → Specular IOR Level. `spec = clamp(0.70 − 0.40 × roughness)` saved as 4K grayscale JPG. 20 packed JPGs = 172,577,904 B; blend 229,006,466 B (scene18) |
| **Wall plaster texture (Stage 18)** | All four walls use the rebuilt **`M_ENV_Plaster_Wall`** on Poly Haven's free CC0 4K **"Beige Wall 001"** (`beige_wall_001`; diff sRGB + nor_gl + rough 4096 × 4096 JPGs, 7,102,983 B, 3.0 m tile; packed as `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}`, the 49th–51st packed images of 51 in pack order, `bpy.data.images` list indices 30–32). New **`WallUV`** layer (world-space planar UVs in metres, continuous across wall segments) on all **17 `M_ENV_Plaster_Wall` meshes** — back, front, right + 5 left piers / 4 lintels / 4 sills (= the four sides, 16 room wall boxes) + the hallway diorama's wall faces in `ENV_Door_Exterior` — and on `ENV_Door_Cutter` so Boolean door reveals inherit it. Material graph (11 nodes): `UVMap(WallUV)` → `Mapping` (scale 1/3.0) → `Tex_Color` sRGB → HSV (sat 0.84, val 1.34) → tint (1.00, 1.02, 1.08) → Base Color; `Tex_Normal` (Non-Color) → `Normal Map` (tangent, `WallUV`, strength 0.55) → Normal; `Tex_Roughness` (Non-Color) → `Map Range` (0.43–0.90 → 0.62–0.90) → Roughness; Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat 0 preserved; old procedural Noise/ColorRamp/Bump removed (Bump nodes 28 → 27). Geometry and material count (95) unchanged |
| **Open student notebooks (Stage 15)** | The 5 open books `SM_SD_Textbook_01..05` (on student desks in `SD_Textbooks`) show the packed `TEX_OpenNotebook_Photosynthesis` spread (2720 × 1530 WebP, 299,064 B) via the new **`M_SD_OpenNotebook_Pages`** material and `OpenNotebookUV` layer on their 30 top page faces: paper crop u 0.045–0.957 / v 0.045–0.950 fitted aspect-preserving to the 0.292 m page width → 0.1630 m image depth with 0.0295 m cream bands near/far, roughness 0.70–0.82; geometry unchanged, closed notebooks untouched |
| **Book cover labels (Stage 16)** | 108 printed spine labels across the 222 books: the outside (+Y book-local) face of each label box uses one of four packed Wikimedia Commons scans — `TEX_BookLabel_Barclay` (book_label_barclay.jpg, 594 × 536, PD), `TEX_BookLabel_Puvill` (book_label_puvill.jpg, 2342 × 1215, CC0), `TEX_BookLabel_Petzman` (book_label_petzman.png, 1619 × 772, PD), `TEX_BookLabel_Marbled` (book_label_marbled.jpg, 960 × 1286, PD) — via new `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}` materials (UV layer `LabelUV`, sRGB Cubic EXTEND → Base Color, Noise → Map Range → Roughness 0.58–0.74, no Bump), mapped upright (never mirrored), 28 / 34 / 20 / 26 labels per variant; the 1 mm edges and hidden label back keep the plain pages/cream/gold material; book geometry and the 20261230 layout unchanged |
| **Power-strip cable (Stage 16)** | `SM_PowerStrip_Cable` rebuilt: strip anchor moved X −2.40 → **−2.35** (plug local x −0.010, still in the wall outlet at X −2.36); the cable is a 134-ring, 24-segment smooth tube (radius 0.0034 m, Catmull-Rom curve) that drops from the plug in front of the baseboard, sweeps across the floor, loops around the strip's **left end outside the body** and enters the dark strain-relief collar coaxially at local (−0.170, 0, 0.015); 3,728 verts / 3,716 polys / 7,352 tris; bbox X −2.5638…−2.2000 / Y 3.0945…3.2395 / Z 0…0.3435 (clears desk edge −2.58 by 0.016 m) |
| **Wood grain on frames & shelves (Stage 17)** | Wood furniture built by scripts 16 and 24 is rebuilt from scratch on every run; re-running those scripts without re-running 28 dropped the `WoodUV` layer, so the 4K wood maps sampled a single flat texel on the **back-wall walnut bookcase** (`SM_Bookcase_BackWall`), **right-wall oak shelves** (`SM_WallShelf_RightWall`), **4 oak baseboard trim infills** and the **oak coat-hook rail**. Stage 17 moves the per-face grain-aligned projection into the shared **`scripts/wood_uv.py`** (`build_wood_uvs()`), imported by 28 and called at the end of 16 and 24; all **127 wood meshes / 3,240 wood faces** now carry a valid `WoodUV` layer again (the 7 formerly missing meshes included), so `M_Hero_TeacherDesk_Walnut` (Walnut Veneer 1.05 m) and `M_ENV_OakWindow_Y` (Oak Veneer 1.83 m) show real grain on the shelf frames, shelf boards and trims. No image, vertex or transform changed. A second helper `scripts/pbr_polish.py` mirrors script 26's Stage-9 polish (Bump cap ≤ 0.08, unlinked Base Color clamp 0.04–0.85, roughness MapRange, paper micro-bump) on the materials 16/24 rebuild so future re-runs stay clean-room-identical; in the delivered scene all 95 material signatures equal scene16 and the clean-room build (0 diffs; 0 Base Color violations) |
| **Cameras** | 27 total — `CAM_Main` stays the active scene camera — since **Stage 12** a **16 mm** wide establishing lens at **(3.75, −2.75, 2.05)** in the back-right corner aimed at **(−2.90, 2.20, 1.05)** diagonally across the room (rot X 83.12° / Z 53.34°; 36 mm sensor, HFOV ≈ 96.7°, DOF f/5.6, focus 8.35 m, clip 0.08–100), viewing the whole classroom: four left windows, teacher desk/chair, all 16 desks + chairs, chalkboard + clock, solar mobile, pendant lamps, beams, oak floor, walnut bookcase, Einstein quote poster, science posters and wastebasket (the right-wall map/shelves/doors, AC unit and coat hooks sit behind/below the camera); **26 feature cameras** (24–85 mm) live in `04_Cameras/CAMS_Feature`, including **`CAM_Door`** (24 mm door render), **`CAM_Bookcase`** (29 mm back bookcase), **`CAM_WallShelves`** (27 mm right-wall shelves), **`CAM_WorldMap`** (36 mm framed world map), **`CAM_BackWallQuote`** (40 mm back-wall Einstein poster), **`CAM_TeacherDeskProps`** (34 mm teacher-desk props overview), **`CAM_TeacherDeskBooksPencil`** (50 mm close-up of the teacher-desk books, spiral notebook, loose pen and pencil — Stage 11), **`CAM_ClassroomDetails`** (30 mm back-right room-hardware corner overview) and **one dedicated camera per room-hardware item** — **`CAM_WallOutlets`** (45 mm), **`CAM_ACUnit`** (34 mm), **`CAM_LightSwitch`** (45 mm), **`CAM_BaseboardTrim`** (35 mm), **`CAM_FireExtinguisher`** (40 mm), **`CAM_CoatHooks`** (40 mm), **`CAM_PowerStrip`** (34 mm) — plus the original 11 cameras for teacher desk, blackboard, book, lamps, windows, student desks, clock and desk row; all 27 cameras have the viewport passepartout enabled at opacity 1.0 (Stage 13) |
| **Render** | **1920 × 1080 @ 100 %** (1080p), **CYCLES** (GPU: OptiX on the build machine, CUDA/CPU fallback; **maximum 50 samples** — `scene.cycles.samples = 50` since Stage 14, adaptive sampling threshold 0.015 / min 16, OpenImageDenoise denoiser, bounces total/diffuse/glossy/transmission/volume/transparent = 12/4/4/12/2/16, volume step rate 1.0), PNG RGB 8-bit, film opaque, AgX view transform, `AgX - Medium High Contrast` look, exposure 0.8, gamma 1.0. Output resolution and the Cycles sample limit are scene-level settings shared by all 27 cameras (Blender camera datablocks have no per-camera resolution override) |
| **Camera renders (Stage 14; refreshed in Stage 18)** | All **27 current cameras** rendered individually at 1920 × 1080 (Cycles max 50 samples + OIDN, 319.9 s on the RTX 3090 in Stage 18) into `renders/cameras_1080p/`: `CAM_Main.png` + 26 feature-camera PNGs (`CAM_ACUnit.png` … `CAM_WorldMap.png`), plus a labelled 6 × 5 `_contact_sheet.png` — 28 PNGs, 65,167,116 B (27 renders 60,713,539 B + sheet 4,453,577 B) |
| **Atmosphere** | `05_Atmosphere` (2 objects): `SM_Volumetric_Domain` = cube X −4.22…4.22 / Y −3.22…3.22 / Z 0.03…3.17 strictly inside the room, `M_Atmo_Volumetric_Haze` Principled Volume (warm tint (1.0, 0.93, 0.84), density 0.005, anisotropy 0.65, Volume output only — no surface shader); `SM_DustMotes` = 560 low-poly icospheres (subdivisions 1 = 20 tris each, nominal radius 0.0015–0.0030 m before 0.80–1.20 per-axis jitter — effective ≈ 1.2–3.6 mm, measured vertex circumradii 1.33–3.49 mm, mean 2.39 mm; merged mesh 6,720 verts / 11,200 tris) scattered inside the sunlit window shafts, `M_Atmo_DustMote` Principled BSDF (base (0.85, 0.82, 0.74), transmission 0.25, no emission) |
| **Units** | Metric, scale 1.0, metres |
| **Blender** | Built and verified on **5.3.1**; uses only the standard `bpy` API |

## Repository layout

```
Classroom Scene/
├── README.md                     ← this file
├── credits.md                    ← ALL external texture site links supplied so far + licences/attribution
├── LICENSE                       ← MIT placeholder (replace author + year, or pick another license)
├── .gitignore
├── blend/
│   ├── classroom_scene01.blend   ← earliest snapshot — dressed room (Mode C) + 11 feature cameras (Mode D), before the posters and later stages
│   ├── classroom_scene02.blend   ← poster-stage snapshot — adds the 4 framed science posters in FrontWall_ScienceArt
│   ├── classroom_scene03.blend   ← door/solar-stage snapshot — adds ENV_Doors + SD_DoorCorner + SD_HangingSolarSystem
│   ├── classroom_scene04.blend   ← bookshelf-stage snapshot — adds 14 feature cameras (incl. CAM_Door/CAM_Bookcase/CAM_WallShelves) + SD_BackWallBookcase + SD_RightWallShelves (222 books)
│   ├── classroom_scene05.blend   ← world-map-stage snapshot — adds SD_RightWallMap + CAM_WorldMap (15 feature cameras total)
│   ├── classroom_scene06.blend   ← back-wall-quote / chalkboard-stage snapshot — adds SD_BackWallQuote (CAM_BackWallQuote, 16 feature cameras) + the photosynthesis chalkboard texture
│   ├── classroom_scene07.blend   ← teacher-desk-props-stage snapshot — adds TeacherDesk_Props (15 props) and CAM_TeacherDeskProps (17 feature cameras)
│   ├── classroom_scene08.blend   ← room-hardware-stage snapshot (EEVEE) — adds Classroom_Details (6 outlets, AC unit, light switch, 4 baseboard trims, textured wet-chemical extinguisher, coat hooks, power strip + cable), CAM_ClassroomDetails + 7 per-item hardware cameras (25 feature cameras); 290 objects / 88 materials / 22 textures
│   ├── classroom_scene09.blend   ← Stage-9 Mode D lookdev snapshot — Cycles + packed HDRI World + LGT_Key_Sun + SM_Volumetric_Domain + SM_DustMotes + PBR polish, CAM_Main 35 mm aisle view; 292 objects / 90 materials / 23 packed textures (45,344,324 B)
│   ├── classroom_scene10.blend   ← Stage-10 wood PBR snapshot — the 12 wooden materials rebuilt with 20 packed 4K Poly Haven / derived wood maps + WoodUV layers; 292 objects / 26 cameras / 43 packed textures (218,327,300 B)
│   ├── classroom_scene11.blend   ← Stage-11 snapshot — adds the dedicated 50 mm CAM_TeacherDeskBooksPencil feature camera for the textbooks, spiral notebook, loose pen and pencil on the teacher desk; 293 objects / 27 cameras (35 mm CAM_Main + 26 feature) / 43 packed textures (218,332,836 B; corrected snapshot with Cycles samples 192)
│   ├── classroom_scene12.blend   ← Stage-12 snapshot — CAM_Main moved to the back-right corner as a 16 mm wide establishing view of the whole classroom; same 293 objects / 27 cameras / 43 packed textures (218,332,836 B, Cycles samples 192)
│   ├── classroom_scene13.blend   ← Stage-13 snapshot — viewport passepartout enabled on all 27 cameras at opacity 1.0; same 293 objects / 27 cameras (218,333,764 B, Cycles samples 192)
│   ├── classroom_scene14.blend   ← Stage-14 snapshot — final render settings 1920×1080 @ 100 % PNG RGB and Cycles maximum samples 50 for all 27 cameras; same 293 objects / 27 cameras / 43 packed textures (218,333,764 B)
│   ├── classroom_scene15.blend   ← Stage-15 snapshot — open-notebook "PHOTOSYNTHESIS" spread applied to the five open student books (M_SD_OpenNotebook_Pages + TEX_OpenNotebook_Photosynthesis + OpenNotebookUV); same 293 objects / 27 cameras / 91 materials / 44 packed textures (218,706,883 B)
│   ├── classroom_scene16.blend   ← Stage-16 snapshot — printed antique book labels on the outside faces of 108 spine labels (4 packed Wikimedia scans + 4 M_Book_Label_* materials + LabelUV) and rebuilt high-resolution power-strip cable looping around the strip's left end; 293 objects / 27 cameras / 95 materials / 48 packed textures / 93,828 verts / 95,155 polys / 173,644 tris (221,779,070 B)
│   ├── classroom_scene17.blend   ← Stage-17 snapshot — WoodUV grain projection restored on the 7 wooden meshes rebuilt by scripts 16/24 (walnut bookcase, oak wall shelves, 4 oak baseboard trims, oak coat-hook rail) via scripts/wood_uv.py, and scripts/pbr_polish.py keeps the Stage-9 material polish on rebuilt materials; same 293 objects / 27 cameras / 95 materials / 48 packed textures / 93,828 verts / 95,155 polys / 173,644 tris (221,873,171 B)
│   ├── classroom_scene18.blend   ← current numbered scene (Stage 18) — Poly Haven 4K CC0 "Beige Wall 001" plaster texture (Color/Normal/Roughness, 3 packed maps) on all four walls via the rebuilt M_ENV_Plaster_Wall + world-space WallUV on 17 wall/hallway meshes (+ ENV_Door_Cutter); same 293 objects / 27 cameras / 95 materials / 51 packed textures / 93,828 verts / 95,155 polys / 173,644 tris (229,006,466 B)
│   └── Classroom_Scene.blend     ← identical in-sync copy of the current scene (same contents and SHA-256 as classroom_scene18.blend)
├── renders/
│   ├── main_camera_1920x1080.png        ← CAM_Main (Stage-12 16 mm back-right-corner wide view of the whole classroom), CYCLES max 50 samples + OIDN (Stage 18), 1920×1080: plaster-textured walls, windows, teacher desk, 16 desks, chalkboard + clock, solar mobile, beams, oak floor, labelled bookcase with walnut grain, Einstein quote, science posters, wastebasket (2,740,610 B)
│   ├── teacher_desk_corner_1920x1080.png ← Cycles 1920×1080, max 50 samples (Stage 18): plaster-textured corner walls, teacher desk/chair, left windows + poster pair, rebuilt power strip/cable at the outlet (24 mm temporary camera, removed afterwards; 2,749,047 B)
│   ├── cameras_1080p/                     ← 1080p renders of all 27 current cameras (CAM_Main + 26 feature cameras; added in Stage 14, refreshed in Stage 18), each 1920×1080 PNG at Cycles max 50 samples + OIDN, + labelled 6×5 _contact_sheet.png (28 PNGs, 65,167,116 B; 27 renders 60,713,539 B)
│   ├── previews/                        ← all test renders (all preview folders refreshed in Stage 18 except the 3 historical wastebasket checks)
│   │   ├── feature_cameras/             ← 26 feature-camera previews (640×360, Cycles look, incl. CAM_Door/CAM_Bookcase/CAM_WallShelves/CAM_WorldMap/CAM_BackWallQuote/CAM_TeacherDeskProps/CAM_TeacherDeskBooksPencil/CAM_ClassroomDetails and the 7 hardware item cameras) + 5×6 _contact_sheet.png
│   │   ├── wastebasket/                 ← 3 wastebasket / paper-wad check renders (1152×648)
│   │   ├── posters/                     ← 4 poster QA previews (1280×720) + labelled _poster_contact_sheet.png (refreshed: chalkboard visible in the wide view)
│   │   ├── doors_solar/                 ← 6 door / basketball / solar-system previews (1280×720) + labelled _door_solar_contact_sheet.png
│   │   ├── bookshelves/                 ← 6 bookcase / wall-shelf / world-map previews (1280×720) + labelled _bookshelves_contact_sheet.png (2×3)
│   │   ├── backwall_quote/              ← 3 Einstein-poster previews (1280×720) + labelled _backwall_quote_contact_sheet.png (2×2)
│   │   ├── blackboard/                  ← 4 chalkboard-texture previews (1280×720) + labelled _blackboard_contact_sheet.png (2×2)
│   │   ├── teacher_desk_props/          ← 6 teacher-desk prop previews (1280×720) + labelled _teacher_desk_props_contact_sheet.png (2×3)
│   │   ├── classroom_details/           ← 7 room-hardware previews (1280×720, Cycles look) + labelled _classroom_details_contact_sheet.png (2×4)
│   │   ├── lookdev_cycles/               ← Stage-9 lookdev: 7 Cycles previews (1280×720: main camera, golden-hour wide, windows & sky, sun shafts, backlit dust motes, glass close-up, teacher desk props) + labelled _lookdev_cycles_contact_sheet.png (2×4), refreshed in the Stage-10 wood look, Stage 15/16/17 and again in Stage 18
│   │   └── wood_pbr/                     ← Stage-10 wood PBR: 9 Cycles previews (1280×720: main camera, floor & desks, windows & beams, teacher desk corner, door corner, bookcase & shelves, Atoms poster frame, apple & pencils, world-map frame) + labelled _wood_pbr_contact_sheet.png (3×3)
├── docs/
│   ├── scene_manifest.md         ← full scene manifest, human-readable
│   ├── scene_manifest.json       ← same manifest, machine-readable (every object, bbox, material, light, camera)
│   └── CLASSROOM_QA.md           ← QA report: hierarchy, grounding, clearance, overlaps, warnings
├── textures/                     ← the only external assets (loaded + packed by scripts 11, 14, 16, 18, 19, 20, 22, 24, 26, 28, 34 and 35; 27 files + HDRI/classroom_env.hdr + Wall/beige_wall_001 3 files + Wood/<5 sets> 20 files = 51 files)
│   ├── periodic_table.png        ← 2000×1400, landscape (Periodic table with atomic number, symbol, electron configuration — Britannica)
│   ├── planets_chart.png         ← 1500×1078, landscape ("Our Solar System" chart)
│   ├── atom_model.png            ← 1024×1536, portrait ("ATOMS — Explore the Building Blocks of Matter")
│   ├── volcano_diagram.png       ← 2448×3083, portrait (USGS volcano hazards cutaway, Myers & Driedger 2008)
│   ├── 2k_sun.jpg                ← 2048×1024 equirectangular map (Solar System Scope, CC BY 4.0)
│   ├── 2k_mercury.jpg            ← 2048×1024
│   ├── 2k_venus_atmosphere.jpg   ← 2048×1024
│   ├── 2k_earth_daymap.jpg       ← 2048×1024
│   ├── 2k_moon.jpg               ← 2048×1024
│   ├── 2k_mars.jpg               ← 2048×1024
│   ├── 2k_jupiter.jpg            ← 2048×1024
│   ├── 2k_saturn.jpg             ← 2048×1024
│   ├── 2k_saturn_ring_alpha.png  ← 2048×125 RGBA radial ring strip
│   ├── 2k_uranus.jpg             ← 2048×1024
│   ├── 2k_neptune.jpg            ← 2048×1024
│   ├── world_map.jpg             ← 2476×1942 "The World Political" map (National Geographic via MapTrove)
│   ├── einstein_quote_poster.jpg ← 866×1300 "The true sign of intelligence…" Einstein quote poster (Walmart Images)
│   ├── blackboard_photosynthesis.webp ← 3061×1312 "PHOTOSYNTHESIS" chalk-art chalkboard (Higgsfield image URL)
│   ├── open_notebook_photosynthesis.webp ← 2720×1530 open student-notebook "PHOTOSYNTHESIS" spread (Stage 15; Higgsfield image URL)
│   ├── book_label_barclay.jpg    ← 594×536 "Andrew Barclay bookbinding label 3" antique engraved label (Stage 16; Wikimedia Commons, public domain)
│   ├── book_label_puvill.jpg     ← 2342×1215 "Librería Puvill" red ornate bookseller label (Stage 16; Wikimedia Commons, CC0)
│   ├── book_label_petzman.png    ← 1619×772 "A. P. Petzman bookbinding workshop" bold B/W label (Stage 16; Wikimedia Commons, public domain)
│   ├── book_label_marbled.jpg    ← 960×1286 "Marbled-paper-1869" hand-marbled book paper (Stage 16; Wikimedia Commons, public domain)
│   ├── teacher_book_01_planetbound.jpg ← 1920×1362 "Planet Bound" wrap cover (J.L. Wilson Designs via ArtStation)
│   ├── teacher_book_02_earth_expanded.jpg ← 1920×1286 "Earth Expanded" wrap cover (PSDCovers)
│   ├── teacher_book_03_man_in_space.jpg ← 956×675 "Man in Space" wrap cover (Beetiful Book Covers)
│   ├── fire_extinguisher_wet_chemical.jpg ← 1772×1772 "WET CHEMICAL" fire-extinguisher sign label (Linden Signs & Graphics)
│   ├── HDRI/classroom_env.hdr   ← 4096×2048 Radiance HDR, 17,665,729 B — "Qwantani Afternoon (Pure Sky)" 4K HDRI (Poly Haven, CC0; Greg Zaal & Jarod Guest)
│   ├── Wall/beige_wall_001/     ← Stage-18 4K wall plaster PBR maps (Poly Haven CC0, 4096×4096 JPG; 3 files, 7,102,983 B):
│   │   ├── beige_wall_001_diff_4k.jpg    ← sRGB diffuse (1,103,790 B) → TEX_Wall_BeigeWall001_Color
│   │   ├── beige_wall_001_nor_gl_4k.jpg  ← OpenGL normal (3,386,993 B) → TEX_Wall_BeigeWall001_Normal
│   │   └── beige_wall_001_rough_4k.jpg  ← roughness (2,612,200 B) → TEX_Wall_BeigeWall001_Roughness
│   └── Wood/                    ← Stage-10 4K wood PBR maps (Poly Haven CC0, 4096×4096 JPG; 20 files ≈ 172.6 MB), one folder per set:
│       ├── wooden_floor_01/     ← {diff, nor_gl, rough}_4k.jpg downloaded + derived spec_4k.jpg  → Floor (oak plank floor)
│       ├── dark_wood/           ← {diff, nor_gl, rough}_4k.jpg downloaded + derived spec_4k.jpg  → DarkWood (beams, baseboards, chalk tray/frame, poster frames, coat hooks)
│       ├── oak_veneer_01/       ← {diff, nor_gl, rough}_4k.jpg downloaded + derived spec_4k.jpg  → OakVeneer (window joinery, doors, wall shelf, pencils)
│       ├── teak_veneer/         ← {diff, nor_gl, rough}_4k.jpg downloaded + derived spec_4k.jpg  → Teak (student desks/chairs, wooden apple)
│       └── walnut_veneer/       ← {diff, nor_gl, rough}_4k.jpg downloaded + derived spec_4k.jpg  → Walnut (teacher desk/chair, bookcase)
└── scripts/
    ├── run_all.py                ← one-command rebuild (runs 01 → 06 + 09 + 10 + 11 + 13 + 14 + 16 + 18 + 19 + 20 + 22 + 24 + 26 + 28 + 30 + 31 + 32 + 34 + 35, then optional 07/08/33)
    ├── 01_environment.py         ← collections, room shell, 4 recessed windows, ceiling beams, chalkboard
    ├── 02_world_lights_camera.py ← initial sky world, 8 lights, CAM_Main, resolution / render / colour-management settings (world + lights later superseded by Stage-9 script 26)
    ├── 03_materials_world_lights_retune.py ← retuned procedural materials, initial sky gradient, EEVEE-era light energies (superseded by script 26)
    ├── 04_student_desks.py       ← hero desk + chair, front-left desk, 4 × 4 grid with jittered yaw
    ├── 05_teacher_desk.py        ← walnut/leather teacher desk + chair, brass hardware
    ├── 06_move_teacher_desk_to_corner.py ← moves teacher desk/chair to the far front-left corner + prints clearance checks
    ├── 07_export_manifest_and_blend.py   ← writes docs/scene_manifest.*, blend/classroom_scene18.blend and blend/Classroom_Scene.blend (01–17 snapshots untouched; manifest has per-camera passepartout blocks and render.cycles_samples)
    ├── 08_render_stills.py       ← renders both 1920×1080 Cycles stills at the saved final settings (max 50 samples since Stage 14; enables OptiX/CUDA GPU in-process for clean rebuilds; temporary 24 mm preview camera removed afterwards)
    ├── 09_set_dressing.py        ← Mode C set dressing under 02_Set_Dressing: notebooks, textbooks, pencils, chalk, wastebasket + 9 crumpled paper wads, clock, pendant lights
    ├── 10_feature_cameras.py     ← Mode D: 26 feature cameras in 04_Cameras/CAMS_Feature, incl. CAM_Door, CAM_Bookcase, CAM_WallShelves, CAM_WorldMap, CAM_BackWallQuote, CAM_TeacherDeskProps, the Stage-11 teacher-desk books + pencil close-up CAM_TeacherDeskBooksPencil (50 mm), CAM_ClassroomDetails and one camera per hardware item (CAM_WallOutlets, CAM_ACUnit, CAM_LightSwitch, CAM_BaseboardTrim, CAM_FireExtinguisher, CAM_CoatHooks, CAM_PowerStrip); CAM_Main stays active
    ├── 11_science_posters.py     ← 4 framed science posters in 02_Set_Dressing/FrontWall_ScienceArt + M_Frame_Wood + M_Poster_* (packs the 4 PNGs)
    ├── 12_render_poster_previews.py ← renders the 4 poster QA previews into renders/previews/posters/ (temporary cameras removed afterwards)
    ├── 13_doors_and_corner_ball.py ← right-wall doorway Boolean cut, ENV_Doors (glazed double doors, casing, exterior hall) + SD_DoorCorner basketball
    ├── 14_hanging_solar_system.py ← SD_HangingSolarSystem: 10 textured globes + Saturn ring + brass boom/canopies + cords (packs 11 Solar System Scope maps)
    ├── 15_render_door_solar_previews.py ← renders the 6 door / basketball / solar-system QA previews into renders/previews/doors_solar/
    ├── 16_bookshelves.py         ← SD_BackWallBookcase (walnut case + 111 books) + SD_RightWallShelves (oak wall shelves + 111 books); 5 new M_Book_* materials; Stage 16: 4 packed Wikimedia book-label scans on the outside face of the 108 spine labels (M_Book_Label_* + LabelUV, upright, edges/back untouched, layout unchanged); Stage 17: calls wood_uv.build_wood_uvs() and pbr_polish.polish_materials() at the end so the rebuilt walnut bookcase and oak wall shelf keep their WoodUV grain projection and the 5 rebuilt M_Book_* materials keep the Stage-9 roughness polish
    ├── 17_render_shelf_previews.py ← renders the 6 bookcase / wall-shelf / world-map QA previews into renders/previews/bookshelves/
    ├── 18_world_map.py           ← SD_RightWallMap: framed political world map beside the right-wall shelves (M_Poster_WorldMap from world_map.jpg, packed)
    ├── 19_backwall_quote.py      ← SD_BackWallQuote: framed Einstein quote poster centred on the back wall (M_Poster_EinsteinQuote from einstein_quote_poster.jpg, packed)
    ├── 20_blackboard_texture.py  ← UV-maps ENV_Chalkboard_Slate and rebuilds M_ENV_Slate_Chalkboard around the packed photosynthesis chalkboard WebP
    ├── 21_render_stage_previews.py ← QA-only: refreshes all feature-camera previews, renders the backwall_quote/ and blackboard/ previews
    ├── 22_teacher_desk_props.py  ← Mode C TeacherDesk_Props: 3 scattered textured hardcovers, spiral notebook, pen cup + 3 tools, loose pen/pencil, folded sunglasses, coffee mug, sticky notes, wooden apple (packs 3 book covers)
    ├── 23_render_teacher_desk_previews.py ← QA-only: renders the 6 teacher-desk prop previews into renders/previews/teacher_desk_props/
    ├── 24_classroom_details.py   ← Mode C Classroom_Details: 6 wall outlets, floor-standing AC unit, light switch, 4 baseboard trim infills, fire extinguisher with the packed "WET CHEMICAL" sign label (textures/fire_extinguisher_wet_chemical.jpg), coat hooks, floor surge strip + cable (reuses M_Desk_Steel / M_ENV_OakBeam_*; adds 5 procedural materials + M_FireExtinguisher_Label); Stage 16: cable rebuilt as a smooth 24-segment Catmull-Rom tube looping around the strip's left end into the collar, strip anchor X −2.35; Stage 17: calls wood_uv.build_wood_uvs() and pbr_polish.polish_materials() at the end so the rebuilt oak baseboard trims and coat-hook rail keep WoodUV and the 5 rebuilt plastic/metal/label materials keep the Stage-9 roughness / paper-bump polish
    ├── 25_render_classroom_details_previews.py ← QA-only: renders the 7 room-hardware previews from the saved hardware cameras into renders/previews/classroom_details/ (Cycles look)
    ├── 26_lookdev_cycles_mode_d.py ← Stage-9 Mode D lookdev: Cycles GPU/OIDN/AgX exposure 0.8; packs the 4K HDRI (textures/HDRI/classroom_env.hdr) into the World via Mapping rot Z 128.93° → Background 1.1; LGT_Key_Sun (SUN 5.2 W/m², 2.0°, ~4900 K, 20° elevation from azimuth 195°); subtle fills; SM_Volumetric_Domain (Principled Volume density 0.005, anisotropy 0.65) + SM_DustMotes (560 icospheres r 1.5–3.0 mm in the sun shafts) in 05_Atmosphere; PBR polish (albedo clamp 0.04–0.85, Bump ≤ 0.08, Noise→MapRange roughness, paper micro-bump, Cycles glass with transparent-shadow light path); CAM_Main = 35 mm aisle view, f/5.6 DOF
    ├── 27_render_lookdev_previews.py ← QA-only: renders the 7 Stage-9 Cycles lookdev previews (1280×720, 96 samples) into renders/previews/lookdev_cycles/
    ├── 28_wood_pbr_textures.py   ← Stage-10 wood PBR: loads/packs the 20 wood JPGs (5 sets × Color/Normal/Roughness/Specular) as TEX_Wood_*, adds the per-face grain-aligned WoodUV layer to 127 wooden mesh datablocks (3,240 wood faces), rebuilds the 12 wooden materials around Principled BSDF (Color→HSV→tint→Base Color, Normal→Normal Map, Roughness→Map Range, Specular→Specular IOR Level); geometry/transforms untouched; Stage 17: imports build_wood_uvs from the shared scripts/wood_uv.py helper (also called by 16 and 24)
    ├── 29_render_wood_previews.py ← QA-only: renders the 9 Stage-10 wood PBR previews (1280×720, 96 samples) into renders/previews/wood_pbr/
    ├── 30_main_camera_corner_wide.py ← Stage-12 camera pass: overrides CAM_Main to the back-right corner (3.75, −2.75, 2.05), 16 mm lens aimed at (−2.90, 2.20, 1.05), rot X 83.12° / Z 53.34°, DOF f/5.6 @ 8.350 m, clip 0.08–100; prints room-bounds/inside-mesh checks and a 21-subject framing report; leaves CAM_Main active
    ├── 31_camera_passepartout.py  ← Stage-13 viewport display pass: enables show_passepartout and sets passepartout_alpha = 1.0 on all 27 camera datablocks (CAM_Main + 26 feature cameras; renders unaffected)
    ├── 32_final_render_settings.py ← Stage-14 final render settings: 1920×1080 @ 100 %, PNG RGB 8-bit, opaque film, Cycles maximum samples 50 (adaptive 0.015 / min 16 and OIDN unchanged); shared by all 27 cameras
    ├── 33_render_all_cameras_1080p.py ← Stage-14 render pass (run by run_all --render/--all after 08): renders every current camera (CAM_Main + 26 feature cameras) at 1920×1080 with max 50 samples into renders/cameras_1080p/<CAMERA>.png; enables OptiX/CUDA in-process and restores CAM_Main
    ├── 34_open_notebook_texture.py ← Stage-15 material pass: packs textures/open_notebook_photosynthesis.webp (2720×1530 WebP) as TEX_OpenNotebook_Photosynthesis, adds OpenNotebookUV + the M_SD_OpenNotebook_Pages material to the 5 open student books SM_SD_Textbook_01..05 (30 top page faces, aspect-preserving spread with cream bands); geometry unchanged
    ├── 35_wall_plaster_texture.py ← Stage-18 wall pass: loads/packs the 3 Poly Haven 4K CC0 "Beige Wall 001" maps (diff/nor_gl/rough) as TEX_Wall_BeigeWall001_{Color,Normal,Roughness}, adds world-space planar WallUV (metres) to all 17 M_ENV_Plaster_Wall meshes + ENV_Door_Cutter, rebuilds M_ENV_Plaster_Wall (WallUV → Mapping 1/3.0 → Color sRGB → HSV/tint → Base Color; Normal Map 0.55; Roughness Map Range 0.43–0.90 → 0.62–0.90; 11 nodes, old procedural Noise/ColorRamp/Bump removed); geometry unchanged
    ├── wood_uv.py                ← Stage-17 shared helper (not a build step): build_wood_uvs() adds/refreshes the per-face grain-aligned WoodUV projection (metres, U along the grain) on every mesh that uses one of the 12 wood-PBR materials; used by 28 for the initial pass and by 16/24 after they rebuild their wooden meshes
    ├── pbr_polish.py             ← Stage-17 shared helper (not a build step): mirrors script 26's material polish — Bump cap ≤ 0.08, unlinked Base Color clamp 0.04–0.85, Object→Noise→MapRange roughness variation (0.35–0.65 → rough ±0.05) and paper micro-bump (0.03); called by 16 (M_Book_* materials) and 24 (plastic/metal/label materials) so finished-scene re-runs keep the Stage-9 polish; 26 skips materials that already have the nodes
    └── dev_history/              ← probe scripts and the first (failed) environment attempt, kept for transparency
```

## Opening the scene

Open `blend/classroom_scene18.blend` (or its identical copy `blend/Classroom_Scene.blend`)
in Blender 5.3 or newer (built on 5.3.1). Blender's viewport opens on the rendered scene;
the active camera is `CAM_Main` (Stage 12: 16 mm wide view from the back-right corner across
the whole classroom — windows, teacher desk, student desks, chalkboard, solar mobile,
bookcase, quote and posters) and the render engine is already set to **CYCLES** (maximum **50
samples** since Stage 14, OptiX GPU with CUDA/CPU fallback, OpenImageDenoise, AgX
`Medium High Contrast`, exposure 0.8). Press `F12` to render 1920×1080. Every camera
datablock has its viewport passepartout enabled at opacity 1.0 (Stage 13), so looking through
any camera masks the area outside the frame completely. All 51 external images (4 science posters + the world
map + the Einstein quote poster + the photosynthesis chalkboard + the open-notebook
photosynthesis spread + four antique book-label scans (Stage 16) + 11 solar-system maps +
3 teacher-desk book covers + the wet-chemical extinguisher sign label + the 4K HDRI
`textures/HDRI/classroom_env.hdr` + the 20 wood PBR maps under `textures/Wood/` + the 3 wall
plaster PBR maps under `textures/Wall/beige_wall_001/`) are packed
into the file, so the blends are self-contained. The walls on all four sides now carry the
Stage-18 scanned plaster texture (see `CAM_BackWallQuote.png`, `CAM_Door.png` and the
`lookdev_cycles/` previews). `CAM_Book` looks at the open student book
on desk R1C3, whose pages now show the Stage-15 notebook spread; `CAM_Bookcase` /
`CAM_WallShelves` see the Stage-16 printed labels on the book spines and `CAM_PowerStrip`
shows the rebuilt cable; the bookcase, wall shelf, baseboard trims and coat-hook rail now
show the 4K wood grain again (Stage 17 `WoodUV` fix — check `CAM_Bookcase.png`,
`CAM_WallShelves.png` and `CAM_WorldMap.png`). `blend/classroom_scene17.blend` (Stage-17
wood-UV pass, 95 materials, 48 packed textures, 221,873,171 B), `blend/classroom_scene16.blend` (Stage-16
book-label / cable pass, 95 materials, 48 packed textures, 221,779,070 B),
`blend/classroom_scene15.blend` (Stage-15 open-notebook pass,
218.7 MB), `blend/classroom_scene14.blend` (Stage-14 final render settings, 218.3 MB),
`blend/classroom_scene13.blend` (Stage-13
passepartout pass, 218.3 MB), `blend/classroom_scene12.blend` (Stage-12 corner-wide
`CAM_Main`, 218.3 MB), `blend/classroom_scene11.blend` (Stage-11
teacher-desk camera, 218.3 MB; corrected snapshot with Cycles samples 192), `blend/classroom_scene10.blend` (Stage-10 wood PBR, 43
textures, 218.3 MB), `blend/classroom_scene09.blend` (Stage-9 lookdev, 23 textures,
45.3 MB), `blend/classroom_scene08.blend` (room-hardware stage, EEVEE, 290 objects),
`classroom_scene07.blend` (teacher-desk props stage), `classroom_scene06.blend` (back-wall
quote/chalkboard stage), `classroom_scene05.blend` (world-map stage),
`classroom_scene04.blend` (bookshelf stage), `classroom_scene03.blend` (door/solar stage),
`classroom_scene02.blend` (poster stage) and `classroom_scene01.blend` (pre-poster) are kept
as earlier snapshots.
The door opening is a live non-destructive Boolean on `ENV_Wall_Right` /
`ENV_Baseboard_Right` driven by the hidden `ENV_Door_Cutter` in `ENV_Doors`. Dedicated
saved cameras live in `CAMS_Feature`: `CAM_Door` for the corner doors, `CAM_Bookcase` /
`CAM_WallShelves` for the two shelf units, `CAM_WorldMap` for the framed world map,
`CAM_BackWallQuote` for the Einstein quote poster, `CAM_TeacherDeskProps` for the teacher-desk
props, `CAM_TeacherDeskBooksPencil` for the Stage-11 close-up of the textbooks, spiral
notebook, loose pen and pencil on the teacher desk, `CAM_ClassroomDetails` for the
back-right room-hardware corner overview, and one
dedicated camera per room-hardware item: `CAM_WallOutlets`, `CAM_ACUnit`, `CAM_LightSwitch`,
`CAM_BaseboardTrim`, `CAM_FireExtinguisher` (shows the textured sign label), `CAM_CoatHooks`
and `CAM_PowerStrip` (floor surge strip + cable up to the teacher-area outlet).
Select one and press `Ctrl+Numpad 0` (or set `scene.camera`) to render that shot; each camera
has its viewport passepartout enabled at opacity 1.0 (Stage 13). To render all 27 cameras at
1920 × 1080 with the final 50-sample Cycles settings, run `scripts/33_render_all_cameras_1080p.py`
(27 PNGs into `renders/cameras_1080p/`).

## Rebuilding from scratch

Requires Blender 5.x (tested on 5.3.1). No Python packages or add-ons are needed; the 51
source images live in `textures/` (27 at the top level + `HDRI/classroom_env.hdr` + 3 under
`Wall/beige_wall_001/` + 20 under `Wood/<set>/`) and are packed into the saved blends.

```powershell
# from the "Classroom Scene" folder
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" `
  --background --factory-startup --python scripts/run_all.py -- --all
```

Options after `--`:

| Option | Effect |
|---|---|
| *(none)* | Build only in memory; **no files are written** (good for validating the scripts) |
| `--save` | Also runs `07_export_manifest_and_blend.py`: rewrites `docs/scene_manifest.*`, `blend/classroom_scene18.blend` and `blend/Classroom_Scene.blend` (`blend/classroom_scene01.blend` … `classroom_scene17.blend` are never overwritten) |
| `--render` | Also runs `08_render_stills.py` and `33_render_all_cameras_1080p.py`: rewrites the two 1920×1080 Cycles stills in `renders/` (max 50 samples) and all 27 camera renders in `renders/cameras_1080p/` (1920×1080, max 50 samples); both enable the OptiX/CUDA GPU in the render process when available |
| `--all` | `--save` + `--render` |
| `--reset` | Required only when running from Blender's foreground GUI/Text Editor, because the build wipes all objects and collections in the current file |

> **Warning:** `run_all.py` clears every object and collection in the *currently open* file
> before building. Run it in a fresh file / `--background --factory-startup`, never on a
> `.blend` you care about. It only writes the blend files via `save_as_mainfile(copy=True)`,
> so the currently open file is never overwritten.

Individual steps can also be run in order from Blender's Text Editor or with
`blender --background --python scripts/<file>.py`.

### Pipeline order

| # | Script | What it does |
|---|---|---|
| 01 | `01_environment.py` | Creates the six master collections and the `ENV_*` sub-collections; builds the floor, wall piers/sills/lintels, 4 true recessed windows (linings, casings, sashes, mullion, transoms, glass), ceiling slab + 5 beams, baseboards, and the chalkboard with its tray, 3 chalk sticks and eraser. |
| 02 | `02_world_lights_camera.py` | World background, the sun key, 4 window fill areas, 2 ceiling fills, board wash, `CAM_Main`, 1920×1080, EEVEE sampling/raytracing/shadow settings, and colour management (AgX / `AgX - Medium High Contrast`). |
| 03 | `03_materials_world_lights_retune.py` | Retunes the procedural materials (plaster, oak, glass, slate, chalk, felt…), replaces the flat world with a vertical sky gradient, and sets the final light energies/colors. (The slate's procedural base colour is later replaced by script 20's image texture; the procedural roughness/bump noise is kept.) |
| 04 | `04_student_desks.py` | Builds `SM_Desk_Hero` and `SM_Chair_Hero` (bevel + weighted-normal modifiers), plus the front-left hero placement `SM_Desk_Hero` and 15 desk + 16 chair instances in a 4 × 4 grid with small deterministic yaw/position jitter. |
| 05 | `05_teacher_desk.py` | Builds `SM_TeacherDesk` and `SM_TeacherChair` with walnut, leather blotter, brass hardware and rubber feet. |
| 06 | `06_move_teacher_desk_to_corner.py` | Places the teacher desk at (−3.34, 2.28, 0) and chair at (−3.58, 2.86, 0) with 9° yaw, then prints exact AABB clearances against the sill, baseboard, wall, student row and chalkboard. |
| 09 | `09_set_dressing.py` | Mode C set dressing under `02_Set_Dressing` (self-contained and idempotent — removes only prior `SM_SD_*` objects, `SD_*` child collections and unused `M_SD_*` materials): 9 notebooks, 5 open textbooks, 13 pencils, 7 chalk pieces, a steel wastebasket half-filled with 9 crumpled paper wads, a wall clock and 3 pendant fixtures, each grounded by its evaluated bounding box. |
| 10 | `10_feature_cameras.py` | Mode D feature cameras (self-contained and idempotent — rebuilds only `04_Cameras/CAMS_Feature`, never modifies `CAM_Main`): 26 cameras with 36 mm sensor, DOF focused on their aim target — the 11 original views + `CAM_Door` (24 mm, (2.20, −0.50, 1.30) → (4.15, 2.15, 1.30)), `CAM_Bookcase` (29 mm, (−2.85, 0.45, 1.50) → (−3.30, −3.08, 1.15)), `CAM_WallShelves` (27 mm, (1.55, −1.45, 1.58) → (4.12, −1.40, 1.74)), `CAM_WorldMap` (36 mm, (1.85, 0.20, 1.62) → (4.15, 0.48, 1.75)), `CAM_BackWallQuote` (40 mm, (0.35, −0.35, 1.60) → (0.00, −3.25, 1.74)), `CAM_TeacherDeskProps` (34 mm, (−1.80, 1.30, 1.56) → (−3.42, 2.28, 0.775)), `CAM_TeacherDeskBooksPencil` (50 mm, (−2.50, 1.54, 1.11) → (−3.70, 2.165, 0.750)), `CAM_ClassroomDetails` (30 mm, (0.95, −0.45, 1.52) → (3.75, −2.95, 0.95)) and one dedicated camera per room-hardware item: `CAM_WallOutlets` (45 mm, (−3.42, 0.755, 0.68) → (−4.25, 0.755, 0.29)), `CAM_ACUnit` (34 mm, (2.95, −1.88, 0.70) → (4.08, −2.83, 0.31)), `CAM_LightSwitch` (45 mm, (3.05, 0.55, 1.35) → (4.25, 1.20, 1.20)), `CAM_BaseboardTrim` (35 mm, (−3.45, −0.55, 0.34) → (−4.25, 0.45, 0.10)), `CAM_FireExtinguisher` (40 mm, (3.75, 2.02, 1.02) → (4.04, 3.20, 0.96)), `CAM_CoatHooks` (40 mm, (2.55, −2.05, 1.62) → (2.85, −3.25, 1.72)) and `CAM_PowerStrip` (34 mm, (−1.75, 2.45, 0.55) → (−2.42, 3.20, 0.19)). `CAM_Main` remains the active scene camera. |
| 11 | `11_science_posters.py` | Self-contained and idempotent `FrontWall_ScienceArt` builder: loads and packs the 4 PNGs from `textures/`, creates `M_Frame_Wood` (procedural UV-grain wood) and the 4 `M_Poster_*` materials (`ShaderNodeTexImage` → Principled Base Color, sRGB, roughness 0.75), and builds each `SM_Poster_*` assembly (mitred wooden frame + raised inner molding + backing board + poster print 2 mm proud) baked into the front-wall plane with bevel + weighted-normal modifiers. |
| 13 | `13_doors_and_corner_ball.py` | Idempotent door stage: adds hidden `ENV_Door_Cutter` and non-destructive Boolean `Doors_Opening` modifiers on `ENV_Wall_Right` + `ENV_Baseboard_Right` (real 1.40 × 2.42 m opening at Y 1.45–2.85); builds `ENV_Door_Frame` (oak casing/liners/astragal + brass threshold), two glazed oak leaves `ENV_Door_Leaf_L/R` (2 × 3 lites each, 6 mm glass, lever handles, hinges, kickplates), `ENV_Door_Exterior` (hallway box + bright daylight window) and `SM_DoorCorner_Basketball` in `SD_DoorCorner`. |
| 14 | `14_hanging_solar_system.py` | Idempotent `SD_HangingSolarSystem` builder: loads/packs the 11 Solar System Scope maps, creates 12 `M_Solar_*` materials (UV → image → Base Color; Sun also emissive; ring alpha → Alpha), builds UV spheres for Sun + 8 planets + Moon, Saturn's tilted alpha ring, brass ceiling canopies/boom in `SM_Solar_Frame` and strings in `SM_Solar_Cords`. |
| 07 | `07_export_manifest_and_blend.py` | Read-only inspection → `docs/scene_manifest.json` + `.md` (incl. `render.cycles_samples` and a `passepartout` block on every camera); saves a copy to `blend/classroom_scene18.blend` and `blend/Classroom_Scene.blend`, leaving `blend/classroom_scene01.blend` … `classroom_scene17.blend` untouched. |
| 34 | `34_open_notebook_texture.py` | **Stage-15 open-notebook pass** (idempotent; no vertices/transforms/objects changed): loads/packs `textures/open_notebook_photosynthesis.webp` (2720 × 1530 WebP, 299,064 B) as `TEX_OpenNotebook_Photosynthesis` (44th packed image); builds `M_SD_OpenNotebook_Pages` (UV Map `OpenNotebookUV` → Image Texture sRGB/Cubic/EXTEND → MixRGB band mask → Base Color; Noise → Map Range 0.70–0.82 → Roughness; cream bands `(0.886, 0.869, 0.764)`); adds `OpenNotebookUV` to the 5 open student books `SM_SD_Textbook_01..05` and assigns the new material (4th slot) to their 6 top page faces each (30 faces total). Texture paper crop u 0.045–0.957 / rows 0.050–0.955 is fitted aspect-preserving (1.7915) across the 0.292 m page width → 0.1630 m deep, centred, with 0.0295 m cream bands near/far; the page frame follows each book's baked yaw. Closed notebooks are untouched. |
| 35 | `35_wall_plaster_texture.py` | **Stage-18 wall pass** (idempotent; geometry untouched): loads/packs `textures/Wall/beige_wall_001/beige_wall_001_{diff,nor_gl,rough}_4k.jpg` (4096 × 4096 JPGs, 7,102,983 B, Poly Haven CC0 "Beige Wall 001") as `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}` (the 49th–51st packed images of 51; `bpy.data.images` list indices 30–32; Color sRGB, Normal/Roughness Non-Color); adds/refreshes the world-space planar `WallUV` layer (metres, dominant world normal axis per face, continuous across segments) on all **17 `M_ENV_Plaster_Wall` objects** (back/front/right + 5 left piers/4 lintels/4 sills = 16 room wall boxes, plus hallway walls in `ENV_Door_Exterior`; 224 verts / 168 polys) and on `ENV_Door_Cutter` so Boolean reveals inherit it; rebuilds `M_ENV_Plaster_Wall` (11 nodes, one Principled BSDF): `UVMap(WallUV)` → `Mapping` (scale 1/3.0) → `Tex_Color` (sRGB, Linear, Repeat) → HSV (0.84 / 1.34) → tint (1.00, 1.02, 1.08) → Base Color; `Tex_Normal` (Non-Color) → Normal Map (tangent, `WallUV`, strength 0.55); `Tex_Roughness` (Non-Color) → Map Range (0.43–0.90 → 0.62–0.90) → Roughness; preserves Specular IOR Level 0.32 / IOR 1.5 / Metallic 0 / Coat 0; replaces the procedural Noise/ColorRamp/Bump tree (Bump nodes 28 → 27). Material count stays 95 (56 → 55 procedural, 39 → 40 image-textured); 3 packed images added (48 → 51). |
| 30 | `30_main_camera_corner_wide.py` | **Stage-12 camera pass** (idempotent; edits only the existing `CAM_Main` camera object in `04_Cameras`, nothing added or moved): lens **16 mm** (36 mm sensor, `sensor_fit AUTO`, ~96.7° horizontal / ~64.7° vertical FOV), location **(3.75, −2.75, 2.05)** in the back-right corner (0.50 m from the right wall, 0.50 m from the back wall, 2.05 m above the floor), aimed at **(−2.90, 2.20, 1.05)** → rot X 83.12° / Z 53.34°, DOF on **f/5.6** @ 8.350 m, clip 0.08–100; `scene.camera = CAM_Main`. Prints placement checks (inside room bounds, inside no solid mesh — the haze cube surrounds every camera by design) and a 21-subject framing report (21/21 have geometry in frame). Runs after 28 in `BUILD_SCRIPTS`, overriding script 26's Stage-9 35 mm aisle framing of `CAM_Main`. |
| 31 | `31_camera_passepartout.py` | **Stage-13 viewport pass** (idempotent; edits only camera datablock display properties): sets `show_passepartout = True` and `passepartout_alpha = 1.0` on all 27 camera datablocks — `CAM_Main` + the 26 feature cameras (all 27 were at the 0.5 default in the saved scene12). Viewport-only: no effect on renders, lighting, materials, geometry or camera data; `CAM_Main` stays active. |
| 32 | `32_final_render_settings.py` | **Stage-14 final render settings** (idempotent; scene-level, shared by all 27 cameras): 1920 × 1080 @ 100 %, pixel aspect 1.0, PNG RGB 8-bit, opaque film, and **Cycles maximum samples 50** (`scene.cycles.samples = 50`; adaptive 0.015 / min 16, OIDN denoise and preview samples 64 unchanged). Raises if the engine is not `CYCLES`. |
| 33 | `33_render_all_cameras_1080p.py` | **Stage-14 all-camera render pass** (run by `run_all.py --render/--all` after 08): renders every current camera — `CAM_Main` + the 26 `CAMS_Feature` cameras, 27 total — individually at 1920 × 1080 with max 50 samples + OIDN PNG RGB into `renders/cameras_1080p/<CAMERA>.png`; enables OptiX/CUDA in-process (CPU fallback), restores camera/filepath/output/samples and leaves `CAM_Main` active. 170.9 s on the RTX 3090 (27 PNGs, 1,785,843–2,733,706 B each). |
| 08 | `08_render_stills.py` | Renders both 1920 × 1080 PNG stills with the scene's render settings (CYCLES max 50 samples since Stage 14 + OIDN, OptiX/CUDA GPU enabled in-process when available): `renders/main_camera_1920x1080.png` from `CAM_Main` (Stage-12 16 mm corner-wide whole-room view: windows, teacher desk, 16 desks, chalkboard + clock, solar mobile, beams, oak floor; 35 mm aisle view in Stages 9–11) and `renders/teacher_desk_corner_1920x1080.png` with a temporary 24 mm camera (teacher desk/chair, left windows + poster pair, power strip/outlet) that is removed afterwards. Restores camera, filepath and output settings. |
| 12 | `12_render_poster_previews.py` | QA-only (not part of `run_all.py`): renders four 1280×720 poster previews into `renders/previews/posters/` with temporary cameras and restores the scene. |
| 15 | `15_render_door_solar_previews.py` | QA-only (not part of `run_all.py`): renders six 1280×720 previews of the doors, corner basketball and hanging solar system into `renders/previews/doors_solar/` with temporary cameras and restores the scene. |
| 16 | `16_bookshelves.py` | Idempotent bookshelf stage: builds `SM_Bookcase_BackWall` (walnut case, crown, 8 open compartments, 2 shaker doors + brass knobs) and `SM_Bookcase_BackWall_Books` (111 books) in `SD_BackWallBookcase`; `SM_WallShelf_RightWall` (oak 2-bay × 3-tier wall shelf) and `SM_WallShelf_RightWall_Books` (111 books) in `SD_RightWallShelves`. Adds 5 `M_Book_*` materials; fixed RNG seed 20261230; books are 4–6 boxes each (cover boards, recessed pages, spine bands/labels). **Stage 16:** loads/packs four Wikimedia Commons public-domain / CC0 label scans (`textures/book_label_{barclay.jpg,puvill.jpg,petzman.png,marbled.jpg}`) as `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}`, builds `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}` (UV Map `LabelUV` → Image sRGB/Cubic/EXTEND → Base Color; Noise → Map Range → Roughness 0.58–0.74), adds `LabelUV` + four label slots to the two book meshes, and assigns a label material to the **outside +Y face only** of all 108 spine label boxes (28 / 34 / 20 / 26 per variant), mapped upright without mirroring; edges/back keep plain pages/cream/gold; the 20261230 layout RNG stream and all book geometry are unchanged. Reuses existing `M_Book_Rust` on re-runs (no `.001` duplicates) and ignores the Stage-9 atmosphere cube in its collision check. **Stage 17:** calls `wood_uv.build_wood_uvs()` at the end, restoring `WoodUV` on the rebuilt walnut bookcase and oak wall shelf. |
| 17 | `17_render_shelf_previews.py` | QA-only (not part of `run_all.py`): renders six 1280×720 previews into `renders/previews/bookshelves/` — bookcase and shelf overviews from the saved `CAM_Bookcase` / `CAM_WallShelves`, world-map overview from `CAM_WorldMap`, plus one temporary detail camera per group (removed afterwards); restores the scene. |
| 18 | `18_world_map.py` | Idempotent world-map stage: loads/packs `textures/world_map.jpg` (2476 × 1942), creates `M_Poster_WorldMap` (UVMap → TEX_IMAGE sRGB → Base Color, roughness 0.75), builds `SM_Poster_WorldMap` in `SD_RightWallMap` using the same mitred `M_Frame_Wood` frame + raised molding + backing + print 2 mm proud construction, rotated onto the right wall at (4.25, 0.48, 1.75); checks clearances to shelves/door and all existing meshes. |
| 19 | `19_backwall_quote.py` | Idempotent back-wall quote stage: loads/packs `textures/einstein_quote_poster.jpg` (866 × 1300), creates `M_Poster_EinsteinQuote` (UVMap → TEX_IMAGE sRGB → Base Color, roughness 0.75), builds `SM_Poster_EinsteinQuote` in `SD_BackWallQuote` with the same frame construction, rotated onto the BACK wall (Y = −3.25) centred at X = 0.00, Z = 1.75 (print 0.6995 × 1.0500 m, frame outer 0.8195 × 1.1700 m); checks centring, wall flushness, baseboard/beam clearances and collisions with every other mesh. |
| 20 | `20_blackboard_texture.py` | Idempotent chalkboard re-texture: loads/packs `textures/blackboard_photosynthesis.webp` (3061 × 1312), adds the `UVMap` layer to `ENV_Chalkboard_Slate` (front face 3.6 × 1.5 m, centred cover crop of 1.4 % top/bottom so the 3061:1312 aspect is not stretched), rebuilds `M_ENV_Slate_Chalkboard` as UVMap → TEX_IMAGE (sRGB, Cubic, EXTEND) → Base Color with the procedural slate roughness noise + micro-bump retained, and re-assigns it to the slate. |
| 21 | `21_render_stage_previews.py` | QA-only (not part of `run_all.py`): re-renders all 26 feature-camera previews (640 × 360; every camera in `CAMS_Feature`, incl. `CAM_TeacherDeskBooksPencil.png`) plus three back-wall quote previews and four chalkboard previews (1280 × 720) with the scene's current engine (Cycles since stage 9), temporary detail cameras removed afterwards; restores the scene. |
| 22 | `22_teacher_desk_props.py` | Mode C `TeacherDesk_Props` builder (idempotent): reads the walnut top (Z 0.755) and leather blotter (Z 0.762) heights off `SM_TeacherDesk`; loads/packs the 3 book-cover JPEGs; builds `SM_TeacherBook_01..03` (wrap UVs over back/spine/front), `SM_Notebook_01` (spiral notebook with 15 coil loops), `SM_PenCup` + 3 leaning inserts, `SM_Pen_Loose`, `SM_Pencil_Loose`, `SM_Sunglasses_Frame` + `SM_Sunglasses_Lens`, `SM_CoffeeMug`, `SM_StickyNotes` and `SM_DeskFigurine`; validates surfaces, desk bounds and collisions. |
| 23 | `23_render_teacher_desk_previews.py` | QA-only (not part of `run_all.py`): renders six 1280 × 720 previews of the teacher-desk props into `renders/previews/teacher_desk_props/` (overview from `CAM_TeacherDeskProps`, wide view from `CAM_TeacherDesk`, four temporary close-ups that are removed afterwards). |
| 24 | `24_classroom_details.py` | Mode C `Classroom_Details` builder (idempotent): adds 6 duplex wall outlets (standard 70 × 114 mm matte off-white faceplates with two receptacles, slots, ground holes and screw; Z 0.35) on the front/back/left/right walls, the floor-standing AC cabinet in the back-right corner (light-gray housing, plinth on floor, 7 + 4 angled front louver slats, top exhaust grille, dark control bezel with green LED + label; rear notch clears the right baseboard), the rocker light switch on the right wall by the door (Y 1.20, Z 1.20), 4 left-wall baseboard trim infills under the windows (oak, 0.13 m high, 0.022 m thick), the wall-mounted fire extinguisher on the front wall right section (red cylinder, steel valve/bracket/clamps, gauge, two handles, hose + nozzle, and a UV-mapped 120° front label printed with the supplied "WET CHEMICAL" sign from `textures/fire_extinguisher_wet_chemical.jpg`, packed as `TEX_FireExtinguisher_WetChemical`), the oak coat-hook cubby rail on the back wall right section (5 steel double hooks with ball tips) and the floor surge strip + plug + curved cable at the teacher-area outlet. **Stage 16 cable fix:** anchor moved X −2.40 → −2.35 (plug local x −0.010, still in the outlet at X −2.36), `SM_PowerStrip_Cable` rebuilt with a 134-ring, 24-segment smooth Catmull-Rom cable (radius 0.0034 m, 7,352 tris) that drops from the plug in front of the baseboard, sweeps across the floor, loops around the strip's LEFT end outside the body and enters the strain-relief collar coaxially at local (−0.170, 0, 0.015) — no longer passing through the strip body/outlets; validation ignores the Stage-9 atmosphere cube on re-runs. All meshes rotation/scale baked; checks wall/floor contact, baseboard notch clearances, label UVs and zero unintended overlaps. Adds 6 materials — 5 procedural (`M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Plastic_LightGray`, `M_Metal_Red`, `M_LED_Green`) and 1 image-textured (`M_FireExtinguisher_Label`, 22nd packed external texture) — and reuses `M_Desk_Steel`, `M_ENV_OakBeam_X/Y`. **Stage 17:** calls `wood_uv.build_wood_uvs()` at the end, restoring `WoodUV` on the rebuilt oak baseboard trim infills and coat-hook rail. |
| 25 | `25_render_classroom_details_previews.py` | QA-only (not part of `run_all.py`): renders seven 1280 × 720 previews of the room hardware into `renders/previews/classroom_details/` directly from the saved cameras (`CAM_ClassroomDetails`, `CAM_ACUnit`, `CAM_CoatHooks`, `CAM_LightSwitch`, `CAM_FireExtinguisher`, `CAM_PowerStrip`, `CAM_BaseboardTrim`) with the scene's current engine; no temporary cameras. |
| 26 | `26_lookdev_cycles_mode_d.py` | Stage-9 Mode D lookdev (idempotent; geometry untouched except adding the 2 atmosphere objects): sets CYCLES GPU/OptiX + OIDN, 192 samples (the saved final cap is lowered to 50 samples by Stage-14 script 32), AgX Medium High Contrast exposure 0.8; loads/packs `textures/HDRI/classroom_env.hdr` (4K HDR, 17,665,729 B) as `TEX_HDRI_QwantaniAfternoon` and rebuilds the World (Generated → Mapping rot Z 128.93° → Environment → Background 1.1); replaces the sun with `LGT_Key_Sun` (SUN 5.2 W/m², 2.0°, (1.0, 0.84, 0.66), azimuth 195°, elevation 20°) and lowers the fills (WinFill 6 W each, CeilingFill 14 W each, BoardWash 14 W); adds `SM_Volumetric_Domain` + `M_Atmo_Volumetric_Haze` (Principled Volume density 0.005, anisotropy 0.65, warm tint, volume-only) and `SM_DustMotes` + `M_Atmo_DustMote` (560 low-poly icospheres, r 1.5–3.0 mm, seeded in the sun shafts); PBR polish (Principled BSDF check, base colour clamp 0.04–0.85, Bump ≤ 0.08, Noise→MapRange roughness on 66 flat-roughness materials, paper-grain bump on 11 print materials, `M_ENV_Glass_Window` rebuilt as Cycles glass with Light Path transparent-shadow mix); sets `CAM_Main` to 35 mm at (0, −2.95, 1.50) aimed at (0, 3.25, 1.55), f/5.6 DOF focus 6.20 m. Validates everything and prints a report. |
| 28 | `28_wood_pbr_textures.py` | Stage-10 wood PBR pass (idempotent; no vertex/transform changes): loads and packs 20 4096 × 4096 JPGs as `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}` (Poly Haven CC0 sets `wooden_floor_01`, `dark_wood`, `oak_veneer_01`, `teak_veneer`, `walnut_veneer`; 15 downloaded maps + 5 derived specular maps `clamp(0.70 − 0.40 × roughness)`); adds the `WoodUV` layer (per-face planar UVs in metres, U along the grain = projected longest face edge, fixed local X for the apple) to 127 mesh datablocks (3,240 wood faces); rebuilds the 12 wooden materials: `UVMap(WoodUV)` → `Mapping` (scale 1/tile in metres, rotation Z +90° for the V-grain OakVeneer/Walnut images) → Image Texture Color (sRGB, Linear, Repeat) → HSV → optional multiply tint → Base Color; Normal GL (Non-Color) → Normal Map (tangent, `WoodUV`, strengths 0.15–0.55) → Normal; Roughness (Non-Color) → Map Range → Roughness; Specular (Non-Color) → Specular IOR Level; prints a full report. **Stage 17:** the `WoodUV` projection now lives in the shared `scripts/wood_uv.py` helper (`build_wood_uvs()`), which 28 imports (and checks against its own 12-material list); 16 and 24 call the same helper on re-runs. |
| 29 | `29_render_wood_previews.py` | QA-only (not part of `run_all.py`): renders nine 1280 × 720 Cycles wood PBR previews (96 samples) into `renders/previews/wood_pbr/`: `wood_main_cam.png` (from `CAM_Main`), `wood_floor_desks.png`, `wood_windows_beams.png`, `wood_teacher_desk.png`, `wood_door_corner.png`, `wood_bookcase_shelves.png`, `wood_poster_frame_atoms.png`, `wood_apple_pencils.png` and `wood_frame_worldmap.png` (from `CAM_WorldMap`); temporary cameras are removed afterwards. |
| 27 | `27_render_lookdev_previews.py` | QA-only (not part of `run_all.py`): renders seven 1280 × 720 Cycles lookdev previews (96 samples) into `renders/previews/lookdev_cycles/`: `lookdev_main_cam.png` (from `CAM_Main`), `lookdev_golden_hour_wide.png`, `lookdev_windows_sky.png`, `lookdev_sun_shafts_desks.png`, `lookdev_dust_motes_backlit.png`, `lookdev_glass_window_closeup.png` (temporary cameras, removed afterwards) and `lookdev_teacher_desk_props.png` (from `CAM_TeacherDeskProps`). |
| — | `wood_uv.py` | **Stage-17 shared helper** (not in `BUILD_SCRIPTS`): `build_wood_uvs(meshes=None)` adds/refreshes the `WoodUV` layer (per-face planar UVs in metres, U along the grain = projected longest face edge, fixed local X for `M_Desk_Wood`) on every mesh that uses one of the 12 wood-PBR materials; deduplicates the Stage-10 projection out of 28 and lets 16/24 re-project the meshes they rebuild. Returns stats; never moves vertices or changes materials. |
| — | `pbr_polish.py` | **Stage-17 shared helper** (not in `BUILD_SCRIPTS`): `polish_materials(rough_names=(), paper_names=())` mirrors script 26's Stage-9 material polish — clamp unlinked Base Color to 0.04–0.85, cap Bump ≤ 0.08, add `LD_RoughCoord`/`LD_RoughNoise`/`LD_RoughMap` roughness variation where Roughness is flat, add `LD_PaperCoord`/`LD_PaperNoise`/`LD_PaperBump` paper micro-bump for paper/print materials; called at the end of 16 (5 `M_Book_*`) and 24 (4 plastic/metal + `M_FireExtinguisher_Label` + paper bump), and 26 skips nodes that already exist. |
| — | `renders/previews/` | Test renders saved in-repo (refreshed in Stage 18 with the 4K plaster walls — earlier in Stage 17 wood grain, Stage 16 book-label/cable pass, Stage 15 open-notebook pass, Stage-10 Cycles wood look, feature cameras / back-wall quote / blackboard again in Stage 11/12 — except the early wastebasket checks): `wood_pbr/` (9 wood previews + labelled 3×3 `_wood_pbr_contact_sheet.png`), `lookdev_cycles/` (7 lookdev previews + labelled 2×4 `_lookdev_cycles_contact_sheet.png`), `feature_cameras/` (26 camera previews incl. `CAM_TeacherDeskBooksPencil.png`, `CAM_ClassroomDetails.png`, `CAM_TeacherDeskProps.png`, `CAM_BackWallQuote.png`, `CAM_WorldMap.png`, `CAM_WallShelves.png`, `CAM_Bookcase.png`, `CAM_Door.png` and the 7 hardware item cameras + 5×6 labelled `_contact_sheet.png`), `wastebasket/` (3 bin/paper checks, 1152×648), `posters/` (4 poster checks + contact sheet), `doors_solar/` (6 door/solar checks + contact sheet), `bookshelves/` (6 bookcase/shelf/world-map checks + 2×3 contact sheet), `backwall_quote/` (3 Einstein-poster checks + 2×2 contact sheet), `blackboard/` (4 chalkboard checks + 2×2 contact sheet), `teacher_desk_props/` (6 teacher-desk previews + 2×3 contact sheet) and `classroom_details/` (7 room-hardware previews + 2×4 contact sheet). |

## Scene structure

```
Scene Collection
├── 00_Environment
│   ├── ENV_Floor         (1)   oak plank floor, top at Z = 0
│   ├── ENV_Walls         (24)  wall piers, sills, lintels, baseboards
│   ├── ENV_Windows       (72)  4 windows × 18 parts (casings, linings, sashes, mullion, transoms, glass)
│   ├── ENV_Ceiling       (6)   slab + 5 beams
│   ├── ENV_Chalkboard    (12)  slate, frame, tray, 3 chalk sticks, 2 eraser parts
│   └── ENV_Doors         (5)   ENV_Door_Frame, ENV_Door_Leaf_L, ENV_Door_Leaf_R, ENV_Door_Exterior + hidden ENV_Door_Cutter
├── 01_Hero_Assets
│   ├── Hero_StudentDesks (32)  16 desks (SM_Desk_Hero, SM_Desk_R1C2 … SM_Desk_R4C4)
│   │                           16 chairs (SM_Chair_Hero, SM_Chair_R1C2 … SM_Chair_R4C4)
│   └── Hero_TeacherDesk  (2)   SM_TeacherDesk, SM_TeacherChair
├── 02_Set_Dressing       (0)   master collection for dressing, posters, corner ball + solar mobile
│   ├── SD_Notebooks      (9)   SM_SD_Notebook_01..08 (student desks) + _09 (teacher blotter)
│   ├── SD_Textbooks      (5)   SM_SD_Textbook_01..05 (open, on student desks; top page faces use `M_SD_OpenNotebook_Pages` + `OpenNotebookUV` — Stage 15)
│   ├── SD_Pencils        (13)  SM_SD_Pencil_01..12 (student desks) + _13 (teacher blotter)
│   ├── SD_Wastebasket    (10)  SM_SD_Wastebasket_01 (steel bin) + SM_SD_CrumpledPaper_01..09
│   ├── SD_Chalk          (7)   SM_SD_Chalk_White_01..03, _Yellow_01..02, _Pink_01..02 (on the tray)
│   ├── SD_WallClock      (1)   SM_SD_Clock (above the chalkboard, centred on X = 0)
│   ├── SD_PendantLights  (3)   SM_SD_Pendant_01..03 (share SM_SD_Pendant_01_mesh)
│   ├── FrontWall_ScienceArt (4) SM_Poster_PeriodicTable, SM_Poster_Planets, SM_Poster_AtomModel, SM_Poster_VolcanoDiagram
│   ├── SD_DoorCorner     (1)   SM_DoorCorner_Basketball (dia. 0.24 m on the floor by the corner doors)
│   ├── SD_HangingSolarSystem (13) SM_Solar_Sun, _Mercury, _Venus, _Earth, _Moon, _Mars, _Jupiter, _Saturn, _SaturnRing, _Uranus, _Neptune, _Frame, _Cords
│   ├── SD_BackWallBookcase (2)  SM_Bookcase_BackWall (walnut case) + SM_Bookcase_BackWall_Books (111 books)
│   ├── SD_RightWallShelves (2)  SM_WallShelf_RightWall (oak shelves) + SM_WallShelf_RightWall_Books (111 books)
│   ├── SD_RightWallMap   (1)   SM_Poster_WorldMap (framed political world map next to the wall shelves)
│   ├── SD_BackWallQuote  (1)   SM_Poster_EinsteinQuote (framed Einstein quote poster centred on the back wall)
│   ├── TeacherDesk_Props (15)  SM_TeacherBook_01..03, SM_Notebook_01, SM_PenCup, SM_PenCup_Pen_01, SM_PenCup_Pen_02, SM_PenCup_Pencil_03, SM_Pen_Loose, SM_Pencil_Loose, SM_Sunglasses_Frame, SM_Sunglasses_Lens, SM_CoffeeMug, SM_StickyNotes, SM_DeskFigurine
│   └── Classroom_Details (15)  SM_WallOutlet_Front_Teacher, _Front_Right, _Back_Right, _Back_Left, _Left_Window, _Right_Back, SM_AC_Unit, SM_LightSwitch, SM_Baseboard_Trim_01..04, SM_FireExtinguisher, SM_CoatHooks, SM_PowerStrip_Cable
├── 03_Lights            (8)   LGT_Key_Sun (SUN, golden-hour key, replaces LGT_Sun_Key), LGT_WinFill_01..04, LGT_CeilingFill_01/02, LGT_BoardWash
├── 04_Cameras           (1)   CAM_Main (active scene camera — 16 mm back-right-corner wide whole-room view since Stage 12; was 35 mm central-aisle in Stages 9–11; passepartout on, alpha 1.0 — as on all 27 cameras — since Stage 13)
│   └── CAMS_Feature     (26)  CAM_ACUnit, CAM_BackWallQuote, CAM_BaseboardTrim, CAM_Blackboard, CAM_BlackboardDetail, CAM_Book, CAM_Bookcase, CAM_ClassroomDetails, CAM_Clock, CAM_CoatHooks, CAM_DeskRow, CAM_Door, CAM_FireExtinguisher, CAM_LampDetail, CAM_Lamps, CAM_LightSwitch, CAM_PowerStrip, CAM_StudentDesks, CAM_TeacherDesk, CAM_TeacherDeskBooksPencil, CAM_TeacherDeskDetail, CAM_TeacherDeskProps, CAM_WallOutlets, CAM_WallShelves, CAM_Windows, CAM_WorldMap
└── 05_Atmosphere        (2)   SM_Volumetric_Domain (bounded Principled Volume haze cube), SM_DustMotes (560 sunlit dust-mote icospheres)
```

Naming: `ENV_*` for the room shell (`ENV_Door_*` for the corner doorway), `SM_<Asset>_<Part|Slot>`
for mesh assets, `SM_SD_*` for Mode C set dressing, `SM_Poster_*` for the six framed prints
(4 science posters + world map + Einstein quote), `SM_TeacherBook_*`, `SM_Notebook_01`,
`SM_PenCup*`, `SM_Pen_Loose`, `SM_Pencil_Loose`, `SM_Sunglasses_*`, `SM_CoffeeMug`,
`SM_StickyNotes`, `SM_DeskFigurine` for the 15 teacher-desk props, `SM_WallOutlet_*`,
`SM_AC_Unit`, `SM_LightSwitch`, `SM_Baseboard_Trim_*`, `SM_FireExtinguisher`, `SM_CoatHooks`
and `SM_PowerStrip_Cable` for the 15 room-hardware objects, `SM_Volumetric_Domain` and
`SM_DustMotes` for the Stage-9 atmosphere objects, `SM_DoorCorner_Basketball`
for the corner ball, `SM_Solar_*` for the hanging solar system, `SM_Bookcase_*` /
`SM_WallShelf_*` for the bookshelves and their books, `M_*` for materials (`M_ENV_*`,
`M_Hero_*`, `M_SD_*`, `M_Frame_Wood`, `M_Poster_*`, `M_Door_*`, `M_Solar_*`, `M_Book_*`,
`M_TeacherBook_*`, `M_TeacherDesk_*`, `M_Paper_Matte`, `M_Desk_Wood`, `M_Desk_Steel`,
`M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Plastic_LightGray`, `M_Metal_Red`, `M_LED_Green`,
`M_FireExtinguisher_Label`, `M_Atmo_Volumetric_Haze`, `M_Atmo_DustMote`), `LGT_*` for
lights (`LGT_Key_Sun`, `LGT_WinFill_*`, `LGT_CeilingFill_*`, `LGT_BoardWash`), `CAM_*` for
cameras (`CAM_ClassroomDetails` overview + `CAM_WallOutlets`, `CAM_ACUnit`, `CAM_LightSwitch`,
`CAM_BaseboardTrim`, `CAM_FireExtinguisher`, `CAM_CoatHooks`, `CAM_PowerStrip` for the
hardware items); texture datablocks are `TEX_Poster_*`, `TEX_Solar_*`,
`TEX_Chalkboard_Photosynthesis`, `TEX_TeacherBook_01..03`, `TEX_FireExtinguisher_WetChemical`
and `TEX_HDRI_QwantaniAfternoon`.

### Set dressing (Mode C)

48 `SM_SD_*` objects (44 unique meshes — the 3 pendants share one mesh), all at scale
(1, 1, 1); every tabletop object's evaluated bounding-box minimum Z is snapped to its
support surface:

| Group | Count | Grounded at | Notes |
|---|---|---|---|
| Notebooks | 9 | student desks Z = 0.76 (8) · teacher blotter Z = 0.762 (1) | blue / green / red covers, cream paper block, dark spine; yaw follows the jittered desk |
| Open textbooks | 5 | student desks Z = 0.76 | teal / burgundy / ochre covers, fanned open page blocks |
| Pencils | 13 | student desks Z = 0.76 (12) · teacher blotter Z = 0.762 (1) | yellow painted hex barrel, wood cone, graphite tip, pink eraser, brass ferrule |
| Chalk pieces | 7 | chalk tray shelf Z = 0.935 | 3 white, 2 yellow (reuses `M_ENV_Chalk_White` / `M_ENV_Chalk_Yellow`), 2 pink, behind the tray lip |
| Wastebasket | 1 | floor Z = 0.0 | galvanised steel, tapered, X 2.76–3.08 · Y 2.78–3.10, rim Z 0.336, inner floor Z 0.014 |
| Crumpled paper | 9 | stacked inside the bin (3 bottom, 3 middle, 3 top) | three wad sizes, Z 0.015–0.184 (top ≈ 53 % of the bin's 0.322 m interior depth), max 13 mm from the inner wall, no poke-through |
| Wall clock | 1 | mounted on the front wall face Y = 3.25 | Z 2.654–3.026, X ±0.186, centred above the chalkboard |
| Pendant lights | 3 | canopy on the beam underside Z = 2.96 | at (−1.90, −1.30), (−2.10, 0.00), (2.40, 1.30); rim Z = 2.14 |

All 25 student-desk tabletop items sit inside their desk's footprint, the teacher notebook
and pencil sit on the leather blotter, and the 7 new chalk pieces are clear of the 3
original `ENV_Chalk_*` sticks and the eraser on the tray. Each paper wad is a single
flat-shaded 320-face crumpled icosphere (162 verts), clamped against 8–11 random fold
planes and dented, baked into its own mesh. Dressing materials: 24 new untextured
Principled `M_SD_*` materials (including `M_SD_Paper_Crumpled` for the wads), plus the 2
reused chalk materials.

**Pendant lights** are modelled fixtures only: brass canopy, cord, brass lamp holder,
enamel shade, cream reflector and a bulb with `M_SD_Bulb_Emissive` (emission
(1.0, 0.70, 0.38), strength 14.0). They are emissive mesh materials, **not** light
objects — `03_Lights` stays at 8 lights, and the pendants add visible glow without
changing the lighting rig.

### Framed science posters (`02_Set_Dressing/FrontWall_ScienceArt`)

`11_science_posters.py` mounts four framed educational posters on the front wall face
(`Y = 3.25`) as four single-mesh assemblies, each carrying `M_Frame_Wood` for the frame
and backing plus its own `M_Poster_*` material for the print:

| Object | Poster material | Source texture | Pixels | Orientation | Print W × H | Frame outer W × H | Wall band | Frame X range | Frame Z range |
|---|---|---|---|---|---|---|---|---|---|
| `SM_Poster_PeriodicTable` | `M_Poster_PeriodicTable` | `textures/periodic_table.png` | 2000 × 1400 | landscape | 0.914 × 0.640 m | 1.024 × 0.750 m | left of chalkboard (behind teacher desk) | −4.150 … −3.126 | 1.67 … 2.42 |
| `SM_Poster_Planets` | `M_Poster_Planets` | `textures/planets_chart.png` | 1500 × 1078 | landscape | 0.891 × 0.640 m | 1.001 × 0.750 m | left of chalkboard (behind teacher desk) | −2.986 … −1.985 | 1.67 … 2.42 |
| `SM_Poster_AtomModel` | `M_Poster_AtomModel` | `textures/atom_model.png` | 1024 × 1536 | portrait | 0.573 × 0.860 m | 0.683 × 0.970 m | right of chalkboard | 2.249 … 2.933 | 1.35 … 2.32 |
| `SM_Poster_VolcanoDiagram` | `M_Poster_VolcanoDiagram` | `textures/volcano_diagram.png` | 2448 × 3083 | portrait | 0.683 × 0.860 m | 0.793 × 0.970 m | right of chalkboard | 3.093 … 3.886 | 1.35 … 2.32 |

All four are flush on the wall (`Y = 3.25` at the back) and project 0.041 m into the room
(`Y = 3.209 … 3.250`), with rotation `(0, 0, 0)` and scale `(1, 1, 1)` — geometry is baked
in the wall plane. Each `SM_Poster_*` has 44 verts / 39 polys / 78 tris and two
non-destructive modifiers: Bevel (2.2 mm, 2 segments, 35° angle limit) and Weighted
Normal (face-area, keep sharp).

**Frame construction and materials**

- `M_Frame_Wood` (4 users): a procedural walnut/honey wood — `UVMap` → two stretched
  Noise layers (`Grain Streaks` + `Fine Figure`, multiplied) → three-stop warm brown
  ramp (linear albedo 0.055 / 0.205 / 0.455 max) → Principled Base Color, roughness
  0.42–0.60 driven by the grain, subtle bump, specular 0.38, coat 0.08. Frame UVs are in
  metres, so grain runs along each rail; a per-poster UV offset avoids cloned grain.
- Each wooden frame is a closed mitred ring: 55 mm wide rails, 34 mm deep, plus a
  29 mm raised inner molding that stands a further 7 mm proud (sunk 1 mm into the rail
  face to avoid coplanar faces). A 12 mm backing board sits flush on the wall, inset
  3 mm behind the rails.
- `M_Poster_*` (1 user each): `UVMap` → `ShaderNodeTexImage` (`Poster Image`, sRGB,
  Cubic interpolation, extension `EXTEND`) → Principled BSDF **Base Color**; Roughness
  **0.75**, Specular IOR Level 0.25, Metallic 0, Coat 0 — matte/satin paper.
- The poster print plane sits at `Y = 3.236`, exactly **+0.002 m proud** of the backing
  face (`Y = 3.238`) and 20 mm recessed behind the 34 mm frame face (`Y = 3.216`; 27 mm
  behind the molding), so there is no Z-fighting. Its UVs map the exact clear opening
  `W × H` to 0…1; the 4 mm perimeter hidden under the rails maps just outside 0…1 and
  uses `EXTEND`, so the visible print is never cropped and the bevel on the plane's
  outer edge is hidden.
- The four PNGs are loaded from `textures/`, **packed into the .blend** (self-contained)
  and stored with the relative path `//../textures/<file>` (correct from
  `blend/*.blend`). Image datablocks: `TEX_Poster_PeriodicTable`, `TEX_Poster_Planets`,
  `TEX_Poster_AtomModel`, `TEX_Poster_VolcanoDiagram`. Source files stay in `textures/`.

**Layout on the front wall**

- Left clear band `X −4.25 … −1.885` (between the wall corner and the chalkboard frame):
  the two landscape frames occupy `X −4.150 … −1.985`, leaving 0.100 m to the wall corner
  and 0.100 m to the chalkboard frame, 0.140 m between the frames. Tops at Z 2.42, bottoms
  at Z 1.67 — 0.67 m above the teacher chair back (Z 0.998) and 0.91 m above the desk
  (Z 0.762).
- Right clear band `X 1.885 … 4.25`: the two portrait frames occupy `X 2.249 … 3.886`,
  leaving 0.364 m to the chalkboard frame and 0.364 m to the right wall, 0.160 m between
  the frames. Tops at Z 2.32, bottoms at Z 1.35 — clear of the wastebasket (top Z 0.339)
  and below the sightline of the right pendant lamp (rim Z 2.14 at Y 1.30) from the
  central aisle.
- No poster overlaps the chalkboard zone (`|X| < 1.885`), wall clock (`X ±0.186`,
  Z 2.654–3.026) or ceiling beams. Test previews are in `renders/previews/posters/`.

### Corner double doors and basketball (`ENV_Doors`, `SD_DoorCorner`)

`13_doors_and_corner_ball.py` cuts a real doorway through the right wall by the front-right
corner (the corner with the wastebasket) and builds closed double doors with glazed upper
lites, plus a basketball on the floor in that corner. There was no basketball object in the
earlier scene, so the corner ball was added with the doors as part of this stage.

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `ENV_Door_Cutter` (hidden) | `ENV_Doors` | 4.200–4.560 / 1.450–2.850 / −0.020–2.420 | 8 / 6 / 12 | `M_ENV_OakWindow_Z` | none |
| `ENV_Door_Frame` | `ENV_Doors` | 4.203–4.500 / 1.325–2.975 / 0.000–2.550 | 160 / 108 / 264 | `M_ENV_OakWindow_Z`, `M_Hero_Brass_Hardware` | Bevel, WeightedNormal |
| `ENV_Door_Leaf_L` | `ENV_Doors` | 4.2745–4.368 / 1.4925–2.144 / 0.020–2.360 | 452 / 330 / 816 | `M_ENV_OakWindow_Z`, `M_ENV_Glass_Window`, `M_Hero_Brass_Hardware` | Bevel, WeightedNormal |
| `ENV_Door_Leaf_R` | `ENV_Doors` | 4.2745–4.368 / 2.156–2.8075 / 0.020–2.360 | 452 / 330 / 816 | same | Bevel, WeightedNormal |
| `ENV_Door_Exterior` | `ENV_Doors` | 4.500–5.650 / 0.900–3.400 / −0.060–3.020 | 96 / 72 / 144 | `M_ENV_Plaster_Wall`, `M_ENV_Plaster_Ceiling`, `M_ENV_OakFloor_Worn`, `M_Door_Hallway_Daylight`, `M_ENV_OakWindow_Z` | none |
| `SM_DoorCorner_Basketball` | `SD_DoorCorner` | 3.380–3.620 / 2.700–2.940 / 0.000–0.240 | 1,382 / 1,408 / 2,760 | `M_Door_Basketball`, `M_SD_Graphite` | none |

**Opening and frame**

- `ENV_Wall_Right` (0.25 m thick, X 4.25–4.50) and `ENV_Baseboard_Right` each carry a
  non-destructive Boolean **DIFFERENCE** modifier named `Doors_Opening` using the hidden
  `ENV_Door_Cutter` (cutter Y 1.45–2.85, Z −0.02–2.42, X 4.20–4.56). The base mesh stays
  intact, so the opening is a real through-wall cut, not a decal; the cutter has
  `hide_render = True` and is hidden from view.
- Rough opening: **1.40 m wide × 2.42 m tall**, centred at Y 2.15 (Y 1.45–2.85). Inside it
  the oak jamb liners (50 mm) leave a clear opening **Y 1.50–2.80 (1.30 m) × Z 0.018–2.37**.
  A brass threshold/saddle fills the floor of the opening (Z 0–0.018); hinges/pivot stops
  sit at Y 1.555 and 2.745.
- Room-side casing stands 28 mm proud of the wall (oak face at X 4.222): side casings
  Y 1.35–1.45 and 2.85–2.95, header casing Z 2.42–2.52, crown cap Y 1.325–2.975 at
  Z 2.52–2.55. The old baseboard ends butt under the casing edges. Applied oak stops line
  the jambs and head; an oak astragal covers the meeting gap at Y 2.15.
- Two closed oak leaves sit at X 4.322–4.368 (46 mm thick, 0.644 m wide × 2.34 m tall):
  `ENV_Door_Leaf_L` Y 1.500–2.144 and `ENV_Door_Leaf_R` Y 2.156–2.800, leaving a 12 mm
  meeting gap under the astragal. Each leaf has 95 mm stiles, bottom/ lock/ top rails, a
  recessed lower panel with a raised field, **six glass lites (2 × 3)** formed by oak
  muntins over one glass sheet, a brass lever + rose on the meeting stile, three brass
  hinges on the outer edge, and a brass kick plate.
- Glass reuses `M_ENV_Glass_Window` (alpha 0.12, roughness 0.035, transparent shadow).
  Oak reuses `M_ENV_OakWindow_Z` (true vertical grain, matching the window/door joinery).
  Brass reuses `M_Hero_Brass_Hardware`. No light objects were added.
- `ENV_Door_Exterior` is an unlit hallway box behind the wall (X 4.50–5.65, Y 0.90–3.40,
  floor at Z 0–−0.06, ceiling at 2.92–3.02) with plaster walls, oak floor and a bright
  oak-framed four-lite daylight window on the far wall at X 5.54–5.55, Y 1.72–2.86,
  Z 1.20–2.36 (`M_Door_Hallway_Daylight`, emission strength 1.35). It is what the door
  lites show from the room.

**Basketball**

- `SM_DoorCorner_Basketball` is a 0.24 m diameter orange sphere (radius 0.12 m) with
  pebbled-leather bump (`M_Door_Basketball`, roughness 0.72) and three graphite seam rings
  (`M_SD_Graphite`), centred at **(3.50, 2.82, 0.12)** — resting exactly on the floor
  (Z 0–0.24), 0.59 m in front of the door casing, clear of the wastebasket (X 2.76–3.08,
  Y 2.78–3.10) and the front/right baseboards.
- Preview renders: `renders/previews/doors_solar/door_view.png`,
  `door_closeup_lites.png`, `corner_basketball.png`.

### Hanging solar system (`SD_HangingSolarSystem`)

`14_hanging_solar_system.py` builds a 3D mobile hung from the ceiling slab over the central
desk area, between the beams at Y = −1.30 and Y = 0.00. All 13 objects are at rotation
(0, 0, 0) and scale (1, 1, 1) (axial tilts are baked into the sphere meshes); the globes are
smooth-shaded UV spheres with a duplicated seam column so every equirectangular map maps
0…1 around and 0…1 pole-to-pole.

| Object | Radius (m) | World centre (x, y, z) | Axial tilt | Map (`textures/`) | Material / roughness |
|---|---|---|---|---|---|
| `SM_Solar_Sun` | 0.190 | (−0.25, −0.60, 2.43) | 7.25° | `2k_sun.jpg` | `M_Solar_Sun` 0.46 + emission 1.6 |
| `SM_Solar_Mercury` | 0.032 | (0.02, −0.46, 2.30) | 0.03° | `2k_mercury.jpg` | `M_Solar_Mercury` 0.88 |
| `SM_Solar_Venus` | 0.050 | (0.23, −0.74, 2.17) | 177.40° | `2k_venus_atmosphere.jpg` | `M_Solar_Venus` 0.82 |
| `SM_Solar_Earth` | 0.055 | (0.48, −0.52, 2.38) | 23.44° | `2k_earth_daymap.jpg` | `M_Solar_Earth` 0.55 |
| `SM_Solar_Moon` | 0.015 | (0.595, −0.56, 2.38) | 6.68° | `2k_moon.jpg` | `M_Solar_Moon` 0.90 |
| `SM_Solar_Mars` | 0.040 | (0.73, −0.70, 2.21) | 25.19° | `2k_mars.jpg` | `M_Solar_Mars` 0.86 |
| `SM_Solar_Jupiter` | 0.130 | (1.07, −0.50, 2.34) | 3.13° | `2k_jupiter.jpg` | `M_Solar_Jupiter` 0.82 |
| `SM_Solar_Saturn` | 0.108 | (1.50, −0.68, 2.12) | 26.73° | `2k_saturn.jpg` | `M_Solar_Saturn` 0.82 |
| `SM_Solar_SaturnRing` | 0.130–0.215 (ring) | (1.50, −0.68, 2.12) | 26.73° + −18° yaw | `2k_saturn_ring_alpha.png` | `M_Solar_SaturnRing` 0.78, alpha blended |
| `SM_Solar_Uranus` | 0.075 | (1.87, −0.50, 2.38) | 97.77° | `2k_uranus.jpg` | `M_Solar_Uranus` 0.78 |
| `SM_Solar_Neptune` | 0.072 | (2.21, −0.68, 2.21) | 28.32° | `2k_neptune.jpg` | `M_Solar_Neptune` 0.80 |

- **Suspension:** `SM_Solar_Frame` (brass, reused `M_Hero_Brass_Hardware`) holds two round
  ceiling canopies at X 0.20 and 1.73 on the ceiling slab (Y −0.60, Z 3.176–3.200), a
  2.86 m boom rod from X −0.47 to 2.40 at Z 2.78 with end knobs and collars, and small
  canopy bosses. `SM_Solar_Cords` (charcoal cord, `M_Solar_Cord`) contains the two
  suspension wires plus ten vertical/slightly splayed planet strings from the boom to each
  globe's top. The Sun hangs at the left end; the planets run left-to-right in order
  Mercury → Neptune, staggered in Y (−0.50 … −0.74) and Z (2.12 … 2.43).
- **Materials:** each planet uses `UVMap` → `ShaderNodeTexImage` (sRGB, Cubic, EXTEND) →
  Principled Base Color, Specular 0.25–0.28, Metallic 0, Coat 0. The Sun links the same
  texture into **Emission Color** (strength 1.6) as well as Base Color. Saturn's ring maps
  the 2048 × 125 RGBA strip radially (u = inner→outer, v = 0.5), linking Color to Base
  Color and Alpha to Principled Alpha (`surface_render_method = BLENDED`).
- **Textures:** the eleven 2K JPG/PNG maps from
  `https://www.solarsystemscope.com/textures/` are loaded from `textures/`, packed into
  the `.blend`, and stored with relative paths `//../textures/<file>`
  (`TEX_Solar_*` datablocks). They are licensed **CC BY 4.0** (Attribution 4.0
  International) — see Credits.
- **Clearances:** mobile extent X −0.489 … 2.419, Y −0.874 … −0.370, Z 2.012 … 3.200.
  Nearest beam edges: Y −1.21 (0.336 m clear) and Y −0.09 (0.280 m clear). Lowest point
  (Saturn) is 2.012 m above the floor, well above the desks (0.76 m) and clear of all three
  pendant lamps (none lies inside the mobile footprint). Canopies are flush on the ceiling
  slab at Z 3.20. No lights are added; the mobile is static (no animation).
- **Scale note:** sizes and distances are deliberately compressed/exaggerated for a
  readable classroom mobile (the Sun is 0.38 m wide, Jupiter 0.26 m, Earth 0.11 m) rather
  than true planetary proportions. Earth's Moon is included; Pluto and dwarf planets are not.
- Preview renders: `renders/previews/doors_solar/solar_system_full.png`,
  `solar_system_inner.png`, `solar_system_outer.png`; the mobile also appears overhead in
  the refreshed `renders/main_camera_1920x1080.png`.

### Bookshelves and books (`SD_BackWallBookcase`, `SD_RightWallShelves`)

`16_bookshelves.py` builds a walnut bookcase against the back wall in the back-left corner
and matching oak wall bookshelves on the free right sidewall. The left sidewall is entirely
windows (only ~0.35 m piers between casings), so the wall-mounted shelving went on the
right sidewall and the floor bookcase on the back wall.

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Bookcase_BackWall` | `SD_BackWallBookcase` | −4.104…−2.496 / −3.223…−2.8585 / 0.000…2.135 | 576 / 534 / 1,044 | `M_Hero_TeacherDesk_Walnut`, `M_Hero_Brass_Hardware` | Bevel, WeightedNormal |
| `SM_Bookcase_BackWall_Books` | `SD_BackWallBookcase` | −4.033…−2.579 / −3.135…−2.929 / 0.705…2.045 | 4,752 / 3,564 / 7,128 | 10 cover materials + `M_Book_Pages` + `M_SD_Brass` + 4 `M_Book_Label_*` (16 slots) | none |
| `SM_WallShelf_RightWall` | `SD_RightWallShelves` | 4.010…4.250 / −2.450…−0.350 / 1.200…2.220 | 56 / 42 / 84 | `M_ENV_OakWindow_Y` | Bevel, WeightedNormal |
| `SM_WallShelf_RightWall_Books` | `SD_RightWallShelves` | 4.031…4.246 / −2.398…−0.408 / 1.300…2.502 | 4,784 / 3,588 / 7,176 | same 16 slots | none |

**Back-wall walnut bookcase**

- Sits against `ENV_Wall_Back` (room face Y = −3.25), X −4.08…−2.52, front face Y −2.902,
  depth 0.32 m, height 2.135 m (crown top). Back edge Y −3.223 sits 5 mm in front of the
  0.13 m baseboard face (−3.228); full object bbox including crown overhang is
  X −4.104…−2.496, Y −3.223…−2.859, Z 0…2.135.
- Construction: 35 mm side panels, 14 mm back panel, recessed toe-kick plinth, bottom board,
  lower centre stile, fixed shelf at Z 0.705, upper centre divider, three open shelves
  (tops Z 1.065 / 1.390 / 1.710, 32 mm thick, front edge recessed 20 mm at Y −2.922), a
  two-step crown cap (top Z 2.135) and two shaker-style cabinet doors (Z 0.132…0.650) with
  recessed panels and brass knobs. Walnut reuses `M_Hero_TeacherDesk_Walnut` (object-space
  grain along X); brass reuses `M_Hero_Brass_Hardware`. Bevel 1.8 mm + Weighted Normal.
- 2 bays × 4 rows = **8 book compartments**; compartment widths 0.730 m; clear heights
  0.328 / 0.293 / 0.288 / 0.370 m. Book counts per bay: left `[15, 13, 14, 15]`, right
  `[13, 14, 14, 13]` = **111 books**.
- Clearances: 0.128 m from the nearest window casing (X −4.232), 0.211 m from student desk
  `SM_Desk_R4C1` (X −2.285); no intersection with the wall, baseboard, window casing, desk,
  chair or any existing mesh (script AABB collision check passed).

**Right-sidewall oak wall shelves**

- Mounted on `ENV_Wall_Right` (X = 4.25), Y −2.45…−0.35, projecting 0.24 m into the room
  (front edge X 4.010), Z 1.200…2.220. Clear of the corner-door casing (which starts at
  Y 1.325 / X 4.203) and the baseboard, below the beams (Z 2.96). None of the existing
  desks, chairs, pendants or walls intersects it (AABB collision check passed).
- Construction: three 40 mm oak uprights at Y −2.45…−2.41, −1.42…−1.38 and −0.39…−0.35
  (X 4.022…4.250, Z 1.200…2.220), a wall back rail and three 45 mm shelf boards (tops
  Z 1.300 / 1.740 / 2.180, X 4.010…4.250). Oak reuses `M_ENV_OakWindow_Y` (grain along Y);
  Bevel 1.8 mm + Weighted Normal.
- 2 bays × 3 shelves = **6 book compartments**; bay widths 0.990 m; clear heights
  0.395 / 0.395 / open. Book counts per bay: left `[19, 19, 19]`, right `[19, 19, 16]` =
  **111 books**. Top-row books reach Z 2.502, well below the beams (2.96).

**The 222 books**

- Each book is assembled from 4–6 boxes inside the merged books mesh: two 4 mm cover boards
  (large faces), a cream page block recessed 6 mm from top/bottom and behind the spine, a
  full-width spine board facing the room, and for most books a cream/gold title label plus
  one or two thin gold spine bands (or two gold bands only). Upright books vary
  24–64 mm wide, 155–205 mm deep (back case) or 165–215 mm deep (wall shelves) and
  178–335 mm tall; **leaning books** (8–14° tilt, resting on the next upright book) are
  placed with a pivot on their bottom outer edge and reserved width so nothing penetrates
  the shelf or its neighbour. A few natural gaps separate groups.
- Palette: 10 cover materials — reused `M_SD_Textbook_Burgundy`, `M_SD_Textbook_Teal`,
  `M_SD_Textbook_Ochre`, `M_SD_Notebook_Blue`, `M_SD_Notebook_Green`, `M_SD_Notebook_Red`
  plus new `M_Book_Plum`, `M_Book_Slate`, `M_Book_Cream`, `M_Book_Rust`; page block
  `M_Book_Pages`; label bases/edges and bands use `M_SD_Brass`, `M_Book_Pages` and
  `M_Book_Cream`; the printed label faces use the Stage-16 label materials.
- **Stage-16 printed labels:** 108 of the 222 books carry a spine label box (62 % of books
  ≥ 30 mm wide; 1 mm thick, 30–50 mm tall, book width − 6 mm wide). **Only the outside face**
  (local +Y, facing the room) carries a packed antique-label scan — one of
  `TEX_BookLabel_{Barclay,Puvill,Petzman,Marbled}` via `M_Book_Label_{Barclay,Puvill,Petzman,Marbled}`
  (28 / 34 / 20 / 26 labels), mapped upright (u left→right as seen from the room, v up, no
  mirroring). The four 1 mm edges and the hidden back keep the original plain
  pages/cream/gold material. Both book meshes get a `LabelUV` layer (only the printed faces
  carry meaningful UVs); geometry, counts, bboxes and the 20261230 layout stream are
  unchanged (still 111 + 111 = 222 books). Materials 91 → 95, packed images 44 → 48.
  Label materials are the same 6-node paper pattern (UV Map → Image sRGB/Cubic/EXTEND →
  Base Color; Object coords → Noise scale 22 → Map Range 0.35–0.65 → Roughness range, no
  Bump).
- All cover/page materials are Principled BSDF (roughness 0.62–0.88, low specular), with a
  fine object-space Noise + Bump (scale 85, bump 0.10/0.0008 m) for cloth/paper tooth.
  New materials: **5** (`M_Book_Plum`, `M_Book_Slate`, `M_Book_Cream`, `M_Book_Rust`,
  `M_Book_Pages`); the other 6 cover/foil materials are reused. Material total: 63 → 68.
- The book layout is generated by a fixed Python `random.Random(20261230)` (weights and
  sizes deterministic), so clean rebuilds produce identical books, meshes and bounding
  boxes. Script AABB checks confirm the books stay entirely inside their frames/shelves.
- Preview renders: `renders/previews/bookshelves/bookcase_backwall.png`,
  `bookcase_detail.png`, `shelf_rightwall.png`, `shelf_detail_rightwall.png`,
  `world_map_rightwall.png`, `world_map_detail.png` and `_bookshelves_contact_sheet.png`.

### Framed political world map (`SD_RightWallMap`)

`18_world_map.py` adds a framed National Geographic **"The World Political"** map on the
right sidewall right next to the oak wall shelves, between them and the corner-door casing.

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Poster_WorldMap` | `SD_RightWallMap` | 4.208…4.250 / −0.150…1.110 / 1.243…2.257 | 44 / 39 / 78 | `M_Frame_Wood`, `M_Poster_WorldMap` | Bevel (2.5 mm), WeightedNormal |

- **Placement:** right wall face X = 4.25 (room toward −X); object origin at wall-plane
  centre (4.25, 0.48, 1.75), rotation (0, 0, 0), scale (1, 1, 1). Print 1.140 × 0.8941 m
  (exact 2476:1942 aspect), frame outer 1.260 × 1.0141 m, depth 0.042 m (35 mm rail + 7 mm
  raised molding).
- **Clearances:** 0.200 m to the right-wall shelves frame (0.258 m to the nearest shelf
  books), 0.215 m to the corner-door casing (starts at Y 1.325), 1.243 m above the floor
  and 0.703 m below the ceiling beams; AABB checks in the script confirm no intersection
  with the shelves/books, door casing or any other mesh, and the object is flush on the
  wall (X max 4.250).
- **Frame construction:** identical family to the science posters — mitred `M_Frame_Wood`
  ring + raised inner molding (`M_Frame_Wood` reused, UV grain running along every rail),
  12 mm backing board, print face **+0.002 m proud** of the backing board (backing front
  X 4.238, print X 4.236, rail face X 4.216, molding front X 4.208), hidden 4 mm print
  overlap under the rails with texture `EXTEND`, 2.5 mm Bevel (2 segments, 35°) +
  Weighted Normal. The poster-frame local geometry (x horizontal, −y toward room, z
  vertical) is rotated onto the right wall with a proper rotation and baked into the mesh
  (origin at the wall-plane centre).
- **Material / texture:** `M_Poster_WorldMap` — `UVMap` → `ShaderNodeTexImage`
  (`TEX_Poster_WorldMap`, sRGB, Cubic, EXTEND) → Principled Base Color, Roughness **0.75**,
  Specular 0.25, Metallic 0, Coat 0. Source `textures/world_map.jpg` is a 2476 × 1942 JPEG
  (947,453 B) downloaded from
  `https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg`
  (MapTrove; "The World Political", National Geographic). It is **packed** into the blend
  and stored as `//../textures/world_map.jpg`. Rights remain with National Geographic /
  MapTrove; see `credits.md` and README Credits.
- **Camera / previews:** saved feature camera `CAM_WorldMap` (36 mm, at (1.85, 0.20, 1.62)
  aimed at (4.15, 0.48, 1.75), f/6.3 @ 2.32 m) frames the map with the corner door casing
  at left and the shelf books at right. Previews: `renders/previews/feature_cameras/CAM_WorldMap.png`
  (640 × 360 from the actual camera), `renders/previews/bookshelves/world_map_rightwall.png`
  (1280 × 720 from `CAM_WorldMap`), `world_map_detail.png` (close temp-camera view) and the
  refreshed 2 × 3 `_bookshelves_contact_sheet.png`.

### Framed Einstein quote poster (`SD_BackWallQuote`)

`19_backwall_quote.py` hangs a framed motivational poster on the **back wall** (the wall
behind the student desks, opposite the chalkboard), centred at `X = 0.00`.

| Object | Collection | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Modifiers |
|---|---|---|---|---|---|
| `SM_Poster_EinsteinQuote` | `SD_BackWallQuote` | −0.4097…0.4097 / −3.2500…−3.2080 / 1.1650…2.3350 | 44 / 39 / 78 | `M_Frame_Wood`, `M_Poster_EinsteinQuote` | Bevel (2.5 mm), WeightedNormal |

- **Placement:** back wall face Y = −3.25 (room toward +Y); object origin at wall-plane
  centre (0.00, −3.25, 1.75), rotation (0, 0, 0), scale (1, 1, 1). Print **0.6995 × 1.0500 m**
  (exact 866:1300 portrait aspect), frame outer **0.8195 × 1.1700 m**, depth 0.042 m
  (35 mm rail + 7 mm raised molding).
- **Clearances:** 1.035 m above the baseboard (top Z 0.13), 0.625 m below the ceiling beam
  soffit (Z 2.96), 2.086 m horizontal gap to the walnut back-wall bookcase (ends X −2.496);
  the script's AABB test confirms no intersection with the bookcase, wall, student furniture
  or any other mesh, and the back is flush at Y = −3.2500.
- **Frame construction:** same family as the science posters and world map — mitred
  `M_Frame_Wood` ring + raised inner molding, 12 mm backing board, print face **+0.002 m
  proud** of the backing (hidden 4 mm print overlap under the rails with texture `EXTEND`),
  2.5 mm Bevel (2 segments, 35°) + Weighted Normal. The local poster-frame geometry
  (x horizontal, −y toward room, z vertical) is mapped onto the back wall with a proper
  180° Z rotation (local +x → world −X = screen right when looking −Y at the back wall) and
  baked into the mesh (origin at the wall-plane centre).
- **Material / texture:** `M_Poster_EinsteinQuote` — `UVMap` → `ShaderNodeTexImage`
  (`TEX_Poster_EinsteinQuote`, sRGB, Cubic, EXTEND) → Principled Base Color, Roughness
  **0.75**, Specular 0.25, Metallic 0, Coat 0. Source `textures/einstein_quote_poster.jpg`
  is an 866 × 1300 JPEG (82,514 B) downloaded from
  `https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg`
  (Walmart Images: "The true sign of intelligence is not knowledge but imagination." —
  Albert Einstein). It is **packed** into the blend and stored as
  `//../textures/einstein_quote_poster.jpg`. Rights remain with the poster's publisher /
  Walmart; see `credits.md` §4 and README Credits.
- **Camera / previews:** saved feature camera `CAM_BackWallQuote` (40 mm, at (0.35, −0.35,
  1.60) aimed at (0.00, −3.25, 1.74), f/6.3 @ 2.92 m) frames the complete poster on the
  back wall. Previews: `renders/previews/feature_cameras/CAM_BackWallQuote.png` (640 × 360),
  `renders/previews/backwall_quote/quote_backwall.png` (1280 × 720 from `CAM_BackWallQuote`),
  `quote_detail.png` (quote text / frame close-up), `quote_wide_context.png` (poster +
  bookcase + desks) and the 2 × 2 `_backwall_quote_contact_sheet.png`.

### Chalkboard main texture (`ENV_Chalkboard_Slate`, `M_ENV_Slate_Chalkboard`)

`20_blackboard_texture.py` gives the existing chalkboard slate a new UV map and rebuilds its
material around the supplied chalk-art illustration — geometry, oak frame, chalk tray,
chalk/eraser props and the wall clock are untouched.

- **Mesh / UVs:** `ENV_Chalkboard_Slate` (3.6 × 0.028 × 1.5 m box at (0.00, 3.236, 1.770),
  front face at Y = 3.222 facing the room) gains a `UVMap` layer. The front face spans
  u 0…1 across 3.6 m and a centred vertical slice **v 0.0139…0.9861** (cover fit: the
  3061:1312 image drawn 3.6 m wide is 1.543 m tall, so 1.4 % top and bottom are cropped —
  no stretching); the 5 hidden edge/back faces sample a dark corner patch (0.03, 0.04).
  UV orientation reads un-mirrored from the room: image left at world −X, bottom at Z 1.02.
- **Material:** `M_ENV_Slate_Chalkboard` (same datablock/name, so material count stays 70):
  `UVMap` → `ShaderNodeTexImage` ("Chalkboard Image", `TEX_Chalkboard_Photosynthesis`,
  sRGB, Cubic, EXTEND) → Principled Base Color. Procedural slate character is kept for
  sheen: Texture Coordinate (Object) → Mapping → Noise → Map Range → Roughness
  **0.55–0.78**; a micro Noise (scale 120) → Bump (strength 0.10, distance 0.0008) →
  Normal; Specular IOR Level 0.32, Metallic 0, Coat 0.
- **Source:** `textures/blackboard_photosynthesis.webp` — 3061 × 1312 WebP (296,196 B)
  downloaded from
  `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_000659_2ae51afd-be44-46ca-b192-e693154ec14b.7784f50ff5fb8957f81a83b1c87144328f552d73f8e9a66a5ad1602754c39baf.png`
  (Higgsfield image URL: "PHOTOSYNTHESIS" chalkboard diagram with sunlight, plant, leaf
  cutaway, chlorophyll/stomata labels, "How it works" list and the balanced equation). It is
  **packed** as `TEX_Chalkboard_Photosynthesis` and stored as
  `//../textures/blackboard_photosynthesis.webp`. See `credits.md` §5.
- **Previews:** `renders/previews/blackboard/blackboard_chalkboard.png` (from `CAM_Blackboard`),
  `blackboard_tray_detail.png` (from `CAM_BlackboardDetail`), `blackboard_main_view.png`
  (from `CAM_Main`), `blackboard_diagram_closeup.png` (temp close-up of the title/diagram)
  and the 2 × 2 `_blackboard_contact_sheet.png`. `12_render_poster_previews.py` was rerun so
  `posters_frontwall_wide.png` shows the new chalkboard, and `08_render_stills.py` re-rendered
  both delivery stills (the new texture is readable from `CAM_Main`).

### Teacher-desk props (`TeacherDesk_Props`, script 22)

`22_teacher_desk_props.py` dresses the teacher's desk top (reading both surface heights
from `SM_TeacherDesk` itself: **walnut top Z = 0.755** over X −4.10…−2.58 / Y 1.92…2.64 and
**leather blotter top Z = 0.762** over X −3.70…−2.98 / Y 2.22…2.58).

| Object | Location (m) | World bbox X / Y / Z (m) | Verts / polys / tris | Materials | Notes |
|---|---|---|---|---|---|
| `SM_TeacherBook_01` | (−3.955, 2.360, 0.755) | −4.0711…−3.8389 / 2.2246…2.4954 / 0.7550…0.7812 | 80 / 24 / 48 | `M_TeacherBook_01`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | "Planet Bound", 6×9 hardcover, spine 0.0262 m, yaw −24° baked, flat on walnut top |
| `SM_TeacherBook_02` | (−3.900, 2.075, 0.755) | −4.0161…−3.7839 / 1.9396…2.2104 / 0.7550…0.8098 | 80 / 24 / 48 | `M_TeacherBook_02`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | "Earth Expanded", spine 0.0548 m, yaw +24° baked |
| `SM_TeacherBook_03` | (−3.670, 2.070, 0.755) | −3.7649…−3.5751 / 1.9442…2.1958 / 0.7550…0.7834 | 80 / 24 / 48 | `M_TeacherBook_03`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine` | "Man in Space", spine 0.0284 m, yaw −10° baked |
| `SM_Notebook_01` | (−3.450, 2.085, 0.755) | −3.5484…−3.3530 / 1.9646…2.2054 / 0.7550…0.7702 | 1340 / 1320 / 2640 | `M_TeacherDesk_NotebookCover`, `M_Paper_Matte`, `M_SD_Notebook_Spine`, `M_Desk_Steel` | closed spiral/composition notebook 0.165 × 0.220 × 0.0144 m, marbled cover, paper label + 5 ruled lines, cloth spine tape, 15 steel coil loops |
| `SM_Pen_Loose` | (−3.270, 2.110, 0.755) | −3.3024…−3.2404 / 2.0456…2.1734 / 0.7550…0.7681 | 440 / 530 / 848 | `M_SD_Notebook_Blue`, `M_SD_Brass`, `M_SD_Graphite` | navy capped pen 0.140 m, brass band + clip, graphite nib, yaw 65° |
| `SM_Pencil_Loose` | (−3.110, 2.080, 0.755) | −3.1362…−3.0865 / 1.9922…2.1677 / 0.7551…0.7634 | 344 / 396 / 668 | `M_SD_Eraser_Pink`, `M_Desk_Steel`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite` | 0.1815 m yellow hex pencil, steel ferrule, yaw 75° |
| `SM_StickyNotes` | (−2.920, 1.985, 0.755) | −2.9619…−2.8762 / 1.9413…2.0270 / 0.7550…0.7639 | 16 / 12 / 24 | `M_TeacherDesk_Sticky` | yellow pad 0.074 × 0.074 × 0.008 m + offset 0.076 × 0.076 m top sheet, yaw 8° |
| `SM_CoffeeMug` | (−2.720, 2.040, 0.755) | −2.7620…−2.6409 / 1.9980…2.0820 / 0.7550…0.8525 | 656 / 740 / 1300 | `M_TeacherDesk_MugCeramic`, `M_TeacherDesk_Coffee` | cream speckled stoneware mug Ø 0.084 m × 0.0975 m, swept tube handle, coffee disc at Z 0.082 |
| `SM_PenCup` | (−2.730, 2.400, 0.755) | −2.7703…−2.6897 / 2.3597…2.4403 / 0.7550…0.8550 | 682 / 720 / 1360 | `M_Desk_Steel`, `M_SD_Brass` | tapered brushed-steel cup 0.100 m tall, rolled rim, hollow cavity, hollow brass foot ring (stage-7 QA fix) |
| `SM_PenCup_Pen_01` | (−2.730, 2.400, 0.755) | −2.7512…−2.6794 / 2.4118…2.4202 / 0.7592…0.8940 | 222 / 282 / 420 | `M_Desk_Steel`, `M_SD_Notebook_Blue` | navy pen, 0.150 m, leaning out of the cup in Y-lane +0.016 m (clip outside) |
| `SM_PenCup_Pen_02` | (−2.730, 2.400, 0.755) | −2.7513…−2.6840 / 2.3799…2.3881 / 0.7592…0.8850 | 222 / 282 / 420 | `M_Desk_Steel`, `M_SD_Notebook_Red` | burgundy pen, 0.140 m, Y-lane −0.016 m |
| `SM_PenCup_Pencil_03` | (−2.730, 2.400, 0.755) | −2.7584…−2.6611 / 2.3959…2.4041 / 0.7584…0.9136 | 344 / 396 / 668 | `M_SD_Eraser_Pink`, `M_Desk_Steel`, `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite` | 0.1815 m yellow pencil, Y-lane 0.000 m (tallest prop, tip Z 0.9136) |
| `SM_DeskFigurine` | (−2.860, 2.125, 0.755) | −2.8995…−2.8205 / 2.0855…2.1645 / 0.7550…0.8445 | 474 / 528 / 936 | `M_Desk_Wood`, `M_Book_Rust`, `M_SD_Notebook_Green` | lathe-turned wooden apple figurine Ø 0.079 m, curved brown stem, green leaf |
| `SM_Sunglasses_Frame` | (−3.120, 2.500, 0.762) | −3.1941…−3.0456 / 2.4563…2.5288 / 0.7620…0.7685 | 308 / 294 / 588 | `M_TeacherDesk_SunglassFrame`, `M_Desk_Steel` | folded wayfarer-style frame: two rounded-rect rims, arched bridge, end pieces, steel hinge screws, two stacked folded temples (0.148 m wide × 0.067 m deep), yaw 4° on the blotter |
| `SM_Sunglasses_Lens` | (−3.120, 2.500, 0.762) | −3.1845…−3.0555 / 2.4754…2.5246 / 0.7620…0.7641 | 96 / 52 / 184 | `M_TeacherDesk_SunglassLens` | two dark tinted lenses, **roughness 0.08**, specular 0.70, coat 0.8 |

- **Textbook wrap mapping:** each cover is a full 6 × 9 in wrap spread (back cover | spine |
  front cover). Front cover print size 0.1524 × 0.2286 m; spine thickness derived from the
  texture's own wrap proportions (book 01: 104/908 px → 0.0262 m; book 02: 205/857 px →
  0.0548 m; book 03: 56/450 px → 0.0284 m). UVs run continuously across back cover, spine
  outer face and front cover: book 01 `u 0…0.47292 | 0.47292…0.52708 | 0.52708…1`, book 02
  `u 0…0.44653 | 0.44653…0.55347 | 0.55347…1`, book 03 `u 0…0.47071 | 0.47071…0.52929 |
  0.52929…1`, `v 0…1`. Page blocks use `M_SD_Paper_Cream`; board edges `M_SD_Notebook_Spine`.
  All three books lie flat, scattered at −24°/+24°/−10° on the left wood top so every front
  cover is fully visible from `CAM_TeacherDeskProps`, `CAM_TeacherDesk` and `CAM_Main`.
- **Pen-cup inserts:** the three writing tools lean out of the cup over its +X rim in three
  separate Y-lanes (±0.016 m and 0), so they never intersect each other; their base points
  sit 0.8 mm above the cup's inner floor and the script checks the shaft against the inner
  frustum every few millimetres (minimum radial clearance ≈ 0.5–1.0 mm at the rim, no wall
  penetration). The rolled rim is at Z 0.855; the tallest insert (pencil) reaches Z 0.9136.
- **Materials:** 12 new materials — `M_TeacherBook_01..03` (UVMap → image sRGB, Cubic,
  EXTEND → Base Color, roughness 0.42, coat 0.25), and `M_Paper_Matte`, `M_Desk_Wood`,
  `M_Desk_Steel`, `M_TeacherDesk_NotebookCover`, `M_TeacherDesk_Sticky`,
  `M_TeacherDesk_MugCeramic`, `M_TeacherDesk_Coffee`, `M_TeacherDesk_SunglassFrame`,
  `M_TeacherDesk_SunglassLens`. Existing materials reused: `M_SD_Paper_Cream`,
  `M_SD_Notebook_Spine`, `M_SD_Notebook_Blue`, `M_SD_Notebook_Red`, `M_SD_Notebook_Green`,
  `M_SD_Pencil_Paint`, `M_SD_Pencil_Wood`, `M_SD_Graphite`, `M_SD_Eraser_Pink`,
  `M_SD_Brass`, `M_Book_Rust`. The generic names `M_Paper_Matte`, `M_Desk_Wood` and
  `M_Desk_Steel` did not exist in the project before this stage; they were created as shared
  materials and reused across the props (notebook paper → `M_Paper_Matte`; apple body →
  `M_Desk_Wood`; cup, clips, ferrules, coils, hinge screws → `M_Desk_Steel`).
- **Bounds, clearances and sightline:** every prop lies completely inside the desk top
  footprint (1.52 × 0.72 m, minimum ≈ 2 cm margin), all desktop items rest at Z 0.755 (wood)
  or Z 0.762 (blotter: sunglasses only), and an AABB test in the script finds no unintended
  overlap with the existing `SM_SD_Notebook_09` (red notebook), `SM_SD_Pencil_13` (yellow
  pencil) or any other scene mesh (the only permitted bboxes are cup ↔ inserts and frame ↔
  lenses). Nothing overhangs the desk edge into the aisle, so the Stage-9–11 35 mm `CAM_Main`
  aisle sightline was unaffected (the Stage-12 corner-wide `CAM_Main` looks diagonally across
  the room from the back-right corner, also unobstructed); the tallest prop reaches Z 0.9136
  (15.9 cm above the desk top).
- **Previews:** `renders/previews/teacher_desk_props/desk_props_overview.png` (from
  `CAM_TeacherDeskProps`), `desk_props_books.png`, `desk_props_notebook_writing.png`,
  `desk_props_sunglasses.png`, `desk_props_pen_cup_mug.png`, `desk_props_desk_wide.png`
  (from `CAM_TeacherDesk`) and the 2 × 3 `_teacher_desk_props_contact_sheet.png`; see also
  `renders/previews/feature_cameras/CAM_TeacherDeskProps.png`, `CAM_TeacherDesk.png`,
  `CAM_TeacherDeskDetail.png`.

### Room hardware and utilities (`Classroom_Details`, script 24)

`24_classroom_details.py` adds 15 wall-/floor-mounted utility objects in
`02_Set_Dressing/Classroom_Details`, all with rotation (0, 0, 0), scale (1, 1, 1), baked
orientation and Bevel + WeightedNormal modifiers; backed/floor faces touch their supporting
wall or floor plane exactly (no gaps, no through-wall or z-fighting geometry).

| Object | Location / orientation | World bbox X / Y / Z (m) | Verts / polys / tris | Materials |
|---|---|---|---|---|
| `SM_WallOutlet_Front_Teacher` | front wall, centre (−2.36, 3.25, 0.35) | −2.3950…−2.3250 / 3.2389…3.2500 / 0.2930…0.4070 | 246 / 224 / 448 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Desk_Steel` |
| `SM_WallOutlet_Front_Right` | front wall, centre (2.55, 3.25, 0.35) | 2.5150…2.5850 / 3.2389…3.2500 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Back_Right` | back wall, centre (1.85, −3.25, 0.35) | 1.8150…1.8850 / −3.2500…−3.2389 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Back_Left` | back wall, centre (−1.40, −3.25, 0.35) | −1.4350…−1.3650 / −3.2500…−3.2389 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Left_Window` | left wall, centre (−4.25, 0.755, 0.35) | −4.2500…−4.2389 / 0.7200…0.7900 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_WallOutlet_Right_Back` | right wall, centre (4.25, −1.55, 0.35) | 4.2389…4.2500 / −1.5850…−1.5150 / 0.2930…0.4070 | 246 / 224 / 448 | same |
| `SM_AC_Unit` | back-right corner, origin at wall/floor (4.25, −2.84, 0) | 4.0172…4.2500 / −3.2000…−2.4800 / 0.0000…0.6578 | 296 / 268 / 480 | `M_Plastic_LightGray`, `M_Plastic_Dark`, `M_LED_Green`, `M_Plastic_OffWhite`, `M_Desk_Steel` |
| `SM_LightSwitch` | right wall, centre (4.25, 1.20, 1.20) | 4.2314…4.2500 / 1.1625…1.2375 / 1.1400…1.2600 | 180 / 154 / 332 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_Desk_Steel` |
| `SM_Baseboard_Trim_01` | left wall, Y −2.84…−1.69 | −4.2500…−4.2280 / −2.8400…−1.6900 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_02` | left wall, Y −1.33…−0.18 | −4.2500…−4.2280 / −1.3300…−0.1800 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_03` | left wall, Y 0.18…1.33 | −4.2500…−4.2280 / 0.1800…1.3300 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_Baseboard_Trim_04` | left wall, Y 1.69…2.84 | −4.2500…−4.2280 / 1.6900…2.8400 / 0.0000…0.1300 | 8 / 6 / 12 | `M_ENV_OakBeam_Y` |
| `SM_FireExtinguisher` | front wall, origin (4.04, 3.25, 0) | 3.9766…4.1102 / 3.0869…3.2500 / 0.7000…1.2070 | 1754 / 1872 / 3452 | `M_Metal_Red`, `M_Desk_Steel`, `M_Plastic_Dark`, `M_Plastic_OffWhite`, `M_FireExtinguisher_Label` |
| `SM_CoatHooks` | back wall, origin (2.85, −3.25, 1.72) | 2.3800…3.3200 / −3.2500…−3.1772 / 1.6591…1.7905 | 2046 / 2332 / 3984 | `M_ENV_OakBeam_X`, `M_Desk_Steel` |
| `SM_PowerStrip_Cable` | floor at front wall, origin (−2.35, 3.196, 0) | −2.5638…−2.2000 / 3.0945…3.2395 / 0.0000…0.3435 | 3,728 / 3,716 / 7,352 | `M_Plastic_OffWhite`, `M_Plastic_Dark`, `M_LED_Green` |

- **Wall outlets (6):** classic duplex receptacles — rounded matte off-white faceplate
  0.070 × 0.114 × 0.008 m, two raised receptacle bodies (0.036 × 0.031 m) with two dark
  vertical slots + ground hole each, steel mounting screw. Centres at Z = 0.35 m; spread
  across the front wall (one 0.22 m right of the teacher desk, one right of the chalkboard),
  back wall (both sides of the Einstein poster / bookcase), left wall (under window 3) and
  right wall (below the wall shelves). Their backs sit exactly on the wall plane.
- **AC / PTAC unit:** floor-standing low-wall cabinet in the back-right corner — light-gray
  housing 0.72 m wide (Y −3.20…−2.48) × 0.52 m tall cabinet + 0.13 m plinth (total 0.65 m,
  top grille 0.6578 m) × 0.214 m deep. The recessed plinth (X 4.045…4.228, Z 0…0.13) rests
  on the floor and stops flush against the existing right baseboard (front face X 4.228),
  while the main cabinet (X 4.036…4.25, Z 0.13…0.65) sits back against the wall and on the
  plinth/baseboard top — a clean rear notch with no baseboard clipping and no floating gap.
  Front: dark upper louver panel + 7 angled slats, lower intake panel + 4 slats; top: dark
  exhaust panel + 7 bars; dark control bezel with an off-white label strip and a green
  emissive status LED; two steel screws below the lower grille. Clears the shelves (start
  Y −2.45, Z 1.20) and the right-wall outlet.
- **Light switch:** right wall between the world map (ends Y 1.11) and the corner door
  casing (starts Y 1.325), centre (4.25, 1.20, 1.20): off-white plate 0.075 × 0.120 × 0.008 m,
  dark switch surround, tilted rocker paddle (0.0235 × 0.041 m, 9°), two steel screws.
  Visible in `CAM_Door` and the light-switch preview.
- **Baseboard trim infill (4):** oak runs matching the existing baseboards (0.022 m thick,
  0.13 m high, `M_ENV_OakBeam_Y`) under each of the four left-wall windows, filling the gaps
  between the five existing pier baseboards so the perimeter baseboard is continuous around
  the room (door opening remains the only intentional break). The teacher desk clears the
  window-4 run by 0.128 m.
- **Fire extinguisher:** front wall right section at X 4.04 (near the corner exit): red
  cylinder Ø 0.110 m × 0.43 m (Z 0.70…1.13, `M_Metal_Red`), domed shoulder, steel valve,
  red carry handle + steel squeeze lever with pivot pin, pressure gauge facing the room
  (dark bezel, off-white dial, dark needle), black rubber hose with steel clip band and
  downward nozzle, and a steel wall bracket (backplate on wall + two clamp bands around
  the body with connecting blocks). Wrapped around the front of the cylinder is a
  **full-colour "WET CHEMICAL" sign label** (Z 0.782…1.048, 120° front arc, r 0.0548…0.0558,
  16 segments): its 16 outer quads carry `UVMap` coordinates cropped to the printed sign
  inside `textures/fire_extinguisher_wet_chemical.jpg` (u 0.293…0.707, v 0.019…0.982 of the
  1772 × 1772 JPEG), so the red header/extinguisher pictogram, cream "WET CHEMICAL" title,
  two green "F/A" suitability rows and four red prohibition rows read upright and
  un-mirrored; label height 0.266 m × arc 0.1154 m matches the sign's 746:1720 aspect
  exactly (no stretching). The steel clamp bands pass over the label like real retaining
  bands. Clears the Volcano poster (ends X 3.886) by ≥ 0.090 m and the right wall.
- **Coat hooks / cubby rail:** on the back wall right section (behind `CAM_Main`, so clear
  of its sightlines): oak rail 0.94 × 0.105 × 0.022 m with a projecting top shelf lip,
  five steel double hooks at X 2.51 / 2.68 / 2.85 / 3.02 / 3.19 (escutcheon disc, up-curving
  upper horn with ball tip for coats, short lower horn for bags); rail and hook bases sit
  flush on the back wall, total projection only 0.073 m into the room, 1.66–1.79 m above
  the floor, well clear of the Einstein poster and wall outlets.
- **Power strip & cable (Stage-16 rebuild):** off-white surge strip 0.30 × 0.056 × 0.030 m
  on the floor at **(−2.35, 3.196, 0)** beside the teacher desk's right edge (desk ends
  X −2.58; strip body starts X −2.50, collar/cable reach X −2.5638): five outlet modules
  with dark slots + ground holes, tilted dark rocker switch, green surge LED and dark
  strain-relief collar; an off-white plug is seated in the lower socket of
  `SM_WallOutlet_Front_Teacher` (centre X −2.36, Z 0.3275 → plug local x −0.010). The cable
  is a smooth **24-segment tube** (radius 0.0034 m) along a Catmull-Rom curve of 134 rings
  (control points: plug bottom → wall drop → floor sweep → loop around the strip's **left
  end outside the body** → coaxial entry into the collar at local (−0.170, 0, 0.015), ending
  14 mm inside the collar bore). It no longer passes through the strip body or outlets.
  Vertex checks confirm: no cable centerline inside the strip body box (min centreline
  clearance 0.022 m, minus radius 0.0188 m outside the collar entry); strip/cable stay
  4 mm off the baseboard front (low-Z max Y 3.2240 vs 3.228); overall min X −2.5638 → 0.016 m
  clear of the teacher-desk edge (−2.58); plug max Y 3.2395 vs wall 3.25.
- **Materials:** 5 new procedural materials — `M_Plastic_OffWhite` (matte off-white plastic,
  roughness 0.55), `M_Plastic_Dark` (dark plastic/rubber, roughness 0.55), `M_Plastic_LightGray`
  (appliance shell, roughness 0.42), `M_Metal_Red` (red enamel, metallic 0.25, roughness 0.32,
  coat 0.25) and `M_LED_Green` (green emissive, strength 4.0) — plus 1 image-textured
  material, `M_FireExtinguisher_Label` (`UVMap` → `ShaderNodeTexImage`
  `TEX_FireExtinguisher_WetChemical`, sRGB, Cubic, EXTEND → Base Color, roughness 0.42,
  coat 0.15), and reused `M_Desk_Steel` (screws, hooks, brackets, bands, nozzle clip, pivot
  pin), `M_ENV_OakBeam_X` (coat rail) and `M_ENV_OakBeam_Y` (baseboard infills). The label
  JPEG is the 22nd packed external texture; no new lights.
- **Validation / previews:** the script checks wall/floor contact, height bands
  (outlets Z 0.35, switch Z 1.20, hooks 1.66–1.79), AC plinth clearance vs the right
  baseboard, power-strip/cable clearance vs the front baseboard and desk, the packed sRGB
  label image / `UVMap` / material slot / upright UV crop on `SM_FireExtinguisher`, and zero
  AABB overlap with existing meshes except intentionally notched/near-wall items verified at
  vertex level. All seven previews in `renders/previews/classroom_details/`
  (`details_corner_overview.png`, `details_ac_unit.png`, `details_coat_hooks.png`,
  `details_light_switch.png`, `details_fire_extinguisher.png`,
  `details_teacher_outlet_powerstrip.png`, `details_baseboards_outlet.png`) are rendered
  directly from the seven saved hardware cameras; `feature_cameras/` holds their 640 × 360
  previews plus `CAM_ClassroomDetails.png`, and both contact sheets (5 × 5 feature cameras,
  2 × 4 room details) are refreshed.

### Stage 9 — Final lookdev: Cycles, HDRI, golden-hour sun, haze, dust and PBR polish (script 26)

`26_lookdev_cycles_mode_d.py` is the final Mode D lookdev pass. It does not move the room or
hero geometry; it changes the render engine, World, lights, materials and `CAM_Main`, and
adds exactly two objects to the previously empty `05_Atmosphere`.

**1. Render engine and colour management.** `CYCLES`; device GPU via OptiX when available
(CUDA, then CPU fallback); interactive `preview_samples` 64; 192 samples with adaptive
sampling (threshold 0.015, min 16 samples — the saved cap is lowered to **50 samples** by
Stage-14 script 32); denoising on with `OPENIMAGEDENOISE`
(`RGB_ALBEDO_NORMAL`, accurate prefilter); bounces total/diffuse/glossy/transmission/volume/
transparent = 12 / 4 / 4 / 12 / 2 / 16; light tree on; reflective/refractive caustics off;
indirect clamp 10.0; volume step rate 1.0 / max steps 512; `use_fast_gi` off. Resolution
1920 × 1080 @ 100 %, PNG RGB. AgX view transform, `AgX - Medium High Contrast` look,
exposure **0.8**, gamma 1.0. `08_render_stills.py` enables the same OptiX/CUDA device
in-process, so background rebuilds render on the GPU too.

**2. HDRI World.** The HDRI was chosen from Poly Haven (`https://polyhaven.com/hdris`,
Afternoon + Clear filters, Pure Skies) with the Chrome MCP browser and downloaded (4K
`.hdr`) to `textures/HDRI/classroom_env.hdr`:

| Property | Value |
|---|---|
| Asset | **Qwantani Afternoon (Pure Sky)** — clear late-afternoon pure sky with a high-contrast sun, soft horizon haze, blue ambient (by Greg Zaal & Jarod Guest, Poly Haven, CC0) |
| File | `textures/HDRI/classroom_env.hdr` — 4096 × 2048 Radiance HDR, 17,665,729 bytes, MD5 `a43d4ae827832848c5bbe6234741c6d6` |
| Download URL | `https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_afternoon_puresky_4k.hdr` (from asset page `https://polyhaven.com/a/qwantani_afternoon_puresky`) |
| Packed datablock | `TEX_HDRI_QwantaniAfternoon` (float, Linear Rec.709, packed 17,665,729 B, path `//../textures/HDRI/classroom_env.hdr`) |
| World node chain | `Texture Coordinate` (Generated) → `Mapping` (rotation Z **128.93°**) → `Environment Texture` (`EQUIRECTANGULAR`, Linear) → `Background` (strength **1.1**) → `World Output` |

- Blender's equirectangular convention maps image `u` to world azimuth `(0.5 − u) × 360°`;
  the HDRI sun centroid measured from the pixel data is `u = 0.6002`, `v = 0.7268`
  (≈ 40.8° elevation). With the Mapping rotation of +128.93° the HDRI sun appears at
  azimuth **195°** in world space (`atan2(y, x)`; 180° = due −X), i.e. outside the left
  window wall slightly toward the back of the room. This was verified with a temporary
  equirectangular world-only pano probe render: the sun lands at u = 0.209 (≈ 195°), and
  the bright circumsolar sky shows in the upper part of the left-wall windows in the Cycles
  lookdev previews (from interior cameras the window-top sightline caps visible sky
  elevation at ≈ 24–34°, so the HDRI's 40.8° sun disc itself sits just above the visible
  band — what reads as the bright window-top blob is circumsolar glare / bright sky).
- The World is rebuilt from scratch (the old gradient Color Ramp world from scripts 02/03
  no longer exists).

**3. Motivated golden-hour sun + subtle interior practicals (`03_Lights`, 8 lights).**

| Light | Type | Energy | Colour | Angle / placement |
|---|---|---|---|---|
| `LGT_Key_Sun` (new; replaces `LGT_Sun_Key`) | SUN | **5.2 W/m²** | (1.0, 0.84, 0.66) ≈ 4900 K warm golden-hour | disc **2.0°**, rays travel along (0.9077, 0.2432, −0.3420): TO-sun azimuth **195°**, elevation **20°**; location (−6.0, +1.608, 6.0); rot X 70.0° / Z −75.0°; enters through the four left windows and rakes across the desks and oak floor, casting mullion shadows |
| `LGT_WinFill_01..04` | AREA rect 0.95 × 1.8 m | **6 W** each (was 16) | (0.68, 0.82, 1.0) cool | one at each window, aimed into the room |
| `LGT_CeilingFill_01/02` | AREA disk 2.2 m | **14 W** each (was 28) | (1.0, 0.9, 0.8) | soft ceiling bounce, keeps the back-right corner readable |
| `LGT_BoardWash` | AREA rect 1.7 × 0.25 m | **14 W** (was 20) | (1.0, 0.94, 0.86) | washes the chalkboard so the photosynthesis art stays legible in the 35 mm aisle shot |

Light count stays 8; the pendant bulbs, LED and emissive panels remain mesh emission, not
lights.

**4. Bounded volumetric haze (`05_Atmosphere`).**
- `SM_Volumetric_Domain` — an axis-aligned cube mesh (8 verts / 6 quads) spanning
  **X −4.22…4.22, Y −3.22…3.22, Z 0.03…3.17** (strictly inside the room shell: walls at
  ±4.25 / ±3.25, floor top 0.0, ceiling underside 3.20), object at origin with rotation 0,
  scale 1; display type WIRE; collection `05_Atmosphere`.
- Material `M_Atmo_Volumetric_Haze` — two nodes only: `ShaderNodeVolumePrincipled`
  (Color (1.0, 0.93, 0.84) warm dust tint, Density **0.005**, Anisotropy **0.65**, emission
  0) linked to the material's **Volume** output; the Surface output is unlinked. The cube
  is therefore a pure volume with no solid surface, so camera rays pass through it and see
  the mild warm haze and sun shafts rather than a box.
- Density sits at the top of the requested 0.003–0.005 range because 0.0035 produced only
  faint beams at 960 × 540; the chalkboard still reads crisply through the haze.

**5. Atmospheric dust motes (`05_Atmosphere`).**
- `SM_DustMotes` — 560 deterministic (seed 20261230) low-poly icosahedron motes
  (subdivisions 1 = 12 verts / 20 tris each; merged mesh 6,720 verts / 11,200 tris),
  nominal radius **0.0015–0.0030 m** per mote before jitter, each with a random rotation and
  0.80–1.20 per-axis scale jitter — effective vertex circumradii ≈ 1.2–3.6 mm (measured
  1.33–3.49 mm, mean 2.39 mm; 7 of 560 under 1.5 mm, 68 over 3.0 mm; visually negligible). Positions are sampled along the sun-ray direction `SUN_RAY` from the four
  left-wall window openings (Y spans −2.74…−1.79, −1.22…−0.28, 0.28…1.22, 1.79…2.74;
  Z 0.96…2.84; 0.15–8.6 m into the room), rejecting points outside X −4.15…3.45,
  Y −3.05…3.05, Z 0.25…3.02, points within 0.80 m of `CAM_Main`, and points inside any
  other mesh's bounding box (1.2 cm pad). Resulting bbox: X −4.049…2.414, Y −2.631…3.043,
  Z 0.250…2.730.
- Material `M_Atmo_DustMote` — Principled BSDF, Base Color (0.85, 0.82, 0.74) warm bright
  neutral, Roughness 0.50, Transmission Weight 0.25 (slight translucency), IOR 1.10,
  Specular 0.40, **Emission Strength 0.0** (not emissive — the motes only brighten where
  sun/haze light reaches them; they are clearly visible as small specks when backlit, e.g.
  in `lookdev_dust_motes_backlit.png` and `lookdev_teacher_desk_props.png`).

**6. PBR shader polish (all existing materials; geometry untouched).**
- **Principled BSDF check:** 90 materials total; 89 surface materials each have exactly one
  `BSDF_PRINCIPLED` node (`M_Atmo_Volumetric_Haze` is volume-only by design).
- **Albedo clamp 0.04–0.85:** every unlinked Principled Base Color channel is clamped to
  [0.04, 0.85]. **14 existing materials were clamped:** `M_Door_Basketball` (0.032 min),
  `M_Metal_Red` (0.032), `M_Plastic_Dark` (0.035→0.040 min), `M_Paper_Matte` (0.86→0.85 max),
  `M_SD_Bulb_Emissive` (1.0→0.85 max on base colour only; its emission colour (1.0, 0.70, 0.38)
  × 14 is unchanged), `M_SD_Cord`, `M_SD_Paper_Crumpled` (0.87→0.85), `M_SD_Pendant_Enamel`
  (0.035→0.040), `M_Solar_Cord`, `M_TeacherDesk_Coffee` (0.045, 0.022, 0.010 → min 0.040),
  `M_TeacherDesk_Sticky` (0.93→0.85), `M_TeacherDesk_SunglassFrame`,
  `M_TeacherDesk_SunglassLens`, `M_Door_Hallway_Daylight` (0.9→0.85). Two further materials are
  not clamps: `M_ENV_Glass_Window` was rebuilt (base (0.82, 0.92, 0.97) → (0.80, 0.83, 0.85),
  already in range) and `M_Atmo_DustMote` was newly authored at 0.85. No unlinked base channel
  is now below 0.040 or above 0.850. Image-textured Base Colors follow the supplied artwork.
- **Micro-bump cap ≤ 0.08:** all `BUMP` nodes in the file now have Strength ≤ **0.08**
  (39 Bump nodes, max 0.080). 20 materials were reduced from 0.10–0.30:
  `M_ENV_OakFloor_Worn` 0.30→0.08, `M_Frame_Wood` 0.22→0.08,
  `M_ENV_OakBeam_X/Y/Z` 0.20→0.08, `M_ENV_OakWindow_X/Y/Z` 0.17→0.08,
  `M_Door_Basketball` 0.28→0.08, `M_ENV_Plaster_Ceiling` 0.10→0.08,
  `M_ENV_Plaster_Wall` 0.14→0.08, `M_ENV_Slate_Chalkboard` 0.10→0.08,
  `M_Hero_Desk_Wood_Oak` 0.10→0.08, `M_Hero_TeacherDesk_Leather` 0.14→0.08,
  `M_Hero_TeacherDesk_Walnut` 0.10→0.08, `M_Book_Cream/Pages/Plum/Rust/Slate` 0.10→0.08.
  Existing smaller strengths are unchanged (`M_Desk_Wood` 0.08, `M_Desk_Steel` 0.05,
  `M_Hero_Steel_Painted` 0.05, `M_SD_*` 0.02–0.08).
- **Roughness via MapRange:** every surface material whose Principled Roughness was a flat
  value (66 materials) gained a subtle variation chain
  `Texture Coordinate (Object) → Noise (LD_RoughNoise, scale 22, detail 2) → Map Range
  (LD_RoughMap, 0.35…0.65 → r₀−w … r₀+w, clamped to 0.01…1.0, w = 0.05 for r₀ ≥ 0.25 else
  max(0.004, 0.12·r₀)) → Roughness`. 84 of the 89 surface materials now drive Roughness
  through a MapRange node (the exceptions are the four emissive materials
  `M_SD_Bulb_Emissive`, `M_LED_Green`, `M_Solar_Sun`, `M_Door_Hallway_Daylight` and the dust
  material). Existing roughness links in oak/plaster/floor/slate/steel/brass etc. are kept.
- **Paper-grain micro-bump:** `M_Paper_Matte`, the six poster/print materials
  (`M_Poster_PeriodicTable`, `M_Poster_Planets`, `M_Poster_AtomModel`,
  `M_Poster_VolcanoDiagram`, `M_Poster_WorldMap`, `M_Poster_EinsteinQuote`), the three
  teacher book covers (`M_TeacherBook_01..03`) and `M_FireExtinguisher_Label` each gained
  `Object coords → Noise (scale 110) → Bump (strength 0.03, distance 0.0003)` into Normal.
- **Cycles glass `M_ENV_Glass_Window`** (6 users: 4 window panes + 2 door leaves) rebuilt
  from the old single Principled node into: `Texture Coordinate (Object) → Noise (scale 7.0)
  → Map Range (0.028…0.045) → Principled Roughness`; Principled BSDF Base Color
  (0.80, 0.83, 0.85), Transmission Weight **1.0**, IOR 1.45, Metallic 0; and the transparent
  shadow trick — `Light Path · Is Shadow Ray → Mix Shader Factor`, Mix Shader input 1 =
  Principled BSDF (camera/glossy rays), input 2 = Transparent BSDF (0.97, 0.985, 1.0)
  (shadow rays) → Material Output → Surface. Sun and sky light pass straight through the
  panes for shadows/illumination while the camera sees physical glass with reflections
  (the bright HDRI sky / circumsolar glow and a soft streak are visible in the window close-up preview).
  `use_transparent_shadow = True`, `surface_render_method = DITHERED`.

**7. Camera (`CAM_Main`) — Stage-9 framing, later superseded by Stage 12.** `CAM_Main` is
now a **35 mm** lens (36 mm sensor, `sensor_fit AUTO`) at **(0.0, −2.95, 1.50)** in the
central desk aisle between the two back-row desks,
aimed at **(0.0, 3.25, 1.55)** — straight down the aisle at the chalkboard and front-wall
science art. Rotation X 90.46° / Z 0.0°; DOF on, **f/5.6**, focus **6.2002 m**, clip
0.08–100. It stays the active scene camera. From this position the chalkboard, clock, both
inner posters (Planets left, Atom Model right), the inner edges of the outer posters,
front desk rows, some dust motes and the sun streak on the left wall are in frame; the
door corner, right-wall shelves/world map, bookcase, back wall, teacher desk, AC unit and
coat hooks are outside this lens's field of view (use the feature cameras).

**8. Renders and validation.** `08_render_stills.py` re-rendered both 1920 × 1080 stills
with Cycles (192 samples, OIDN, GPU) and `27_render_lookdev_previews.py` produced 7
1280 × 720 lookdev previews (96 samples) into `renders/previews/lookdev_cycles/`; the
existing preview scripts were re-run in the new Cycles look and all nine contact sheets
rebuilt. Headless reopen of the saved blend confirmed: 292 objects / 258 meshes / 226
unique meshes / 90 materials / 8 lights / 26 cameras / 23 packed `TEX_*` images, 90,732
verts / 92,045 polys / 167,452 tris, engine CYCLES (GPU, OIDN, adaptive 0.015), AgX Medium
High Contrast exposure 0.8, World with `TEX_ENVIRONMENT` + `MAPPING` rot Z 128.93° +
`BACKGROUND` 1.1, `LGT_Key_Sun` 5.2 W/m² 2.0°, `SM_Volumetric_Domain`/`SM_DustMotes` in
`05_Atmosphere`, `CAM_Main` 35 mm / f/5.6 / focus 6.2002, active (Stage-9 state — Stage 12
resets `CAM_Main` to 16 mm / f/5.6 / focus 8.350 in the back-right corner; see "Stage 12").

### Stage 10 — Real 4K wood PBR textures for all wooden materials (script 28)

Brief: change all the wooden materials by grabbing free 4K wood textures online (found
with the Chrome MCP browser) and applying all the maps — bump/normal, roughness and
specular. Poly Haven's wood category (https://polyhaven.com/textures/wood, 139 CC0 assets)
was browsed with the Chrome MCP browser and five 4K sets were picked to cover all **12
wooden materials**. Their 4K Color (Diffuse), Normal (OpenGL +Y) and Roughness JPGs were
downloaded into `textures/Wood/<id>/` (15 files, 155,766,418 B); Poly Haven sets are
metal/rough, so a 4K **Specular** JPG per set was derived from its Roughness map
(`spec = clamp(0.70 − 0.40 × roughness)`, 5 files, 16,811,486 B). `scripts/28_wood_pbr_textures.py`
then loads and packs all 20 JPGs as `TEX_Wood_<Set>_{Color,Normal,Roughness,Specular}`
(43 packed image datablocks total with the earlier 23), adds a `WoodUV` UV layer to every
mesh carrying a wooden material, and rebuilds the 12 wooden materials around one
Principled BSDF each. **No geometry, vertex positions, topology, object transforms,
lights, cameras, atmosphere or non-wood materials were changed** (`WoodUV` is the only
mesh-data addition; the poster frames keep their `UVMap` for the poster print).

**1. Texture sets (5 sets × 4 maps, 4096 × 4096 JPG, `textures/Wood/<id>/`; Poly Haven, CC0 1.0).**

| Set | Poly Haven asset | Authors | Native size | Grain axis | Download folder & files |
|---|---|---|---|---|---|
| Floor | **Wooden Floor 01** — https://polyhaven.com/a/wooden_floor_01 | Charlotte Baglioni (scanning), Rico Cilliers (processing) | 1988 × 1988 mm | image U (horizontal) | `textures/Wood/wooden_floor_01/`: `wooden_floor_01_{diff,nor_gl,rough}_4k.jpg` + derived `wooden_floor_01_spec_4k.jpg` |
| DarkWood | **Dark Wood** — https://polyhaven.com/a/dark_wood | Dario Barresi (baking), Dimitrios Savvas (photography), Rico Cilliers (tiling) | 2000 × 2000 mm | image U (horizontal) | `textures/Wood/dark_wood/`: `dark_wood_{diff,nor_gl,rough}_4k.jpg` + derived `dark_wood_spec_4k.jpg` |
| OakVeneer | **Oak Veneer 01** — https://polyhaven.com/a/oak_veneer_01 | Jenelle van Heerden | 1830 × 1830 mm | image V (vertical) | `textures/Wood/oak_veneer_01/`: `oak_veneer_01_{diff,nor_gl,rough}_4k.jpg` + derived `oak_veneer_01_spec_4k.jpg` |
| Teak | **Teak Veneer** — https://polyhaven.com/a/teak_veneer | Jenelle van Heerden | 1000 × 1000 mm | image U (horizontal) | `textures/Wood/teak_veneer/`: `teak_veneer_{diff,nor_gl,rough}_4k.jpg` + derived `teak_veneer_spec_4k.jpg` |
| Walnut | **Walnut Veneer** — https://polyhaven.com/a/walnut_veneer | Jenelle van Heerden | 1800 × 1800 mm | image V (vertical) | `textures/Wood/walnut_veneer/`: `walnut_veneer_{diff,nor_gl,rough}_4k.jpg` + derived `walnut_veneer_spec_4k.jpg` |

Download URL pattern: `https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/<id>/<id>_<map>_4k.jpg`
with `<map>` = `diff`, `nor_gl`, `rough`. Exact URLs, authors, file sizes and MD5s are in
`credits.md` §9; per-image custom properties (`source_url`, `source_page`, `source_site`,
`license`, `authors`, `role`, `texture_set`) travel with the packed images — the 5 derived
`*_spec_4k.jpg` maps carry no `source_url` (original work, not Poly Haven downloads;
`source_page` still identifies the source set).

**2. Material → set mapping and look settings (all 12 wooden materials).**

| Material | Set (grain) | Tile (m) | Normal Map strength | Roughness Map Range (from → to) | HSV (sat, val) | Colour tint | Used by |
|---|---|---|---|---|---|---|---|
| `M_ENV_OakFloor_Worn` | Floor (U) | 1.988 | 0.50 | 0.18–0.30 → 0.24–0.42 | 0.94, 0.97 | — | floor (`ENV_Floor_Oak`), hallway door exterior |
| `M_ENV_OakBeam_X` | DarkWood (U) | 2.000 | 0.55 | 0.50–0.74 → 0.46–0.68 | 0.82, 1.10 | (1.00, 1.22, 1.30) | 5 ceiling beams, front/back baseboards, chalk tray, board frame top/bottom, coat-hook rail |
| `M_ENV_OakBeam_Y` | DarkWood (U) | 2.000 | 0.55 | 0.50–0.74 → 0.46–0.68 | 0.82, 1.10 | (1.00, 1.22, 1.30) | left/right baseboards + 4 baseboard trim infills |
| `M_ENV_OakBeam_Z` | DarkWood (U) | 2.000 | 0.55 | 0.50–0.74 → 0.46–0.68 | 0.82, 1.10 | (1.00, 1.22, 1.30) | chalkboard frame left/right |
| `M_Frame_Wood` | DarkWood (U) | 0.750 | 0.40 | 0.50–0.74 → 0.40–0.58 | 0.95, 1.06 | (1.00, 1.12, 1.08) | all 6 poster frames (4 front wall + world map + Einstein quote) |
| `M_ENV_OakWindow_X` | OakVeneer (V) | 1.830 | 0.38 | 0.30–0.75 → 0.30–0.56 | 1.10, 0.90 | — | eraser back |
| `M_ENV_OakWindow_Y` | OakVeneer (V) | 1.830 | 0.38 | 0.30–0.75 → 0.30–0.56 | 1.10, 0.90 | — | window heads, sills, linings, transoms + oak wall shelf |
| `M_ENV_OakWindow_Z` | OakVeneer (V) | 1.830 | 0.38 | 0.30–0.75 → 0.30–0.56 | 1.10, 0.90 | — | window jambs/frames/casings/mullions, corner door frame + leaves |
| `M_SD_Pencil_Wood` | OakVeneer (V) | 0.220 | 0.15 | 0.30–0.75 → 0.55–0.72 | 0.90, 1.15 | — | 15 pencils (wood cones / shafts) |
| `M_Hero_Desk_Wood_Oak` | Teak (U) | 1.000 | 0.38 | 0.58–0.78 → 0.28–0.46 | 0.97, 0.98 | — | 16 student desks + 16 chairs |
| `M_Desk_Wood` | Teak (U) | 0.250 | 0.25 | 0.58–0.78 → 0.30–0.44 | 1.00, 1.00 | — | wooden apple figurine (fixed local-X grain) |
| `M_Hero_TeacherDesk_Walnut` | Walnut (V) | 1.050 | 0.38 | 0.45–0.67 → 0.24–0.42 | 1.12, 0.82 | — | teacher desk, teacher chair, back-wall bookcase |

Inherited Principled scalar inputs are preserved from the old materials: Metallic 0,
IOR 1.5, Specular Tint white, **Coat Weight 0.0** (floor, beams, pencils) / **0.08**
(windows, frames) / **0.20–0.22** (student desks, apple, teacher desk/chair/bookcase), and
**Coat Roughness 0.03–0.30** (floor 0.03, pencils 0.12, apple 0.15, walnut 0.20, student
desks 0.22, beams 0.25, windows 0.25, frames 0.30). Material names are kept from earlier
stages (e.g. `M_Hero_Desk_Wood_Oak` is now mapped with the Teak Veneer set and
`M_ENV_OakBeam_*` with Dark Wood) so scripts and manifests stay stable.

**3. Shader graph (same topology on 11 of the 12 wood materials).**

```
UV Map (WoodUV: metres, U = along grain, V = across grain)
  └─ Mapping (scale = 1/tile in metres; Rotation Z = +90° for the V-grain OakVeneer/Walnut images)
       ├─ Image Texture "Color"   (TEX_Wood_<Set>_Color,   sRGB, Linear, REPEAT)
       │     → Hue/Saturation/Value → Multiply tint (only when non-1) → Principled Base Color
       ├─ Image Texture "Normal"  (TEX_Wood_<Set>_Normal,  Non-Color, nor_gl OpenGL +Y)
       │     → Normal Map (space TANGENT, uv_map WoodUV, strength 0.15–0.55) → Principled Normal
       ├─ Image Texture "Roughness" (TEX_Wood_<Set>_Roughness, Non-Color)
       │     → Map Range (LINEAR, clamped, source-range → AgX-safe range) → Principled Roughness
       └─ Image Texture "Specular" (TEX_Wood_<Set>_Specular, Non-Color)
             → Principled Specular IOR Level
Principled BSDF → Material Output
```

`M_Desk_Wood` (the wooden apple) has neutral HSV (sat 1.00 / val 1.00) and no colour tint, so
it skips `WoodHSB` and `WoodTint` (10 nodes instead of 11; `M_ENV_OakBeam_*` and
`M_Frame_Wood` add `WoodTint` → 12 nodes). The old procedural wood trees (object-space
Noise → 3-stop ColorRamp → multiply oak figure → Mix, Noise → MapRange roughness, Noise →
Bump) are gone; the 11 wood Bump nodes were replaced by tangent-space Normal Maps
(`WoodNormalMap` + `WoodHSB` + `WoodTint` + `WoodRoughMapRange` nodes; node names are
stable and idempotent; `M_SD_Pencil_Wood` had no Bump node). All maps are sampled through the same
Mapping node, so Color, Normal, Roughness and Specular stay registered.

**4. `WoodUV` — per-face grain-aligned planar UVs in metres (no vertex moved).**

- 127 mesh datablocks carry wooden materials (13,342 faces total, of which **3,240 faces use
  a wooden material**); each gets the `WoodUV` layer (`uv_layers.new` / refreshed in place).
- Per face: `t` = the face's **longest edge projected onto the face plane** (the piece's
  length: beam, casing, stile, rail, shelf, desk top, chair slat/leg, poster-frame bar,
  pencil shaft), `b = n × t`; every loop stores `(p·t, p·b)` in **metres** (U along the
  grain, V across). The Mapping node's `1/tile` scale and 90° rotation turn that into
  image UVs, so a 4K map covers 1.988 m (floor), 2.0 m (beams), 1.83 m (windows/doors),
  1.05 m (walnut), 1.0 m (teak desks), 0.75 m (frames), 0.25 m (apple) or 0.22 m (pencils).
- The organic wooden-apple mesh (`SM_DeskFigurine`, 360 wood faces) uses a fixed local-X
  grain axis so its grain stays coherent around the curve instead of jumping between
  triangulated faces.
- Existing UV layers are untouched (the six poster assemblies keep `UVMap` for the print);
  non-wood materials ignore `WoodUV`. Vertex coordinates, polygons, modifiers, transforms
  and bounding boxes are unchanged.

**5. Derived specular maps.** Poly Haven publishes Diffuse/Normal/Roughness (and ARM),
not a specular map, so a 4096 × 4096 8-bit grayscale `*_spec_4k.jpg` was written per set
from its Roughness map: `spec = clamp(0.70 − 0.40 × roughness)` → 0.62 at roughness 0.20,
0.50 at 0.50, 0.40 at 0.75 (values increase slightly where the scanned wood is smoother).
It feeds Principled **Specular IOR Level** directly (Non-Color), on top of the preserved
Coat layer, so specular response is texture-driven alongside roughness.

**6. Result / validation.** Script 28 prints a full report; headless reopen of
`classroom_scene10.blend` confirmed: 43 packed `TEX_*` images (22 earlier + HDRI + 20 wood
maps `TEX_Wood_{Floor,DarkWood,OakVeneer,Teak,Walnut}_{Color,Normal,Roughness,Specular}`,
each 4096 × 4096, packed bytes equal the files on disk), the 12 wood materials each with
1 Principled BSDF + 4 image textures + Normal Map + Map Range + HSV/tint nodes, all
Roughness/Normal/Base Color/Specular IOR Level sockets linked, and the new `WoodUV` layer
on the 127 meshes; object counts, geometry totals (90,732 / 92,045 / 167,452), transforms
and world bounding boxes are identical to `classroom_scene09.blend`. The Bump-node count
drops from 39 to **28** (the 11 wooden Bump nodes were removed — `M_SD_Pencil_Wood` had
none — and all remaining non-wood Bump nodes are ≤ 0.08); non-wood materials keep their Stage-9 PBR
polish untouched. Blend size grows from 45,344,324 B to **218,327,300 B** because the 20
4K JPGs (172,577,904 B) are packed.

**7. Renders & previews.** `08_render_stills.py` re-rendered both 1920 × 1080 Cycles stills
with the new wood; `29_render_wood_previews.py` rendered 9 wood PBR previews into
`renders/previews/wood_pbr/`; `27` (lookdev) and all earlier preview scripts were re-run
in the Stage-10 wood look and all ten contact sheets rebuilt (see "Renders and previews").

### Stage 11 — Dedicated teacher-desk books & pencil camera (script 10)

Brief: "create a new camera for the pencil and books on the teacher's table." One new
feature camera was added to `04_Cameras/CAMS_Feature` by extending `10_feature_cameras.py`
(now **26 feature cameras**; `CAM_Main` stays the active scene camera):

| Camera | Lens | Location | Aim target | Rot X / Z | F-stop / focus | Clip | Shot |
|---|---|---|---|---|---|---|---|
| `CAM_TeacherDeskBooksPencil` | 50 mm | (−2.50, 1.54, 1.11) | (−3.70, 2.165, 0.750) | 75.10° / 62.49° | f/6.3 @ 1.400 m | 0.05–100 | Close-up of the three textbooks (`SM_TeacherBook_01..03` — "Planet Bound", "Earth Expanded", "Man in Space"), the spiral notebook, the loose pen and the loose yellow pencil on the walnut teacher desk top, in window light from the left; the red blotter notebook sits at right and only the eraser tip of the blotter pencil touches the far-right frame edge |

- 36 mm sensor, `sensor_fit = AUTO`, DOF on with fixed focus distance 1.400 m on the
  books/pencil group (no focus object), camera 1.40 m from the target and 0.35 m above the
  desk top (camera Z 1.11; desk top Z 0.762; 1.11 m above the floor), inside no solid mesh
  (checked against every mesh bbox + the room bounds — on the clean-room build order 10
  runs before 26 adds the atmosphere, so the placement check reports `none`; re-running 10
  on the finished scene lists the haze cube `SM_Volumetric_Domain` for every camera by
  design), yaw 62.49° (from the front-right toward the front-left corner).
- Geometry, materials, lights, world, atmosphere and the other cameras are untouched:
  **293 objects** = 258 mesh + 8 lights + **27 cameras** (`CAM_Main` + 26 feature cameras);
  manifest `stats.objects = 293`, `stats.cameras = 27`. All counts of meshes (258 / 226
  unique), materials (90), textures (43), geometry (90,732 / 92,045 / 167,452) are
  unchanged from Stage 10.
- Saved as `blend/classroom_scene11.blend` (+ identical byte copy `Classroom_Scene.blend`):
  **218,332,836 B** each. (Stage-12 note: `classroom_scene11.blend` was later re-saved as a
  corrected snapshot with Cycles `samples = 192`, after the live session's samples value had
  drifted to 50 during the Stage-11 save — see Stage 12. The corrected `classroom_scene11.blend`
  has SHA-256 `DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`; it is not the
  current scene, and `Classroom_Scene.blend` now mirrors Stage 12.) `classroom_scene10.blend`
  (218,327,300 B) is kept as the Stage-10 snapshot.
- Preview: `renders/previews/feature_cameras/CAM_TeacherDeskBooksPencil.png` (640 × 360,
  Cycles, rendered by `21_render_stage_previews.py`); all 26 feature-camera previews were
  re-rendered and the labelled feature sheet rebuilt as **5 columns × 6 rows** (2560 × 1728,
  `_contact_sheet.png`). Totals at Stage 11: **91 preview PNGs** (81 preview renders + 10
  contact sheets) + 2 delivery stills = **93 rendered PNGs** (Stage 14 later adds 27 camera
  1080p renders + 1 camera contact sheet, and the preview total stays 91). The two 1920 × 1080
  stills are unchanged at Stage 11 (the new camera is an alternate; `CAM_Main` remains active).
- Stage-10 QA doc/provenance nits fixed in the same pass: derived `*_spec_4k.jpg` images no
  longer carry a `source_url` custom property (`28_wood_pbr_textures.py` updated and the 5
  packed images edited before saving — they are original work, not Poly Haven downloads;
  `source_page` still identifies the source set); README/QA wording corrected for
  `M_Desk_Wood` (no `WoodHSB`/`WoodTint` nodes — 10 nodes), "Inherited Principled values",
  and the exact Coat ranges (Coat Weight 0.0–0.22, Coat Roughness 0.03–0.30).

### Stage 12 — CAM_Main moved to the back-right corner as a whole-room wide view (script 30)

Brief: "But the main camera should be in the corner of the room, viewing the whole room."
This supersedes the Stage-9 35 mm central-aisle framing of `CAM_Main`. Rather than edit
the Stage-9 lookdev script, the change is a new idempotent pass, `30_main_camera_corner_wide.py`
(last entry of `run_all.py` BUILD_SCRIPTS, after 28), which overrides only the existing
`CAM_Main` camera object in `04_Cameras` — no geometry, material, light, world, texture or
other camera changes.

| Property | `CAM_Main` (final, Stage 12) |
|---|---|
| Type / lens | PERSP, **16 mm** on the 36 mm sensor, `sensor_fit AUTO` → HFOV ≈ 96.7°, VFOV ≈ 64.7° at 16:9 |
| Location | **(3.75, −2.75, 2.05)** — back-right corner: 0.50 m from the right wall (X 4.25), 0.50 m from the back wall (Y −3.25), 2.05 m above the floor, inside the room bounds and inside no solid mesh (the haze cube `SM_Volumetric_Domain` surrounds every camera by design) |
| Aim / rotation | aim target **(−2.90, 2.20, 1.05)** (front-left: teacher-desk / chalkboard side) → rot X **83.12°** / Y 0° / Z **53.34°** |
| Depth of field | on, **f/5.6**, fixed focus distance **8.350 m** (= \|target − location\|, no focus object; at 16 mm f/5.6 the depth of field is effectively the whole room) |
| Clip | 0.08–100 m |
| Status | active scene camera (`scene.camera = CAM_Main`) |

**What the frame shows** (1920 × 1080 still + `lookdev_main_cam.png` / `wood_main_cam.png` /
`blackboard_main_view.png`): the whole classroom from the corner — the back-wall Einstein
quote poster and walnut bookcase at the left edge; the four recessed left-wall windows with
the HDRI sky; the teacher desk/chair with props in the front-left near the windows; all 16
student desks + chairs (nearest rows in the foreground); the photosynthesis chalkboard with
the wall clock, `SM_Poster_Planets` and `SM_Poster_PeriodicTable` (partly behind the board
edge); `SM_Poster_AtomModel` and `SM_Poster_VolcanoDiagram` at the right; the solar-system
mobile and three pendant lamps overhead; the five dark ceiling beams; the oak floor with
sun patches; the steel wastebasket and the corner basketball at the bottom-right edge.
**What stays out of frame:** the right-wall world map, the oak wall shelves, the corner
doors, the light switch, the fire extinguisher, the AC unit, the coat-hook rail and the
power strip (all behind/below the camera or at the right/front-right edge) — use the
feature cameras/previews for those. The 16 mm rectilinear perspective stretches shapes at
the frame edges (left/right walls, outer posters), and the chalkboard/teacher desk are
small at ~8–10 m; close-up feature cameras cover detail.

`30_main_camera_corner_wide.py` also prints a framing report: 21/21 sampled subjects
(windows 01/04, teacher desk + chair, `SM_Desk_Hero`, `SM_Desk_R4C4`, `SM_Chair_Hero`,
`SM_Chair_R4C4`, chalkboard, clock, Atoms + Planets posters, bookcase, Einstein poster,
solar Sun + Neptune, pendants 01/03, `SM_TeacherBook_01`, a paper wad, basketball) have
geometry inside the frame (chalkboard u 0.58–0.82 / v 0.44–0.67, Atoms poster u 0.86–0.96,
Einstein poster u 0.04–0.10, bookcase u 0.11–0.17, teacher desk u 0.45–0.53 — full 1920 × 1080
frame coordinates; camera chosen from 11 test candidates across all four corners at 16–18 mm).

**Render-state correction made in the same pass.** While preparing Stage 12 it was found
that the live Blender session's Cycles `samples` value had drifted from 192 to 50 before
the Stage-11 save, so `classroom_scene11.blend` had been saved with `samples = 50`
(all listed render settings — preview samples 64, adaptive 0.015 / min 16, OIDN, bounces,
volume steps, light tree, caustics off, indirect clamp, AgX 0.8 — matched scene10; the only
other Cycles-property difference found was `denoising_use_gpu`, `true` in scene11/12 vs
`false` in scene10/clean-room, with no visual effect). Both the snapshot and the current
scene were corrected: `classroom_scene11.blend` was re-saved from the live scene with
`samples = 192` and the Stage-11 35 mm `CAM_Main` (SHA-256 now
`DBC61AE4453AE31AEB70189573F6A484755DC3862F29DA42BB4B42C8A7BE5EB9`, 218,332,836 B);
`classroom_scene12.blend` = `Classroom_Scene.blend` was then saved with `samples = 192` and
the Stage-12 corner `CAM_Main` — **218,332,836 B** each, SHA-256
`55F9B6697D740D8021B3330F63F78F5F6357F5DA085A7A9A811B20457FB204CE`.

**Refreshed outputs (Stage 12; the stills were re-rendered again at 50 max samples in Stage 14).** `08_render_stills.py` re-rendered both 1920 × 1080 stills at 192
samples + OIDN on the RTX 3090 (46.9 s): `main_camera_1920x1080.png` = the corner wide view
(2,743,115 B), `teacher_desk_corner_1920x1080.png` = unchanged 24 mm temp-camera view
(2,637,073 B). `27_render_lookdev_previews.py` (`lookdev_main_cam.png`), `29_render_wood_previews.py`
(`wood_main_cam.png`) and `21_render_stage_previews.py` (`blackboard_main_view.png` + the 26
feature previews, 3 quote, 4 blackboard) were re-run on the saved scene, and the lookdev,
wood, blackboard and feature contact sheets rebuilt. Counts stay **91 preview PNGs
(81 preview renders + 10 contact sheets) + 2 stills = 93 PNGs**.

### Stage 13 — Passepartout enabled on all 27 cameras (script 31)

Brief: "for all cameras enable passpartout and set it to 1." `31_camera_passepartout.py`
(idempotent; 21st `BUILD_SCRIPTS` entry, after 30) sets `show_passepartout = True` and
`passepartout_alpha = 1.0` on all 27 camera datablocks — `CAM_Main` + the 26 cameras in
`CAMS_Feature` (all 27 were at the 0.5 default in the saved scene12; the script reported 26
changed in the live session and all 27 in a clean rebuild). These are **viewport-only
display properties**: looking through any
camera in the 3D viewport now masks everything outside the camera frame with a fully opaque
passepartout. Cycles/EEVEE renders, lighting, materials, geometry, camera data and the active
camera (`CAM_Main`) are unchanged. Verified after the pass: 27/27 camera datablocks with
`show_passepartout = True` and `passepartout_alpha = 1.0`. Saved as
`blend/classroom_scene13.blend` = `Classroom_Scene.blend` = **218,333,764 B** (same 293
objects / 27 cameras / 43 packed textures; SHA-256
`0A2F57B61A0B0296EF0310CF3C0E851EA5C6627E3A3288441B03471490DA3F31`). The manifest (`07`) now
records a `passepartout` block (`{"enabled": true, "alpha": 1.0}`) on every camera entry.

### Stage 14 — 1080p final render settings (max 50 samples) and all 27 cameras rendered (scripts 32–33)

Brief: "Make sure all the camera resolution final render is 1080p and render all current
cameras and save them under my renders folder, project directory. And for all the final cycles
render maximum samples: use 50." In Blender, output resolution and the Cycles sample limit
are **scene-level render settings shared by every camera** (camera datablocks have no
per-camera resolution override), so `32_final_render_settings.py` (22nd and last
`BUILD_SCRIPTS` entry) sets them once for all 27 cameras:

| Setting | Value (Stage 14) |
|---|---|
| Resolution | **1920 × 1080** (1080p) at 100 %, pixel aspect 1.0 × 1.0 |
| Output format | PNG, RGB, 8-bit, film opaque (`film_transparent = False`) |
| Cycles samples | `scene.cycles.samples = 50` — **maximum 50 samples per pixel** for final Cycles renders (adaptive sampling 0.015 / min 16, OpenImageDenoise unchanged; preview samples stay 64) |
| Engine / colour | `CYCLES` (script 32 raises if the engine is not CYCLES); AgX / `AgX - Medium High Contrast`, exposure 0.8, gamma 1.0 (unchanged) |
| Applies to | all **27 cameras** (`CAM_Main` + 26 feature cameras) — whichever camera is active |

`33_render_all_cameras_1080p.py` (run by `run_all.py --render/--all` right after `08`) then
rendered **every current camera** at those settings — `CAM_Main` plus the 26 `CAMS_Feature`
cameras in alphabetical order, 27 PNGs into `renders/cameras_1080p/`:

| Camera | Lens | File size |
|---|---|---|
| `CAM_ACUnit` | 34 mm | 1,987,778 B |
| `CAM_BackWallQuote` | 40 mm | 1,948,434 B |
| `CAM_BaseboardTrim` | 35 mm | 2,073,453 B |
| `CAM_Blackboard` | 28 mm | 2,376,848 B |
| `CAM_BlackboardDetail` | 40 mm | 2,258,819 B |
| `CAM_Book` | 50 mm | 1,962,147 B |
| `CAM_Bookcase` | 29 mm | 2,207,719 B |
| `CAM_ClassroomDetails` | 30 mm | 2,036,802 B |
| `CAM_Clock` | 85 mm | 2,035,694 B |
| `CAM_CoatHooks` | 40 mm | 1,785,843 B |
| `CAM_DeskRow` | 32 mm | 2,458,475 B |
| `CAM_Door` | 24 mm | 2,364,468 B |
| `CAM_FireExtinguisher` | 40 mm | 1,880,552 B |
| `CAM_LampDetail` | 32 mm | 2,000,759 B |
| `CAM_Lamps` | 28 mm | 2,295,158 B |
| `CAM_LightSwitch` | 45 mm | 2,041,841 B |
| `CAM_Main` | 16 mm | 2,733,706 B |
| `CAM_PowerStrip` | 34 mm | 2,261,072 B |
| `CAM_StudentDesks` | 26 mm | 2,396,019 B |
| `CAM_TeacherDesk` | 32 mm | 2,354,409 B |
| `CAM_TeacherDeskBooksPencil` | 50 mm | 2,165,476 B |
| `CAM_TeacherDeskDetail` | 50 mm | 2,175,245 B |
| `CAM_TeacherDeskProps` | 34 mm | 2,295,223 B |
| `CAM_WallOutlets` | 45 mm | 1,817,017 B |
| `CAM_WallShelves` | 27 mm | 2,063,287 B |
| `CAM_Windows` | 32 mm | 2,489,798 B |
| `CAM_WorldMap` | 36 mm | 2,439,723 B |

All 27 are 1920 × 1080 RGB PNGs (58,905,765 B total, 1,785,843–2,733,706 B each; 170.9 s on
the RTX 3090 with in-process OptiX; mean brightness 44.0 `CAM_LampDetail` – 142.3
`CAM_PowerStrip`, no blank or clipped frames). A labelled 6 × 5 `_contact_sheet.png`
(2880 × 1460, 4,151,656 B) was assembled from them with PIL outside Blender, so
`renders/cameras_1080p/` holds **28 PNGs / 63,057,421 B**. `08_render_stills.py` also re-ran
on the scene14 settings (17.5 s): `main_camera_1920x1080.png` **2,733,969 B**,
`teacher_desk_corner_1920x1080.png` **2,656,663 B** (50 samples + OIDN, replacing the
192-sample Stage-12 stills). The earlier preview folders under `renders/previews/` were not
re-rendered (lookdev/wood previews stay 96 samples; feature/earlier previews keep their
previous settings). Saved as `classroom_scene14.blend` = `Classroom_Scene.blend` =
**218,333,764 B** each, SHA-256
`7CE4E8A37BDB0C67C2C9291368FC9761C67A5CB721E0C6E9CBCB2CC5A4BD226E`; `classroom_scene13.blend`
is kept as the Stage-13 snapshot. The manifest now records `render.cycles_samples: 50` and a
`passepartout` block per camera.

### Stage 15 — Open-notebook "PHOTOSYNTHESIS" spread on all five open student notebooks (script 34)

Brief: "Apply this texture for all the open student notebooks." + the supplied URL
(`https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_035603_096720cf-d709-454d-b12f-0b652bd80b94.8b5549559cacfd3d7fffc67ac94740fd6355a6f7f10c59b5780c2f6c7ffdee1b.png`).
In this scene the open student notebooks are the five open books `SM_SD_Textbook_01..05` in
`02_Set_Dressing/SD_Textbooks` on the student desks — the closed `SM_SD_Notebook_01..09` and
the teacher's closed spiral `SM_Notebook_01` are untouched. The change is a new idempotent
pass, `34_open_notebook_texture.py` (23rd and last `BUILD_SCRIPTS` entry, after 32), which
only touches those five meshes' UV layer and material slots — no vertex, transform, modifier,
object or closed-notebook change.

| Property | Stage 15 |
|---|---|
| Packed texture | `textures/open_notebook_photosynthesis.webp` — 2720 × 1530 WebP, 299,064 B, sRGB, stored as `TEX_OpenNotebook_Photosynthesis` (relative path `//../textures/open_notebook_photosynthesis.webp`) — the **44th packed image**. The artwork is an open two-page notebook spread: "PHOTOSYNTHESIS" title, leaf anatomy / chloroplast, light-dependent reactions, Calvin cycle, rate graphs and summary box, with a centre binding. |
| New material | `M_SD_OpenNotebook_Pages` — **91st material** (image-textured): `UV Map (OpenNotebookUV)` → Image Texture (sRGB, Cubic, EXTEND) → MixRGB (band mask) → Principled Base Color; Roughness via Object coords → Noise (scale 22) → Map Range 0.35–0.65 → **0.70–0.82** (same `LD_Rough*` paper pattern as `M_SD_Paper_Cream`); Specular IOR Level 0.5, Metallic 0, Coat 0. |
| UV / faces | Each textbook mesh gets one new UV layer `OpenNotebookUV` (it had none) and a 4th material slot; its **6 top page faces** (the +Z tops of the 3 left + 3 right page-stack boxes) are assigned to `M_SD_OpenNotebook_Pages` → **30 faces total** across the five books. All other faces (cover, page-block sides, spine/gutter strip) keep `M_SD_Textbook_*`, `M_SD_Paper_Cream`, `M_SD_Notebook_Spine`. Mesh counts per book unchanged: 64 verts / 48 faces. |
| Mapping | Aspect-preserving fit of the texture's paper interior (crop **u 0.045–0.957**, image rows **0.050–0.955** from the top = Blender v 0.045–0.950, inside the photographed pages' rounded corners; crop aspect **1.7915**) across the open page width (**0.292 m**) → displayed depth **0.1630 m**, centred front-to-back on the 0.222 m page; the remaining **0.0295 m** near/far bands get cream `(0.886, 0.869, 0.764)` matched to the texture paper. u runs left page → right page, v runs toward the chalkboard (+y), so the spread reads upright from the student side (the raw top-face UVs extend to v −0.1188…1.1138 across the full stepped page; everything outside 0.045–0.950 is masked to cream). The page frame is derived per mesh from its two topmost page faces, following each book's baked yaw (−8.36° … +8.46°). |
| Geometry / scene | Unchanged: 293 objects (258 mesh + 8 lights + 27 cameras), 226 unique meshes, 90,732 / 92,045 / 167,452 geometry totals, transforms, modifiers and the 5 textbook placements; now **91 materials** and **44 packed `TEX_*` images**. Closed notebooks untouched. |

`34` reports the packed image, material users (5), UV range and all five books' mapping (page
0.2920 × 0.2220 m, image 0.1630 m deep, bands 0.0295 m, 6 top faces each → 30). A `CAM_Book`
1080p test render confirmed the full spread reads upright across the pages with the cream
bands blending into the page stacks. On the saved scene15 `08_render_stills.py` re-rendered
both stills, `33_render_all_cameras_1080p.py` re-rendered all 27 cameras (incl.
`CAM_Book.png`, `CAM_DeskRow.png`, `CAM_StudentDesks.png`, `CAM_Main.png`) and every
preview folder except the three historical wastebasket checks, all 10 preview contact sheets
and the camera contact sheet were refreshed. Saved as
`classroom_scene15.blend` = `Classroom_Scene.blend` = **218,706,883 B** each, SHA-256
`5AF0AC8D79AC379C304E3BE1CA4EC7B040773694996289BF0BFF87F46A20565B`; `classroom_scene14.blend`
is kept as the Stage-14 snapshot. The manifest records 91 materials and the new textbook
material slots.

### Stage 16 — Printed antique labels on the shelf-book spines + power-strip cable rebuild (scripts 16 and 24)

Brief: "Okay now use the Chrome MCP and find free textures online for the Book cover labels
and apply them. Only the outside part. Their resolution doesn't matter but make sure it's a
decent resolution. also The power strip cables are not correct right now. They're passing
inside the main power supply so fix that. Fix the cables and they look very low resolution."

**A. Book cover labels (script 16).** The book cover labels in this scene are the spine
label boxes on the 222 hardbacks in `SD_BackWallBookcase` / `SD_RightWallShelves` (108 labels).
Using the Chrome browser, four public-domain / CC0 scans of real antique bookbinder /
bookseller labels and marbled book paper were found on Wikimedia Commons (credits.md §12):

| Material | Packed image | Source file | Size / bytes | Licence | Labels |
|---|---|---|---|---|---|
| `M_Book_Label_Barclay` | `TEX_BookLabel_Barclay` | `book_label_barclay.jpg` — "Andrew Barclay bookbinding label 3" (engraved bookbinder label) | 594 × 536 JPG, 96,032 B | Public domain | 28 |
| `M_Book_Label_Puvill` | `TEX_BookLabel_Puvill` | `book_label_puvill.jpg` — "Bookseller's label of Librería Puvill, Barcelona" (red ornate border) | 2342 × 1215 JPG, 1,469,448 B | CC0 1.0 | 34 |
| `M_Book_Label_Petzman` | `TEX_BookLabel_Petzman` | `book_label_petzman.png` — "Label of A. P. Petzman bookbinding workshop" (bold black/white) | 1619 × 772 PNG, 398,157 B | Public domain | 20 |
| `M_Book_Label_Marbled` | `TEX_BookLabel_Marbled` | `book_label_marbled.jpg` — "Marbled-paper-1869.jpg" (960 px Wikimedia thumbnail) | 960 × 1286 JPG, 541,283 B | Public domain | 26 |

- **Only the outside part:** of each label box (6 faces) only the outside face (local +Y,
  facing the room) is reassigned to a label material and given `LabelUV` coordinates (u
  left→right as seen from the room = local −x, v up = +z, full 0–1, no mirroring/flip); the
  four 1 mm edges and hidden back keep the original plain `M_Book_Pages` / `M_Book_Cream` /
  `M_SD_Brass` material. Label materials use UV Map `LabelUV` → Image (sRGB, Cubic, EXTEND)
  → Base Color, Object coords → Noise (scale 22) → Map Range 0.35–0.65 → Roughness
  0.58–0.74, one Principled BSDF, no Bump.
- A separate RNG stream (`random.Random(SEED + 16)`) picks the variant only, so the main
  `20261230` book-layout stream and all book geometry are unchanged: `SM_Bookcase_BackWall_Books`
  4,752 / 3,564 / 7,128 and `SM_WallShelf_RightWall_Books` 4,784 / 3,588 / 7,176 verts / polys
  / tris, same 111 + 111 books and bboxes. Both meshes gain one UV layer (`LabelUV`) and
  four material slots (12 → 16); materials 91 → **95** (56 procedural + 39 image-textured),
  packed images 44 → **48**.
- The script reuses an existing `M_Book_Rust` (also used by the teacher-desk apple) on
  re-runs and drops stale label images; its collision check ignores the Stage-9 atmosphere
  cube so it can be re-run on the finished scene. The label photos are tiny in the
  whole-room `CAM_Main` view but read clearly in `CAM_Bookcase.png` / `CAM_WallShelves.png`
  and the `bookshelves/` previews; e.g. the Puvill, Barclay and Petzman labels are legible in
  close-up renders.

**B. Power-strip cable (script 24).** Previously `SM_PowerStrip_Cable`'s cable left the plug,
arced down the wall and passed **through the strip body/outlet modules** before reaching the
left collar, as a coarse 10-segment, 12-ring tube. Stage 16 rebuilds it:

| Item | Stage 16 |
|---|---|
| Strip anchor | moved **X −2.40 → −2.35** (5 cm off the teacher desk); plug local x −0.010 still seats in the wall outlet at world X −2.36 |
| Cable | Catmull-Rom spline through 17 control points, 7 samples/segment → **134 rings**, tube **24 radial segments** (`segs=24`, radius 0.0034 m, smooth, caps), 3,728 verts / 3,716 polys / 7,352 tris (was 632 / 606 / 1,160) |
| Route | plug bottom → drape down the wall in front of the baseboard → lands on the floor → sweeps across the floor to the left → **loops around the strip's left end outside the body** → enters the dark strain-relief collar coaxially at local (−0.170, 0, 0.015), ending 14 mm inside the collar bore |
| Checks | 0 cable centerline samples inside the strip body box (min centreline distance to the body 0.022 m / 0.0188 m surface clearance outside the collar entry); bbox X −2.5638…−2.2000, Y 3.0945…3.2395, Z 0…0.3435; low-Z max Y 3.2240 vs baseboard front 3.228; min X −2.5638 → 0.016 m clear of the desk edge −2.58; plug max Y 3.2395 vs wall 3.25; collisions validated |
| Scene delta | only `SM_PowerStrip_Cable` geometry + `SM_Bookcase_BackWall` / `SM_WallShelf_RightWall` material/UV data changed vs scene15 (plus the four label images/materials and removed duplicates); all other 290 objects, 27 cameras, lights, materials, render settings identical |

**Refreshed outputs and save.** On the saved scene16 both stills (`08`), all 27 cameras (`33`)
and every preview folder except the three historical wastebasket checks + all 10 preview
contact sheets and the camera contact sheet were re-rendered. Saved as
`classroom_scene16.blend` = `Classroom_Scene.blend` = **221,779,070 B** each, SHA-256
`4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`; `classroom_scene15.blend`
is kept as the Stage-15 snapshot. The manifest records 95 materials and
the new cable counts/bbox.

### Stage 17 — Wood grain restored on the shelf frames, shelves and trims + Stage-9 polish kept on rebuilt materials (scripts 16 / 24 / 28 + shared `wood_uv.py` / `pbr_polish.py`)

Brief: "Apply the wooden material for the wall frames and shelves too"

**Cause.** The walnut back-wall bookcase `SM_Bookcase_BackWall`
(`M_Hero_TeacherDesk_Walnut`), the oak right-wall shelves `SM_WallShelf_RightWall`
(`M_ENV_OakWindow_Y`), the four oak baseboard trim infills `SM_Baseboard_Trim_01..04`
(`M_ENV_OakBeam_Y`) and the oak coat-hook rail `SM_CoatHooks` (`M_ENV_OakBeam_X`) were
already switched to the Stage-10 4K wood PBR materials, but they are **rebuilt from scratch**
by `16_bookshelves.py` and `24_classroom_details.py`. When those scripts were re-run on the
finished scene (Stage 16 re-ran both), the freshly created meshes had no `WoodUV` layer —
the layer was only produced by `28_wood_pbr_textures.py`, which had already run — so their
wood materials sampled UV (0, 0) over the whole surface and rendered as flat matte brown.
The poster and window frames, which kept `WoodUV`, looked correctly grained. This was
visible in the Stage-16 `CAM_Bookcase.png`, `CAM_WallShelves.png` and `CAM_WorldMap.png`
renders and in the `wood_pbr/` previews. These scripts also recreate/delete materials, so
without care a finished-scene re-run could leave the rebuilt materials with their authored,
unclamped Base Colors (e.g. `M_Metal_Red` blue 0.032, `M_Plastic_Dark` 0.035/0.037 — below
the documented 0.04 floor) and without the Stage-9 roughness / paper nodes that script 26 adds
earlier in a clean build.

**Fix.** The per-face grain-aligned projection moved out of script 28 into a shared helper
`scripts/wood_uv.py` (`build_wood_uvs(meshes=None)`), and a second shared helper
`scripts/pbr_polish.py` (`polish_materials(...)`) mirrors script 26's material-polish rules
(Bump cap ≤ 0.08, unlinked Base Color clamp 0.04–0.85, roughness variation, paper
micro-bump) for the rebuilt materials:

| Check | Result | Status |
|---|---|---|
| Shared helpers | `scripts/wood_uv.py` — 12 wood-PBR material names (fixed local X grain for `M_Desk_Wood`, longest-face-edge grain for all others), planar per-face UVs in metres (U along the grain, V across); 28 imports it (and asserts its own `MATERIALS` keys match) for the initial pass; **16 and 24 import it and call `build_wood_uvs()` at the end**, so re-running either builder on a finished scene keeps the layer. `scripts/pbr_polish.py` — `polish_materials()` mirrors 26's Stage-9 rules: `clamp_base_color` (0.04–0.85), `cap_bumps` (≤ 0.08), `LD_RoughCoord`/`LD_RoughNoise`/`LD_RoughMap` roughness variation, `LD_PaperCoord`/`LD_PaperNoise`/`LD_PaperBump` (0.03) paper micro-bump | PASS |
| Repaired meshes | the 7 meshes that had no `WoodUV` layer in scene16 are re-projected: `SM_Bookcase_BackWall` (walnut, 534 polys incl. brass knob faces), `SM_WallShelf_RightWall` (oak, 42 polys), `SM_Baseboard_Trim_01..04` (oak, 4 × 6 polys), `SM_CoatHooks` (oak rail + shelf lip + hooks) — 216 wood faces (138 + 42 + 24 + 12). Result: **127 wood meshes / 3,240 wood faces, 0 missing, 0 degenerate** (13,342 faces total on those meshes, 360 fixed-axis apple faces) | PASS |
| Stage-9 polish kept (`pbr_polish.py`) | a finished-scene re-run without this helper would keep the authored, unclamped Base Colors (`M_Metal_Red` blue 0.032, `M_Plastic_Dark` 0.035/0.037) and could lose 26's polish nodes. `scripts/pbr_polish.py` now applies 26's rules at the end of 16/24: clamp unlinked Base Color to 0.04–0.85, cap Bump ≤ 0.08, `LD_Rough*` on `M_Book_Cream`, `M_Book_Pages`, `M_Book_Plum`, `M_Book_Slate`, `M_Metal_Red`, `M_Plastic_Dark`, `M_Plastic_LightGray`, `M_Plastic_OffWhite`, `M_FireExtinguisher_Label`, `LD_PaperBump` (0.03) on `M_FireExtinguisher_Label`; 26 skips nodes that already exist. **Final check: 0 Base Color violations; 89/94 surface materials MapRange-roughness; 28 Bump nodes max 0.0800; all 95 material signatures (nodes, links, unlinked input values, bumps) are identical between scene16, scene17 and the clean-room build — 0 diffs** | PASS |
| Materials / look | material counts unchanged (still 95 materials / 48 packed images; 12 wood-PBR graphs with 4 image textures each); all 95 material signatures equal scene16 and the clean-room build (0 diffs). `M_Hero_TeacherDesk_Walnut` (Walnut Veneer, 1.05 m tile) now shows vertical grain on the bookcase sides and horizontal grain on shelves/crown/doors; `M_ENV_OakWindow_Y` (Oak Veneer, 1.83 m tile) shows oak grain on the right-wall shelf boards and uprights; the oak baseboard trim infills and coat-hook rail are grained too. Verified in test renders (`test17_bookcase.png`, `test17_wallshelves.png`: bookcase panels/doors show walnut grain, right-wall shelves show oak boards; before the fix both were uniform brown) | PASS |
| Scene delta vs scene16 | only UV data added: `WoodUV` on those 7 meshes (216 wood faces); vertex coordinates, topology, transforms, modifiers, material assignments, **all 95 material signatures**, render settings and Stage-15/16 contents unchanged; counts **93,828 / 95,155 / 173,644** verts/polys/tris, 293 objects, 226 unique meshes, 95 materials, 48 packed images, 27 cameras. (Raw polygon array order on the two rebuilt frame meshes differs — same coordinates and face cycles.) | PASS |
| Save | `classroom_scene17.blend` = `Classroom_Scene.blend` = **221,873,171 B** each, SHA-256 `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0` (scene16 kept as the Stage-16 snapshot at 221,779,070 B, SHA-256 `4E7289EC870952CAEA7AB471CC8B2E315A2823055294B5930130F68A3F061759`; the +94,101 B delta vs scene16 is the restored `WoodUV` arrays on the 7 meshes — 216 wood faces, e.g. the 2,332-poly coat-hook mesh; no texture content changed); manifest regenerated (same stats, 95 materials) and differs from the clean-room manifest only in the 9 crumpled paper wads (0 material/signature diffs) | PASS |
| Refreshed outputs / clean-room | 2 stills (`08`) in 18.0 s, 27 cameras (`33`) in 169.6 s, preview refresh via OptiX wrapper 213.3 s (scripts 12, 15, 17, 21, 23, 25, 27, 29) + 10 preview sheets + camera sheet; clean-room rebuild (test18): exit 0 in 469.0 s, blends 221,780,675 B, stills 2,735,410 / 2,650,845 B, 27 camera PNGs 58,906,196 B | PASS |

### Stage 18 — 4K painted-plaster texture on all four walls (script 35, Poly Haven CC0)

Brief: "Okay work on the wall textures now. It looks generic. Can you use the Chrome MCP
server to find a free 4K texture and apply it to the walls for all four sides?"

**Finding the texture (Chrome MCP).** Using the Chrome browser tools, Poly Haven's
Concrete/Plaster & Stucco collection (https://polyhaven.com/textures/concrete/plaster-stucco)
was searched via its public asset API; candidate 4K sets were compared by thumbnail
(`beige_wall_001`, `beige_wall_002`, `plastered_wall`, `white_stucco`) and **"Beige Wall
001"** (`beige_wall_001`, category Concrete/Plaster & Stucco / Painted Plaster — "smooth
beige painted plaster with subtle grain and a matte finish, showing soft color variation and
surface blemishes") was picked for its warm indoor painted-plaster look and 3.0 × 3.0 m tile.
It is **CC0 1.0** (Poly Haven; photography Dimitrios Savva, processing Rico Cilliers; credited
in `credits.md` §14). Three 4K JPGs were downloaded unmodified from the Poly Haven URLs
returned by the API and verified against the published MD5 hashes:

| File in `textures/Wall/beige_wall_001/` | Map | Size | Bytes | MD5 |
|---|---|---|---|---|
| `beige_wall_001_diff_4k.jpg` | Color (sRGB) → `TEX_Wall_BeigeWall001_Color` | 4096 × 4096 | 1,103,790 | `626521ffbdb51ec8bb35b089b22d2e84` |
| `beige_wall_001_nor_gl_4k.jpg` | Normal GL (Non-Color) → `TEX_Wall_BeigeWall001_Normal` | 4096 × 4096 | 3,386,993 | `42c3e5549ab9abd76e2fa0351a812455` |
| `beige_wall_001_rough_4k.jpg` | Roughness (Non-Color) → `TEX_Wall_BeigeWall001_Roughness` | 4096 × 4096 | 2,612,200 | `8e35f796e1defb23cb471fea3c8efd3f` |

Total 7,102,983 B, packed as the 49th–51st images of 51 in pack order (`bpy.data.images` list indices 30–32) with relative paths
`//../textures/Wall/beige_wall_001/...` (packed bytes equal the files on disk).

**Script 35 (`35_wall_plaster_texture.py`, idempotent, no vertex moved):**

| Check | Result | Status |
|---|---|---|
| Scope — all four sides | `M_ENV_Plaster_Wall` is used by **17 meshes**: `ENV_Wall_Back`, `ENV_Wall_Front`, `ENV_Wall_Right` and the 5 left piers + 4 lintels + 4 sills (`ENV_Wall_Left_Pier_01..05`, `ENV_Wall_Left_Lintel_01..04`, `ENV_Wall_Left_Sill_01..04`) = 16 room wall boxes covering the back, front, right and left sides, plus the hallway diorama's wall faces in `ENV_Door_Exterior` | PASS |
| `WallUV` layer | world-space planar UVs in metres (dominant world face normal picks the projection plane: face ±X → (Y, Z), ±Y → (X, Z), ±Z → (X, Y)), so the plaster is continuous across every segment of a wall and around all four sides; added to all 17 meshes (224 verts / 168 polys) and to hidden `ENV_Door_Cutter` so the Boolean door opening's reveal faces inherit the same projection; other UV layers (`WoodUV` on `ENV_Door_Exterior`) untouched | PASS |
| Material rebuild | `M_ENV_Plaster_Wall` (same datablock, 17 users, 11 nodes, one Principled BSDF): `UVMap(WallUV)` → `Mapping` (`WallMapping`, scale 1/3.0) → `Tex_Color` (sRGB, Linear, Repeat) → `WallHSB` (sat 0.84, val 1.34) → `WallTint` multiply (1.00, 1.02, 1.08) → Base Color; `Tex_Normal` (Non-Color) → `WallNormalMap` (tangent, `WallUV`, strength 0.55) → Normal; `Tex_Roughness` (Non-Color) → `WallRoughMapRange` (0.43–0.90 → 0.62–0.90) → Roughness. Preserved unlinked Principled values: Specular IOR Level 0.32, IOR 1.5, Metallic 0, Coat Weight 0, Coat Roughness 0.03, Sheen Weight 0. Old procedural Noise → ColorRamp → Base Color, Noise → MapRange → Roughness and Noise → Bump → Normal nodes removed. Material still counts as MapRange-roughness (89/94); **Bump nodes 28 → 27** (max strength still 0.0800) | PASS |
| Look | test renders (`test18_main.png`, `test18_backwall.png`, `test18_blackboard.png`, `test18_wallshelves.png`, `test18_door.png`, `test18_details.png`; temporary session test renders, not stored in the repo): the four walls now show real scanned painted-plaster grain, trowel/brush variation and soft color blemishes instead of flat procedural colour; warm beige palette kept close to the old plaster (slightly richer, 1365 px/m at 4K over the 3.0 m tile); corners/seams continuous; door reveal clean | PASS |
| Scene delta vs scene17 | only `M_ENV_Plaster_Wall` (rebuilt node tree, 28 → 27 Bump), `WallUV` on 17 wall/hallway meshes + `ENV_Door_Cutter`, and 3 packed images (`TEX_Wall_BeigeWall001_*`) differ; 293 objects, 226 unique meshes, **93,828 / 95,155 / 173,644** verts/polys/tris, 95 materials (56 → **55 procedural**, 39 → **40 image-textured**), packed images 48 → **51** (28 sRGB incl. wall Color + 1 HDRI + 20 wood + 2 wall Non-Color), 27 cameras, 8 lights, render settings and all other 94 materials unchanged | PASS |
| Save | `classroom_scene18.blend` = `Classroom_Scene.blend` = **229,006,466 B** each, SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`; +7,133,295 B vs scene17 (3 JPGs 7,102,983 B + WallUV arrays + wall material nodes); scene17 kept as the Stage-17 snapshot; manifest regenerated (95 materials incl. the rebuilt `M_ENV_Plaster_Wall` node list and 17 wall rows; the manifest has no packed-image or Bump tally) | PASS |
| Refreshed outputs / clean-room | 2 stills (`08`) in 18.2 s, 27 cameras (`33`) in 319.9 s, preview refresh via OptiX wrapper 275.6 s (scripts 12, 15, 17, 21, 23, 25, 27, 29) + 10 preview sheets + camera sheet; clean-room rebuild (test19): exit 0 in 459.4 s, blends 228,911,890 B, stills 2,735,571 / 2,743,505 B, 27 camera PNGs 60,549,736 B | PASS |

### Feature cameras (Mode D)

`10_feature_cameras.py` builds 26 static alternate cameras under
`04_Cameras/CAMS_Feature`, including the dedicated door camera `CAM_Door`, the bookshelf
cameras `CAM_Bookcase` / `CAM_WallShelves`, the world-map camera `CAM_WorldMap`, the
back-wall quote camera `CAM_BackWallQuote`, the teacher-desk props camera
`CAM_TeacherDeskProps`, the Stage-11 teacher-desk books + pencil close-up
`CAM_TeacherDeskBooksPencil`, the room-hardware corner overview camera `CAM_ClassroomDetails`
and one dedicated camera per room-hardware item: `CAM_WallOutlets`, `CAM_ACUnit`,
`CAM_LightSwitch`, `CAM_BaseboardTrim`, `CAM_FireExtinguisher`, `CAM_CoatHooks` and
`CAM_PowerStrip`. All use a 36 mm sensor, `sensor_fit = AUTO`, clip end 100 m and depth of
field focused on their aim target; `CAM_Main` is untouched by script 10 and stays the active
scene camera (since Stage 12: the 16 mm back-right-corner wide view described above). All 26
feature cameras — like `CAM_Main` — have the viewport passepartout enabled at opacity 1.0
(Stage 13); `33_render_all_cameras_1080p.py` renders each of them at 1920 × 1080 with max 50
samples into `renders/cameras_1080p/` (Stage 14; see the table there for file sizes).

| Camera | Lens | Location | Aim target | F-stop | Shot |
|---|---|---|---|---|---|
| `CAM_TeacherDesk` | 32 mm | (−0.25, 0.95, 1.32) | (−3.42, 2.36, 0.70) | f/4.0 | Teacher desk and chair in the front-left corner with window light behind |
| `CAM_TeacherDeskDetail` | 50 mm | (−2.52, 1.60, 1.16) | (−3.36, 2.42, 0.775) | f/6.3 | Notebook and pencil on the leather blotter |
| `CAM_TeacherDeskBooksPencil` | 50 mm | (−2.50, 1.54, 1.11) | (−3.70, 2.165, 0.750) | f/6.3 | **Teacher-desk books + pencil camera (Stage 11)**: 50 mm close-up of the three scattered textbooks ("Planet Bound", "Earth Expanded", "Man in Space"), spiral notebook, loose pen and loose yellow pencil on the walnut desk top, window light from the left; the red blotter notebook sits at right, and only the eraser tip of the blotter pencil touches the far-right frame edge (DOF focus 1.40 m, clip start 0.05; camera 1.40 m from target, 0.35 m above the desk top — Z 1.11, 1.11 m above the floor — inside no solid mesh; the haze cube `SM_Volumetric_Domain` surrounds every camera by design) |
| `CAM_TeacherDeskProps` | 34 mm | (−1.80, 1.30, 1.56) | (−3.42, 2.28, 0.775) | f/5.6 | **Teacher-desk props camera**: overview of the scattered textbooks, spiral notebook, loose pen/pencil, pen cup, mug, sunglasses, sticky notes and wooden apple figurine (DOF focus 2.05 m, clip start 0.08) |
| `CAM_ClassroomDetails` | 30 mm | (0.95, −0.45, 1.52) | (3.75, −2.95, 0.95) | f/6.3 | **Room-hardware corner overview camera**: low-wall AC unit, coat-hook cubby rail and wall outlets in the back-right corner — the right-wall outlet is in view; the back-wall outlet sits at the frame edge behind the desk row (DOF focus 3.80 m, clip start 0.08) |
| `CAM_WallOutlets` | 45 mm | (−3.42, 0.755, 0.68) | (−4.25, 0.755, 0.29) | f/5.6 | **Wall-outlet camera**: duplex receptacle on the left wall under window 3, with the oak baseboard trim top and floor seam along the bottom of the frame (DOF focus 0.92 m, clip start 0.05) |
| `CAM_ACUnit` | 34 mm | (2.95, −1.88, 0.70) | (4.08, −2.83, 0.31) | f/5.6 | **AC unit camera**: light-gray louvered cabinet in the back-right corner — plinth on the floor with floor/baseboard context, upper/lower louver grilles, top exhaust grille, control bezel with green LED (DOF focus 1.53 m, clip start 0.08) |
| `CAM_LightSwitch` | 45 mm | (3.05, 0.55, 1.35) | (4.25, 1.20, 1.20) | f/5.6 | **Light-switch camera**: rocker switch plate at 1.2 m on the right wall between the framed world map and the corner door casing (DOF focus 1.37 m, clip start 0.05) |
| `CAM_BaseboardTrim` | 35 mm | (−3.45, −0.55, 0.34) | (−4.25, 0.45, 0.10) | f/5.6 | **Baseboard-trim camera**: low view along the left wall showing the oak trim infill under window 3, the pier baseboards, floor seam and the outlet above (DOF focus 1.30 m, clip start 0.05) |
| `CAM_FireExtinguisher` | 40 mm | (3.75, 2.02, 1.02) | (4.04, 3.20, 0.96) | f/6.3 | **Fire-extinguisher camera**: near-frontal view of the front-wall section — red cylinder wrapped in the full textured WET CHEMICAL sign label (all rows read upright and un-mirrored), valve, pressure gauge, carry/squeeze handles, hose, nozzle and steel wall bracket (DOF focus 1.22 m, clip start 0.08) |
| `CAM_CoatHooks` | 40 mm | (2.55, −2.05, 1.62) | (2.85, −3.25, 1.72) | f/5.6 | **Coat-hooks camera**: oak cubby rail with shelf lip and five steel double hooks on the back wall right section (DOF focus 1.24 m, clip start 0.08) |
| `CAM_PowerStrip` | 34 mm | (−1.75, 2.45, 0.55) | (−2.42, 3.20, 0.19) | f/6.3 | **Power-strip & cable camera**: floor surge strip beside the teacher desk, curved cable rising past the baseboard to the plug in the teacher-area front-wall outlet (DOF focus 1.07 m, clip start 0.08) |
| `CAM_Blackboard` | 28 mm | (0.20, −0.48, 1.76) | (0.00, 3.24, 1.93) | f/8.0 | Chalkboard slate, oak frame, tray and the wall clock above |
| `CAM_BlackboardDetail` | 40 mm | (0.30, 2.52, 1.55) | (−0.28, 3.15, 0.955) | f/5.6 | Chalk tray close-up: eraser and coloured chalk sticks against the slate |
| `CAM_Book` | 50 mm | (0.44, 0.58, 1.12) | (0.615, 1.375, 0.78) | f/7.1 | Open textbook and pencil on student desk R1C3 |
| `CAM_Lamps` | 28 mm | (0.55, 1.50, 1.60) | (−2.05, −0.55, 2.56) | f/4.0 | Two glowing pendant lamps under the oak beams |
| `CAM_LampDetail` | 32 mm | (0.85, 2.45, 1.55) | (2.40, 1.30, 2.48) | f/4.0 | Pendant lamp shade, reflector and bulb close-up |
| `CAM_Windows` | 32 mm | (3.35, 0.05, 1.55) | (−4.25, 0.00, 1.74) | f/8.0 | Row of four recessed oak windows across the room |
| `CAM_StudentDesks` | 26 mm | (0.30, 2.72, 1.72) | (0.15, −1.60, 0.72) | f/5.6 | Looking down the 4 × 4 student desk grid from the front |
| `CAM_Clock` | 85 mm | (0.55, 0.90, 1.95) | (0.00, 3.21, 2.84) | f/4.0 | Wall clock above the chalkboard |
| `CAM_DeskRow` | 32 mm | (1.28, −3.04, 1.16) | (0.55, 0.40, 0.88) | f/4.0 | Low view along a desk row toward the teacher desk and windows |
| `CAM_Door` | 24 mm | (2.20, −0.50, 1.30) | (4.15, 2.15, 1.30) | f/6.3 | **Dedicated door camera**: corner double doors with glazed lites, brass lever handles and kickplates, hallway daylight window seen through the glass, the two right-wall posters, basketball and wastebasket (DOF focus 3.29 m, clip start 0.08) |
| `CAM_Bookcase` | 29 mm | (−2.85, 0.45, 1.50) | (−3.30, −3.08, 1.15) | f/6.3 | **Dedicated back-wall bookcase camera**: walnut bookcase in the back-left corner with all 8 open book compartments, cabinet doors, brass knobs and crown, plus neighboring desk/windows for context (DOF focus 3.58 m, clip start 0.08) |
| `CAM_WallShelves` | 27 mm | (1.55, −1.45, 1.58) | (4.12, −1.40, 1.74) | f/6.3 | **Dedicated right-sidewall shelf camera**: oak 2-bay × 3-tier wall shelves filled with books (DOF focus 2.58 m, clip start 0.08) |
| `CAM_WorldMap` | 36 mm | (1.85, 0.20, 1.62) | (4.15, 0.48, 1.75) | f/6.3 | **Dedicated world-map camera**: framed National Geographic political world map on the right wall between the oak wall shelves (books at right) and corner door casing (left) (DOF focus 2.32 m, clip start 0.08) |
| `CAM_BackWallQuote` | 40 mm | (0.35, −0.35, 1.60) | (0.00, −3.25, 1.74) | f/6.3 | **Dedicated back-wall quote camera**: framed Albert Einstein quote poster centred on the back wall behind the student desks (DOF focus 2.92 m, clip start 0.08) |

Test previews (640 × 360) of all 26 cameras and the wastebasket are saved under
`renders/previews/` (`feature_cameras/CAM_Door.png`, `CAM_Bookcase.png`,
`CAM_WallShelves.png`, `CAM_WorldMap.png`, `CAM_BackWallQuote.png`,
`CAM_TeacherDeskProps.png`, `CAM_TeacherDeskBooksPencil.png`, `CAM_ClassroomDetails.png`,
`CAM_WallOutlets.png`, `CAM_ACUnit.png`, `CAM_LightSwitch.png`, `CAM_BaseboardTrim.png`,
`CAM_FireExtinguisher.png`, `CAM_CoatHooks.png`, `CAM_PowerStrip.png` and the refreshed
5 × 6 `_contact_sheet.png` with all 26 labelled, plus `wastebasket/`). The bookcase/shelf/
world-map overview renders in `renders/previews/bookshelves/` are rendered from the saved
`CAM_Bookcase`, `CAM_WallShelves` and `CAM_WorldMap` cameras, not temporary cameras; the
teacher-desk overview in `renders/previews/teacher_desk_props/` is rendered from the saved
`CAM_TeacherDeskProps` and `CAM_TeacherDesk`; all seven previews in
`renders/previews/classroom_details/` are rendered directly from the seven saved hardware
cameras (`CAM_ClassroomDetails`, `CAM_ACUnit`, `CAM_CoatHooks`, `CAM_LightSwitch`,
`CAM_FireExtinguisher`, `CAM_PowerStrip`, `CAM_BaseboardTrim`).
The poster QA previews (1280 × 720 + contact sheet) are in `renders/previews/posters/`; the
door/solar previews in `renders/previews/doors_solar/`; the back-wall quote previews in
`renders/previews/backwall_quote/`; the chalkboard previews in
`renders/previews/blackboard/`; the teacher-desk prop previews in
`renders/previews/teacher_desk_props/`; the room-hardware previews in
`renders/previews/classroom_details/`.

### Lights

| Light | Type | Energy | Colour | Notes |
|---|---|---|---|---|
| `LGT_Key_Sun` | SUN | **5.2** | warm golden-hour (1.0, 0.84, 0.66) ≈ 4900 K | **2.0°** disc; travels along (0.9077, 0.2432, −0.3420) — TO-sun azimuth 195°, elevation 20°; enters through the 4 left windows and casts mullion shadows across desks/floor (Stage 9; replaces `LGT_Sun_Key`) |
| `LGT_WinFill_01..04` | AREA rect 0.95 × 1.8 m | **6.0** each | cool (0.68, 0.82, 1.0) | one at each window, aimed into the room (subtle sky bounce) |
| `LGT_CeilingFill_01/02` | AREA disk 2.2 m | **14.0** each | warm white (1.0, 0.9, 0.8) | soft bounce from the ceiling; keeps the back-right corner readable |
| `LGT_BoardWash` | AREA rect 1.7 × 0.25 m | **14.0** | warm white (1.0, 0.94, 0.86) | washes the chalkboard |

The World is the packed 4K HDRI `TEX_HDRI_QwantaniAfternoon` (Background strength 1.1,
Mapping rotation Z 128.93°), not a gradient (Stage 9).

## Renders and previews

Final renders use Cycles with a **maximum of 50 samples** (`scene.cycles.samples = 50`,
Stage 14) + OpenImageDenoise + AgX Medium High Contrast exposure 0.8 on the OptiX GPU.
All render sets were refreshed on the saved scene18 in Stage 18 (4K plaster wall texture on
all four sides; Stage 17 had refreshed them with the restored wood grain; Stage 16 with the
book labels and rebuilt cable): the 2 stills, the 27 camera renders and all active preview
folders (91 preview PNGs incl. the 10 rebuilt contact sheets; the three historical Stage-1
wastebasket checks are unchanged). Lookdev and wood previews are rendered at 96 samples
(scripts 27/29 force 96); scripts 12/15/17/21/23/25 render at the saved 50-sample setting;
the three wastebasket checks remain the historical Stage-1 EEVEE renders.

- Final stills (`08_render_stills.py`, Cycles, 1920 × 1080, max 50 samples + OIDN): `renders/main_camera_1920x1080.png`
  (from the active **16 mm `CAM_Main` in the back-right corner**: the whole classroom —
  Einstein quote + bookcase at left, four left windows, teacher desk/chair, all 16 desks,
  chalkboard + clock + science posters, solar mobile, pendant lamps, beams, oak floor,
  wastebasket; the walls show the Stage-18 4K plaster texture; the five open student books
  show the Stage-15 notebook spread, the shelf books the Stage-16 printed labels and the
  Stage-17 wood grain) and `renders/teacher_desk_corner_1920x1080.png` (temporary 24 mm
  camera: teacher desk/chair, the plaster walls, the left windows and poster pair, wall
  outlet + power strip) — **2,740,610 B / 2,749,047 B** in Stage 18 (Stage 17:
  2,740,818 B / 2,656,461 B; Stage 16: 2,739,858 B / 2,654,825 B; Stage 15:
  2,740,875 B / 2,656,509 B).
- All-camera 1080p renders (`33_render_all_cameras_1080p.py`, Cycles, 1920 × 1080, max
  50 samples + OIDN; added in Stage 14, refreshed in Stage 18): `renders/cameras_1080p/` holds one PNG per current camera —
  `CAM_Main.png` plus 26 feature-camera renders (`CAM_ACUnit.png`, `CAM_BackWallQuote.png`,
  `CAM_BaseboardTrim.png`, `CAM_Blackboard.png`, `CAM_BlackboardDetail.png`, `CAM_Book.png`,
  `CAM_Bookcase.png`, `CAM_ClassroomDetails.png`, `CAM_Clock.png`, `CAM_CoatHooks.png`,
  `CAM_DeskRow.png`, `CAM_Door.png`, `CAM_FireExtinguisher.png`, `CAM_LampDetail.png`,
  `CAM_Lamps.png`, `CAM_LightSwitch.png`, `CAM_PowerStrip.png`, `CAM_StudentDesks.png`,
  `CAM_TeacherDesk.png`, `CAM_TeacherDeskBooksPencil.png`, `CAM_TeacherDeskDetail.png`,
  `CAM_TeacherDeskProps.png`, `CAM_WallOutlets.png`, `CAM_WallShelves.png`, `CAM_Windows.png`,
  `CAM_WorldMap.png`) — plus a labelled 6 × 5 `_contact_sheet.png` (2880 × 1460; assembled with
  PIL outside Blender). 27 renders = **60,713,539 B** (1,831,139–2,741,005 B
  each), 319.9 s on the RTX 3090; with the sheet 28 PNGs, **65,167,116 B**.
  `CAM_Book.png` shows the textured open student notebook, `CAM_Bookcase.png` /
  `CAM_WallShelves.png` show the printed book labels and the Stage-17 walnut / oak grain on
  the shelf frames and boards, `CAM_BackWallQuote.png` / `CAM_Door.png` / `CAM_Blackboard.png`
  show the Stage-18 plaster walls, and `CAM_PowerStrip.png` shows the rebuilt cable looping
  around the strip's left end.
- Stage-9 lookdev previews, `renders/previews/lookdev_cycles/` (1280 × 720, Cycles):
  - `lookdev_main_cam.png` — from the saved **`CAM_Main`** (Stage-12 16 mm corner-wide view of the whole room);
  - `lookdev_golden_hour_wide.png` — temp 24 mm camera (3.55, 2.55, 1.58) → (−3.2, −0.8, 1.20):
    whole-room golden-hour rake, HDRI sky, warm sun patches and dust specks;
  - `lookdev_windows_sky.png` — temp 28 mm camera (2.2, −2.3, 1.55) → (−4.25, 0.3, 1.55):
    four left-wall windows with HDRI sky, sun patches, desks and teacher desk;
  - `lookdev_sun_shafts_desks.png` — temp 24 mm camera (2.90, 2.10, 1.55) → (−2.6, −1.2, 1.15):
    sun shafts across the desk grid, solar mobile and back-wall Einstein poster;
  - `lookdev_dust_motes_backlit.png` — temp 45 mm camera (−0.5, 0.75, 1.32) → (−4.25, 0.15, 2.05):
    backlit dust motes and bounded haze glow against two windows (bright HDRI sky / circumsolar glare in the upper pane);
  - `lookdev_glass_window_closeup.png` — temp 40 mm camera (−2.55, 0.755, 1.50) → (−4.55, 0.755, 1.85):
    Cycles glass with transparent-shadow light path, oak mullions, bright HDRI sky / circumsolar glow and dust motes;
  - `lookdev_teacher_desk_props.png` — from the saved **`CAM_TeacherDeskProps`**: sun-warmed
    teacher-desk props and polished PBR materials;
  - `_lookdev_cycles_contact_sheet.png` — labelled 2 × 4 contact sheet (one spare cell).
- Stage-10 wood PBR previews, `renders/previews/wood_pbr/` (1280 × 720, Cycles, 96 samples,
  `29_render_wood_previews.py`):
  - `wood_main_cam.png` — from the saved **`CAM_Main`** (Stage-12 16 mm corner-wide view:
    whole classroom with oak floor, teak desks, window joinery, beams, frames);
  - `wood_floor_desks.png` — temp 28 mm camera (2.6, −2.2, 1.35) → (−1.2, 0.8, 0.55): worn oak
    plank floor, teak student desks/chairs, window joinery;
  - `wood_windows_beams.png` — temp 24 mm camera (2.3, 0.2, 1.55) → (−4.25, 0.1, 1.9): oak
    veneer window joinery, dark wood ceiling beams, walnut bookcase, oak wall shelf;
  - `wood_teacher_desk.png` — temp 24 mm camera (0.35, 0.35, 1.62) → (−3.15, 2.45, 0.95):
    walnut teacher desk/chair, oak window joinery, teak student desks;
  - `wood_door_corner.png` — temp 24 mm camera (−1.8, 1.9, 1.5) → (4.25, 2.15, 1.25): oak
    veneer doors/frame, walnut bookcase, dark baseboards/frames, oak floor;
  - `wood_bookcase_shelves.png` — temp 24 mm camera (0.9, 0.4, 1.5) → (−3.3, −3.0, 1.15):
    walnut bookcase, Einstein frame, oak windows, teak chair backs;
  - `wood_poster_frame_atoms.png` — temp 45 mm camera (1.55, 2.45, 1.85) → (2.59, 3.23, 1.84):
    close-up of the dark wood Atoms poster frame on the front wall;
  - `wood_apple_pencils.png` — temp 45 mm camera (−2.15, 1.85, 0.98) → (−2.90, 2.14, 0.80):
    teak wooden apple, oak pencil, sticky notes and mug on the walnut teacher desk top;
  - `wood_frame_worldmap.png` — from the saved **`CAM_WorldMap`**: the world map in its dark
    wood frame between the oak wall shelves and corner doors;
  - `_wood_pbr_contact_sheet.png` — labelled 3 × 3 contact sheet of all nine.
- Earlier-stage previews, all kept inside `renders/previews/` and refreshed again in Stage
  18 with the 4K plaster walls (Stage 17: wood grain on the shelves/trims; Stage 16: book
  labels and rebuilt cable; Stage 15: open-notebook texture; first refresh
  in the Stage-10 Cycles wood look; feature cameras, backwall quote and blackboard again in
  Stage 11/12; the wastebasket checks remain the historical EEVEE 1152 × 648 renders):
  - `renders/previews/feature_cameras/CAM_*.png` (640 × 360) — one preview per feature
    camera, **26** including `CAM_Door.png`, `CAM_Bookcase.png`, `CAM_WallShelves.png`,
    `CAM_WorldMap.png`, `CAM_BackWallQuote.png`, `CAM_TeacherDeskProps.png`,
    `CAM_TeacherDeskBooksPencil.png` (new Stage-11 teacher-desk books + pencil close-up),
    `CAM_ClassroomDetails.png` and the seven hardware item cameras `CAM_WallOutlets.png`,
    `CAM_ACUnit.png`, `CAM_LightSwitch.png`, `CAM_BaseboardTrim.png`,
    `CAM_FireExtinguisher.png`, `CAM_CoatHooks.png`, `CAM_PowerStrip.png`; plus
    `_contact_sheet.png` with all 26 labelled in a 5 × 6 grid;
  - `renders/previews/wastebasket/bin_preview.png`, `bin_preview2.png`, `bin_preview3.png`
    (1152 × 648) — the wastebasket before/after filling and a high-angle check of the wads;
  - `renders/previews/posters/posters_left_wall.png`, `posters_right_wall.png`,
    `posters_closeup_periodic.png`, `posters_frontwall_wide.png` (1280 × 720) plus
    `_poster_contact_sheet.png` — the two poster pairs, a wood-grain/print close-up and
    the whole front wall, rendered by `12_render_poster_previews.py`;
  - `renders/previews/doors_solar/door_view.png`, `door_closeup_lites.png`,
    `corner_basketball.png`, `solar_system_full.png`, `solar_system_inner.png`,
    `solar_system_outer.png` (1280 × 720) plus `_door_solar_contact_sheet.png` — the corner
    doors, glazing/handles, basketball/wastebasket and the solar mobile overall and in
    close-up, rendered by `15_render_door_solar_previews.py`;
  - `renders/previews/bookshelves/bookcase_backwall.png` (from **`CAM_Bookcase`**),
    `bookcase_detail.png`, `shelf_rightwall.png` (from **`CAM_WallShelves`**),
    `shelf_detail_rightwall.png`, `world_map_rightwall.png` (from **`CAM_WorldMap`**),
    `world_map_detail.png` (1280 × 720) plus `_bookshelves_contact_sheet.png` (2 × 3) —
    the walnut back-wall bookcase, the oak right-wall shelves and the framed world map,
    rendered by `17_render_shelf_previews.py`;
  - `renders/previews/backwall_quote/quote_backwall.png` (from **`CAM_BackWallQuote`**),
    `quote_detail.png` and `quote_wide_context.png` (1280 × 720) plus
    `_backwall_quote_contact_sheet.png` (2 × 2) — rendered by
    `21_render_stage_previews.py`;
  - `renders/previews/blackboard/blackboard_chalkboard.png` (from **`CAM_Blackboard`**),
    `blackboard_tray_detail.png` (from **`CAM_BlackboardDetail`**),
    `blackboard_main_view.png` (from the Stage-12 16 mm corner-wide **`CAM_Main`** — whole-room framing with the chalkboard in view) and
    `blackboard_diagram_closeup.png` (1280 × 720) plus
    `_blackboard_contact_sheet.png` (2 × 2) — the re-textured chalkboard, rendered by
    `21_render_stage_previews.py`;
  - `renders/previews/teacher_desk_props/desk_props_overview.png` (from
    **`CAM_TeacherDeskProps`**), `desk_props_books.png`, `desk_props_notebook_writing.png`,
    `desk_props_sunglasses.png`, `desk_props_pen_cup_mug.png` and
    `desk_props_desk_wide.png` (from **`CAM_TeacherDesk`**) (1280 × 720) plus
    `_teacher_desk_props_contact_sheet.png` (2 × 3) — rendered by
    `23_render_teacher_desk_previews.py`;
  - `renders/previews/classroom_details/details_corner_overview.png` (from
    **`CAM_ClassroomDetails`**), `details_ac_unit.png` (from **`CAM_ACUnit`**),
    `details_coat_hooks.png` (from **`CAM_CoatHooks`**), `details_light_switch.png` (from
    **`CAM_LightSwitch`**), `details_fire_extinguisher.png` (from
    **`CAM_FireExtinguisher`**), `details_teacher_outlet_powerstrip.png` (from
    **`CAM_PowerStrip`**), `details_baseboards_outlet.png` (from **`CAM_BaseboardTrim`**)
    (1280 × 720) plus `_classroom_details_contact_sheet.png` (2 × 4) — the room hardware &
    utilities, rendered directly from the saved cameras by
    `25_render_classroom_details_previews.py`.

All preview folders except the historical wastebasket checks, and all 10 preview contact
sheets, were refreshed again in Stage 18 with the 4K plaster walls (previous refresh:
Stage 17 wood grain; Stage 16 book labels + cable; Stage 15 open-notebook texture;
Stage 14/13 had left them unchanged). There are **91 preview PNGs**
under `renders/previews/` (81 preview renders + 10 contact sheets), **2 delivery stills** and
**27 camera 1080p renders + 1 camera contact sheet** — **121 rendered PNGs** under `renders/`
in total (9 wood PBR previews + sheet, 7 lookdev
previews + sheet, 26 feature cameras + sheet, 3 wastebasket, 4 posters + sheet, 6 door/solar +
sheet, 6 bookshelf/world-map + sheet, 3 back-wall quote + sheet, 4 chalkboard + sheet, 6
teacher-desk props + sheet, 7 room-hardware previews + sheet; 2 stills; 27 `cameras_1080p/`
renders + 1 sheet).

## Verified reproducibility

A clean-room rebuild was run headless with `blender --background --factory-startup
--python scripts/run_all.py -- --all` into an empty temporary folder, using **Blender
5.3.1** (the same version as the live build; earlier rebuilds verified the earlier
stages). It exited `0` in **459.4 s** on the RTX 3090 (run concurrently with the
Stage-18 render pass, so both shared the GPU) and ran all **24** build steps (01–06 + 09 +
10 + 11 + 13 + 14 + 16 + 18 + 19 + 20 + 22 + 24 + 26 + 28 + 30 + 31 + 32 + 34 + 35), export,
both Cycles stills and all 27 camera renders. It produced:

- `blend/classroom_scene18.blend`, `blend/Classroom_Scene.blend`,
  `docs/scene_manifest.json/.md`, both 1920 × 1080 Cycles PNG stills (**2,735,571 B** and
  **2,743,505 B** in the clean room; the repository has 2,740,610 B and
  2,749,047 B — the small byte differences are Cycles noise/dither between runs,
  same content) and 27 camera PNGs in `renders/cameras_1080p/` (**60,549,736 B** in the
  clean room; the repository has 60,713,539 B — same cameras and settings,
  1920 × 1080, max 50 samples). `scripts/` holds **38** top-level `.py` files now:
  `run_all.py` + 01–35 + the Stage-17 shared helpers `wood_uv.py` and `pbr_polish.py` (not
  build steps), plus 5 in `dev_history/`;
- a manifest with **identical statistics** to the one in this repository: **293 objects
  (258 mesh + 8 lights + 27 cameras), 258 meshes, 226 unique meshes, 95 materials, 8
  lights, 27 cameras**, **93,828 verts / 95,155 polys / 173,644 tris** (226 unique mesh
  datablocks: 57,656 / 61,353 / 104,160); identical units and colour management (AgX /
  `AgX - Medium High Contrast`, exposure 0.8, gamma 1.0), identical render settings
  (`CYCLES`, 1920 × 1080 @ 100 %, **samples 50**, film opaque), identical world node list
  (`TEX_COORD` → `MAPPING` → `TEX_ENVIRONMENT` → `BACKGROUND` → `OUTPUT_WORLD`; HDRI
  4096 × 2048 packed 17,665,729 B; Mapping rotation Z 128.93°, Background strength 1.1),
  identical collection tree (all 31 collection rows incl. `ENV_Doors`, the 16
  `02_Set_Dressing` children, `05_Atmosphere` and the 26 feature cameras), an **identical
  material list** (all 95 materials and node-type lists equal: the rebuilt Stage-18
  `M_ENV_Plaster_Wall` with `UVMAP`/`MAPPING`/`TEX_IMAGE` × 3/`HUE_SAT`/`MIX`/`NORMAL_MAP`/
  `MAP_RANGE`/`BSDF_PRINCIPLED`/`OUTPUT_MATERIAL` and its exact values, the 12 Stage-10 wood
  graphs, Stage-15 `M_SD_OpenNotebook_Pages`, the 4 Stage-16 `M_Book_Label_*`, teacher-desk
  and room-hardware materials, `M_Atmo_*`, and every Stage-9 PBR-polish node/level),
  identical lights, identical camera `passepartout` blocks (27 × enabled true, alpha 1.0),
  identical active camera (`CAM_Main` **Stage-12**: 16 mm, loc (3.75, −2.75, 2.05), aim
  (−2.90, 2.20, 1.05), rot X 83.12° / Z 53.34°, DOF f/5.6 @ 8.350 m, clip 0.08–100; plus
  the same 26 feature cameras), and identical door parts, solar bodies/cords/frame, poster
  assemblies, world-map assembly, Einstein-quote assembly, chalkboard UVs/material,
  bookcase/wall-shelf frames and books (same 4,752 / 3,564 / 7,128 and 4,784 / 3,588 / 7,176
  verts/polys/tris, 16-slot material lists, `LabelUV`, 108 labels in the same 28 / 34 / 20 /
  26 assignment), all 15 teacher-desk props, all 15 `Classroom_Details` objects (incl. the
  extinguisher `UVMap` and rebuilt `SM_PowerStrip_Cable`), every textbook's
  `OpenNotebookUV` (30 page faces), the 17 wall/hallway meshes with identical per-face
  `WallUV` coordinates, `ENV_Door_Cutter` (`WallUV`), `SM_Volumetric_Domain`, `SM_DustMotes`
  and object world bounding boxes/rotations — at manifest/object-signature level the 9
  crumpled paper wads are the only differences, their fold/dent detail differing by at most
  ~4 mm in dimensions/bbox between runs (bmesh icosphere vertex order varies, so the seeded
  per-vertex jitter lands on slightly different vertices). Wad counts, placement, containment
  and half-full depth are identical. All 95 material
  signatures (nodes/names, links, unlinked input values, Bump strengths) match the repository
  scene18 exactly (0 diffs; Base Color violations 0; 27 Bump nodes ≤ 0.08; 89/94 surface
  materials MapRange-roughness). The books' fixed `random.Random(20261230)` layout (and the
  separate label variant stream `SEED + 16`), all 26 feature cameras, textbook wrap UVs,
  notebook-page UVs, 108 label UVs, 17 `WallUV` layers, teacher-desk prop meshes, room-hardware
  meshes, extinguisher label UVs, dust-mote positions and every material node graph reproduce
  exactly at manifest/material/object-signature level. Pre-existing raw-mesh caveat (not a
  Stage-18 change): polygon array order can differ between the live-saved scene and a fresh
  rebuild, and because `WoodUV` picks the longest face edge, equal-length ties on 6 wooden
  meshes (`ENV_Door_Leaf_L/R`, `SM_Bookcase_BackWall`, `SM_Chair_Hero`, `SM_CoatHooks`,
  `SM_DeskFigurine`, `SM_Desk_Hero`) can resolve to different (equivalent) grain-axis UV
  values in clean room vs repo — vertex positions (≤1e-7) and face sets are identical. The
  Stage-18 `WallUV` projection is axis-aligned with no tie-break and matches exactly on all
  17 wall/hallway meshes + cutter. The clean-room blends also carry the Stage-17 `WoodUV`
  layers on the 7 meshes rebuilt by 16/24 (127 wood meshes / 3,240 wood faces) — script 28
  runs after them and the Stage-17 helpers are still called at the end of 16/24;
- The clean-room `blend/classroom_scene18.blend` was reopened headlessly: **293 objects /
  258 meshes / 27 cameras / 95 materials / 51 packed `TEX_*` images** (28 sRGB images incl.
  the wall Color, 1 HDRI, 20 wood maps and the 2 wall Normal/Roughness maps = 3 wall maps
  overall, all wood/wall maps 4096 × 4096 and packed; `TEX_OpenNotebook_Photosynthesis` 2720 × 1530 packed
  299,064 B; four `TEX_BookLabel_*` packed bytes equal disk; `TEX_Wall_BeigeWall001_Color/
  Normal/Roughness` packed bytes equal the three JPGs on disk), `WoodUV` on **127 meshes /
  3,240 wood faces** (0 missing), `WallUV` on **17 wall/hallway meshes + `ENV_Door_Cutter`**
  (0 missing; 168 polys on the 17), `OpenNotebookUV` on the 5 open textbooks (30 faces),
  `LabelUV` on the 2 book meshes (108 faces), **27** Bump nodes (0 in wood materials; none
  on `M_ENV_Plaster_Wall`; max 0.0800, 0 > 0.08), all 12 wood materials with 4 image
  textures + linked Base Color / Roughness / Normal / Specular IOR Level,
  `M_ENV_Plaster_Wall` with 3 image textures (Color/Normal/Roughness) + linked Base Color /
  Roughness / Normal, Cycles `samples = 50`, 27/27 cameras passepartout on / alpha 1.0,
  `CAM_Main` active (16 mm corner wide), engine `CYCLES`. The clean-room log confirms
  `WALL PLASTER (Stage 18): Beige Wall 001 beige_wall_001 packed (4096 x 4096, 3.00 m tile)
  -> M_ENV_Plaster_Wall`, `TOTALS: 17 wall objects, 224 verts / 168 polys, cutter WallUV
  added: True`, `WALL PLASTER DONE: 17 wall objects textured with WallUV ...`, `WOOD UV: 127
  wood meshes, 13342 faces (3240 on wood, 360 fixed-axis)`, `BOOK LABELS (Stage 16): 108
  printed outside faces on 222 books | LabelUV layers: 2/2 | variants
  {'M_Book_Label_Barclay': 28, 'M_Book_Label_Puvill': 34, 'M_Book_Label_Petzman': 20,
  'M_Book_Label_Marbled': 26}`, `OPEN NOTEBOOK TEXTURE DONE: 5 open student notebooks
  textured, 30 top page faces assigned`, `PASSEPARTOUT done: all 27 cameras enabled with
  alpha 1.0 -> True`, `FINAL RENDER SETTINGS: 1920x1080 @ 100% ... Cycles max samples = 50`,
  `CAM_MAIN framing: 21/21 sampled subjects have geometry inside the frame`, `CAMERA RENDERS
  DONE: 27 files ... active camera restored: CAM_Main` and `STATS objects 293 / cameras 27`;
- All **51 textures** (4 science posters + 11 solar maps + the world map + the Einstein
  quote poster + the chalkboard WebP + the open-notebook spread WebP + the 4 Wikimedia
  book-label scans + the 3 book-cover JPEGs + the wet-chemical extinguisher sign JPEG + the
  4K HDRI `HDRI/classroom_env.hdr` + the 20 wood PBR maps under `Wood/<id>/` + the 3 wall
  plaster maps under `Wall/beige_wall_001/`) are packed into the clean-room blends too, so
  those files open without needing the external `textures/` folder (the relative paths
  `//../textures/<file>`, `//../textures/HDRI/classroom_env.hdr`,
  `//../textures/Wood/<id>/...` and `//../textures/Wall/beige_wall_001/...` resolve to it
  when the blends sit in `blend/`). The clean-room blends are **228,911,890 B** each (identical
  datablock counts and manifest statistics to the repository scene); the live-saved repository
  `classroom_scene18.blend` and `Classroom_Scene.blend` are **229,006,466 B** each (94,576 B
  larger from Blender's file layout in a scene saved repeatedly in a live session; identical
  SHA-256 `82DF10CBC7B4B3D207C2C79BDBF3240B9D6E717468117BF94F406BCC8D5881F7`; byte-identical
  pair, `Classroom_Scene.blend` is refreshed as a copy of `classroom_scene18.blend`). Snapshots `classroom_scene01.blend` …
  `classroom_scene17.blend` are kept and never overwritten (`classroom_scene11.blend`
  `DBC61AE4…5EB9`; `classroom_scene12.blend` `55F9B669…04CE`; `classroom_scene13.blend`
  `0A2F57B6…3F31`; `classroom_scene14.blend` `7CE4E8A3…226E`; `classroom_scene15.blend`
  `5AF0AC8D…65B`, 218,706,883 B; `classroom_scene16.blend`
  `4E7289EC…61759`, 221,779,070 B; `classroom_scene17.blend`
  `F80294FC4463EA207C902CB829C01259C86BB90625561AAFBE7148BF0E7141B0`, 221,873,171 B).
- Earlier clean-room builds also exited `0` (all stages): Stage 17 (test18, wood-UV pass):
  469.0 s, blends 221,780,675 B, stills 2,735,410 / 2,650,845 B, 27 camera PNGs 58,906,196 B;
  Stage 16 (test17, labels + cable): 472.2 s, blends 221,780,675 B, stills 2,736,137 /
  2,652,253 B, 27 camera PNGs 58,908,185 B; Stage 15 (test16): 350.9 s, blends 218,626,019 B,
  stills 2,735,315 / 2,651,427 B, 27 camera PNGs 58,829,960 B; Stage 13/14: 285.3 s (blends
  218,252,980 B); Stage 12: 60.8 s.


## Known limitations

See [docs/CLASSROOM_QA.md](docs/CLASSROOM_QA.md) for the full list. In short:

- Image textures now drive **51 packed images**: the 28 sRGB images (4 science posters,
  11 solar-system maps, world map, Einstein quote poster, chalkboard, the Stage-15
  open-notebook photosynthesis spread, the 4 Stage-16 antique book labels, 3 book covers,
  extinguisher sign, the Stage-18 wall plaster Color map), the World HDRI, the **20
  Stage-10 wood PBR maps** and the **2 remaining Stage-18 wall non-color maps** (Normal GL
  and Roughness; with the wall Color above the wall set = 3 maps; 51 = 28 + 1 + 20 + 2). All 12 wooden
  materials and the wall material are texture-driven now (scanned veneer/floor/timber sets,
  painted plaster); the remaining 55 materials are procedural at object-independent scales.
- **Stage-10 wood limits:** the Poly Haven sets are CC0 photo-scans of flat veneer/planks;
  they are mapped as per-face planar UVs (`WoodUV`) with a longest-edge grain heuristic —
  grain runs along each piece, but UV seams exist at every hard edge/bevel (no continuous
  wrap around rounded corners or curved moldings) and some small end-grain faces show
  cross grain. The grain direction is heuristic, not artist-authored per panel. Material
  names are historical (`M_Hero_Desk_Wood_Oak` now uses Teak Veneer, `M_ENV_OakBeam_*`
  and `M_Frame_Wood` use Dark Wood, `M_ENV_OakWindow_*`/`M_SD_Pencil_Wood` use Oak Veneer
  01, `M_Hero_TeacherDesk_Walnut` uses Walnut Veneer at a 1.05 m tile). The **Specular**
  maps are *derived* from the Roughness maps (Poly Haven ships metal/rough maps, not
  measured specular); no AO, displacement/height, metalness or glossiness maps are wired
  (the Normal Map supplies the bump detail; strengths 0.15–0.55). The new 4K maps make the
  saved blend **229,006,466 B** in scene18 (221,873,171 B in scene17; 221,779,070 B in scene16; 218,706,883 B at Stage 15; 218,333,764 B at Stage 14; 218,327,300 B at Stage 10; ≈ 5.0× the 45.3 MB Stage-9 file; 172.6 MB of packed wood JPGs + 7.1 MB packed wall JPGs) and add ~1–2 s texture-load time per render; a GPU is recommended more than ever.
  The 11 wooden Bump nodes are gone (`M_SD_Pencil_Wood` had none; **27** non-wood Bump nodes remain, all ≤ 0.08; the wall Bump was replaced by its Normal Map in Stage 18).
- The lookdev renders in **Cycles** (OptiX GPU; CUDA/CPU fallback) with OIDN denoising,
  adaptive sampling and a bounded volumetric haze + 560 dust motes. The saved scene caps
  final renders at **50 maximum samples** since Stage 14 (`scene.cycles.samples = 50`;
  Stages 9–12 used 192), while the lookdev/wood previews were rendered at 96 samples. GPU
  rendering is strongly recommended (Stage 18: the two 1920 × 1080 stills take
  ≈18.2 s at 50 samples, all 27 cameras at 1920 × 1080 take ≈319.9 s and the
  8-script preview refresh took 275.6 s on the RTX 3090 (run concurrently with
  clean-room test19; Stage 17: 18.0 s / 169.6 s / 213.3 s; Stage 15: 18.2 s / 192.9 s /
  487.2 s; Stage 14: 17.5 s / 170.9 s); a CPU-only render of the same scene is much slower). The Cycles glass material
  (`M_ENV_Glass_Window`: transmission + Light Path transparent-shadow mix) is tuned for
  Cycles; the earlier EEVEE look is superseded and the EEVEE previews were replaced except
  the three wastebasket checks.
- `05_Atmosphere` is a static bounded volumetric haze cube (`SM_Volumetric_Domain`, density
  0.005, anisotropy 0.65, warm tint, covering X ±4.22 / Y ±3.22 / Z 0.03–3.17) and a static
  merged mesh of 560 low-poly dust-mote icospheres (`SM_DustMotes`, radius 1.5–3.0 mm,
  seeded in the sunlit window shafts, no emission). Neither animates (no drifting dust, no
  animated fog/turbulence), the haze cube stops just inside the room shell (the exterior
  hallway diorama is outside it), and the motes are only visibly bright where direct sun /
  haze backlights them. There is no volumetric light-shaft mesh, only true volume scattering.
- `LGT_Key_Sun` rakes in at 20° elevation, while the HDRI's own sun disc sits at ≈40.8°
  elevation (its bright sky / circumsolar glow is what shows at the top of the left-wall
  windows from interior views — window-top sightlines cap visible sky elevation at ≈24–34° —
  and it still adds some direct light through the panes): the two sun angles are deliberately not physically matched — the
  HDRI supplies sky/sun radiance and the key light motivates the low golden-hour shadows.
  The Mapping rotation only aligns their azimuth (195°).
- The Stage-9 PBR polish is procedural and bounded by design and now applies to the
  non-wood materials: Base Color clamped to 0.04–0.85 for unlinked colours (image textures
  keep their artwork whites/darks), every remaining Bump strength ≤ 0.08, flat-roughness
  non-wood materials vary Roughness through Noise → MapRange by about ±0.05 (or ±12 % for
  glossy materials), and the 12 wood materials use the 4K Roughness/Normal maps instead
  (the four emissive materials and the dust material keep a flat roughness).
- Pendant lights are emissive mesh fixtures in `02_Set_Dressing` (`SD_PendantLights`), not
  light objects; they do not cast light or shadows — the 8-light rig does the lighting.
  The pendant bulbs, sun globe, hallway daylight panel, LED materials and AC/power-strip
  LEDs remain emissive meshes, not lights.
- All chalk sticks, new and original, are static separate mesh objects resting on the tray.
- The 9 paper wads are flat-shaded faceted crumpled icospheres, not subdivided smooth
  paper; they fill the lower half of the bin (top at Z ≈ 0.184 of a 0.336 m rim). The
  wastebasket is visible at the lower right of the Stage-12 wide `CAM_Main` view, but the
  individual wads inside it are too small to read from `CAM_Main` (use the feature/preview
  images).
- The 26 feature cameras (including the dedicated `CAM_Door` door-render camera,
  `CAM_Bookcase` back-wall bookcase camera, `CAM_WallShelves` right-sidewall camera,
  `CAM_WorldMap` world-map camera, `CAM_BackWallQuote` back-wall quote camera,
  `CAM_TeacherDeskProps` teacher-desk props camera, the Stage-11
  `CAM_TeacherDeskBooksPencil` books + pencil close-up camera, `CAM_ClassroomDetails`
  room-hardware corner overview camera and the seven per-item hardware cameras `CAM_WallOutlets`,
  `CAM_ACUnit`, `CAM_LightSwitch`, `CAM_BaseboardTrim`, `CAM_FireExtinguisher`,
  `CAM_CoatHooks`, `CAM_PowerStrip`) are static alternates for previews and stills;
  `CAM_Main` remains the active scene camera. `CAM_BlackboardDetail` is a diagonal close-up
  and deliberately crops the outermost chalk at the frame edge. Render specs: `CAM_Door`
  24 mm at (2.20, −0.50, 1.30) → (4.15, 2.15, 1.30), f/6.3; `CAM_Bookcase` 29 mm at
  (−2.85, 0.45, 1.50) → (−3.30, −3.08, 1.15), f/6.3; `CAM_WallShelves` 27 mm at (1.55,
  −1.45, 1.58) → (4.12, −1.40, 1.74), f/6.3; `CAM_WorldMap` 36 mm at (1.85, 0.20, 1.62) →
  (4.15, 0.48, 1.75), f/6.3; `CAM_BackWallQuote` 40 mm at (0.35, −0.35, 1.60) → (0.00,
  −3.25, 1.74), f/6.3; `CAM_TeacherDeskProps` 34 mm at (−1.80, 1.30, 1.56) → (−3.42, 2.28,
  0.775), f/5.6; `CAM_ClassroomDetails` 30 mm at (0.95, −0.45, 1.52) → (3.75, −2.95, 0.95),
  f/6.3; `CAM_WallOutlets` 45 mm at (−3.42, 0.755, 0.68) → (−4.25, 0.755, 0.29), f/5.6;
  `CAM_ACUnit` 34 mm at (2.95, −1.88, 0.70) → (4.08, −2.83, 0.31), f/5.6;
  `CAM_LightSwitch` 45 mm at (3.05, 0.55, 1.35) → (4.25, 1.20, 1.20), f/5.6;
  `CAM_BaseboardTrim` 35 mm at (−3.45, −0.55, 0.34) → (−4.25, 0.45, 0.10), f/5.6;
  `CAM_FireExtinguisher` 40 mm at (3.75, 2.02, 1.02) → (4.04, 3.20, 0.96), f/6.3;
  `CAM_CoatHooks` 40 mm at (2.55, −2.05, 1.62) → (2.85, −3.25, 1.72), f/5.6;
  `CAM_PowerStrip` 34 mm at (−1.75, 2.45, 0.55) → (−2.42, 3.20, 0.19), f/6.3;
  `CAM_TeacherDeskBooksPencil` 50 mm at (−2.50, 1.54, 1.11) → (−3.70, 2.165, 0.750), f/6.3
  @ 1.40 m. `CAM_TeacherDeskBooksPencil` is a tight 50 mm close-up: the far-right frame
  edge clips all but the eraser tip of the blotter pencil, the sticky notes, mug, apple,
  pen cup and sunglasses stay out of frame, and the top-right corner keeps a little empty
  wall above the desk.
  Previews: `renders/previews/feature_cameras/` `CAM_Door.png`, `CAM_Bookcase.png`,
  `CAM_WallShelves.png`, `CAM_WorldMap.png`, `CAM_BackWallQuote.png`,
  `CAM_TeacherDeskProps.png`, `CAM_TeacherDeskBooksPencil.png`,
  `CAM_ClassroomDetails.png` and the seven hardware item previews; the bookcase/shelf/world-map, quote/chalkboard, teacher-desk and all seven
  room-hardware previews in `renders/previews/bookshelves/`, `backwall_quote/`,
  `blackboard/`, `teacher_desk_props/` and `classroom_details/` are rendered from the saved
  cameras.
- `CAM_Main` (Stage 12) is a 16 mm wide view from the back-right corner (3.75, −2.75, 2.05)
  aimed at (−2.90, 2.20, 1.05): it shows the whole classroom — Einstein quote poster and
  walnut bookcase at the left edge, four left windows, teacher desk/chair, all 16 student
  desks + chairs, photosynthesis chalkboard + clock, inner science posters + Atoms poster
  fully and the Periodic Table / Volcano posters partly at the board/right edge, the solar
  mobile, pendant lamps, ceiling beams, oak floor, wastebasket and the basketball at the
  bottom-right corner. The 16 mm rectilinear perspective stretches subjects near the frame
  edges (walls/outer posters), and the chalkboard/teacher desk read small at ~8–10 m — the
  feature cameras (`CAM_Blackboard*`, `CAM_TeacherDesk*`, `CAM_TeacherDeskBooksPencil`, …)
  and previews cover close-up detail.
- **Final render settings are scene-level, not per-camera:** Blender camera datablocks store
  lens/sensor/DOF/clip/passepartout, not output resolution or sample limits, so the Stage-14
  1920 × 1080 @ 100 % PNG / Cycles max-50-samples settings apply to whichever of the 27
  cameras is active (all 27 renders in `renders/cameras_1080p/` use them). Only one camera can
  be active at a time and the `.blend` has no built-in batch-render operator or timeline
  camera-switch markers — use `33_render_all_cameras_1080p.py` to re-render all 27. The
  50-sample cap with adaptive sampling (0.015) and OIDN is a speed/quality trade-off: the
  dimmest corner/close-up shots (`CAM_LampDetail`, `CAM_CoatHooks`, `CAM_WallOutlets`,
  `CAM_FireExtinguisher`) are the noisiest at 50 samples compared with the 192-sample
  lookdev previews. No 4K/2K variant of the camera renders exists.
- The **passepartout** settings (`show_passepartout = True`, `passepartout_alpha = 1.0` on all
  27 camera datablocks, Stage 13) are viewport-only display properties: at opacity 1.0 the
  area outside the active camera frame is hidden while looking through a camera, but renders
  and exported images are unaffected. Preview folders were not re-rendered after Stage 13/14
  except the two delivery stills and the 27 `cameras_1080p/` renders.
- **Stage-15 open-notebook texture limits:** the "PHOTOSYNTHESIS" spread is a single fixed
  2720 × 1530 bitmap applied to the five open student books `SM_SD_Textbook_01..05` only —
  its text is not editable/vector and the pages are flat (no page-turning geometry); the
  closed `SM_SD_Notebook_01..09` and the teacher's spiral `SM_Notebook_01` keep their plain
  covers/paper. The 16:9 artwork is fitted aspect-preserving across the 0.292 m page width:
  it prints across the middle 0.163 m of the 0.222 m page depth and the outer 0.0295 m
  near/far bands are flat cream matched to the texture paper (not full-bleed) — a deliberate
  choice to show the whole spread without cropping or stretching the text; the photographed
  pages' rounded corners / white background are cropped out (u 0.045–0.957, rows
  0.050–0.955). At whole-room distances (`CAM_Main`) the spread is only a few pixels tall;
  it reads clearly in `CAM_Book.png` (50 mm) and the desk-row views. The artwork is
  AI-generated/third-party material supplied via a Higgsfield URL (credits §11, not MIT).
- **Stage-16 book-label limits:** only the 108 existing spine labels are printed (108 of the
  222 books carry a label box; the other 114 books have only gold bands) and **only their
  outside face** — the 1 mm label edges and hidden backs keep plain pages/cream/gold
  material. The labels are four fixed public-domain / CC0 bitmap scans of historical
  bookbinder / bookseller labels and 19th-century marbled paper (credits §12): text is baked
  into the art (not editable), the Petzman and Puvill labels carry period non-English
  lettering, and the marbled sheet is an abstract pattern rather than a printed ticket. Each
  label fills its whole box face (slight aspect differences tolerated; no cropping of label
  art); the two merged book meshes stay as one mesh per shelf unit (no per-book objects) and the
  labels remain flat 1 mm sticker boxes with no extra bevelled paper edge. At whole-room
  distances (`CAM_Main`) they read as small coloured marks; they are legible in
  `CAM_Bookcase.png` / `CAM_WallShelves.png` and the `bookshelves/` previews.
- **Stage-16 power-strip cable limits:** `SM_PowerStrip_Cable` is a static mesh (no physics
  or drooping animation). The strip anchor moved 5 cm right of its Stage-8–15 position
  (−2.40 → −2.35) to leave room for the cable loop around its left end; the loop reaches
  X −2.5638, i.e. 0.016 m clear of the teacher-desk bbox edge (−2.58). The cable's last
  14 mm sit inside the solid strain-relief collar bore (hidden); the collar and strip body
  are unchanged. The 24-segment, 134-ring tube raises the cable to 7,352 tris (was 1,160);
  it is still a modest single mesh and not a simulated cable.
- **Stage-18 wall-texture limits:** the walls use one fixed 3-map scanned set (Beige Wall
  001, CC0; 4K Color/Normal/Roughness, no AO/displacement wired) mapped with world-space
  planar `WallUV` at a 3.0 m tile (1365 px/m). The projection is a dominant-axis box
  projection (no artist unwrap): pattern is continuous across each flat wall segment and
  the four sides, but there is no continuous wrap around the outside corners/ends of wall
  boxes and no per-face painting control; all 17 `M_ENV_Plaster_Wall` users share the same
  material and tile, including the small hallway diorama behind the door lites. The
  material's procedural Noise/ColorRamp/Bump tree was replaced (no procedural bump now; the
  scanned Normal Map supplies the subtle grain, Bump nodes 28 → 27). `ENV_Door_Cutter`
  carries `WallUV` so Boolean door-reveal faces stay textured; if the wall texture is
  changed, edit `35_wall_plaster_texture.py` (HSV 0.84 / 1.34, tint 1.00/1.02/1.08,
  normal 0.55, roughness 0.62–0.90) and re-run it. Keeping the 4K wall maps adds
  7,102,983 B to the packed blend.
- **Stage-17 wood-grain limits:** the fix restores the existing Stage-10 `WoodUV` projection
  — it does not add new textures or continuous UVs. As with all other wood surfaces, the
  grain direction is a longest-edge heuristic, seams exist at hard edges, and the
  bookcase/shelves remain one merged mesh each (no per-plank UV authoring). If a builder is
  re-run on a finished scene, scripts 16 and 24 now re-project `WoodUV` themselves via
  `wood_uv.build_wood_uvs()`; after any manual mesh edit, re-run 28 (or call
  `wood_uv.build_wood_uvs()` and `pbr_polish.polish_materials()`, which also clamps unlinked
  Base Colors to 0.04–0.85). Scene17 is 94,101 B larger than scene16 — the restored `WoodUV`
  arrays on 7 meshes / 216 wood faces — not a geometry, material-signature or texture-content
  change (all 95 material signatures equal scene16 and the clean room).
- The volcano source image includes a thin black keyline around its artwork; it sits
  inside the wooden frame as supplied.
- The double doors are fixed closed leaves modelled in a real Boolean-cut opening (no
  rig, constraint or opening animation); the hinges, levers and astragal are static
  geometry. The opening depends on the hidden `ENV_Door_Cutter` and its non-destructive
  `Doors_Opening` Boolean modifiers — keep the cutter in `ENV_Doors` if the wall is edited.
- `ENV_Door_Exterior` is a small unlit hallway diorama behind the door lites with an
  emissive daylight window (`M_Door_Hallway_Daylight`); no exterior world, corridor or
  light objects are modelled behind it.
- No basketball existed in the saved earlier scene; the 0.24 m corner ball was added on the
  floor at (3.50, 2.82) with the doors so the "corner with the basketball" reference is
  explicit. It is a static prop (no physics).
- The solar-system mobile is static (no rotation/orbit animation). Planet and satellite
  sizes and spacing are compressed/exaggerated for readability, not to true scale; Pluto
  and dwarf planets are omitted, Earth's Moon is included. The Sun's emissive material
  (strength 1.6) makes the globe glow but does not cast light — the 8-light rig is
  unchanged; Saturn's ring is a single alpha-blended annulus. The maps are 2K CC BY 4.0
  textures from Solar System Scope (credited below).
- `CAM_Main` (Stage-12 corner wide view from the back-right corner) does not frame the
  right-wall corner doors and basketball corner (only the basketball edge at the bottom
  right), the right-sidewall oak shelves, the world map, the AC unit, the coat-hook rail,
  the light switch, the fire extinguisher or the power strip — those sit behind/below the
  camera or just outside the right/front-right frame edge. Use the saved feature cameras
  `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`, `CAM_BackWallQuote`,
  `CAM_TeacherDeskProps`, `CAM_ClassroomDetails` and the seven per-item hardware cameras
  (or `renders/previews/`).
- The bookcase and wall shelves are static furniture without rigged doors or physics. The
  222 books are stylized box-built hardbacks (straight spines with gold-band blocks and, on
  108 books, the Stage-16 printed label faces; titles/designs are bitmap textures, not text
  objects, and spines/pages stay straight boxes without curved page edges) merged into one
  mesh per unit — editable via `16_bookshelves.py` (fixed seed 20261230) rather than as
  individual objects. The left sidewall is fully windowed (only ~0.35 m piers), so no shelf
  was placed there; the wall shelves are on the right sidewall and the bookcase on the back
  wall's left corner.
- `CAM_Door`, `CAM_Bookcase`, `CAM_WallShelves`, `CAM_WorldMap`, `CAM_BackWallQuote`,
  `CAM_TeacherDeskProps`, `CAM_ClassroomDetails` and the seven hardware item cameras
  (`CAM_WallOutlets`, `CAM_ACUnit`, `CAM_LightSwitch`, `CAM_BaseboardTrim`,
  `CAM_FireExtinguisher`, `CAM_CoatHooks`, `CAM_PowerStrip`) are still cameras only
  (static like the other feature cameras); rendering from one requires selecting it /
  assigning `scene.camera`, since `CAM_Main` remains active by design. The generated
  previews for those cameras were rendered by temporarily switching `scene.camera` and
  restoring it.
- The framed world map is a flat printed image (`world_map.jpg`, 2476 × 1942; "The World
  Political", National Geographic via MapTrove) on a static `SM_Poster_WorldMap` assembly
  sharing the poster-frame construction and `M_Frame_Wood` material; labels are not live
  text, and the map artwork is **third-party copyrighted material** (not MIT) — keep the
  `credits.md` entry / attribution and verify MapTrove/National Geographic terms before
  publication. Gaps: 0.200 m to the shelf frame, 0.215 m to the door casing.
- The framed Einstein quote poster is likewise a flat printed image
  (`einstein_quote_poster.jpg`, 866 × 1300; "The true sign of intelligence is not knowledge
  but imagination." — Albert Einstein, via Walmart Images) on a static
  `SM_Poster_EinsteinQuote` assembly on the back wall, sharing the same frame construction
  and `M_Frame_Wood` material. Print is 0.6995 × 1.0500 m (≈ 1,238 px/m source); text is not
  live/editable, and the poster artwork is **third-party material** (not MIT) — keep the
  `credits.md` §4 entry and verify publisher/Walmart terms before publication.
- The chalkboard's "PHOTOSYNTHESIS" art is a single fixed image
  (`blackboard_photosynthesis.webp`, 3061 × 1312, Higgsfield image URL) mapped onto the
  slate's front face with a 1.4 % top/bottom cover crop; chalk text is not editable/3D
  geometry, and the illustration carries the source URL/licence note in `credits.md` §5.
  Per-object UVs exist only on the slate's front face (the hidden edge/back faces sample a
  dark corner patch).
- The 15 teacher-desk props are static, non-rigged meshes (no physics/animation): the three
  textbooks (print size 0.1524 × 0.2286 m) use the supplied 6 × 9 wrap covers as flat
  textures (placeholder back-cover copy/AUTHOR NAME/example ISBN is part of the supplied
  artwork; no editable page content), the pen-cup pens/pencil lean at fixed angles in
  separate Y-lanes (min ≈ 0.5 mm rim clearance; base 0.8 mm above the cup floor), and the
  sunglasses lenses are opaque dark low-roughness (0.08) rather than refractive
  transmission glass. The teacher-desk props book-cover artwork is third-party material
  (not MIT) — keep the `credits.md` §6 entries and verify each designer's/site's terms
  before publication.
- The teacher desk sits in the far front-left corner; in the Stage-12 corner-wide `CAM_Main`
  view it is visible but small at ~8–9 m (the small props are only a few pixels), so use
  `CAM_TeacherDeskProps`, `CAM_TeacherDesk`, `CAM_TeacherDeskDetail`,
  `CAM_TeacherDeskBooksPencil` (or `renders/previews/teacher_desk_props/`, `lookdev_cycles/`
  and `wood_pbr/`) to inspect the props. All
  props stay within the desk top footprint, so the sightline down the aisle stays clear; the existing
  `SM_SD_Notebook_09` (red notebook) and `SM_SD_Pencil_13` (yellow pencil) remain on the
  blotter.
- The 15 `Classroom_Details` objects are static, non-functional set dressing: outlets and
  the power strip have no live wiring (the plug/cable are decorative geometry, the cable
  ends at the strip collar), the light switch and AC controls are fixed geometry (no rig or
  animation), the AC unit has no airflow/fan/duct and its green LED is emissive only (it
  casts no light — the 8-light rig is unchanged), the extinguisher has no hose/powder
  mechanics and hangs empty-bracket-stable on its wall clamps, the coat hooks are unloaded,
  and the baseboard trim runs are separate butt-jointed oak segments (not a single boolean-
  merged mesh). The baseboard under the right wall is hidden behind the AC plinth notch,
  not cut; the power strip/cable sit 4 mm in front of the front baseboard. Materials
  `M_Plastic_*`, `M_Metal_Red` and `M_LED_Green` are procedural; the extinguisher label
  uses the packed external sign image `fire_extinguisher_wet_chemical.jpg`
  (`M_FireExtinguisher_Label` / `TEX_FireExtinguisher_WetChemical`, third-party sign
  artwork — keep the `credits.md` §7 entry and verify the site's terms before publication),
  whose small print is naturally soft at scene scale in the wide room shots.
- The room hardware sits mostly outside `CAM_Main`'s Stage-12 wide framing (the AC unit and
  coat-hook rail are below/behind the camera in the dimmer back-right corner; the fire
  extinguisher, light switch and most outlets are outside or behind the right/left frame
  edges, apart from the teacher-area outlet near the teacher desk at the left). In the golden-hour
  look that corner is lit only by the subtle fills (CeilingFill 14 W, WinFill 6 W), so
  `details_corner_overview.png`, `details_ac_unit.png`, `details_coat_hooks.png` and
  `CAM_ACUnit.png` are moodier/darker than the Stage-8 EEVEE previews; use
  `CAM_ClassroomDetails`, the seven dedicated hardware cameras, `CAM_Door` and
  `renders/previews/classroom_details/` to inspect the hardware.

## License

Released under the MIT License — see [LICENSE](LICENSE). The copyright line currently
contains a placeholder (`<YOUR NAME>`) that must be replaced before publishing; the author
may choose a different license instead. The four science poster images, the world-map
image, the Einstein quote-poster image, the chalkboard illustration, the open-notebook
photosynthesis spread illustration, the four antique bookbinder / bookseller label scans,
the three teacher-desk book covers and the "WET CHEMICAL" fire-extinguisher sign label are
third-party artwork from the sources listed in [credits.md](credits.md) and below and are
**not** covered by this project's MIT license; verify their terms before redistributing or
publishing the scene. The four Stage-16 book-label scans are marked **Public domain** or
**CC0 1.0** on Wikimedia Commons (no attribution required; credited in `credits.md` §12). The eleven solar-system
maps from Solar System Scope are used under CC BY 4.0 (Attribution 4.0 International) —
keep the attribution in `credits.md`, below, and in `14_hanging_solar_system.py` with any
redistribution. The HDRI environment map (`textures/HDRI/classroom_env.hdr`, Poly Haven
"Qwantani Afternoon (Pure Sky)" by Greg Zaal & Jarod Guest), the five Stage-10 wood PBR
texture sets (`textures/Wood/`: Wooden Floor 01, Dark Wood, Oak Veneer 01, Teak Veneer,
Walnut Veneer, Poly Haven) and the Stage-18 wall plaster maps (`textures/Wall/beige_wall_001/`:
Beige Wall 001, Poly Haven) are released under **CC0 1.0 Universal** (public domain
dedication, https://polyhaven.com/license); they are credited in `credits.md` §8, §9 and
§14 and below even though attribution is not required.

## Credits

The canonical, complete ledger of every external texture site link supplied to date is
**[credits.md](credits.md)**. Summary:

- Geometry, remaining procedural materials, lighting, cameras, frame and door
  construction, solar system assembly, bookcase/wall-shelf and book construction,
  world-map and Einstein-quote frames, chalkboard UV mapping/material rebuild,
  teacher-desk prop geometry/materials, room-hardware geometry/materials (outlets, AC
  unit, switch, baseboard trims, extinguisher body/hardware/label UVs, coat hooks, power
  strip/cable), Stage-9 lookdev (Cycles / OptiX settings, HDRI World node graph,
  `LGT_Key_Sun`, `SM_Volumetric_Domain` + `M_Atmo_Volumetric_Haze`, `SM_DustMotes` +
  `M_Atmo_DustMote`, PBR polish and Cycles glass, Stage-9 35 mm `CAM_Main`), the Stage-10
  wood pass (`WoodUV` per-face grain-aligned UV layers, the `TEX_Wood_*` material graphs,
  the five derived `*_spec_4k.jpg` specular maps), the Stage-11 `CAM_TeacherDeskBooksPencil`
  feature camera, the Stage-12 corner-wide `CAM_Main` pass (`30_main_camera_corner_wide.py`), the
  Stage-13 passepartout pass (`31_camera_passepartout.py`), the Stage-14 final render
  settings (`32_final_render_settings.py`) and all-camera 1080p render pass
  (`33_render_all_cameras_1080p.py`), the Stage-15 open-notebook material/UV pass
  (`34_open_notebook_texture.py`: `OpenNotebookUV`, `M_SD_OpenNotebook_Pages`, band mask),
  the Stage-16 book-label pass (`16_bookshelves.py`: `LabelUV`, `M_Book_Label_*`, outside-
  face-only label mapping), the Stage-16 power-strip cable rebuild
  (`24_classroom_details.py`), the Stage-17 shared helpers `wood_uv.py` (WoodUV projection)
  and `pbr_polish.py` (Stage-9 material polish mirror for finished-scene re-runs), the
  wood-grain restoration on the rebuilt bookcase, wall shelf, baseboard trims and coat-hook
  rail, the Stage-18 wall pass (`35_wall_plaster_texture.py`: `WallUV` world-space
  projection + rebuilt `M_ENV_Plaster_Wall`), and renders: generated in Blender Python
  (`bpy`, `bmesh`, `mathutils`) — no add-ons. The only external textures added in the
  room-hardware stage were the supplied fire-extinguisher sign label, in Stage 9 the Poly
  Haven 4K HDRI, in Stage 10 the five Poly Haven 4K wood PBR sets, in Stage 15 the supplied
  open-notebook photosynthesis spread, in Stage 16 the four Wikimedia Commons book-label
  scans, and in Stage 18 the three Poly Haven 4K Beige Wall 001 plaster maps (all below).
- Poster textures (downloaded from the URLs supplied in the brief; rights remain with
  their respective creators/publishers):
  - `periodic_table.png` — "Periodic table with atomic number, symbol, and electron
    configuration", Encyclopædia Britannica (`cdn.britannica.com`).
  - `planets_chart.png` — "Our Solar System" chart (`i.etsystatic.com`, Etsy listing
    13642619).
  - `atom_model.png` — "ATOMS — Explore the Building Blocks of Matter", Examples.com
    (`images.examples.com`).
  - `volcano_diagram.png` — volcano hazards cutaway by Bobbie Myers and Carolyn Driedger,
    2008, USGS Volcano Hazards Program (`d9-wret.s3.us-west-2.amazonaws.com`).
- Solar-system textures (`2k_*.jpg`, `2k_saturn_ring_alpha.png`, 11 files): **Solar System
  Scope — Solar Textures**, https://www.solarsystemscope.com/textures/, licensed under
  **Attribution 4.0 International (CC BY 4.0)**, https://creativecommons.org/licenses/by/4.0/.
  The site notes the maps are based on NASA elevation and imagery data with colours tuned
  from Messenger, Viking, Cassini and Hubble observations.
- World-map texture (`world_map.jpg`, 2476 × 1942): **"The World Political"** (National
  Geographic) via **MapTrove**, https://www.maptrove.com/ — exact source URL
  https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg.
  Rights remain with National Geographic Partners / MapTrove; used as classroom wall art,
  not under this project's MIT license — see `credits.md`.
- Einstein quote-poster texture (`einstein_quote_poster.jpg`, 866 × 1300): **"The true sign
  of intelligence is not knowledge but imagination." — Albert Einstein** motivational
  classroom poster via **Walmart Images** — exact source URL
  https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg.
  Third-party poster artwork, not under this project's MIT license — see `credits.md` §4.
- Chalkboard texture (`blackboard_photosynthesis.webp`, 3061 × 1312): **"PHOTOSYNTHESIS"**
  chalk-art classroom diagram supplied via the **Higgsfield** image URL (`images.higgs.ai`,
  proxying a user-prompt-generated image on `d8j0ntlcm91z4.cloudfront.net`) — exact source
  URL in `credits.md` §5. Used as the chalkboard main surface texture; not under this
  project's MIT license — confirm service/content terms before publication.
- Open student-notebook texture (`open_notebook_photosynthesis.webp`, 2720 × 1530 WebP,
  299,064 B): an open two-page notebook spread titled **"PHOTOSYNTHESIS"** (same diagram
  content as the chalkboard), supplied via the **Higgsfield** image URL (`images.higgs.ai`,
  proxying a generated image on `d8j0ntlcm91z4.cloudfront.net`) — exact source URL in
  `credits.md` §11 and the Stage-15 brief. Used across the pages of the five open student
  books `SM_SD_Textbook_01..05`; not under this project's MIT license — confirm
  service/content terms before publication.
- Book-label textures (4 files, `credits.md` §12; Stage 16) — found via the Chrome browser
  on **Wikimedia Commons**; all **Public domain** or **CC0 1.0**:
  - `book_label_barclay.jpg` (594 × 536) — "Andrew Barclay bookbinding label 3", public
    domain, https://commons.wikimedia.org/wiki/File:Andrew_Barclay_bookbinding_label_3.jpg;
  - `book_label_puvill.jpg` (2342 × 1215) — "Bookseller's label of Librería Puvill (now
    Puvill Libros, S.A.), founded in 1945 in Barcelona, Spain", CC0, Wikimedia Commons;
  - `book_label_petzman.png` (1619 × 772) — "Label of A. P. Petzman bookbinding workshop",
    public domain, Wikimedia Commons;
  - `book_label_marbled.jpg` (960 × 1286, 960 px Wikimedia thumbnail of "Marbled-paper-
    1869.jpg") — 19th-century marbled paper, public domain, Wikimedia Commons.
- Teacher-desk book-cover textures (3 JPEGs, 6 × 9 wrap spreads; `credits.md` §6):
  - `teacher_book_01_planetbound.jpg` (1920 × 1362) — **"Planet Bound"** premade cover by
    J.L. Wilson Designs via **ArtStation** (`cdnb.artstation.com`), exact URL in
    `credits.md` §6.
  - `teacher_book_02_earth_expanded.jpg` (1920 × 1286) — **"Earth Expanded"** free 6 × 9
    cover design via **PSDCovers** (`www.psdcovers.com`), exact URL in `credits.md` §6.
  - `teacher_book_03_man_in_space.jpg` (956 × 675) — **"Man in Space"** premade cover by
    Kevin Carlson via **Beetiful Book Covers** (`beetifulbookcovers.com`), exact URL in
    `credits.md` §6.
  Third-party premade cover artwork, not under this project's MIT license; verify each
  designer's/site's terms before publication.
- Fire-extinguisher sign label (`fire_extinguisher_wet_chemical.jpg`, 1772 × 1772):
  **"WET CHEMICAL"** fire-extinguisher identification sign via **Linden Signs & Graphics**
  (`lindensigns.org`) — exact source URL
  https://lindensigns.org/wp-content/uploads/WET-CHEMCIAL-Fire-Extinguisher.jpg, mapped
  around the extinguisher cylinder as `M_FireExtinguisher_Label`; third-party sign artwork,
  not under this project's MIT license — see `credits.md` §7 and verify the site's terms
  before publication.
- HDRI environment texture (`HDRI/classroom_env.hdr`, 4096 × 2048 Radiance HDR, 17,665,729
  B): **"Qwantani Afternoon (Pure Sky)"** by **Greg Zaal & Jarod Guest** via **Poly Haven**
  — asset page https://polyhaven.com/a/qwantani_afternoon_puresky, exact download URL
  https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_afternoon_puresky_4k.hdr.
  Released under **CC0 1.0 Universal** (https://polyhaven.com/license); credited in
  `credits.md` §8. Loaded into the World as `TEX_HDRI_QwantaniAfternoon` (Mapping rot Z
  128.93°, Background 1.1).
- Wall plaster textures (`textures/Wall/beige_wall_001/`, 3 JPGs, 4096 × 4096, 7,102,983 B;
  `credits.md` §14; Stage 18) — **"Beige Wall 001"** (`beige_wall_001`) by **Dimitrios
  Savva** (photography) and **Rico Cilliers** (processing) via **Poly Haven**, asset page
  https://polyhaven.com/a/beige_wall_001, found with the Chrome browser in Poly Haven's
  Concrete/Plaster & Stucco collection. Released under **CC0 1.0 Universal**
  (https://polyhaven.com/license). Packed as `TEX_Wall_BeigeWall001_{Color,Normal,Roughness}`
  and used by `M_ENV_Plaster_Wall` on all four walls.
- Wood PBR textures (`textures/Wood/<id>/`, 20 JPGs, 4096 × 4096, 172,577,904 B; `credits.md`
  §9) — five **Poly Haven** CC0 4K sets (Color, Normal GL, Roughness) found through
  https://polyhaven.com/textures/wood and downloaded from
  `https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/<id>/`:
  - **Wooden Floor 01** (`wooden_floor_01`) by Charlotte Baglioni (scanning) & Rico
    Cilliers (processing) — https://polyhaven.com/a/wooden_floor_01;
  - **Dark Wood** (`dark_wood`) by Dario Barresi (baking), Dimitrios Savvas (photography) &
    Rico Cilliers (tiling) — https://polyhaven.com/a/dark_wood;
  - **Oak Veneer 01** (`oak_veneer_01`) by Jenelle van Heerden — https://polyhaven.com/a/oak_veneer_01;
  - **Teak Veneer** (`teak_veneer`) by Jenelle van Heerden — https://polyhaven.com/a/teak_veneer;
  - **Walnut Veneer** (`walnut_veneer`) by Jenelle van Heerden — https://polyhaven.com/a/walnut_veneer.
  Released under **CC0 1.0 Universal** (https://polyhaven.com/license); the 5 derived
  `*_spec_4k.jpg` specular maps are original work from this project. Packed as
  `TEX_Wood_<Set>_{Color,Normal,Roughness,Specular}` and used by the 12 wooden materials.
- Built in Blender 5.3.1 with AgX colour management; Stage-9 lookdev / Stage-10 wood
  lookdev previews rendered at 96 samples, and delivery stills + all 27 camera renders in
  **Cycles** (OptiX GPU, OpenImageDenoise, max **50 samples** since Stage 14; 192 samples in
  Stages 9–12).
