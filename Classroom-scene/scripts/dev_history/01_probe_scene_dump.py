import bpy, json
s = bpy.context.scene
d = {
 "version": bpy.app.version_string,
 "scene": s.name,
 "objects": [o.name for o in bpy.data.objects],
 "collections": [(c.name, [o.name for o in c.objects]) for c in bpy.data.collections],
 "unit": s.unit_settings.system, "scale": s.unit_settings.scale_length,
 "engine": s.render.engine,
 "view_transform": s.view_settings.view_transform,
 "look": s.view_settings.look,
 "world": s.world.name if s.world else None,
}
print(json.dumps(d, indent=1))
