# Scene Manifest — Classroom Scene

Generated from the live scene in Blender 5.3.1 (read-only inspection).

## Summary

| Property | Value |
|---|---|
| Scene | Scene |
| Units | METRIC, scale 1.0, METERS |
| Color management | AgX / AgX - Medium High Contrast |
| Render engine | CYCLES |
| Cycles max samples | 50 |
| Resolution | 1920 x 1080 @ 100% |
| Objects | 293 (258 meshes, 8 lights, 27 cameras) |
| Unique mesh datablocks | 226 |
| Geometry (base mesh) | 93828 verts / 95155 polys / 173644 tris |
| Materials | 95 |

## Collections

| Collection path | Direct objects |
|---|---|
| Scene Collection/00_Environment | 0 |
| Scene Collection/00_Environment/ENV_Ceiling | 6 |
| Scene Collection/00_Environment/ENV_Chalkboard | 12 |
| Scene Collection/00_Environment/ENV_Doors | 5 |
| Scene Collection/00_Environment/ENV_Floor | 1 |
| Scene Collection/00_Environment/ENV_Walls | 24 |
| Scene Collection/00_Environment/ENV_Windows | 72 |
| Scene Collection/01_Hero_Assets | 0 |
| Scene Collection/01_Hero_Assets/Hero_StudentDesks | 32 |
| Scene Collection/01_Hero_Assets/Hero_TeacherDesk | 2 |
| Scene Collection/02_Set_Dressing | 0 |
| Scene Collection/02_Set_Dressing/Classroom_Details | 15 |
| Scene Collection/02_Set_Dressing/FrontWall_ScienceArt | 4 |
| Scene Collection/02_Set_Dressing/SD_BackWallBookcase | 2 |
| Scene Collection/02_Set_Dressing/SD_BackWallQuote | 1 |
| Scene Collection/02_Set_Dressing/SD_Chalk | 7 |
| Scene Collection/02_Set_Dressing/SD_DoorCorner | 1 |
| Scene Collection/02_Set_Dressing/SD_HangingSolarSystem | 13 |
| Scene Collection/02_Set_Dressing/SD_Notebooks | 9 |
| Scene Collection/02_Set_Dressing/SD_Pencils | 13 |
| Scene Collection/02_Set_Dressing/SD_PendantLights | 3 |
| Scene Collection/02_Set_Dressing/SD_RightWallMap | 1 |
| Scene Collection/02_Set_Dressing/SD_RightWallShelves | 2 |
| Scene Collection/02_Set_Dressing/SD_Textbooks | 5 |
| Scene Collection/02_Set_Dressing/SD_WallClock | 1 |
| Scene Collection/02_Set_Dressing/SD_Wastebasket | 10 |
| Scene Collection/02_Set_Dressing/TeacherDesk_Props | 15 |
| Scene Collection/03_Lights | 8 |
| Scene Collection/04_Cameras | 1 |
| Scene Collection/04_Cameras/CAMS_Feature | 26 |
| Scene Collection/05_Atmosphere | 2 |

## Materials

| Material | Users | Description |
|---|---|---|
| M_Atmo_DustMote | 1 | nodes: BSDF_PRINCIPLED, OUTPUT_MATERIAL |
| M_Atmo_Volumetric_Haze | 1 | nodes: OUTPUT_MATERIAL, PRINCIPLED_VOLUME |
| M_Book_Cream | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Book_Label_Barclay | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Book_Label_Marbled | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Book_Label_Petzman | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Book_Label_Puvill | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Book_Pages | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Book_Plum | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Book_Rust | 3 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Book_Slate | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Desk_Steel | 17 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Desk_Wood | 1 | nodes: BSDF_PRINCIPLED, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_Door_Basketball | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Door_Hallway_Daylight | 1 | nodes: BSDF_PRINCIPLED, OUTPUT_MATERIAL |
| M_ENV_Chalk_White | 5 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_ENV_Chalk_Yellow | 3 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_ENV_Felt_Eraser | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_ENV_Glass_Window | 6 | nodes: BSDF_PRINCIPLED, BSDF_TRANSPARENT, LIGHT_PATH, MAP_RANGE, MIX_SHADER, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_ENV_OakBeam_X | 12 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, MIX, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakBeam_Y | 10 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, MIX, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakBeam_Z | 2 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, MIX, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakFloor_Worn | 2 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakWindow_X | 1 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakWindow_Y | 41 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_OakWindow_Z | 33 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_Plaster_Ceiling | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_ENV_Plaster_Wall | 17 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, MIX, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_ENV_Slate_Chalkboard | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAPPING, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_FireExtinguisher_Label | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Frame_Wood | 6 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, MIX, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_Hero_Brass_Hardware | 7 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_Hero_Desk_Wood_Oak | 2 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_Hero_Rubber_Foot | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_Hero_Steel_Painted | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_Hero_TeacherDesk_Leather | 2 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_Hero_TeacherDesk_Walnut | 3 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_LED_Green | 2 | nodes: BSDF_PRINCIPLED, OUTPUT_MATERIAL |
| M_Metal_Red | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Paper_Matte | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Plastic_Dark | 10 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Plastic_LightGray | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Plastic_OffWhite | 10 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Poster_AtomModel | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Poster_EinsteinQuote | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Poster_PeriodicTable | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Poster_Planets | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Poster_VolcanoDiagram | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Poster_WorldMap | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_SD_Accent_Red | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Brass | 19 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Bulb_Emissive | 1 | nodes: BSDF_PRINCIPLED, OUTPUT_MATERIAL |
| M_SD_Chalk_Pink | 2 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Clock_Face | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Clock_Frame | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Cord | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Eraser_Pink | 15 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Graphite | 17 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Ink | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Notebook_Blue | 7 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Notebook_Green | 6 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Notebook_Red | 6 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Notebook_Spine | 18 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_OpenNotebook_Pages | 5 | nodes: BSDF_PRINCIPLED, MAP_RANGE, MATH, MIX_RGB, OUTPUT_MATERIAL, SEPXYZ, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_SD_Paper_Cream | 17 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Paper_Crumpled | 9 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Pencil_Paint | 15 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Pencil_Wood | 15 | nodes: BSDF_PRINCIPLED, HUE_SAT, MAPPING, MAP_RANGE, NORMAL_MAP, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_SD_Pendant_Enamel | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Pendant_Reflector | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Textbook_Burgundy | 3 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Textbook_Ochre | 4 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Textbook_Teal | 4 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_SD_Wastebasket_Steel | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Solar_Cord | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_Solar_Earth | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Jupiter | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Mars | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Mercury | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Moon | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Neptune | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Saturn | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_SaturnRing | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Sun | 1 | nodes: BSDF_PRINCIPLED, OUTPUT_MATERIAL, TEX_IMAGE, UVMAP |
| M_Solar_Uranus | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_Solar_Venus | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_TeacherBook_01 | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_TeacherBook_02 | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_TeacherBook_03 | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_IMAGE, TEX_NOISE, UVMAP |
| M_TeacherDesk_Coffee | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_TeacherDesk_MugCeramic | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_TeacherDesk_NotebookCover | 1 | nodes: BSDF_PRINCIPLED, BUMP, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE, VALTORGB |
| M_TeacherDesk_Sticky | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_TeacherDesk_SunglassFrame | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |
| M_TeacherDesk_SunglassLens | 1 | nodes: BSDF_PRINCIPLED, MAP_RANGE, OUTPUT_MATERIAL, TEX_COORD, TEX_NOISE |

## Lights

| Light | Type | Energy (W) | Color (RGB) | Size / Angle | Location |
|---|---|---|---|---|---|
| LGT_BoardWash | AREA | 14.0 | [1.0, 0.94, 0.86] | 1.7 x 0.25 | [0.0, 1.35, 2.86] |
| LGT_CeilingFill_01 | AREA | 14.0 | [1.0, 0.9, 0.8] | 2.2 | [0.2, -1.55, 2.9] |
| LGT_CeilingFill_02 | AREA | 14.0 | [1.0, 0.9, 0.8] | 2.2 | [0.2, 1.55, 2.9] |
| LGT_Key_Sun | SUN | 5.2 | [1.0, 0.84, 0.66] | 2.0 deg | [-6.0, 1.6077, 6.0] |
| LGT_WinFill_01 | AREA | 6.0 | [0.68, 0.82, 1.0] | 0.95 x 1.8 | [-4.08, -2.265, 1.9] |
| LGT_WinFill_02 | AREA | 6.0 | [0.68, 0.82, 1.0] | 0.95 x 1.8 | [-4.08, -0.755, 1.9] |
| LGT_WinFill_03 | AREA | 6.0 | [0.68, 0.82, 1.0] | 0.95 x 1.8 | [-4.08, 0.755, 1.9] |
| LGT_WinFill_04 | AREA | 6.0 | [0.68, 0.82, 1.0] | 0.95 x 1.8 | [-4.08, 2.265, 1.9] |

## Cameras

- **CAM_ACUnit** — lens 34.0 mm, sensor 36.0 mm, location [2.95, -1.88, 0.7], rotation [75.202, 0.0, -130.054] deg, DOF {'use_dof': True, 'focus_distance': 1.527, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_BackWallQuote** — lens 40.0 mm, sensor 36.0 mm, location [0.35, -0.35, 1.6], rotation [92.744, 0.0, 173.118] deg, DOF {'use_dof': True, 'focus_distance': 2.924, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_BaseboardTrim** — lens 35.0 mm, sensor 36.0 mm, location [-3.45, -0.55, 0.34], rotation [79.385, 0.0, 38.66] deg, DOF {'use_dof': True, 'focus_distance': 1.303, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_Blackboard** — lens 28.0 mm, sensor 36.0 mm, location [0.2, -0.48, 1.76], rotation [92.613, -0.0, 3.077] deg, DOF {'use_dof': True, 'focus_distance': 3.729, 'aperture_fstop': 8.0}, passepartout True alpha 1.0
- **CAM_BlackboardDetail** — lens 40.0 mm, sensor 36.0 mm, location [0.3, 2.52, 1.55], rotation [55.207, 0.0, 42.634] deg, DOF {'use_dof': True, 'focus_distance': 1.043, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_Book** — lens 50.0 mm, sensor 36.0 mm, location [0.44, 0.58, 1.12], rotation [67.331, -0.0, -12.414] deg, DOF {'use_dof': True, 'focus_distance': 0.882, 'aperture_fstop': 7.1}, passepartout True alpha 1.0
- **CAM_Bookcase** — lens 29.0 mm, sensor 36.0 mm, location [-2.85, 0.45, 1.5], rotation [84.383, 0.0, 172.735] deg, DOF {'use_dof': True, 'focus_distance': 3.576, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_ClassroomDetails** — lens 30.0 mm, sensor 36.0 mm, location [0.95, -0.45, 1.52], rotation [81.366, 0.0, -131.76] deg, DOF {'use_dof': True, 'focus_distance': 3.797, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_Clock** — lens 85.0 mm, sensor 36.0 mm, location [0.55, 0.9, 1.95], rotation [110.546, -0.0, 13.393] deg, DOF {'use_dof': True, 'focus_distance': 2.536, 'aperture_fstop': 4.0}, passepartout True alpha 1.0
- **CAM_CoatHooks** — lens 40.0 mm, sensor 36.0 mm, location [2.55, -2.05, 1.62], rotation [94.622, 0.0, -165.964] deg, DOF {'use_dof': True, 'focus_distance': 1.241, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_DeskRow** — lens 32.0 mm, sensor 36.0 mm, location [1.28, -3.04, 1.16], rotation [85.448, -0.0, 11.981] deg, DOF {'use_dof': True, 'focus_distance': 3.528, 'aperture_fstop': 4.0}, passepartout True alpha 1.0
- **CAM_Door** — lens 24.0 mm, sensor 36.0 mm, location [2.2, -0.5, 1.3], rotation [90.0, -0.0, -36.347] deg, DOF {'use_dof': True, 'focus_distance': 3.29, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_FireExtinguisher** — lens 40.0 mm, sensor 36.0 mm, location [3.75, 2.02, 1.02], rotation [87.173, 0.0, -13.808] deg, DOF {'use_dof': True, 'focus_distance': 1.217, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_LampDetail** — lens 32.0 mm, sensor 36.0 mm, location [0.85, 2.45, 1.55], rotation [115.728, 0.0, -126.573] deg, DOF {'use_dof': True, 'focus_distance': 2.142, 'aperture_fstop': 4.0}, passepartout True alpha 1.0
- **CAM_Lamps** — lens 28.0 mm, sensor 36.0 mm, location [0.55, 1.5, 1.6], rotation [106.169, 0.0, 128.254] deg, DOF {'use_dof': True, 'focus_distance': 3.447, 'aperture_fstop': 4.0}, passepartout True alpha 1.0
- **CAM_LightSwitch** — lens 45.0 mm, sensor 36.0 mm, location [3.05, 0.55, 1.35], rotation [83.728, 0.0, -61.557] deg, DOF {'use_dof': True, 'focus_distance': 1.373, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_Main** — **active scene camera** — lens 16.0 mm, sensor 36.0 mm, location [3.75, -2.75, 2.05], rotation [83.122, -0.0, 53.337] deg, DOF {'use_dof': True, 'focus_distance': 8.35, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_PowerStrip** — lens 34.0 mm, sensor 36.0 mm, location [-1.75, 2.45, 0.55], rotation [70.304, 0.0, 41.775] deg, DOF {'use_dof': True, 'focus_distance': 1.068, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_StudentDesks** — lens 26.0 mm, sensor 36.0 mm, location [0.3, 2.72, 1.72], rotation [76.974, -0.0, 178.011] deg, DOF {'use_dof': True, 'focus_distance': 4.437, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_TeacherDesk** — lens 32.0 mm, sensor 36.0 mm, location [-0.25, 0.95, 1.32], rotation [79.868, -0.0, 66.021] deg, DOF {'use_dof': True, 'focus_distance': 3.524, 'aperture_fstop': 4.0}, passepartout True alpha 1.0
- **CAM_TeacherDeskBooksPencil** — lens 50.0 mm, sensor 36.0 mm, location [-2.5, 1.54, 1.11], rotation [75.1, 0.0, 62.488] deg, DOF {'use_dof': True, 'focus_distance': 1.4, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_TeacherDeskDetail** — lens 50.0 mm, sensor 36.0 mm, location [-2.52, 1.6, 1.16], rotation [71.842, -0.0, 45.69] deg, DOF {'use_dof': True, 'focus_distance': 1.235, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_TeacherDeskProps** — lens 34.0 mm, sensor 36.0 mm, location [-1.8, 1.3, 1.56], rotation [67.481, 0.0, 58.829] deg, DOF {'use_dof': True, 'focus_distance': 2.05, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_WallOutlets** — lens 45.0 mm, sensor 36.0 mm, location [-3.42, 0.755, 0.68], rotation [64.832, 0.0, 90.0] deg, DOF {'use_dof': True, 'focus_distance': 0.917, 'aperture_fstop': 5.6}, passepartout True alpha 1.0
- **CAM_WallShelves** — lens 27.0 mm, sensor 36.0 mm, location [1.55, -1.45, 1.58], rotation [93.562, -0.0, -88.885] deg, DOF {'use_dof': True, 'focus_distance': 2.576, 'aperture_fstop': 6.3}, passepartout True alpha 1.0
- **CAM_Windows** — lens 32.0 mm, sensor 36.0 mm, location [3.35, 0.05, 1.55], rotation [91.432, 0.0, 90.377] deg, DOF {'use_dof': True, 'focus_distance': 7.602, 'aperture_fstop': 8.0}, passepartout True alpha 1.0
- **CAM_WorldMap** — lens 36.0 mm, sensor 36.0 mm, location [1.85, 0.2, 1.62], rotation [93.211, -0.0, -83.059] deg, DOF {'use_dof': True, 'focus_distance': 2.321, 'aperture_fstop': 6.3}, passepartout True alpha 1.0

## World

```json
{
  "name": "World",
  "nodes": [
    {
      "name": "World Output",
      "type": "OUTPUT_WORLD"
    },
    {
      "name": "Background",
      "type": "BACKGROUND",
      "color": [
        0.8,
        0.8,
        0.8,
        1.0
      ],
      "strength": 1.1
    },
    {
      "name": "Environment Texture",
      "type": "TEX_ENVIRONMENT"
    },
    {
      "name": "Mapping",
      "type": "MAPPING"
    },
    {
      "name": "Texture Coordinate",
      "type": "TEX_COORD"
    }
  ]
}
```

## Mesh objects

| Object | Collection | Mesh | Verts | Polys | Tris | World bbox X / Y / Z (m) | Materials | Modifiers |
|---|---|---|---|---|---|---|---|---|
| ENV_Baseboard_Back | ENV_Walls | ENV_Baseboard_Back | 8 | 6 | 12 | X -4.25..4.25; Y -3.25..-3.228; Z 0.0..0.13 | M_ENV_OakBeam_X | BEVEL |
| ENV_Baseboard_Front | ENV_Walls | ENV_Baseboard_Front | 8 | 6 | 12 | X -4.25..4.25; Y 3.228..3.25; Z 0.0..0.13 | M_ENV_OakBeam_X | BEVEL |
| ENV_Baseboard_Left_01 | ENV_Walls | ENV_Baseboard_Left_01 | 8 | 6 | 12 | X -4.25..-4.228; Y -3.228..-2.84; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL |
| ENV_Baseboard_Left_02 | ENV_Walls | ENV_Baseboard_Left_02 | 8 | 6 | 12 | X -4.25..-4.228; Y -1.69..-1.33; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL |
| ENV_Baseboard_Left_03 | ENV_Walls | ENV_Baseboard_Left_03 | 8 | 6 | 12 | X -4.25..-4.228; Y -0.18..0.18; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL |
| ENV_Baseboard_Left_04 | ENV_Walls | ENV_Baseboard_Left_04 | 8 | 6 | 12 | X -4.25..-4.228; Y 1.33..1.69; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL |
| ENV_Baseboard_Left_05 | ENV_Walls | ENV_Baseboard_Left_05 | 8 | 6 | 12 | X -4.25..-4.228; Y 2.84..3.228; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL |
| ENV_Baseboard_Right | ENV_Walls | ENV_Baseboard_Right | 8 | 6 | 12 | X 4.228..4.25; Y -3.228..3.228; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL, BOOLEAN |
| ENV_Beam_01 | ENV_Ceiling | ENV_Beam_01 | 8 | 6 | 12 | X -4.26..4.26; Y -2.69..-2.51; Z 2.96..3.21 | M_ENV_OakBeam_X | BEVEL |
| ENV_Beam_02 | ENV_Ceiling | ENV_Beam_02 | 8 | 6 | 12 | X -4.26..4.26; Y -1.39..-1.21; Z 2.96..3.21 | M_ENV_OakBeam_X | BEVEL |
| ENV_Beam_03 | ENV_Ceiling | ENV_Beam_03 | 8 | 6 | 12 | X -4.26..4.26; Y -0.09..0.09; Z 2.96..3.21 | M_ENV_OakBeam_X | BEVEL |
| ENV_Beam_04 | ENV_Ceiling | ENV_Beam_04 | 8 | 6 | 12 | X -4.26..4.26; Y 1.21..1.39; Z 2.96..3.21 | M_ENV_OakBeam_X | BEVEL |
| ENV_Beam_05 | ENV_Ceiling | ENV_Beam_05 | 8 | 6 | 12 | X -4.26..4.26; Y 2.51..2.69; Z 2.96..3.21 | M_ENV_OakBeam_X | BEVEL |
| ENV_Ceiling_Slab | ENV_Ceiling | ENV_Ceiling_Slab | 8 | 6 | 12 | X -4.65..4.5; Y -3.5..3.5; Z 3.2..3.32 | M_ENV_Plaster_Ceiling |  |
| ENV_ChalkTray_Board | ENV_Chalkboard | ENV_ChalkTray_Board | 8 | 6 | 12 | X -1.9..1.9; Y 3.07..3.25; Z 0.895..0.935 | M_ENV_OakBeam_X | BEVEL |
| ENV_ChalkTray_Lip | ENV_Chalkboard | ENV_ChalkTray_Lip | 8 | 6 | 12 | X -1.9..1.9; Y 3.07..3.094; Z 0.935..0.978 | M_ENV_OakBeam_X | BEVEL |
| ENV_Chalk_Stick_01 | ENV_Chalkboard | ENV_Chalk_Stick_01 | 36 | 20 | 68 | X 0.419..0.501; Y 3.1585..3.1715; Z 0.9351..0.9479 | M_ENV_Chalk_White |  |
| ENV_Chalk_Stick_02 | ENV_Chalkboard | ENV_Chalk_Stick_02 | 36 | 20 | 68 | X 0.548..0.622; Y 3.1695..3.1825; Z 0.9351..0.9479 | M_ENV_Chalk_White |  |
| ENV_Chalk_Stick_03 | ENV_Chalkboard | ENV_Chalk_Stick_03 | 36 | 20 | 68 | X -0.448..-0.392; Y 3.1455..3.1585; Z 0.9351..0.9479 | M_ENV_Chalk_Yellow |  |
| ENV_Chalkboard_Frame_Bottom | ENV_Chalkboard | ENV_Chalkboard_Frame_Bottom | 8 | 6 | 12 | X -1.8..1.8; Y 3.165..3.25; Z 0.935..1.02 | M_ENV_OakBeam_X | BEVEL |
| ENV_Chalkboard_Frame_L | ENV_Chalkboard | ENV_Chalkboard_Frame_L | 8 | 6 | 12 | X -1.885..-1.8; Y 3.165..3.25; Z 0.935..2.605 | M_ENV_OakBeam_Z | BEVEL |
| ENV_Chalkboard_Frame_R | ENV_Chalkboard | ENV_Chalkboard_Frame_R | 8 | 6 | 12 | X 1.8..1.885; Y 3.165..3.25; Z 0.935..2.605 | M_ENV_OakBeam_Z | BEVEL |
| ENV_Chalkboard_Frame_Top | ENV_Chalkboard | ENV_Chalkboard_Frame_Top | 8 | 6 | 12 | X -1.8..1.8; Y 3.165..3.25; Z 2.52..2.605 | M_ENV_OakBeam_X | BEVEL |
| ENV_Chalkboard_Slate | ENV_Chalkboard | ENV_Chalkboard_Slate | 8 | 6 | 12 | X -1.8..1.8; Y 3.222..3.25; Z 1.02..2.52 | M_ENV_Slate_Chalkboard |  |
| ENV_Door_Cutter | ENV_Doors | ENV_Door_Cutter_mesh | 8 | 6 | 12 | X 4.2..4.56; Y 1.45..2.85; Z -0.02..2.42 | M_ENV_OakWindow_Z |  |
| ENV_Door_Exterior | ENV_Doors | ENV_Door_Exterior_mesh | 96 | 72 | 144 | X 4.5..5.65; Y 0.9..3.4; Z -0.06..3.02 | M_ENV_Plaster_Wall, M_ENV_Plaster_Ceiling, M_ENV_OakFloor_Worn, M_Door_Hallway_Daylight, M_ENV_OakWindow_Z |  |
| ENV_Door_Frame | ENV_Doors | ENV_Door_Frame_mesh | 160 | 108 | 264 | X 4.203..4.5; Y 1.325..2.975; Z 0.0..2.55 | M_ENV_OakWindow_Z, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| ENV_Door_Leaf_L | ENV_Doors | ENV_Door_Leaf_L_mesh | 452 | 330 | 816 | X 4.2745..4.368; Y 1.4925..2.144; Z 0.02..2.36 | M_ENV_OakWindow_Z, M_ENV_Glass_Window, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| ENV_Door_Leaf_R | ENV_Doors | ENV_Door_Leaf_R_mesh | 452 | 330 | 816 | X 4.2745..4.368; Y 2.156..2.8075; Z 0.02..2.36 | M_ENV_OakWindow_Z, M_ENV_Glass_Window, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| ENV_Eraser_Back | ENV_Chalkboard | ENV_Eraser_Back | 8 | 6 | 12 | X -0.83..-0.69; Y 3.128..3.19; Z 0.95..0.985 | M_ENV_OakWindow_X | BEVEL |
| ENV_Eraser_Felt | ENV_Chalkboard | ENV_Eraser_Felt | 8 | 6 | 12 | X -0.83..-0.69; Y 3.128..3.19; Z 0.935..0.95 | M_ENV_Felt_Eraser | BEVEL |
| ENV_Floor_Oak | ENV_Floor | ENV_Floor_Oak | 8 | 6 | 12 | X -4.65..4.5; Y -3.5..3.5; Z -0.06..0.0 | M_ENV_OakFloor_Worn |  |
| ENV_Wall_Back | ENV_Walls | ENV_Wall_Back | 8 | 6 | 12 | X -4.65..4.5; Y -3.5..-3.25; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Front | ENV_Walls | ENV_Wall_Front | 8 | 6 | 12 | X -4.65..4.5; Y 3.25..3.5; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Lintel_01 | ENV_Walls | ENV_Wall_Left_Lintel_01 | 8 | 6 | 12 | X -4.65..-4.25; Y -2.84..-1.69; Z 2.95..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Lintel_02 | ENV_Walls | ENV_Wall_Left_Lintel_02 | 8 | 6 | 12 | X -4.65..-4.25; Y -1.33..-0.18; Z 2.95..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Lintel_03 | ENV_Walls | ENV_Wall_Left_Lintel_03 | 8 | 6 | 12 | X -4.65..-4.25; Y 0.18..1.33; Z 2.95..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Lintel_04 | ENV_Walls | ENV_Wall_Left_Lintel_04 | 8 | 6 | 12 | X -4.65..-4.25; Y 1.69..2.84; Z 2.95..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Pier_01 | ENV_Walls | ENV_Wall_Left_Pier_01 | 8 | 6 | 12 | X -4.65..-4.25; Y -3.5..-2.84; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Pier_02 | ENV_Walls | ENV_Wall_Left_Pier_02 | 8 | 6 | 12 | X -4.65..-4.25; Y -1.69..-1.33; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Pier_03 | ENV_Walls | ENV_Wall_Left_Pier_03 | 8 | 6 | 12 | X -4.65..-4.25; Y -0.18..0.18; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Pier_04 | ENV_Walls | ENV_Wall_Left_Pier_04 | 8 | 6 | 12 | X -4.65..-4.25; Y 1.33..1.69; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Pier_05 | ENV_Walls | ENV_Wall_Left_Pier_05 | 8 | 6 | 12 | X -4.65..-4.25; Y 2.84..3.5; Z 0.0..3.2 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Sill_01 | ENV_Walls | ENV_Wall_Left_Sill_01 | 8 | 6 | 12 | X -4.65..-4.25; Y -2.84..-1.69; Z 0.0..0.85 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Sill_02 | ENV_Walls | ENV_Wall_Left_Sill_02 | 8 | 6 | 12 | X -4.65..-4.25; Y -1.33..-0.18; Z 0.0..0.85 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Sill_03 | ENV_Walls | ENV_Wall_Left_Sill_03 | 8 | 6 | 12 | X -4.65..-4.25; Y 0.18..1.33; Z 0.0..0.85 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Left_Sill_04 | ENV_Walls | ENV_Wall_Left_Sill_04 | 8 | 6 | 12 | X -4.65..-4.25; Y 1.69..2.84; Z 0.0..0.85 | M_ENV_Plaster_Wall |  |
| ENV_Wall_Right | ENV_Walls | ENV_Wall_Right | 8 | 6 | 12 | X 4.25..4.5; Y -3.5..3.5; Z 0.0..3.2 | M_ENV_Plaster_Wall | BOOLEAN |
| ENV_Win01_Casing_Head | ENV_Windows | ENV_Win01_Casing_Head | 8 | 6 | 12 | X -4.25..-4.232; Y -2.915..-1.615; Z 2.95..3.025 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Casing_L | ENV_Windows | ENV_Win01_Casing_L | 8 | 6 | 12 | X -4.25..-4.232; Y -2.915..-2.84; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_Casing_R | ENV_Windows | ENV_Win01_Casing_R | 8 | 6 | 12 | X -4.25..-4.232; Y -1.69..-1.615; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_Frame_Bottom | ENV_Windows | ENV_Win01_Frame_Bottom | 8 | 6 | 12 | X -4.6025..-4.5175; Y -2.746..-1.784; Z 0.874..0.944 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Frame_L | ENV_Windows | ENV_Win01_Frame_L | 8 | 6 | 12 | X -4.6025..-4.5175; Y -2.816..-2.746; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_Frame_R | ENV_Windows | ENV_Win01_Frame_R | 8 | 6 | 12 | X -4.6025..-4.5175; Y -1.784..-1.714; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_Frame_Top | ENV_Windows | ENV_Win01_Frame_Top | 8 | 6 | 12 | X -4.6025..-4.5175; Y -2.746..-1.784; Z 2.856..2.926 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Glass | ENV_Windows | ENV_Win01_Glass | 8 | 6 | 12 | X -4.562..-4.558; Y -2.756..-1.774; Z 0.934..2.866 | M_ENV_Glass_Window |  |
| ENV_Win01_HeadLining | ENV_Windows | ENV_Win01_HeadLining | 8 | 6 | 12 | X -4.5175..-4.25; Y -2.816..-1.714; Z 2.926..2.95 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_JambL | ENV_Windows | ENV_Win01_JambL | 8 | 6 | 12 | X -4.5175..-4.25; Y -2.84..-2.816; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_JambR | ENV_Windows | ENV_Win01_JambR | 8 | 6 | 12 | X -4.5175..-4.25; Y -1.714..-1.69; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_Mullion_V | ENV_Windows | ENV_Win01_Mullion_V | 8 | 6 | 12 | X -4.595..-4.525; Y -2.291..-2.239; Z 0.944..2.856 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win01_SillLining | ENV_Windows | ENV_Win01_SillLining | 8 | 6 | 12 | X -4.5175..-4.25; Y -2.816..-1.714; Z 0.85..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_SillNose | ENV_Windows | ENV_Win01_SillNose | 8 | 6 | 12 | X -4.25..-4.175; Y -2.9..-1.63; Z 0.838..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Transom_1L | ENV_Windows | ENV_Win01_Transom_1L | 8 | 6 | 12 | X -4.595..-4.525; Y -2.746..-2.291; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Transom_1R | ENV_Windows | ENV_Win01_Transom_1R | 8 | 6 | 12 | X -4.595..-4.525; Y -2.239..-1.784; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Transom_2L | ENV_Windows | ENV_Win01_Transom_2L | 8 | 6 | 12 | X -4.595..-4.525; Y -2.746..-2.291; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win01_Transom_2R | ENV_Windows | ENV_Win01_Transom_2R | 8 | 6 | 12 | X -4.595..-4.525; Y -2.239..-1.784; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Casing_Head | ENV_Windows | ENV_Win02_Casing_Head | 8 | 6 | 12 | X -4.25..-4.232; Y -1.405..-0.105; Z 2.95..3.025 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Casing_L | ENV_Windows | ENV_Win02_Casing_L | 8 | 6 | 12 | X -4.25..-4.232; Y -1.405..-1.33; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_Casing_R | ENV_Windows | ENV_Win02_Casing_R | 8 | 6 | 12 | X -4.25..-4.232; Y -0.18..-0.105; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_Frame_Bottom | ENV_Windows | ENV_Win02_Frame_Bottom | 8 | 6 | 12 | X -4.6025..-4.5175; Y -1.236..-0.274; Z 0.874..0.944 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Frame_L | ENV_Windows | ENV_Win02_Frame_L | 8 | 6 | 12 | X -4.6025..-4.5175; Y -1.306..-1.236; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_Frame_R | ENV_Windows | ENV_Win02_Frame_R | 8 | 6 | 12 | X -4.6025..-4.5175; Y -0.274..-0.204; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_Frame_Top | ENV_Windows | ENV_Win02_Frame_Top | 8 | 6 | 12 | X -4.6025..-4.5175; Y -1.236..-0.274; Z 2.856..2.926 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Glass | ENV_Windows | ENV_Win02_Glass | 8 | 6 | 12 | X -4.562..-4.558; Y -1.246..-0.264; Z 0.934..2.866 | M_ENV_Glass_Window |  |
| ENV_Win02_HeadLining | ENV_Windows | ENV_Win02_HeadLining | 8 | 6 | 12 | X -4.5175..-4.25; Y -1.306..-0.204; Z 2.926..2.95 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_JambL | ENV_Windows | ENV_Win02_JambL | 8 | 6 | 12 | X -4.5175..-4.25; Y -1.33..-1.306; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_JambR | ENV_Windows | ENV_Win02_JambR | 8 | 6 | 12 | X -4.5175..-4.25; Y -0.204..-0.18; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_Mullion_V | ENV_Windows | ENV_Win02_Mullion_V | 8 | 6 | 12 | X -4.595..-4.525; Y -0.781..-0.729; Z 0.944..2.856 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win02_SillLining | ENV_Windows | ENV_Win02_SillLining | 8 | 6 | 12 | X -4.5175..-4.25; Y -1.306..-0.204; Z 0.85..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_SillNose | ENV_Windows | ENV_Win02_SillNose | 8 | 6 | 12 | X -4.25..-4.175; Y -1.39..-0.12; Z 0.838..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Transom_1L | ENV_Windows | ENV_Win02_Transom_1L | 8 | 6 | 12 | X -4.595..-4.525; Y -1.236..-0.781; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Transom_1R | ENV_Windows | ENV_Win02_Transom_1R | 8 | 6 | 12 | X -4.595..-4.525; Y -0.729..-0.274; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Transom_2L | ENV_Windows | ENV_Win02_Transom_2L | 8 | 6 | 12 | X -4.595..-4.525; Y -1.236..-0.781; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win02_Transom_2R | ENV_Windows | ENV_Win02_Transom_2R | 8 | 6 | 12 | X -4.595..-4.525; Y -0.729..-0.274; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Casing_Head | ENV_Windows | ENV_Win03_Casing_Head | 8 | 6 | 12 | X -4.25..-4.232; Y 0.105..1.405; Z 2.95..3.025 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Casing_L | ENV_Windows | ENV_Win03_Casing_L | 8 | 6 | 12 | X -4.25..-4.232; Y 0.105..0.18; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_Casing_R | ENV_Windows | ENV_Win03_Casing_R | 8 | 6 | 12 | X -4.25..-4.232; Y 1.33..1.405; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_Frame_Bottom | ENV_Windows | ENV_Win03_Frame_Bottom | 8 | 6 | 12 | X -4.6025..-4.5175; Y 0.274..1.236; Z 0.874..0.944 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Frame_L | ENV_Windows | ENV_Win03_Frame_L | 8 | 6 | 12 | X -4.6025..-4.5175; Y 0.204..0.274; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_Frame_R | ENV_Windows | ENV_Win03_Frame_R | 8 | 6 | 12 | X -4.6025..-4.5175; Y 1.236..1.306; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_Frame_Top | ENV_Windows | ENV_Win03_Frame_Top | 8 | 6 | 12 | X -4.6025..-4.5175; Y 0.274..1.236; Z 2.856..2.926 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Glass | ENV_Windows | ENV_Win03_Glass | 8 | 6 | 12 | X -4.562..-4.558; Y 0.264..1.246; Z 0.934..2.866 | M_ENV_Glass_Window |  |
| ENV_Win03_HeadLining | ENV_Windows | ENV_Win03_HeadLining | 8 | 6 | 12 | X -4.5175..-4.25; Y 0.204..1.306; Z 2.926..2.95 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_JambL | ENV_Windows | ENV_Win03_JambL | 8 | 6 | 12 | X -4.5175..-4.25; Y 0.18..0.204; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_JambR | ENV_Windows | ENV_Win03_JambR | 8 | 6 | 12 | X -4.5175..-4.25; Y 1.306..1.33; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_Mullion_V | ENV_Windows | ENV_Win03_Mullion_V | 8 | 6 | 12 | X -4.595..-4.525; Y 0.729..0.781; Z 0.944..2.856 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win03_SillLining | ENV_Windows | ENV_Win03_SillLining | 8 | 6 | 12 | X -4.5175..-4.25; Y 0.204..1.306; Z 0.85..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_SillNose | ENV_Windows | ENV_Win03_SillNose | 8 | 6 | 12 | X -4.25..-4.175; Y 0.12..1.39; Z 0.838..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Transom_1L | ENV_Windows | ENV_Win03_Transom_1L | 8 | 6 | 12 | X -4.595..-4.525; Y 0.274..0.729; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Transom_1R | ENV_Windows | ENV_Win03_Transom_1R | 8 | 6 | 12 | X -4.595..-4.525; Y 0.781..1.236; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Transom_2L | ENV_Windows | ENV_Win03_Transom_2L | 8 | 6 | 12 | X -4.595..-4.525; Y 0.274..0.729; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win03_Transom_2R | ENV_Windows | ENV_Win03_Transom_2R | 8 | 6 | 12 | X -4.595..-4.525; Y 0.781..1.236; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Casing_Head | ENV_Windows | ENV_Win04_Casing_Head | 8 | 6 | 12 | X -4.25..-4.232; Y 1.615..2.915; Z 2.95..3.025 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Casing_L | ENV_Windows | ENV_Win04_Casing_L | 8 | 6 | 12 | X -4.25..-4.232; Y 1.615..1.69; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_Casing_R | ENV_Windows | ENV_Win04_Casing_R | 8 | 6 | 12 | X -4.25..-4.232; Y 2.84..2.915; Z 0.874..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_Frame_Bottom | ENV_Windows | ENV_Win04_Frame_Bottom | 8 | 6 | 12 | X -4.6025..-4.5175; Y 1.784..2.746; Z 0.874..0.944 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Frame_L | ENV_Windows | ENV_Win04_Frame_L | 8 | 6 | 12 | X -4.6025..-4.5175; Y 1.714..1.784; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_Frame_R | ENV_Windows | ENV_Win04_Frame_R | 8 | 6 | 12 | X -4.6025..-4.5175; Y 2.746..2.816; Z 0.874..2.926 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_Frame_Top | ENV_Windows | ENV_Win04_Frame_Top | 8 | 6 | 12 | X -4.6025..-4.5175; Y 1.784..2.746; Z 2.856..2.926 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Glass | ENV_Windows | ENV_Win04_Glass | 8 | 6 | 12 | X -4.562..-4.558; Y 1.774..2.756; Z 0.934..2.866 | M_ENV_Glass_Window |  |
| ENV_Win04_HeadLining | ENV_Windows | ENV_Win04_HeadLining | 8 | 6 | 12 | X -4.5175..-4.25; Y 1.714..2.816; Z 2.926..2.95 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_JambL | ENV_Windows | ENV_Win04_JambL | 8 | 6 | 12 | X -4.5175..-4.25; Y 1.69..1.714; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_JambR | ENV_Windows | ENV_Win04_JambR | 8 | 6 | 12 | X -4.5175..-4.25; Y 2.816..2.84; Z 0.85..2.95 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_Mullion_V | ENV_Windows | ENV_Win04_Mullion_V | 8 | 6 | 12 | X -4.595..-4.525; Y 2.239..2.291; Z 0.944..2.856 | M_ENV_OakWindow_Z | BEVEL |
| ENV_Win04_SillLining | ENV_Windows | ENV_Win04_SillLining | 8 | 6 | 12 | X -4.5175..-4.25; Y 1.714..2.816; Z 0.85..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_SillNose | ENV_Windows | ENV_Win04_SillNose | 8 | 6 | 12 | X -4.25..-4.175; Y 1.63..2.9; Z 0.838..0.874 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Transom_1L | ENV_Windows | ENV_Win04_Transom_1L | 8 | 6 | 12 | X -4.595..-4.525; Y 1.784..2.239; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Transom_1R | ENV_Windows | ENV_Win04_Transom_1R | 8 | 6 | 12 | X -4.595..-4.525; Y 2.291..2.746; Z 1.55733..1.60533 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Transom_2L | ENV_Windows | ENV_Win04_Transom_2L | 8 | 6 | 12 | X -4.595..-4.525; Y 1.784..2.239; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| ENV_Win04_Transom_2R | ENV_Windows | ENV_Win04_Transom_2R | 8 | 6 | 12 | X -4.595..-4.525; Y 2.291..2.746; Z 2.19467..2.24267 | M_ENV_OakWindow_Y | BEVEL |
| SM_AC_Unit | Classroom_Details | SM_AC_Unit_mesh | 296 | 268 | 480 | X 4.01716..4.25; Y -3.2..-2.48; Z 0.0..0.65775 | M_Plastic_LightGray, M_Plastic_Dark, M_LED_Green, M_Plastic_OffWhite, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_Baseboard_Trim_01 | Classroom_Details | SM_Baseboard_Trim_01_mesh | 8 | 6 | 12 | X -4.25..-4.228; Y -2.84..-1.69; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL, WEIGHTED_NORMAL |
| SM_Baseboard_Trim_02 | Classroom_Details | SM_Baseboard_Trim_02_mesh | 8 | 6 | 12 | X -4.25..-4.228; Y -1.33..-0.18; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL, WEIGHTED_NORMAL |
| SM_Baseboard_Trim_03 | Classroom_Details | SM_Baseboard_Trim_03_mesh | 8 | 6 | 12 | X -4.25..-4.228; Y 0.18..1.33; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL, WEIGHTED_NORMAL |
| SM_Baseboard_Trim_04 | Classroom_Details | SM_Baseboard_Trim_04_mesh | 8 | 6 | 12 | X -4.25..-4.228; Y 1.69..2.84; Z 0.0..0.13 | M_ENV_OakBeam_Y | BEVEL, WEIGHTED_NORMAL |
| SM_Bookcase_BackWall | SD_BackWallBookcase | SM_Bookcase_BackWall_mesh | 576 | 534 | 1044 | X -4.104..-2.496; Y -3.223..-2.8585; Z 0.0..2.135 | M_Hero_TeacherDesk_Walnut, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| SM_Bookcase_BackWall_Books | SD_BackWallBookcase | SM_Bookcase_BackWall_Books_mesh | 4752 | 3564 | 7128 | X -4.033..-2.57909; Y -3.13456..-2.929; Z 0.705..2.04538 | M_SD_Textbook_Teal, M_Book_Pages, M_Book_Label_Barclay, M_SD_Brass, M_Book_Rust, M_Book_Label_Puvill, M_SD_Notebook_Blue, M_SD_Notebook_Green, M_Book_Label_Marbled, M_Book_Plum, M_SD_Textbook_Burgundy, M_Book_Cream, M_Book_Slate, M_Book_Label_Petzman, M_SD_Notebook_Red, M_SD_Textbook_Ochre |  |
| SM_Chair_Hero | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -2.145..-1.755; Y 0.6454..1.085; Z 0.0..0.86527 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot | BEVEL, WEIGHTED_NORMAL |
| SM_Chair_R1C2 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -0.85124..-0.45273; Y 0.62139..1.06887; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R1C3 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 0.46751..0.8765; Y 0.62101..1.07771; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R1C4 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 1.72604..2.13075; Y 0.569..1.02193; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R2C1 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -2.13298..-1.73411; Y -0.61786..-0.17006; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R2C2 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -0.8322..-0.43864; Y -0.62636..-0.18326; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R2C3 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 0.4647..0.85958; Y -0.65534..-0.21106; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R2C4 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 1.74535..2.15675; Y -0.6726..-0.21379; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R3C1 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -2.17045..-1.75575; Y -1.90397..-1.44228; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R3C2 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -0.86475..-0.46495; Y -1.93049..-1.48187; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R3C3 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 0.45841..0.86852; Y -1.93223..-1.47454; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R3C4 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 1.72997..2.12697; Y -1.87805..-1.4319; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R4C1 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -2.14161..-1.74697; Y -3.15302..-2.70896; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R4C2 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X -0.82698..-0.42314; Y -3.1112..-2.65902; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R4C3 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 0.43348..0.82406; Y -3.13757..-2.6971; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Chair_R4C4 | Hero_StudentDesks | SM_Chair_Hero | 1056 | 980 | 2024 | X 1.7565..2.16275; Y -3.18179..-2.72749; Z 0.0..0.86575 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_CoatHooks | Classroom_Details | SM_CoatHooks_mesh | 2046 | 2332 | 3984 | X 2.38..3.32; Y -3.25..-3.17721; Z 1.6591..1.7905 | M_ENV_OakBeam_X, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_CoffeeMug | TeacherDesk_Props | SM_CoffeeMug_mesh | 656 | 740 | 1300 | X -2.762..-2.6409; Y 1.998..2.082; Z 0.755..0.8525 | M_TeacherDesk_MugCeramic, M_TeacherDesk_Coffee | WEIGHTED_NORMAL |
| SM_DeskFigurine | TeacherDesk_Props | SM_DeskFigurine_mesh | 474 | 528 | 936 | X -2.8995..-2.8205; Y 2.0855..2.1645; Z 0.755..0.84449 | M_Desk_Wood, M_Book_Rust, M_SD_Notebook_Green | WEIGHTED_NORMAL |
| SM_Desk_Hero | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -2.27..-1.63; Y 1.17..1.63; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot | BEVEL, WEIGHTED_NORMAL |
| SM_Desk_R1C2 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -0.99768..-0.34548; Y 1.13788..1.61501; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R1C3 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 0.30101..0.9427; Y 1.13934..1.60169; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R1C4 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 1.6509..2.29911; Y 1.16176..1.63326; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R2C1 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -2.27314..-1.62102; Y -0.062..0.41501; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R2C2 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -0.95974..-0.31738; Y -0.10576..0.35754; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R2C3 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 0.30644..0.95012; Y -0.06439..0.40073; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R2C4 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 1.61521..2.26337; Y -0.05891..0.41252; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R3C1 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -2.29069..-1.64858; Y -1.33943..-0.8765; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R3C2 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -0.95742..-0.30529; Y -1.34737..-0.87032; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R3C3 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 0.34626..0.99913; Y -1.34656..-0.86848; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R3C4 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 1.62206..2.2631; Y -1.31193..-0.85048; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R4C1 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -2.28473..-1.63473; Y -2.56447..-2.09045; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R4C2 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X -0.96567..-0.32232; Y -2.56195..-2.09727; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R4C3 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 0.32722..0.97756; Y -2.59335..-2.11884; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_Desk_R4C4 | Hero_StudentDesks | SM_Desk_Hero | 1120 | 1018 | 2140 | X 1.65005..2.29792; Y -2.58289..-2.11189; Z 0.0..0.76 | M_Hero_Desk_Wood_Oak, M_Hero_Steel_Painted, M_Hero_Rubber_Foot |  |
| SM_DoorCorner_Basketball | SD_DoorCorner | SM_DoorCorner_Basketball_mesh | 1382 | 1408 | 2760 | X 3.38..3.62; Y 2.7..2.94; Z 0.0..0.24 | M_Door_Basketball, M_SD_Graphite |  |
| SM_DustMotes | 05_Atmosphere | SM_DustMotes_mesh | 6720 | 11200 | 11200 | X -4.04892..2.41352; Y -2.63127..3.04313; Z 0.24979..2.72962 | M_Atmo_DustMote |  |
| SM_FireExtinguisher | Classroom_Details | SM_FireExtinguisher_mesh | 1754 | 1872 | 3452 | X 3.97659..4.11018; Y 3.08691..3.25; Z 0.7..1.20695 | M_Metal_Red, M_Desk_Steel, M_Plastic_Dark, M_Plastic_OffWhite, M_FireExtinguisher_Label | BEVEL, WEIGHTED_NORMAL |
| SM_LightSwitch | Classroom_Details | SM_LightSwitch_mesh | 180 | 154 | 332 | X 4.23136..4.25; Y 1.1625..1.2375; Z 1.14..1.26 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_Notebook_01 | TeacherDesk_Props | SM_Notebook_01_mesh | 1340 | 1320 | 2640 | X -3.54841..-3.353; Y 1.9646..2.2054; Z 0.755..0.77017 | M_TeacherDesk_NotebookCover, M_Paper_Matte, M_SD_Notebook_Spine, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_PenCup | TeacherDesk_Props | SM_PenCup_mesh | 682 | 720 | 1360 | X -2.77032..-2.68968; Y 2.35968..2.44032; Z 0.755..0.855 | M_Desk_Steel, M_SD_Brass | BEVEL, WEIGHTED_NORMAL |
| SM_PenCup_Pen_01 | TeacherDesk_Props | SM_PenCup_Pen_01_mesh | 222 | 282 | 420 | X -2.75119..-2.67941; Y 2.41177..2.42023; Z 0.7592..0.89402 | M_Desk_Steel, M_SD_Notebook_Blue | WEIGHTED_NORMAL |
| SM_PenCup_Pen_02 | TeacherDesk_Props | SM_PenCup_Pen_02_mesh | 222 | 282 | 420 | X -2.75132..-2.68396; Y 2.37986..2.38814; Z 0.7592..0.88496 | M_Desk_Steel, M_SD_Notebook_Red | WEIGHTED_NORMAL |
| SM_PenCup_Pencil_03 | TeacherDesk_Props | SM_PenCup_Pencil_03_mesh | 344 | 396 | 668 | X -2.75842..-2.6611; Y 2.39591..2.40409; Z 0.75838..0.91363 | M_SD_Eraser_Pink, M_Desk_Steel, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_Pen_Loose | TeacherDesk_Props | SM_Pen_Loose_mesh | 440 | 530 | 848 | X -3.30242..-3.24042; Y 2.04561..2.17344; Z 0.755..0.7681 | M_SD_Notebook_Blue, M_SD_Brass, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_Pencil_Loose | TeacherDesk_Props | SM_Pencil_Loose_mesh | 344 | 396 | 668 | X -3.13621..-3.0865; Y 1.99217..2.16766; Z 0.75505..0.76345 | M_SD_Eraser_Pink, M_Desk_Steel, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_AtomModel | FrontWall_ScienceArt | SM_Poster_AtomModel_mesh | 44 | 39 | 78 | X 2.2494..2.93273; Y 3.209..3.25; Z 1.35..2.32 | M_Frame_Wood, M_Poster_AtomModel | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_EinsteinQuote | SD_BackWallQuote | SM_Poster_EinsteinQuote_mesh | 44 | 39 | 78 | X -0.40973..0.40973; Y -3.25..-3.208; Z 1.165..2.335 | M_Frame_Wood, M_Poster_EinsteinQuote | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_PeriodicTable | FrontWall_ScienceArt | SM_Poster_PeriodicTable_mesh | 44 | 39 | 78 | X -4.14991..-3.12563; Y 3.209..3.25; Z 1.67..2.42 | M_Frame_Wood, M_Poster_PeriodicTable | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_Planets | FrontWall_ScienceArt | SM_Poster_Planets_mesh | 44 | 39 | 78 | X -2.98563..-1.98509; Y 3.209..3.25; Z 1.67..2.42 | M_Frame_Wood, M_Poster_Planets | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_VolcanoDiagram | FrontWall_ScienceArt | SM_Poster_VolcanoDiagram_mesh | 44 | 39 | 78 | X 3.09273..3.8856; Y 3.209..3.25; Z 1.35..2.32 | M_Frame_Wood, M_Poster_VolcanoDiagram | BEVEL, WEIGHTED_NORMAL |
| SM_Poster_WorldMap | SD_RightWallMap | SM_Poster_WorldMap_mesh | 44 | 39 | 78 | X 4.208..4.25; Y -0.15..1.11; Z 1.24293..2.25707 | M_Frame_Wood, M_Poster_WorldMap | BEVEL, WEIGHTED_NORMAL |
| SM_PowerStrip_Cable | Classroom_Details | SM_PowerStrip_Cable_mesh | 3728 | 3716 | 7352 | X -2.56383..-2.2; Y 3.0945..3.2395; Z 0.0..0.3435 | M_Plastic_OffWhite, M_Plastic_Dark, M_LED_Green | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_Pink_01 | SD_Chalk | SM_SD_Chalk_Pink_01_mesh | 66 | 80 | 128 | X -0.22999..-0.17001; Y 3.12772..3.14228; Z 0.935..0.948 | M_SD_Chalk_Pink | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_Pink_02 | SD_Chalk | SM_SD_Chalk_Pink_02_mesh | 66 | 80 | 128 | X 1.42402..1.47598; Y 3.13046..3.14554; Z 0.935..0.948 | M_SD_Chalk_Pink | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_White_01 | SD_Chalk | SM_SD_Chalk_White_01_mesh | 66 | 80 | 128 | X -1.48749..-1.41251; Y 3.12857..3.14343; Z 0.935..0.948 | M_ENV_Chalk_White | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_White_02 | SD_Chalk | SM_SD_Chalk_White_02_mesh | 66 | 80 | 128 | X 0.01101..0.08899; Y 3.12673..3.14127; Z 0.935..0.948 | M_ENV_Chalk_White | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_White_03 | SD_Chalk | SM_SD_Chalk_White_03_mesh | 66 | 80 | 128 | X 1.01003..1.08997; Y 3.13105..3.14695; Z 0.935..0.948 | M_ENV_Chalk_White | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_Yellow_01 | SD_Chalk | SM_SD_Chalk_Yellow_01_mesh | 66 | 80 | 128 | X -1.08498..-1.01502; Y 3.12935..3.14465; Z 0.935..0.948 | M_ENV_Chalk_Yellow | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Chalk_Yellow_02 | SD_Chalk | SM_SD_Chalk_Yellow_02_mesh | 66 | 80 | 128 | X 0.17601..0.22399; Y 3.12581..3.14019; Z 0.935..0.948 | M_ENV_Chalk_Yellow | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Clock | SD_WallClock | SM_SD_Clock_mesh | 1524 | 1541 | 2784 | X -0.186..0.186; Y 3.1885..3.25; Z 2.654..3.026 | M_SD_Clock_Frame, M_SD_Brass, M_SD_Clock_Face, M_SD_Ink, M_SD_Accent_Red | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_01 | SD_Wastebasket | SM_SD_CrumpledPaper_01_mesh | 162 | 320 | 320 | X 2.90312..2.98673; Y 2.91706..2.98758; Z 0.0225..0.07962 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_02 | SD_Wastebasket | SM_SD_CrumpledPaper_02_mesh | 162 | 320 | 320 | X 2.85319..2.91871; Y 2.91882..2.99738; Z 0.01468..0.07783 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_03 | SD_Wastebasket | SM_SD_CrumpledPaper_03_mesh | 162 | 320 | 320 | X 2.88605..2.95222; Y 2.85581..2.93774; Z 0.01966..0.09179 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_04 | SD_Wastebasket | SM_SD_CrumpledPaper_04_mesh | 162 | 320 | 320 | X 2.9049..2.99306; Y 2.87787..2.94633; Z 0.07207..0.13695 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_05 | SD_Wastebasket | SM_SD_CrumpledPaper_05_mesh | 162 | 320 | 320 | X 2.85493..2.93893; Y 2.88095..2.95456; Z 0.07211..0.12859 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_06 | SD_Wastebasket | SM_SD_CrumpledPaper_06_mesh | 162 | 320 | 320 | X 2.86727..2.94773; Y 2.94074..3.0194; Z 0.0745..0.13031 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_07 | SD_Wastebasket | SM_SD_CrumpledPaper_07_mesh | 162 | 320 | 320 | X 2.90345..2.98335; Y 2.92511..2.98829; Z 0.11586..0.17745 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_08 | SD_Wastebasket | SM_SD_CrumpledPaper_08_mesh | 162 | 320 | 320 | X 2.85451..2.9293; Y 2.90362..2.99122; Z 0.11357..0.18089 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_CrumpledPaper_09 | SD_Wastebasket | SM_SD_CrumpledPaper_09_mesh | 162 | 320 | 320 | X 2.89653..2.96128; Y 2.86816..2.94316; Z 0.12055..0.18392 | M_SD_Paper_Crumpled | WEIGHTED_NORMAL |
| SM_SD_Notebook_01 | SD_Notebooks | SM_SD_Notebook_01_mesh | 40 | 30 | 60 | X -0.90643..-0.69916; Y 1.28733..1.5385; Z 0.76..0.775 | M_SD_Notebook_Blue, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_02 | SD_Notebooks | SM_SD_Notebook_02_mesh | 40 | 30 | 60 | X 1.99616..2.19232; Y 1.30749..1.55186; Z 0.76..0.775 | M_SD_Notebook_Green, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_03 | SD_Notebooks | SM_SD_Notebook_03_mesh | 40 | 30 | 60 | X -1.93884..-1.75475; Y 0.04094..0.27745; Z 0.76..0.775 | M_SD_Notebook_Green, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_04 | SD_Notebooks | SM_SD_Notebook_04_mesh | 40 | 30 | 60 | X 1.70073..1.91538; Y 0.10676..0.36216; Z 0.76..0.775 | M_SD_Notebook_Red, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_05 | SD_Notebooks | SM_SD_Notebook_05_mesh | 40 | 30 | 60 | X -0.62926..-0.435; Y -1.20775..-0.96458; Z 0.76..0.775 | M_SD_Notebook_Blue, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_06 | SD_Notebooks | SM_SD_Notebook_06_mesh | 40 | 30 | 60 | X -2.07382..-1.88695; Y -2.42709..-2.18872; Z 0.76..0.775 | M_SD_Notebook_Green, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_07 | SD_Notebooks | SM_SD_Notebook_07_mesh | 40 | 30 | 60 | X -0.70965..-0.51832; Y -2.48003..-2.23874; Z 0.76..0.775 | M_SD_Notebook_Blue, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_08 | SD_Notebooks | SM_SD_Notebook_08_mesh | 40 | 30 | 60 | X 0.65676..0.84846; Y -2.45915..-2.21762; Z 0.76..0.775 | M_SD_Notebook_Red, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Notebook_09 | SD_Notebooks | SM_SD_Notebook_09_mesh | 40 | 30 | 60 | X -3.62415..-3.37585; Y 2.29896..2.50142; Z 0.762..0.777 | M_SD_Notebook_Red, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_01 | SD_Pencils | SM_SD_Pencil_01_mesh | 344 | 396 | 668 | X -0.59433..-0.4239; Y 1.2491..1.31498; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_02 | SD_Pencils | SM_SD_Pencil_02_mesh | 344 | 396 | 668 | X 0.51203..0.69304; Y 1.17561..1.19402; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_03 | SD_Pencils | SM_SD_Pencil_03_mesh | 344 | 396 | 668 | X 1.75924..1.80884; Y 1.28623..1.46175; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_04 | SD_Pencils | SM_SD_Pencil_04_mesh | 344 | 396 | 668 | X -0.76687..-0.61166; Y 0.13794..0.23522; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_05 | SD_Pencils | SM_SD_Pencil_05_mesh | 344 | 396 | 668 | X 0.53914..0.72047; Y -0.02839..-0.01429; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_06 | SD_Pencils | SM_SD_Pencil_06_mesh | 344 | 396 | 668 | X 2.03456..2.18596; Y 0.04916..0.15236; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_07 | SD_Pencils | SM_SD_Pencil_07_mesh | 344 | 396 | 668 | X -0.84628..-0.8162; Y -1.25397..-1.07444; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_08 | SD_Pencils | SM_SD_Pencil_08_mesh | 344 | 396 | 668 | X 0.61754..0.79867; Y -1.3056..-1.28869; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_09 | SD_Pencils | SM_SD_Pencil_09_mesh | 344 | 396 | 668 | X 1.86165..2.04268; Y -1.27471..-1.25652; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_10 | SD_Pencils | SM_SD_Pencil_10_mesh | 344 | 396 | 668 | X -0.87721..-0.81387; Y -2.37692..-2.20557; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_11 | SD_Pencils | SM_SD_Pencil_11_mesh | 344 | 396 | 668 | X 0.41717..0.44411; Y -2.47107..-2.29105; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_12 | SD_Pencils | SM_SD_Pencil_12_mesh | 344 | 396 | 668 | X 2.00676..2.17431; Y -2.56989..-2.49665; Z 0.76005..0.76845 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pencil_13 | SD_Pencils | SM_SD_Pencil_13_mesh | 344 | 396 | 668 | X -3.21883..-3.04123; Y 2.31829..2.35901; Z 0.76205..0.77045 | M_SD_Eraser_Pink, M_SD_Brass, M_SD_Pencil_Paint, M_SD_Pencil_Wood, M_SD_Graphite | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Pendant_01 | SD_PendantLights | SM_SD_Pendant_01_mesh | 1766 | 1916 | 3512 | X -2.093..-1.707; Y -1.493..-1.107; Z 2.14..2.96 | M_SD_Brass, M_SD_Cord, M_SD_Pendant_Enamel, M_SD_Pendant_Reflector, M_SD_Bulb_Emissive | WEIGHTED_NORMAL |
| SM_SD_Pendant_02 | SD_PendantLights | SM_SD_Pendant_01_mesh | 1766 | 1916 | 3512 | X -2.293..-1.907; Y -0.193..0.193; Z 2.14..2.96 | M_SD_Brass, M_SD_Cord, M_SD_Pendant_Enamel, M_SD_Pendant_Reflector, M_SD_Bulb_Emissive | WEIGHTED_NORMAL |
| SM_SD_Pendant_03 | SD_PendantLights | SM_SD_Pendant_01_mesh | 1766 | 1916 | 3512 | X 2.207..2.593; Y 1.107..1.493; Z 2.14..2.96 | M_SD_Brass, M_SD_Cord, M_SD_Pendant_Enamel, M_SD_Pendant_Reflector, M_SD_Bulb_Emissive | WEIGHTED_NORMAL |
| SM_SD_Textbook_01 | SD_Textbooks | SM_SD_Textbook_01_mesh | 64 | 48 | 96 | X 0.4561..0.7876; Y 1.24052..1.5005; Z 0.76..0.7747 | M_SD_Textbook_Teal, M_SD_Paper_Cream, M_SD_Notebook_Spine, M_SD_OpenNotebook_Pages | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Textbook_02 | SD_Textbooks | SM_SD_Textbook_02_mesh | 64 | 48 | 96 | X 0.47797..0.81826; Y 0.05187..0.32479; Z 0.76..0.7747 | M_SD_Textbook_Ochre, M_SD_Paper_Cream, M_SD_Notebook_Spine, M_SD_OpenNotebook_Pages | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Textbook_03 | SD_Textbooks | SM_SD_Textbook_03_mesh | 64 | 48 | 96 | X 0.4927..0.83269; Y -1.24404..-0.97156; Z 0.76..0.7747 | M_SD_Textbook_Burgundy, M_SD_Paper_Cream, M_SD_Notebook_Spine, M_SD_OpenNotebook_Pages | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Textbook_04 | SD_Textbooks | SM_SD_Textbook_04_mesh | 64 | 48 | 96 | X 1.76845..2.09676; Y -1.19887..-0.94349; Z 0.76..0.7747 | M_SD_Textbook_Teal, M_SD_Paper_Cream, M_SD_Notebook_Spine, M_SD_OpenNotebook_Pages | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Textbook_05 | SD_Textbooks | SM_SD_Textbook_05_mesh | 64 | 48 | 96 | X 1.80803..2.14028; Y -2.46792..-2.20686; Z 0.76..0.7747 | M_SD_Textbook_Ochre, M_SD_Paper_Cream, M_SD_Notebook_Spine, M_SD_OpenNotebook_Pages | BEVEL, WEIGHTED_NORMAL |
| SM_SD_Wastebasket_01 | SD_Wastebasket | SM_SD_Wastebasket_01_mesh | 1234 | 1280 | 2464 | X 2.7599..3.0801; Y 2.7799..3.1001; Z 0.0..0.33928 | M_SD_Wastebasket_Steel | WEIGHTED_NORMAL |
| SM_Solar_Cords | SD_HangingSolarSystem | SM_Solar_Cords_mesh | 200 | 124 | 352 | X -0.2515..2.2115; Y -0.74145..-0.45857; Z 2.21763..3.18 | M_Solar_Cord |  |
| SM_Solar_Earth | SD_HangingSolarSystem | SM_Solar_Earth_mesh | 781 | 800 | 1520 | X 0.425..0.535; Y -0.57489..-0.46511; Z 2.32511..2.43489 | M_Solar_Earth |  |
| SM_Solar_Frame | SD_HangingSolarSystem | SM_Solar_Frame_mesh | 572 | 474 | 1108 | X -0.489..2.419; Y -0.646..-0.554; Z 2.761..3.2 | M_Hero_Brass_Hardware |  |
| SM_Solar_Jupiter | SD_HangingSolarSystem | SM_Solar_Jupiter_mesh | 1129 | 1152 | 2208 | X 0.94..1.2; Y -0.62981..-0.37019; Z 2.21019..2.46981 | M_Solar_Jupiter |  |
| SM_Solar_Mars | SD_HangingSolarSystem | SM_Solar_Mars_mesh | 497 | 512 | 960 | X 0.69..0.77; Y -0.73996..-0.66004; Z 2.17004..2.24996 | M_Solar_Mars |  |
| SM_Solar_Mercury | SD_HangingSolarSystem | SM_Solar_Mercury_mesh | 379 | 392 | 728 | X -0.012..0.052; Y -0.492..-0.428; Z 2.268..2.332 | M_Solar_Mercury |  |
| SM_Solar_Moon | SD_HangingSolarSystem | SM_Solar_Moon_mesh | 277 | 288 | 528 | X 0.58..0.61; Y -0.5749..-0.5451; Z 2.3651..2.3949 | M_Solar_Moon |  |
| SM_Solar_Neptune | SD_HangingSolarSystem | SM_Solar_Neptune_mesh | 781 | 800 | 1520 | X 2.138..2.282; Y -0.75198..-0.60802; Z 2.13802..2.28198 | M_Solar_Neptune |  |
| SM_Solar_Saturn | SD_HangingSolarSystem | SM_Solar_Saturn_mesh | 947 | 968 | 1848 | X 1.392..1.608; Y -0.78792..-0.57208; Z 2.01208..2.22792 | M_Solar_Saturn |  |
| SM_Solar_SaturnRing | SD_HangingSolarSystem | SM_Solar_SaturnRing_mesh | 160 | 80 | 160 | X 1.28719..1.71281; Y -0.87422..-0.48578; Z 2.0233..2.2167 | M_Solar_SaturnRing |  |
| SM_Solar_Sun | SD_HangingSolarSystem | SM_Solar_Sun_mesh | 781 | 800 | 1520 | X -0.44..-0.06; Y -0.78991..-0.41009; Z 2.24009..2.61991 | M_Solar_Sun |  |
| SM_Solar_Uranus | SD_HangingSolarSystem | SM_Solar_Uranus_mesh | 781 | 800 | 1520 | X 1.795..1.945; Y -0.57498..-0.42502; Z 2.30502..2.45498 | M_Solar_Uranus |  |
| SM_Solar_Venus | SD_HangingSolarSystem | SM_Solar_Venus_mesh | 497 | 512 | 960 | X 0.18..0.28; Y -0.78995..-0.69005; Z 2.12005..2.21995 | M_Solar_Venus |  |
| SM_StickyNotes | TeacherDesk_Props | SM_StickyNotes_mesh | 16 | 12 | 24 | X -2.96192..-2.87621; Y 1.94126..2.02698; Z 0.755..0.7639 | M_TeacherDesk_Sticky | BEVEL, WEIGHTED_NORMAL |
| SM_Sunglasses_Frame | TeacherDesk_Props | SM_Sunglasses_Frame_mesh | 308 | 294 | 588 | X -3.19412..-3.0456; Y 2.45634..2.52878; Z 0.762..0.7685 | M_TeacherDesk_SunglassFrame, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_Sunglasses_Lens | TeacherDesk_Props | SM_Sunglasses_Lens_mesh | 96 | 52 | 184 | X -3.18454..-3.05546; Y 2.47535..2.52465; Z 0.762..0.7641 | M_TeacherDesk_SunglassLens | BEVEL, WEIGHTED_NORMAL |
| SM_TeacherBook_01 | TeacherDesk_Props | SM_TeacherBook_01_mesh | 80 | 24 | 48 | X -4.0711..-3.8389; Y 2.22459..2.49541; Z 0.755..0.78118 | M_TeacherBook_01, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_TeacherBook_02 | TeacherDesk_Props | SM_TeacherBook_02_mesh | 80 | 24 | 48 | X -4.0161..-3.7839; Y 1.93959..2.21041; Z 0.755..0.80975 | M_TeacherBook_02, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_TeacherBook_03 | TeacherDesk_Props | SM_TeacherBook_03_mesh | 80 | 24 | 48 | X -3.76489..-3.57511; Y 1.9442..2.1958; Z 0.755..0.78345 | M_TeacherBook_03, M_SD_Paper_Cream, M_SD_Notebook_Spine | BEVEL, WEIGHTED_NORMAL |
| SM_TeacherChair | Hero_TeacherDesk | SM_TeacherChair | 168 | 126 | 252 | X -3.8574..-3.30973; Y 2.60054..3.16448; Z 0.0..0.99834 | M_Hero_TeacherDesk_Walnut, M_Hero_TeacherDesk_Leather, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| SM_TeacherDesk | Hero_TeacherDesk | SM_TeacherDesk | 324 | 204 | 564 | X -4.1..-2.58; Y 1.92..2.64; Z 0.0..0.762 | M_Hero_TeacherDesk_Walnut, M_Hero_TeacherDesk_Leather, M_Hero_Brass_Hardware | BEVEL, WEIGHTED_NORMAL |
| SM_Volumetric_Domain | 05_Atmosphere | SM_Volumetric_Domain_mesh | 8 | 6 | 12 | X -4.22..4.22; Y -3.22..3.22; Z 0.03..3.17 | M_Atmo_Volumetric_Haze |  |
| SM_WallOutlet_Back_Left | Classroom_Details | SM_WallOutlet_Back_Left_mesh | 246 | 224 | 448 | X -1.435..-1.365; Y -3.25..-3.2389; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallOutlet_Back_Right | Classroom_Details | SM_WallOutlet_Back_Right_mesh | 246 | 224 | 448 | X 1.815..1.885; Y -3.25..-3.2389; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallOutlet_Front_Right | Classroom_Details | SM_WallOutlet_Front_Right_mesh | 246 | 224 | 448 | X 2.515..2.585; Y 3.2389..3.25; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallOutlet_Front_Teacher | Classroom_Details | SM_WallOutlet_Front_Teacher_mesh | 246 | 224 | 448 | X -2.395..-2.325; Y 3.2389..3.25; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallOutlet_Left_Window | Classroom_Details | SM_WallOutlet_Left_Window_mesh | 246 | 224 | 448 | X -4.25..-4.2389; Y 0.72..0.79; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallOutlet_Right_Back | Classroom_Details | SM_WallOutlet_Right_Back_mesh | 246 | 224 | 448 | X 4.2389..4.25; Y -1.585..-1.515; Z 0.293..0.407 | M_Plastic_OffWhite, M_Plastic_Dark, M_Desk_Steel | BEVEL, WEIGHTED_NORMAL |
| SM_WallShelf_RightWall | SD_RightWallShelves | SM_WallShelf_RightWall_mesh | 56 | 42 | 84 | X 4.01..4.25; Y -2.45..-0.35; Z 1.2..2.22 | M_ENV_OakWindow_Y | BEVEL, WEIGHTED_NORMAL |
| SM_WallShelf_RightWall_Books | SD_RightWallShelves | SM_WallShelf_RightWall_Books_mesh | 4784 | 3588 | 7176 | X 4.03076..4.246; Y -2.398..-0.40821; Z 1.3..2.50159 | M_SD_Notebook_Red, M_Book_Pages, M_Book_Label_Petzman, M_SD_Brass, M_Book_Slate, M_SD_Notebook_Green, M_SD_Textbook_Burgundy, M_Book_Plum, M_Book_Label_Marbled, M_SD_Textbook_Teal, M_Book_Label_Puvill, M_SD_Notebook_Blue, M_Book_Cream, M_Book_Label_Barclay, M_Book_Rust, M_SD_Textbook_Ochre |  |
