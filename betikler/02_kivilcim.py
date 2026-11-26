# Örnek 2 — Kıvılcım fıskiyesi: hız, yerçekimi ve ömür ilişkisi
# Blender 5.2 LTS · Scripting > Text Editor > Run Script
import bpy

# Yukarı bakan küçük yayıcı (fıskiye ağzı)
bpy.ops.mesh.primitive_circle_add(vertices=16, radius=0.1, fill_type='NGON', location=(0, 0, 0))
nozzle = bpy.context.active_object
nozzle.name = "Kivilcim_Yayici"

# Kıvılcım görünümü için ışık saçan malzemeli küçük küre
bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=4, radius=1, location=(0, 0, -20))
spark = bpy.context.active_object
spark.name = "Kivilcim"
mat = bpy.data.materials.new("Kivilcim_Isik")
nt = mat.node_tree
bsdf = nt.nodes.get("Principled BSDF")
bsdf.inputs["Emission Color"].default_value = (1.0, 0.45, 0.05, 1.0)
bsdf.inputs["Emission Strength"].default_value = 30.0
spark.data.materials.append(mat)

bpy.context.view_layer.objects.active = nozzle
mod = nozzle.modifiers.new("Kivilcim", type='PARTICLE_SYSTEM')
ps = mod.particle_system.settings
ps.name = "Kivilcim_Ayarlari"
ps.count = 1500
ps.frame_start = 1
ps.frame_end = 100           # 15 parçacık/kare
ps.lifetime = 48             # 2 s @ 24 fps
ps.lifetime_random = 0.5
ps.emit_from = 'FACE'
ps.normal_factor = 6.0       # 6 m/s yukarı -> tepe yüksekliği v²/2g ≈ 1.83 m
ps.factor_random = 2.0       # yanlara saçılma
ps.physics_type = 'NEWTON'
ps.effector_weights.gravity = 1.0
ps.damping = 0.0
ps.render_type = 'OBJECT'
ps.instance_object = spark
ps.particle_size = 0.015
ps.size_random = 0.6

v, g = ps.normal_factor, 9.81
print(f"Kuramsal tepe: {v*v/(2*g):.2f} m, tepeye varış: {v/g:.2f} s = {v/g*24:.1f} kare")
