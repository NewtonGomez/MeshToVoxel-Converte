import trimesh
import numpy as np
import sys
import os

def convertir_binvox_a_txt(ruta_archivo):
    if not os.path.exists(ruta_archivo):
        print(f"Error: El archivo '{ruta_archivo}' no existe.")
        return

    try:
        voxels = trimesh.load(ruta_archivo)
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return
    
    matrix_int = voxels.encoding.dense.astype(int)
    nombre_base = os.path.splitext(ruta_archivo)[0]
    nombre_base = nombre_base.split("/")[1]
    nombre_salida = f"bintxt_samples/{nombre_base}.txt"

    print(f"cant vox: {np.sum(matrix_int)}")

    try:
        with open(nombre_salida, 'w') as f:
            for slice_2d in matrix_int:
                np.savetxt(f, slice_2d, fmt='%d', delimiter=' ')
                f.write("\n") # Separador visual entre capas (Z-axis)
        
        print(f"Éxito: Archivo exportado como '{nombre_salida}'")
        print(f"Dimensiones: {matrix_int.shape}")
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")

if __name__ == "__main__":
    for sample in os.listdir("bv_samples"):
        convertir_binvox_a_txt(f"bv_samples/{sample}")
        break
