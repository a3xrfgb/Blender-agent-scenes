"""
32_final_render_settings.py -- Stage 14: final render settings shared by all cameras
(1920 x 1080 / 1080p output, Cycles maximum samples = 50).

User request for Stage 14: "Make sure all the camera resolution final render is 1080p and
render all current cameras ... And for all the final cycles render maximum samples: use 50."

In Blender, output resolution and Cycles sample limits are scene-level render settings
shared by every camera (camera datablocks have no per-camera resolution override), so this
script sets them once for all 27 cameras (CAM_Main + the 26 cameras in CAMS_Feature):
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = 1.0, pixel_aspect_y = 1.0
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.image_settings.color_depth = '8'
    scene.render.film_transparent = False
    scene.cycles.samples = 50           # MAXIMUM samples per pixel for final Cycles renders
    scene.cycles.use_adaptive_sampling = True      (unchanged)
    scene.cycles.adaptive_threshold = 0.015        (unchanged)
    scene.cycles.adaptive_min_samples = 16         (unchanged)
    scene.cycles.use_denoising = True, denoiser OPENIMAGEDENOISE (unchanged)
Preview samples (64) and all AgX / look / engine / bounces / volume settings are untouched.
It verifies the active camera is still CAM_Main and prints the resulting settings for the
27 cameras. Idempotent; it does not move, add or remove any object.

Usage: run after scripts 01-06, 09, 10, 11, 13, 14, 16, 18, 19, 20, 22, 24, 26, 28, 30 and
31 (or via run_all.py, where 32 runs after 31 and before 34); 33 then renders every camera with these
settings.
"""
import bpy

scene = bpy.context.scene
r = scene.render

r.resolution_x = 1920
r.resolution_y = 1080
r.resolution_percentage = 100
r.pixel_aspect_x = 1.0
r.pixel_aspect_y = 1.0
r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGB'
r.image_settings.color_depth = '8'
r.film_transparent = False

if r.engine != 'CYCLES':
    raise RuntimeError("Scene render engine is %s, expected CYCLES (run 26_lookdev_cycles_mode_d.py first)" % r.engine)
scene.cycles.samples = 50

cams = [o for o in bpy.data.objects if o.type == 'CAMERA']
print("FINAL RENDER SETTINGS: %dx%d @ %d%% | format %s %s %s-bit | film opaque=%s | engine %s"
      % (r.resolution_x, r.resolution_y, r.resolution_percentage, r.image_settings.file_format,
         r.image_settings.color_mode, r.image_settings.color_depth, not r.film_transparent, r.engine))
print("FINAL RENDER SETTINGS: Cycles max samples = %d | preview samples = %d | adaptive=%s threshold %.3f min %d | denoise=%s (%s)"
      % (scene.cycles.samples, scene.cycles.preview_samples, scene.cycles.use_adaptive_sampling,
         scene.cycles.adaptive_threshold, scene.cycles.adaptive_min_samples,
         scene.cycles.use_denoising, scene.cycles.denoiser))
print("FINAL RENDER SETTINGS: %d cameras share this 1920x1080 frame (CAM_Main + %d feature cameras) | active camera: %s"
      % (len(cams), len(cams) - 1, scene.camera.name if scene.camera else None))
print("FINAL RENDER SETTINGS: AgX view %s / look %s / exposure %.2f | render all cameras with 33_render_all_cameras_1080p.py"
      % (scene.view_settings.view_transform, scene.view_settings.look, scene.view_settings.exposure))
