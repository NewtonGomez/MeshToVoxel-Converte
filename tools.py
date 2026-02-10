import os
import trimesh
import numpy as np

def cargar_binvox_a_numpy(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"No se encontró el archivo: {input_path}")
    mesh = trimesh.load(input_path, force='voxel')
    
    data_array = None

    if isinstance(mesh, trimesh.Scene):
        if len(mesh.geometry) == 0:
            raise ValueError("El archivo parece vacío o no contiene geometría válida.")
        primera_geometria = list(mesh.geometry.values())[0]
        data_array = primera_geometria.matrix
    else:
        data_array = mesh.matrix
    return np.array(data_array, dtype=bool)