import bpy, sys, os
src, dst = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
bpy.ops.wm.obj_export(filepath=dst, export_materials=True, apply_modifiers=True)
