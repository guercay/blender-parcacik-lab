# Örnek 3 — Hair (saç) türü parçacıklarla çim
# Blender 5.2 LTS · Scripting > Text Editor > Run Script
import bpy

bpy.ops.mesh.primitive_plane_add(size=4, location=(6, 0, 0))
ground = bpy.context.active_object
ground.name = "Cim_Zemin"

bpy.context.view_layer.objects.active = ground
mod = ground.modifiers.new("Cim", type='PARTICLE_SYSTEM')
ps = mod.particle_system.settings
ps.name = "Cim_Ayarlari"
ps.type = 'HAIR'
ps.count = 1000              # ana (parent) tel
ps.hair_length = 0.25        # 25 cm
ps.emit_from = 'FACE'
ps.distribution = 'JIT'
ps.use_advanced_hair = True
ps.factor_random = 0.08      # tellerin yönünde rastgelelik
ps.child_type = 'INTERPOLATED'
ps.child_percent = 10        # görüntüde 1000 x 10 = 10 000 tel
ps.rendered_child_count = 30 # render'da 1000 x 30 = 30 000 tel
ps.kink = 'CURL'
ps.kink_amplitude = 0.01
ps.roughness_endpoint = 0.05
ps.display_step = 3

print("Çim:", ps.count, "ana tel,", ps.count * ps.rendered_child_count, "render teli")
