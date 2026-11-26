# Örnek 1 — Temel yayıcı (Emitter): kar yağışı
# Blender 5.2 LTS · Scripting sekmesi > Text Editor > New > yapıştır > Run Script
# Sahnedeki mevcut nesnelere dokunmaz; yalnızca yeni nesneler ekler.
import bpy

# 1) Yayıcı düzlem: 10 m x 10 m, 6 m yükseklikte, normali aşağı bakıyor
bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 6))
emitter = bpy.context.active_object
emitter.name = "Kar_Yayici"
emitter.rotation_euler = (3.14159265, 0, 0)   # 180° çevir: normal -Z yönünde

# 2) Kar tanesi olarak kullanılacak küçük küre
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(0, 0, -20))
flake = bpy.context.active_object
flake.name = "Kar_Tanesi"

# 3) Parçacık sistemi
bpy.context.view_layer.objects.active = emitter
mod = emitter.modifiers.new("Kar", type='PARTICLE_SYSTEM')
ps = mod.particle_system.settings
ps.name = "Kar_Ayarlari"
ps.type = 'EMITTER'
ps.count = 2000              # toplam parçacık
ps.frame_start = 1
ps.frame_end = 200           # 2000 / 200 = 10 parçacık/kare
ps.lifetime = 120            # kare (24 fps'de 5 s)
ps.lifetime_random = 0.2
ps.emit_from = 'FACE'
ps.distribution = 'RAND'
ps.normal_factor = 0.5       # normal yönünde 0.5 m/s (aşağı)
ps.factor_random = 0.3       # her yöne rastgele en fazla 0.3 m/s
ps.physics_type = 'NEWTON'
ps.effector_weights.gravity = 0.05   # kar süzülür: yerçekiminin %5'i
ps.brownian_factor = 0.4     # rüzgârda savrulma etkisi
ps.damping = 0.02
ps.render_type = 'OBJECT'
ps.instance_object = flake
ps.particle_size = 0.03
ps.size_random = 0.5

bpy.context.scene.frame_end = 250
oran = ps.count / (ps.frame_end - ps.frame_start + 1)
print(f"Kar sistemi hazır: {ps.count} parçacık, ≈{oran:.0f} parçacık/kare")
