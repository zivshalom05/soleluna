import bpy, sys
src, dst = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
for o in bpy.data.objects:
    if o.type == 'MESH' and len(o.data.polygons) > 3000:
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = 0.3
bpy.ops.export_scene.gltf(filepath=dst, export_apply=True, export_format='GLB')
