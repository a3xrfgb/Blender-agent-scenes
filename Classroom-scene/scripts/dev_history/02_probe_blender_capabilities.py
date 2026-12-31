import bpy
s = bpy.context.scene
print("engines:", [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items])
print("view transforms:", [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items])
try:
    print("looks:", [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['look'].enum_items])
except Exception as e:
    print("looks err", e)
m = bpy.data.materials.new("probe"); m.use_nodes=True
p = next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
print("principled inputs:", [i.name for i in p.inputs])
print("mat attrs:", [a for a in dir(m) if 'blend' in a or 'refract' in a or 'render_method' in a or 'transparen' in a or 'shadow' in a])
for n in ['ShaderNodeMixRGB','ShaderNodeMix','ShaderNodeTexBrick','ShaderNodeTexWave','ShaderNodeTexNoise','ShaderNodeMapping','ShaderNodeTexCoord','ShaderNodeBump','ShaderNodeMapRange','ShaderNodeValToRGB','ShaderNodeSeparateXYZ','ShaderNodeTexGradient']:
    print(n, n in dir(bpy.types))
bpy.data.materials.remove(m)
print("light types:", [i.identifier for i in bpy.types.Light.bl_rna.properties['type'].enum_items])
