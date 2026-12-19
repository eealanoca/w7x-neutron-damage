"""Blender background export of the assembled BM1v meshes and per-layer travel."""
import bpy, numpy as np
from pathlib import Path
scene=bpy.context.scene
scene.frame_set(1)
dg=bpy.context.evaluated_depsgraph_get()
mats={'Pure tungsten':([.57,.615,.68],31.),'Fine-grain graphite':([.258,.269,.275],31.),'Flexible graphite foil':([.26,.23,.21],16.),'CuCrZr':([.81,.462,.262],0.),'Stainless steel':([.71,.737,.762],-14.),'Water':([.235,.462,.572],-14.)}
layers={}
for o in scene.objects:
    if o.type!='MESH' or o.hide_render:continue
    m=o.active_material.name
    print(o.name, m,flush=True)
    c,dist=next(v for k,v in mats.items() if m.startswith(k))
    evaluated=o.evaluated_get(dg)
    mesh=evaluated.to_mesh()
    mesh.calc_loop_triangles()
    transform=evaluated.matrix_world
    rot=transform.to_3x3().inverted().transposed()
    points=layers.setdefault(dist,[])
    for face in mesh.loop_triangles:
        for idx in face.loops:
            normal=rot@mesh.corner_normals[idx].vector
            pos=transform@mesh.vertices[mesh.loops[idx].vertex_index].co
            points.append([*pos,*normal.normalized(),*c])
    evaluated.to_mesh_clear()
np.savez_compressed('data/geometry/baffle.npz',**{str(int(k)):np.array(x,np.float32) for k,x in layers.items()})
print('Export complete',flush=True)
