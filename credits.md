# Credits & External Texture Sources — Classroom Scene

This project's geometry, procedural materials, lighting, cameras, scripts and renders are
original work generated in Blender Python. The **only** external assets are the image
textures in `textures/` (including the `textures/HDRI/` environment map, the
`textures/Wood/` PBR sets and the `textures/Wall/` wall set), downloaded from the sites and URLs listed below. The poster,
solar-system, world-map, back-wall quote-poster, blackboard-texture, teacher-desk-props and
room-hardware / fire-extinguisher-label links were supplied by the project owner in the
stage briefs; the HDRI environment map was selected from Poly Haven's HDRI library in the
Mode D lookdev brief (`https://polyhaven.com/hdris`); the five 4K wood PBR texture sets were
selected from Poly Haven's wood texture category (`https://polyhaven.com/textures/wood`) in
the Stage-10 wood-texture brief; the 4K wall plaster set was found with the Chrome MCP
browser in Poly Haven's Concrete/Plaster & Stucco collection
(`https://polyhaven.com/textures/concrete/plaster-stucco`) for the Stage-18 wall-texture
request.

Retrieved: **2026-12-30** (Stage 18 wall maps also 2026-12-30/31). All **51** files are stored in
`textures/` (27 at the top level + `HDRI/classroom_env.hdr` + 3 under `Wall/beige_wall_001/` +
20 under `Wood/<id>/`) and are all packed into the current saved
blends (`classroom_scene18.blend` and its identical copy `Classroom_Scene.blend`). Earlier
snapshots pack the files that existed at their stage (`classroom_scene02.blend`: 4 posters;
`classroom_scene03.blend` / `classroom_scene04.blend`: 4 posters + 11 solar maps;
`classroom_scene05.blend`: + world map; `classroom_scene06.blend`: + Einstein quote poster +
chalkboard; `classroom_scene07.blend`: 21 files, i.e. + the 3 teacher-desk book covers;
`classroom_scene08.blend`: 22 files, i.e. + the wet-chemical fire-extinguisher sign label;
`classroom_scene09.blend`: 23 files, i.e. + the 4K Poly Haven HDRI; `classroom_scene10.blend`:
all 43 files, i.e. + the 20 wood PBR maps; `classroom_scene11.blend`: the same 43 files, plus
the Stage-11 `CAM_TeacherDeskBooksPencil` camera; `classroom_scene12.blend`: the same 43
files, plus the Stage-12 corner-wide `CAM_Main` camera pass; `classroom_scene13.blend`: the
same 43 files, plus the Stage-13 passepartout pass on all 27 cameras; `classroom_scene14.blend`:
the same 43 files, plus the Stage-14 final render settings (1920 × 1080, Cycles max 50
samples) and the all-camera 1080p render pass; `classroom_scene15.blend`: all 44 files (the
same 43 + `open_notebook_photosynthesis.webp`), plus the Stage-15 open-notebook texture pass
on the five open student books; `classroom_scene16.blend`: all 48 files (the same 44 + the
four Wikimedia book-label scans below), plus the Stage-16 book-label textures on the 108
spine labels and the rebuilt power-strip cable; `classroom_scene17.blend`: the same 48
files, plus the Stage-17 `WoodUV` restoration on the 7 rebuilt wooden meshes and the
pbr_polish helper; `classroom_scene18.blend` (current): all **51** files (the same 48 + the 3
Poly Haven 4K `beige_wall_001` plaster maps below), plus the Stage-18 `WallUV` layer on the
17 wall/hallway meshes and the rebuilt `M_ENV_Plaster_Wall`). The original source files were
not modified beyond conversion to PNG where noted; the HDRI was saved unmodified as downloaded
(Radiance `.hdr`); the Poly Haven wood and wall JPGs were saved unmodified as downloaded.

---

## 1. Educational science poster textures

These four images were supplied as direct image URLs in the poster brief. They are
third-party artwork; copyright remains with the respective publishers/creators. They are
used here as classroom display artwork and are **not** covered by this project's MIT
license — verify their terms before redistributing or publishing the scene.

| # | File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|---|
| 1 | `periodic_table.png` | Periodic table with atomic number, symbol and electron configuration (image bears "© Encyclopædia Britannica, Inc.") | **Encyclopædia Britannica** — https://www.britannica.com/ | https://cdn.britannica.com/14/220014-050-7877CB9F/periodic-table-electron-configuration.jpg | `SM_Poster_PeriodicTable` / `M_Poster_PeriodicTable` |
| 2 | `planets_chart.png` | "Our Solar System" educational chart | **Etsy** (listing/shop 13642619) — https://www.etsy.com/ | https://i.etsystatic.com/13642619/r/il/809a1c/1040894336/il_fullxfull.1040894336_ct78.jpg | `SM_Poster_Planets` / `M_Poster_Planets` |
| 3 | `atom_model.png` | "ATOMS — Explore the Building Blocks of Matter" | **Examples.com** — https://www.examples.com/ | https://images.examples.com/wp-content/uploads/2024/05/Atoms-1-1.png | `SM_Poster_AtomModel` / `M_Poster_AtomModel` |
| 4 | `volcano_diagram.png` | Volcano hazards cutaway (By Bobbie Myers and Carolyn Driedger, 2008) | **USGS Volcano Hazards Program** — https://www.usgs.gov/ | https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/vhp_img1109.jpg | `SM_Poster_VolcanoDiagram` / `M_Poster_VolcanoDiagram` |

Notes:

- The first, second and fourth URLs serve JPEG/WebP payloads; they were converted to true
  PNG files for Blender and saved under the exact filenames above.
- "Our Solar System" (file 2) is an Etsy listing image; its creator's shop/licence terms
  apply.
- The USGS volcano diagram is a U.S. Government work from the USGS Volcano Hazards
  Program; credit the authors as shown above.

---

## 2. Solar-system planet textures

Source page supplied in the solar-system brief:

- **Solar System Scope — Solar Textures:** https://www.solarsystemscope.com/textures/

All eleven 2K maps were downloaded from that page's download URLs:

| # | File in `textures/` | Body / map | Exact download URL |
|---|---|---|---|
| 1 | `2k_sun.jpg` | Sun | https://www.solarsystemscope.com/textures/download/2k_sun.jpg |
| 2 | `2k_mercury.jpg` | Mercury | https://www.solarsystemscope.com/textures/download/2k_mercury.jpg |
| 3 | `2k_venus_atmosphere.jpg` | Venus (atmosphere) | https://www.solarsystemscope.com/textures/download/2k_venus_atmosphere.jpg |
| 4 | `2k_earth_daymap.jpg` | Earth (day map) | https://www.solarsystemscope.com/textures/download/2k_earth_daymap.jpg |
| 5 | `2k_moon.jpg` | Moon | https://www.solarsystemscope.com/textures/download/2k_moon.jpg |
| 6 | `2k_mars.jpg` | Mars | https://www.solarsystemscope.com/textures/download/2k_mars.jpg |
| 7 | `2k_jupiter.jpg` | Jupiter | https://www.solarsystemscope.com/textures/download/2k_jupiter.jpg |
| 8 | `2k_saturn.jpg` | Saturn | https://www.solarsystemscope.com/textures/download/2k_saturn.jpg |
| 9 | `2k_saturn_ring_alpha.png` | Saturn ring (RGBA strip) | https://www.solarsystemscope.com/textures/download/2k_saturn_ring_alpha.png |
| 10 | `2k_uranus.jpg` | Uranus | https://www.solarsystemscope.com/textures/download/2k_uranus.jpg |
| 11 | `2k_neptune.jpg` | Neptune | https://www.solarsystemscope.com/textures/download/2k_neptune.jpg |

**License — Attribution 4.0 International (CC BY 4.0):**
https://creativecommons.org/licenses/by/4.0/

The Solar System Scope page states:

> "Distributed under Attribution 4.0 International license: You may use, adapt, and share
> these textures for any purpose, even commercially."

It also notes that the textures are based on NASA elevation and imagery data, with colours
and shades tuned from true-colour photos made by Messenger, Viking and Cassini spacecraft
and the Hubble Space Telescope; some unmapped areas are filled with fictional terrain.

**Attribution to keep with any redistribution:**

> Solar system textures: **Solar System Scope — Solar Textures**
> (https://www.solarsystemscope.com/textures/), licensed under **CC BY 4.0**
> (https://creativecommons.org/licenses/by/4.0/). Used as packed material maps for the
> hanging solar-system mobile (Sun, Mercury, Venus, Earth, Moon, Mars, Jupiter, Saturn,
> Saturn ring, Uranus, Neptune).

The same attribution is recorded in `README.md`, `docs/CLASSROOM_QA.md`, the docstring of
`scripts/14_hanging_solar_system.py`, and on the `SM_Solar_*` object custom properties.

---

## 3. World map texture

Supplied in the world-map brief as a direct image URL:

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `world_map.jpg` (2476 × 1942 JPEG, 947,453 bytes) | **"The World Political"** — National Geographic political world map (with "National Geographic" logo, country index and map key), via MapTrove | **MapTrove** — https://www.maptrove.com/ | https://www.maptrove.com/media/catalog/product/x/k/i/kids-political-world-education-grades-4-12-map.jpg | `SM_Poster_WorldMap` / `M_Poster_WorldMap` (Collection `SD_RightWallMap`) |

- This is third-party educational map artwork by National Geographic, distributed by
  MapTrove. Copyright remains with National Geographic Partners / MapTrove; it is used
  here as framed classroom wall art and is **not** covered by this project's MIT license.
  Verify MapTrove/National Geographic terms before redistributing or publishing the scene.
- The JPEG was saved unmodified under its original format and packed into the `.blend`
  as `TEX_Poster_WorldMap`; material `M_Poster_WorldMap` uses `ShaderNodeTexImage` (sRGB)
  into Principled Base Color at roughness 0.75.
- Location: right wall, centre `(4.25, 0.48, 1.75)`, between the oak wall shelves and the
  corner double doors (see `README.md` / `docs/CLASSROOM_QA.md` and `scripts/18_world_map.py`).

---

## 4. Back-wall quote poster texture

Supplied in the back-wall frame brief as a direct image URL:

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `einstein_quote_poster.jpg` (866 × 1300 JPEG, 82,514 bytes) | **"The true sign of intelligence is not knowledge but imagination." — Albert Einstein** motivational classroom poster (white typewriter text and black-and-white portrait on a black background) | **Walmart Images** (Walmart product photo, `i5.walmartimages.com`) — https://www.walmart.com/ | https://i5.walmartimages.com/seo/The-True-Sign-Of-Intelligence-Albert-Einstein-Quote-motivational-classroom-poster_9d144a55-f535-4032-8dd2-a16eaaae44fa.a80cc1c935144c18a44e8cfa46f2ba2c.jpeg | `SM_Poster_EinsteinQuote` / `M_Poster_EinsteinQuote` (Collection `SD_BackWallQuote`) |

- This is third-party motivational poster artwork resold through Walmart; copyright
  remains with its publisher/creator and the Einstein likeness/quote may carry separate
  publicity or estate rights. It is used here as framed classroom wall art and is **not**
  covered by this project's MIT license. Verify the seller/publisher terms before
  redistributing or publishing the scene.
- The JPEG was saved unmodified under its original format and packed into the `.blend`
  as `TEX_Poster_EinsteinQuote`; material `M_Poster_EinsteinQuote` uses
  `ShaderNodeTexImage` (sRGB) into Principled Base Color at roughness 0.75.
- Location: BACK wall (behind the student desks) centred at `(0.00, -3.25, 1.75)`; print
  0.6995 × 1.0500 m, frame outer 0.8195 × 1.1700 m (see `README.md` /
  `docs/CLASSROOM_QA.md` and `scripts/19_backwall_quote.py`).

---

## 5. Blackboard main texture

Supplied in the blackboard-texture brief as a direct image URL (a Chalkboard-style
"PHOTOSYNTHESIS" classroom diagram):

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `blackboard_photosynthesis.webp` (3061 × 1312 WebP, 296,196 bytes) | **"PHOTOSYNTHESIS"** chalkboard chalk-art — Sunlight, plant, leaf cutaway, chlorophyll, stomata, CO₂/H₂O/glucose/O₂ labels, "How it works" list and the balanced equation | **Higgsfield** image proxy (`images.higgs.ai`, serving a user-prompt-generated image from `d8j0ntlcm91z4.cloudfront.net`) — https://images.higgs.ai/ | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_000659_2ae51afd-be44-46ca-b192-e693154ec14b.7784f50ff5fb8957f81a83b1c87144328f552d73f8e9a66a5ad1602754c39baf.png | `ENV_Chalkboard_Slate` / `M_ENV_Slate_Chalkboard` (image `TEX_Chalkboard_Photosynthesis`) |

- This is an AI-generated chalkboard illustration supplied by the project owner via the
  Higgsfield image service; it is used as the main base-colour texture of the classroom
  chalkboard. It is **not** covered by this project's MIT license — confirm service and
  content terms before redistributing or publishing the scene.
- The WebP was saved unmodified under its original format and packed into the `.blend`
  as `TEX_Chalkboard_Photosynthesis`; it is mapped onto the front face of
  `ENV_Chalkboard_Slate` with a new `UVMap` layer (3.6 × 1.5 m slate; centred vertical
  cover crop of 1.4 % top/bottom to preserve the 3061:1312 aspect) and feeds Principled
  Base Color through `ShaderNodeTexImage` (sRGB, Cubic, EXTEND); procedural roughness and
  micro-bump noise remain on top for slate sheen.
- Location: front wall chalkboard at `(0.00, 3.236, 1.770)` (see `README.md` /
  `docs/CLASSROOM_QA.md` and `scripts/20_blackboard_texture.py`).

---

## 6. Teacher-desk book-cover textures

Supplied in the teacher-desk-props brief as three direct image URLs (6 × 9 in wrap spreads:
back cover, spine and front cover in one image):

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `teacher_book_01_planetbound.jpg` (1920 × 1362 JPEG, 625,913 bytes) | **"Planet Bound"** sci-fi wrap cover (back-cover copy, spine, alien/planet front cover; premade by J.L. Wilson Designs, artist Jennifer Wilson) | **ArtStation** (`cdnb.artstation.com`) — https://www.artstation.com/ | https://cdnb.artstation.com/p/assets/images/images/027/882/957/large/jennifer-wilson-planetboundprint.jpg | `SM_TeacherBook_01` / `M_TeacherBook_01` (Collection `TeacherDesk_Props`) |
| `teacher_book_02_earth_expanded.jpg` (1920 × 1286 JPEG, 808,466 bytes) | **"Earth Expanded"** sci-fi wrap cover ("When Parallel Universes Collide", by Melissa D. Chamberlain; free 6 × 9 book cover design) | **PSDCovers** — https://www.psdcovers.com/ | https://www.psdcovers.com/wp-content/uploads/2023/03/FREE-6x9-Earth-Expanded-Book-Cover-Design.jpg | `SM_TeacherBook_02` / `M_TeacherBook_02` (Collection `TeacherDesk_Props`) |
| `teacher_book_03_man_in_space.jpg` (956 × 675 JPEG, 164,872 bytes) | **"Man in Space"** wrap cover by Kevin Carlson (astronaut-helmet front cover; premade paperback) | **Beetiful Book Covers** — https://beetifulbookcovers.com/ | https://beetifulbookcovers.com/wp-content/uploads/2021/08/ManInSpace_Paperback.jpg | `SM_TeacherBook_03` / `M_TeacherBook_03` (Collection `TeacherDesk_Props`) |

- These are third-party premade book-cover mockups (some carry placeholder back-cover copy,
  "AUTHOR NAME" or an example ISBN). Copyright remains with the respective designers/sites;
  they are used here as the printed covers of the three hardcover textbooks on the teacher's
  desk and are **not** covered by this project's MIT license. Verify each designer's/site's
  terms before redistributing or publishing the scene.
- The JPEGs were saved unmodified under their original format and packed into the `.blend`
  as `TEX_TeacherBook_01..03`; each `M_TeacherBook_0x` material maps the full wrap
  continuously across the book's back cover, spine and front cover via the `UVMap` layer
  (`ShaderNodeTexImage`, sRGB, Cubic, EXTEND → Principled Base Color, roughness 0.42,
  coat 0.25).
- Location: left side of the teacher-desk top, scattered flat at `(−3.955, 2.360)` /
  `(−3.900, 2.075)` / `(−3.670, 2.070)` (see `README.md` / `docs/CLASSROOM_QA.md` and
  `scripts/22_teacher_desk_props.py`).

---

## 7. Fire-extinguisher sign label texture

Supplied in the room-hardware follow-up as a direct image URL (a "WET CHEMICAL" fire-extinguisher sign):

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `fire_extinguisher_wet_chemical.jpg` (1772 × 1772 JPEG, 113,608 bytes; the printed sign occupies the central 746 × 1720 px rectangle) | **"WET CHEMICAL"** fire-extinguisher identification sign — red header with extinguisher + flames pictogram, cream "WET CHEMICAL" title, green "F" / "A" suitability rows ("SAFE FOR USE ON COOKING OILS & DEEP FAT FIRES", "SAFE FOR USE ON WOOD, PAPER, TEXTILES ETC.") and four red prohibition rows (live electrical equipment, flammable liquid fires, flammable gas, nozzle into fat/oil) on a white sign | **Linden Signs & Graphics** — https://lindensigns.org/ | https://lindensigns.org/wp-content/uploads/WET-CHEMCIAL-Fire-Extinguisher.jpg | `SM_FireExtinguisher` / `M_FireExtinguisher_Label` (image `TEX_FireExtinguisher_WetChemical`, Collection `Classroom_Details`) |

- This is third-party safety-sign artwork; copyright remains with its creator/site. It is
  used here as the printed label wrapped around the extinguisher cylinder and is **not**
  covered by this project's MIT license — verify the site's terms before redistributing or
  publishing the scene.
- The JPEG was saved unmodified under its original format and packed into the `.blend`
  as `TEX_FireExtinguisher_WetChemical` (sRGB, Cubic, EXTEND). `M_FireExtinguisher_Label`
  maps it via the mesh's `UVMap` layer onto a 120° front arc label (0.266 m tall × 0.1154 m
  arc, Z 0.782…1.048), UV-cropped to the sign's printed rectangle (about u 0.293…0.707,
  v 0.019…0.982) so the white page margin is not shown; roughness 0.42, coat 0.15.
- Location: front wall right section at `(4.04, 3.25, 0.70…1.207)` (see `README.md` /
  `docs/CLASSROOM_QA.md` and `scripts/24_classroom_details.py`).

---

## 8. HDRI environment texture (Mode D lookdev)

Selected from Poly Haven's HDRI library in the Mode D lookdev brief (the brief directed the
agent to `https://polyhaven.com/hdris` and to download a clear / late-afternoon outdoor HDRI
at 4K). The HDRI page was browsed with the Chrome MCP browser, filtered to Afternoon + Clear
and "Qwantani Afternoon (Pure Sky)" was chosen; the 4K `.hdr` was downloaded through Chrome
and copied to `textures/HDRI/classroom_env.hdr`.

| File in `textures/` | Subject | Source site | Exact download URL | Used by |
|---|---|---|---|---|
| `HDRI/classroom_env.hdr` (4096 × 2048 Radiance HDR, 17,665,729 bytes; MD5 `a43d4ae827832848c5bbe6234741c6d6`) | **"Qwantani Afternoon (Pure Sky)"** — pure-sky HDRI: clear late-afternoon sky with a high-contrast sun (source image u = 0.6002, v = 0.7268, ≈ 40.8° elevation), soft horizon haze and blue ambient; by Greg Zaal & Jarod Guest | **Poly Haven** — https://polyhaven.com/ (asset page https://polyhaven.com/a/qwantani_afternoon_puresky) | https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/qwantani_afternoon_puresky_4k.hdr | World shader environment texture `TEX_HDRI_QwantaniAfternoon` (packed; Linear Rec.709; Mapping rotation Z 128.93° so the HDRI sun sits outside the left window wall at azimuth 195°) |

- **License:** Poly Haven assets are released under **CC0 1.0 Universal (Public Domain
  Dedication)** — https://polyhaven.com/license — no attribution is legally required; this
  entry credits the authors (Greg Zaal & Jarod Guest) and source anyway.
- The `.hdr` was saved unmodified under its original format and packed into the `.blend`
  as `TEX_HDRI_QwantaniAfternoon` (path `//../textures/HDRI/classroom_env.hdr`, 17,665,729
  packed bytes, colour space Linear Rec.709, float). It feeds the World through
  Texture Coordinate (Generated) → Mapping (rotation Z 128.93°) → Environment Texture
  (EQUIRECTANGULAR, Linear) → Background (strength 1.1) → World Output. See
  `scripts/26_lookdev_cycles_mode_d.py` and `README.md` / `docs/CLASSROOM_QA.md`.

---

## 9. Wood PBR textures (Stage 10)

Selected from Poly Haven's texture library in the Stage-10 brief ("grab a 4K wooden texture
from online ... use the Chrome MCP to find free 4K textures available online"). Poly Haven's
wood category (https://polyhaven.com/textures/wood) was browsed with the Chrome MCP
browser via the Poly Haven asset catalog, and five CC0 4K sets were chosen to cover all 12
wooden materials. Each set's 4K maps were downloaded from
`https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/<id>/<id>_<map>_4k.jpg` (Diffuse,
Normal GL, Roughness) and stored unmodified under `textures/Wood/<id>/`; a fourth 4K map per
set — the **Specular** map — is derived from that set's Roughness map (the Poly Haven
libraries are metal/rough sets): `spec = clamp(0.70 - 0.40 * roughness)`, saved as a
4096 × 4096 8-bit grayscale JPEG (`<id>_spec_4k.jpg`). All 20 JPGs are packed into the
`.blend` as `TEX_Wood_<Set>_Color` / `_Normal` / `_Roughness` / `_Specular` (paths
`//../textures/Wood/<id>/...`).

| Set | Folder in `textures/Wood/` | Source asset (Poly Haven) | Authors | Native size | Grain axis (image) | Used by (materials) |
|---|---|---|---|---|---|---|
| Floor | `wooden_floor_01/` | **Wooden Floor 01** — https://polyhaven.com/a/wooden_floor_01 | Charlotte Baglioni (scanning), Rico Cilliers (processing) | 1988 × 1988 mm | U (horizontal) | `M_ENV_OakFloor_Worn` |
| DarkWood | `dark_wood/` | **Dark Wood** — https://polyhaven.com/a/dark_wood | Dario Barresi (baking), Dimitrios Savvas (photography), Rico Cilliers (tiling) | 2000 × 2000 mm | U (horizontal) | `M_ENV_OakBeam_X`, `M_ENV_OakBeam_Y`, `M_ENV_OakBeam_Z`, `M_Frame_Wood` |
| OakVeneer | `oak_veneer_01/` | **Oak Veneer 01** — https://polyhaven.com/a/oak_veneer_01 | Jenelle van Heerden | 1830 × 1830 mm | V (vertical) | `M_ENV_OakWindow_X`, `M_ENV_OakWindow_Y`, `M_ENV_OakWindow_Z`, `M_SD_Pencil_Wood` |
| Teak | `teak_veneer/` | **Teak Veneer** — https://polyhaven.com/a/teak_veneer | Jenelle van Heerden | 1000 × 1000 mm | U (horizontal) | `M_Hero_Desk_Wood_Oak`, `M_Desk_Wood` |
| Walnut | `walnut_veneer/` | **Walnut Veneer** — https://polyhaven.com/a/walnut_veneer | Jenelle van Heerden | 1800 × 1800 mm | V (vertical) | `M_Hero_TeacherDesk_Walnut` |

File ledger (20 files, 4096 × 4096 JPEG, in `textures/Wood/<id>/`):

| File | Bytes | Source | MD5 |
|---|---|---|---|
| `wooden_floor_01/wooden_floor_01_diff_4k.jpg` | 13,881,969 | Poly Haven 4K Diffuse | `6560909ef8fc7dad083bda8339392d66` |
| `wooden_floor_01/wooden_floor_01_nor_gl_4k.jpg` | 9,172,364 | Poly Haven 4K Normal (OpenGL +Y) | `d3f03fdb356b8e146dd684127628aedd` |
| `wooden_floor_01/wooden_floor_01_rough_4k.jpg` | 6,825,579 | Poly Haven 4K Roughness | `0025d7b2eb7a1fd53a55d951a3876b9b` |
| `wooden_floor_01/wooden_floor_01_spec_4k.jpg` | 1,485,097 | derived from the Roughness map (this project) | — |
| `dark_wood/dark_wood_diff_4k.jpg` | 10,548,308 | Poly Haven 4K Diffuse | `fb929d07e3ce3ddcf0c571a52a9b305b` |
| `dark_wood/dark_wood_nor_gl_4k.jpg` | 6,714,634 | Poly Haven 4K Normal (OpenGL +Y) | `d87ecd21259d921ca3a28dd73d1b7a51` |
| `dark_wood/dark_wood_rough_4k.jpg` | 8,747,349 | Poly Haven 4K Roughness | `aad82cecc56e3b49e4a2a69322f8c642` |
| `dark_wood/dark_wood_spec_4k.jpg` | 2,130,789 | derived from the Roughness map (this project) | — |
| `oak_veneer_01/oak_veneer_01_diff_4k.jpg` | 12,587,069 | Poly Haven 4K Diffuse | `d4c13847045d1a10475a23b0787bf384` |
| `oak_veneer_01/oak_veneer_01_nor_gl_4k.jpg` | 11,584,844 | Poly Haven 4K Normal (OpenGL +Y) | `03b22c26ed6dc71c46ba5f7a19ccc80a` |
| `oak_veneer_01/oak_veneer_01_rough_4k.jpg` | 18,638,525 | Poly Haven 4K Roughness | `b63d5e096d3f8a18b2725659be233121` |
| `oak_veneer_01/oak_veneer_01_spec_4k.jpg` | 6,978,694 | derived from the Roughness map (this project) | — |
| `teak_veneer/teak_veneer_diff_4k.jpg` | 10,080,072 | Poly Haven 4K Diffuse | `2277cb770f8bab3caf6c8999a35c92fb` |
| `teak_veneer/teak_veneer_nor_gl_4k.jpg` | 8,702,316 | Poly Haven 4K Normal (OpenGL +Y) | `aec8586ca8ad9b706609c0b27a119cd4` |
| `teak_veneer/teak_veneer_rough_4k.jpg` | 11,899,672 | Poly Haven 4K Roughness | `2ac693d5371e9f2c435c79781699d3da` |
| `teak_veneer/teak_veneer_spec_4k.jpg` | 3,524,750 | derived from the Roughness map (this project) | — |
| `walnut_veneer/walnut_veneer_diff_4k.jpg` | 8,345,790 | Poly Haven 4K Diffuse | `87ff40ee00151386f9db42ee7cd33a9f` |
| `walnut_veneer/walnut_veneer_nor_gl_4k.jpg` | 7,374,841 | Poly Haven 4K Normal (OpenGL +Y) | `96a8129dcdf6ee32bfb4076ca4062c3d` |
| `walnut_veneer/walnut_veneer_rough_4k.jpg` | 10,663,086 | Poly Haven 4K Roughness | `31debbbee257cd47dbc9d160dfe82776` |
| `walnut_veneer/walnut_veneer_spec_4k.jpg` | 2,692,156 | derived from the Roughness map (this project) | — |

- **License:** all five Poly Haven texture sets are released under **CC0 1.0 Universal
  (Public Domain Dedication)** — https://polyhaven.com/license — no attribution is legally
  required; this ledger credits the authors and source pages anyway. The 5 derived
  `*_spec_4k.jpg` maps and the `WoodUV` UV layers are original work produced by
  `scripts/28_wood_pbr_textures.py`; the derived specular images therefore carry no
  `source_url` custom property in the packed `.blend` (their `role` reads "derived 4K
  specular map…", `source_page` still points at the source set's Poly Haven page).
- **Wiring** (`scripts/28_wood_pbr_textures.py`): every wooden mesh gets a `WoodUV` layer
  (per-face planar UVs in metres, U along the grain = projected longest face edge; fixed
  local X for the wooden apple). Each wooden material: `UVMap(WoodUV) → Mapping (scale
  1/tile; rotation Z +90° for the V-grain OakVeneer/Walnut images) →` Image Texture Color
  (sRGB, Linear, Repeat) → Hue/Saturation/Value → optional multiply tint → Principled Base
  Color; Image Texture Normal (Non-Color, OpenGL +Y) → Normal Map (tangent, `WoodUV`) →
  Normal; Image Texture Roughness (Non-Color) → Map Range → Roughness; Image Texture
  Specular (Non-Color) → Specular IOR Level. Packed image custom properties: the 15
  downloaded maps carry `source_url`, `source_page`, `source_site`, `license`, `authors`,
  `role` and `texture_set`; the 5 derived `*_spec_4k.jpg` carry the same keys except
  `source_url` (original work, not a Poly Haven download).
- **Downloads:** `https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/wooden_floor_01/wooden_floor_01_{diff,nor_gl,rough}_4k.jpg`,
  `.../dark_wood/dark_wood_{diff,nor_gl,rough}_4k.jpg`,
  `.../oak_veneer_01/oak_veneer_01_{diff,nor_gl,rough}_4k.jpg`,
  `.../teak_veneer/teak_veneer_{diff,nor_gl,rough}_4k.jpg`,
  `.../walnut_veneer/walnut_veneer_{diff,nor_gl,rough}_4k.jpg` (15 files, 155,766,418 bytes);
  the 5 `*_spec_4k.jpg` files total 16,811,486 bytes.

---

## 10. Everything else

- All other visuals — room shell, furniture, doors, frames, bookcase, wall shelves, books,
  solar-system globe meshes, brass boom/cords, teacher-desk prop geometry (notebook, pen
  cup, pens, pencils, sunglasses, mug, sticky notes, wooden apple figurine), room hardware
  (wall outlets, AC unit, light switch, baseboard trims, extinguisher body/hardware, coat
  hooks, power strip/cable), atmospheric dust-mote geometry, the volumetric haze domain,
  all non-wood procedural materials, and lighting — are procedural Blender Python (`bpy`,
  `bmesh`, `mathutils`) with no downloaded models, fonts, images or add-ons beyond the
  textures listed above. The wooden materials (section 9) are no longer procedural noise
  shaders: they are driven by the packed Poly Haven 4K Color / Normal / Roughness maps plus
  the derived Specular maps (the world map's and Einstein poster's frames reuse
  `M_Frame_Wood` with the DarkWood set; the wooden apple uses the Teak set; the pencils use
  the OakVeneer set). The room hardware reuses `M_Desk_Steel`, `M_ENV_OakBeam_X/Y` and new
  procedural `M_Plastic_*` / `M_Metal_Red` / `M_LED_Green` materials alongside the one
  external extinguisher-label texture (section 7). The stage-9 PBR polish (roughness
  MapRange variation, capped Bump micro-detail, paper-grain bump) remains procedural on the
  non-wood materials; the stage-10 wood pass replaces the 12 wood material graphs with
  texture-driven PBR (section 9); the stage-18 wall pass replaces the wall plaster graph with
  texture-driven PBR (section 14).
- The four poster images, eleven solar maps, the world-map image, the Einstein quote poster,
  the blackboard illustration, the open-notebook photosynthesis spread (§11), the four
  antique bookbinder / bookseller label scans (§12), the three teacher-desk book covers, the
  wet-chemical extinguisher sign, the Poly Haven 4K HDRI, the 20 Poly Haven / derived 4K
  wood PBR maps and the 3 Poly Haven 4K wall plaster maps (§14) are the complete set of
  **51** external texture files used to date. Root-level `textures/` files outside
  `Classroom Scene/textures/` are unrelated to this project and were not used.

---

## 11. Open student-notebook texture (Stage 15)

Supplied in the Stage-15 brief ("Apply this texture for all the open student notebooks") as a
direct image URL:

| File in `textures/` | Subject | Source site | Exact image URL supplied | Used by |
|---|---|---|---|---|
| `open_notebook_photosynthesis.webp` (2720 × 1530 WebP, 299,064 bytes, saved unmodified) | Open two-page notebook spread titled **"PHOTOSYNTHESIS"** — leaf anatomy / chloroplast, light-dependent reactions, Calvin cycle, rate graphs, summary box, with centre binding | **Higgsfield** image proxy (`images.higgs.ai`, serving a generated image from `d8j0ntlcm91z4.cloudfront.net`) — https://images.higgs.ai/ | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_361gAVg3mcBL2YkMQsx2JXpw0Nr%2Fhf_20261231_035603_096720cf-d709-454d-b12f-0b652bd80b94.8b5549559cacfd3d7fffc67ac94740fd6355a6f7f10c59b5780c2f6c7ffdee1b.png` | `M_SD_OpenNotebook_Pages` on the five open student books `SM_SD_Textbook_01..05` (top page faces, `OpenNotebookUV` layer) |

- This is an AI-generated notebook-spread illustration supplied by the project owner via the
  Higgsfield image service; it uses the same photosynthesis diagram content as the
  chalkboard texture (§5). It is **not** covered by this project's MIT license — confirm
  service and content terms before redistributing or publishing the scene.
- The WebP was saved unmodified and packed into the `.blend` as
  `TEX_OpenNotebook_Photosynthesis` (relative path
  `//../textures/open_notebook_photosynthesis.webp`). `scripts/34_open_notebook_texture.py`
  maps its paper interior (crop u 0.045–0.957, rows 0.050–0.955 from the top) aspect-preserving
  across the 0.292 m open-page width of each of the five books (image 0.1630 m deep, 0.0295 m
  cream bands near/far) through `M_SD_OpenNotebook_Pages`.
- Location: the five open student books `SM_SD_Textbook_01..05` on the student desks
  (collection `02_Set_Dressing/SD_Textbooks`; see `README.md` Stage 15 and
  `docs/CLASSROOM_QA.md`).

---

## 12. Book cover label textures (Stage 16)

Found with the Chrome browser on Wikimedia Commons (free-licence media repository) for the
Stage-16 request "find free textures online for the Book cover labels and apply them. Only
the outside part." Four public-domain / CC0 scans of real antique bookbinder / bookseller
labels and marbled book paper, downloaded unmodified (the marbled sheet as the 960 px
Wikimedia thumbnail) and applied to the OUTSIDE face only of the 108 spine label boxes on
the 222 books (`M_Book_Label_*`, UV layer `LabelUV`, script 16):

| # | File in `textures/` | Subject | Source page (Wikimedia Commons) | Exact image URL | Licence | Material |
|---|---|---|---|---|---|---|
| 1 | `book_label_barclay.jpg` (594 × 536 JPG, 96,032 B) | "Andrew Barclay bookbinding label 3" — engraved ornate bookbinder label ("Books Bound and Sold, Gilt or Plain, by Andrew Barclay … Three Kings in Cornhill, Boston") | https://commons.wikimedia.org/wiki/File:Andrew_Barclay_bookbinding_label_3.jpg | https://upload.wikimedia.org/wikipedia/commons/7/78/Andrew_Barclay_bookbinding_label_3.jpg | Public domain | `M_Book_Label_Barclay` |
| 2 | `book_label_puvill.jpg` (2342 × 1215 JPG, 1,469,448 B) | "Bookseller's label of Librería Puvill (now Puvill Libros, S.A.), founded in 1945 in Barcelona, Spain" — red ornamental border "Libreria Puvill, Libros Antiguos, Boters 10, Barcelona" | https://commons.wikimedia.org/wiki/File:Bookseller%27s_label_of_Librer%C3%ADa_Puvill_(now_Puvill_Libros,_S.A.),_founded_in_1945_in_Barcelona,_Spain.jpg | https://upload.wikimedia.org/wikipedia/commons/7/76/Bookseller%27s_label_of_Librer%C3%ADa_Puvill_%28now_Puvill_Libros%2C_S.A.%29%2C_founded_in_1945_in_Barcelona%2C_Spain.jpg | CC0 1.0 | `M_Book_Label_Puvill` |
| 3 | `book_label_petzman.png` (1619 × 772 PNG, 398,157 B) | "Label of A. P. Petzman bookbinding workshop" — bold black-and-white Cyrillic workshop label ("ПЕРЕПЛЕТНАЯ А. П. ПЕТЦМАНЪ МОСКВА") | https://commons.wikimedia.org/wiki/File:Label_of_A._P._Petzman_bookbinding_workshop.png | https://upload.wikimedia.org/wikipedia/commons/0/09/Label_of_A._P._Petzman_bookbinding_workshop.png | Public domain | `M_Book_Label_Petzman` |
| 4 | `book_label_marbled.jpg` (960 × 1286 JPG, 541,283 B) | "Marbled-paper-1869.jpg" — 19th-century hand-marbled book paper in purple/maroon/gold, cream and blue | https://commons.wikimedia.org/wiki/File:Marbled-paper-1869.jpg | https://upload.wikimedia.org/wikipedia/commons/thumb/f/f1/Marbled-paper-1869.jpg/960px-Marbled-paper-1869.jpg (960 px Wikimedia thumbnail of the 5168 × 6925 original) | Public domain | `M_Book_Label_Marbled` |

- All four are marked **Public domain** or **CC0 1.0** on their Wikimedia Commons file pages
  (no attribution required; credited here as good practice). They are historical label /
  marbled-paper scans, not modern artwork.
- Each image is packed into the `.blend` as `TEX_BookLabel_<Name>` (sRGB, relative path
  `//../textures/book_label_*.jpg|.png`) and mapped upright (u left→right page, v up) on the
  outward +Y face of the label boxes only — the four 1 mm edges and the hidden back keep the
  original plain pages/cream/gold material. No flipping/mirroring is applied.
- Location: the 108 spine labels across the 222 books on `SM_Bookcase_BackWall_Books` and
  `SM_WallShelf_RightWall_Books` (collections `SD_BackWallBookcase`, `SD_RightWallShelves`;
  see `README.md` Stage 16 and `docs/CLASSROOM_QA.md`).

## 13. Stage 17 — no new external assets

The Stage-17 request ("Apply the wooden material for the wall frames and shelves too") added
**no** external files: it re-uses the Stage-10 Poly Haven CC0 wood PBR sets already credited in
§9 (Walnut Veneer on the bookcase, Oak Veneer 01 on the right-wall shelves, Dark Wood on the
oak baseboard trim infills and coat-hook rail) and only restores the grain-aligned `WoodUV`
projection (shared helper `scripts/wood_uv.py`) on the 7 wooden meshes rebuilt by scripts 16
and 24, plus the Stage-9 material polish (shared helper `scripts/pbr_polish.py`: Bump cap,
Base Color clamp 0.04–0.85, roughness variation, paper micro-bump) on the 9 book/hardware
materials those scripts rebuild. All 48 files and licences in §§1–12 are
unchanged. See `README.md` Stage 17 and `docs/CLASSROOM_QA.md` §4.

## 14. Wall plaster textures (Stage 18)

Found with the Chrome MCP browser for the Stage-18 request "Okay work on the wall textures
now. It looks generic. Can you use the Chrome MCP server to find a free 4K texture and apply
it to the walls for all four sides?" Poly Haven's Concrete / Plaster & Stucco collection
(https://polyhaven.com/textures/concrete/plaster-stucco) was queried through the public API
(https://api.polyhaven.com/assets?t=textures&c=plaster); its thumbnails were compared in the
browser and **Beige Wall 001** (`beige_wall_001`, "smooth beige painted plaster with subtle
grain and a matte finish, showing soft color variation and surface blemishes"; 3.0 × 3.0 m
tile, up to 16K) was selected. Three 4K JPG maps were downloaded unmodified from the Poly
Haven CDN (MD5s checked against the API), stored under `textures/Wall/beige_wall_001/` and
packed into the `.blend` as `TEX_Wall_BeigeWall001_Color` / `_Normal` / `_Roughness`:

| # | File in `textures/Wall/beige_wall_001/` | Map | Size / bytes | MD5 | Source page | Exact download URL |
|---|---|---|---|---|---|---|
| 1 | `beige_wall_001_diff_4k.jpg` | Diffuse (sRGB) | 4096 × 4096 JPG, 1,103,790 B | `626521ffbdb51ec8bb35b089b22d2e84` | https://polyhaven.com/a/beige_wall_001 | https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/beige_wall_001/beige_wall_001_diff_4k.jpg |
| 2 | `beige_wall_001_nor_gl_4k.jpg` | Normal GL (Non-Color) | 4096 × 4096 JPG, 3,386,993 B | `42c3e5549ab9abd76e2fa0351a812455` | https://polyhaven.com/a/beige_wall_001 | https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/beige_wall_001/beige_wall_001_nor_gl_4k.jpg |
| 3 | `beige_wall_001_rough_4k.jpg` | Roughness (Non-Color) | 4096 × 4096 JPG, 2,612,200 B | `8e35f796e1defb23cb471fea3c8efd3f` | https://polyhaven.com/a/beige_wall_001 | https://dl.polyhaven.org/file/ph-assets/Textures/jpg/4k/beige_wall_001/beige_wall_001_rough_4k.jpg |

- **Authors / licence:** "Beige Wall 001" by **Dimitrios Savva** (photography) and **Rico
  Cilliers** (processing), Poly Haven, released under **CC0 1.0 Universal**
  (https://polyhaven.com/license; no attribution required, credited here as good practice).
  Category: Concrete/Plaster & Stucco / Painted Plaster; published 2021-07-20; asset id
  `beige_wall_001`. All three files are unmodified downloads (MD5s match the Poly Haven API);
  total 7,102,983 B.
- **Use:** packed as the 49th–51st images of 51 in pack order (`bpy.data.images` list indices 30–32) with relative paths
  `//../textures/Wall/beige_wall_001/beige_wall_001_*_4k.jpg` and mapped through
  `M_ENV_Plaster_Wall` on all four classroom walls (17 `M_ENV_Plaster_Wall` meshes incl. the
  hallway diorama's wall faces) with the world-space planar `WallUV` layer (3.0 m tile;
  script 35, see `README.md` Stage 18 and `docs/CLASSROOM_QA.md` §4). Texture images carry
  `source_url`, `source_page`, `source_site`, `license`, `authors`, `role` and `texture_set`
  custom properties.
