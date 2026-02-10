import os
import numpy as np
from tools import cargar_binvox_a_numpy

if __name__ == "__main__":
    folder = "bv_samples"  
    archivos = [f for f in os.listdir(folder) if f.endswith('.binvox')]
    
    for archivo in archivos:
        ruta = os.path.join(folder, archivo)
        
        try:
            print(f"Procesando: {archivo}")
            
            voxel_array = cargar_binvox_a_numpy(ruta)
            
            print(f"Array cargado. Shape: {voxel_array.shape}")
            print(f"Voxeles ocupados: {voxel_array.sum()}")
            
        except Exception as e:
            print(f"Error: {e}")
        
        print("-" * 30)