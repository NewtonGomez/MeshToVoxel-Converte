import shutil
import subprocess
from os import listdir
from pathlib import Path

def procesar_voxel(input_path, destiny_path, resolution=128):
    input_path = Path(input_path)
    destiny_path = Path(destiny_path)
    
    destiny_path.mkdir(parents=True, exist_ok=True)
    command = ["./binvox", "-e", "-d", str(resolution), str(input_path)]
    
    print(f"🔨 Procesando: {input_path.name}...")
    
    try:
        subprocess.run(command, check=True, text=True)
        generated_file = input_path.with_suffix(".binvox")
        
        if generated_file.exists():
            final_path = destiny_path / generated_file.name
            shutil.move(str(generated_file), str(final_path))
            print(f"Guardado en: {final_path}")
        else:
            print("Error: No se encontró el archivo de salida esperado.")
            
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar binvox: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

output_path = "./bv_samples"
for sample in listdir("stl_samples"):
    procesar_voxel(f"stl_samples/{sample}", output_path, resolution=128)