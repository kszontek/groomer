import json
g=json.load(open('D:/gra/blender_wagon12/postacie/baza/mpfb/mesh_metadata/basemesh_vertex_groups.json')); print([k for k in g if not k.startswith('helper')][:200])
