# Örnek 4 — Geometry Nodes Simulation Zone ile parçacık
# Her karede: ~18 yeni nokta doğar, hız += g·Δt, konum += hız·Δt, yaşı 2 s'yi geçen silinir.
# Blender 5.2 LTS · Scripting > Text Editor > Run Script
import bpy

bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.5, location=(-6, 0, 2))
obj = bpy.context.active_object
obj.name = "GN_Parcacik"

tree = bpy.data.node_groups.new("GN_Parcacik_Sim", 'GeometryNodeTree')
tree.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
tree.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
N, L = tree.nodes, tree.links

gin = N.new('NodeGroupInput');  gin.location = (-1200, 0)
gout = N.new('NodeGroupOutput'); gout.location = (900, 0)

sim_in = N.new('GeometryNodeSimulationInput');   sim_in.location = (-700, 0)
sim_out = N.new('GeometryNodeSimulationOutput'); sim_out.location = (500, 0)
sim_in.pair_with_output(sim_out)

# Doğum: küre yüzeyinde her karede ~18 nokta (seed = kare numarası)
dist = N.new('GeometryNodeDistributePointsOnFaces'); dist.location = (-950, -250)
dist.distribute_method = 'RANDOM'
scene_time = N.new('GeometryNodeInputSceneTime');    scene_time.location = (-1200, -350)
dens = N.new('ShaderNodeValue'); dens.location = (-1200, -200)
dens.outputs[0].default_value = 6.4   # ico-küre alanı ≈ 2.9 m² -> ~18 nokta/kare
L.new(gin.outputs[0], dist.inputs['Mesh'])
L.new(dens.outputs[0], dist.inputs['Density'])
L.new(scene_time.outputs['Frame'], dist.inputs['Seed'])

# Yeni noktalara başlangıç hızı = yüzey normali * 3 m/s, yaş = 0
vel0 = N.new('ShaderNodeVectorMath'); vel0.location = (-700, -350)
vel0.operation = 'SCALE'
vel0.inputs['Scale'].default_value = 3.0
L.new(dist.outputs['Normal'], vel0.inputs[0])
store_v0 = N.new('GeometryNodeStoreNamedAttribute'); store_v0.location = (-450, -250)
store_v0.data_type = 'FLOAT_VECTOR'; store_v0.domain = 'POINT'
store_v0.inputs['Name'].default_value = "hiz"
L.new(dist.outputs['Points'], store_v0.inputs['Geometry'])
L.new(vel0.outputs[0], store_v0.inputs['Value'])

# Zone içi: mevcut + yeni noktaları birleştir
join = N.new('GeometryNodeJoinGeometry'); join.location = (-250, 0)
L.new(sim_in.outputs['Geometry'], join.inputs[0])
L.new(store_v0.outputs[0], join.inputs[0])

# hız += (0,0,-9.81)·Δt
read_v = N.new('GeometryNodeInputNamedAttribute'); read_v.location = (-250, -300)
read_v.data_type = 'FLOAT_VECTOR'; read_v.inputs['Name'].default_value = "hiz"
grav = N.new('ShaderNodeVectorMath'); grav.location = (-50, -400)
grav.operation = 'SCALE'
grav.inputs[0].default_value = (0, 0, -9.81)
L.new(sim_in.outputs['Delta Time'], grav.inputs['Scale'])
v_new = N.new('ShaderNodeVectorMath'); v_new.location = (100, -300)
v_new.operation = 'ADD'
L.new(read_v.outputs['Attribute'], v_new.inputs[0])
L.new(grav.outputs[0], v_new.inputs[1])
store_v = N.new('GeometryNodeStoreNamedAttribute'); store_v.location = (0, 0)
store_v.data_type = 'FLOAT_VECTOR'; store_v.domain = 'POINT'
store_v.inputs['Name'].default_value = "hiz"
L.new(join.outputs[0], store_v.inputs['Geometry'])
L.new(v_new.outputs[0], store_v.inputs['Value'])

# konum += hız·Δt
dx = N.new('ShaderNodeVectorMath'); dx.location = (150, -150)
dx.operation = 'SCALE'
L.new(v_new.outputs[0], dx.inputs[0])
L.new(sim_in.outputs['Delta Time'], dx.inputs['Scale'])
setpos = N.new('GeometryNodeSetPosition'); setpos.location = (200, 0)
L.new(store_v.outputs[0], setpos.inputs['Geometry'])
L.new(dx.outputs[0], setpos.inputs['Offset'])

# yaş += Δt ; yaş > 2 s ise sil
read_age = N.new('GeometryNodeInputNamedAttribute'); read_age.location = (150, 250)
read_age.data_type = 'FLOAT'; read_age.inputs['Name'].default_value = "yas"
age_add = N.new('ShaderNodeMath'); age_add.location = (300, 250)
age_add.operation = 'ADD'
L.new(read_age.outputs['Attribute'], age_add.inputs[0])
L.new(sim_in.outputs['Delta Time'], age_add.inputs[1])
store_age = N.new('GeometryNodeStoreNamedAttribute'); store_age.location = (350, 0)
store_age.data_type = 'FLOAT'; store_age.domain = 'POINT'
store_age.inputs['Name'].default_value = "yas"
L.new(setpos.outputs[0], store_age.inputs['Geometry'])
L.new(age_add.outputs[0], store_age.inputs['Value'])
old = N.new('ShaderNodeMath'); old.location = (450, 250)
old.operation = 'GREATER_THAN'; old.inputs[1].default_value = 2.0
L.new(age_add.outputs[0], old.inputs[0])
delete = N.new('GeometryNodeDeleteGeometry'); delete.location = (450, 0)
delete.domain = 'POINT'
L.new(store_age.outputs[0], delete.inputs['Geometry'])
L.new(old.outputs[0], delete.inputs['Selection'])
L.new(delete.outputs[0], sim_out.inputs['Geometry'])

# Görselleştirme: noktalara 3 cm yarıçap ver, küreyle birleştir
radius = N.new('GeometryNodeSetPointRadius'); radius.location = (650, 0)
radius.inputs['Radius'].default_value = 0.03
L.new(sim_out.outputs['Geometry'], radius.inputs['Points'])
final = N.new('GeometryNodeJoinGeometry'); final.location = (800, 0)
L.new(gin.outputs[0], final.inputs[0])
L.new(radius.outputs[0], final.inputs[0])
L.new(final.outputs[0], gout.inputs[0])

mod = obj.modifiers.new("GN_Parcacik", 'NODES')
mod.node_group = tree
print("GN simülasyonu hazır. Oynatmak için Space, ya da Physics > Simulation Nodes > Bake.")
