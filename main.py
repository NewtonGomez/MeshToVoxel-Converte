import numpy as np
import csv
import os

GRID_SIZE = 128

def get_surface_matrix(voxel_matrix):

    padded = np.pad(voxel_matrix, 1, mode='constant', constant_values=0)
    
    neighbors_sum = (
        padded[:-2, 1:-1, 1:-1] + padded[2:, 1:-1, 1:-1] + # Eje X
        padded[1:-1, :-2, 1:-1] + padded[1:-1, 2:, 1:-1] + # Eje Y
        padded[1:-1, 1:-1, :-2] + padded[1:-1, 1:-1, 2:]   # Eje Z
    )
    
    surface = (voxel_matrix == 1) & (neighbors_sum < 6)
    
    return surface.astype(int)

def load_voxel_data(file_path, grid_size):
    try:
        with open(file_path, "r") as file:
            raw_data = np.loadtxt(file)
        return raw_data.reshape(grid_size, grid_size, grid_size)
    except Exception as e:
        print(f"Error cargando el archivo {file_path}: {e}")
        return None

def calculate_center_of_mass(voxel_matrix):
    mass = voxel_matrix.sum()
    if mass == 0: 
        return (0, 0, 0)
    
    indices = np.indices(voxel_matrix.shape)
    cx = (np.sum(indices[0] * voxel_matrix) / mass) + 0.5
    cy = (np.sum(indices[1] * voxel_matrix) / mass) + 0.5
    cz = (np.sum(indices[2] * voxel_matrix) / mass) + 0.5
    
    return cx, cy, cz

def calculate_rle_bits(flat_data):
    if len(flat_data) == 0: 
        return 0
    
    changes = np.where(flat_data[:-1] != flat_data[1:])[0] + 1
    num_runs = len(changes) + 1
    
    return num_runs * 16

def count_surface_voxels(voxel_matrix):
    padded = np.pad(voxel_matrix, 1, mode='constant')
    
    neighbor_sum = (
        np.roll(padded, 1, axis=0) + np.roll(padded, -1, axis=0) +
        np.roll(padded, 1, axis=1) + np.roll(padded, -1, axis=1) +
        np.roll(padded, 1, axis=2) + np.roll(padded, -1, axis=2)
    )
    
    neighbor_sum_cropped = neighbor_sum[1:-1, 1:-1, 1:-1]
    surface_mask = (voxel_matrix == 1) & (neighbor_sum_cropped < 6)
    
    return int(np.sum(surface_mask))

def save_statistics(output_path, stats):
    header = [
        "Object Name", 
        "Center of Mass", 
        "Total Voxels", 
        "Surface Voxels", 
        "Raw Bits", 
        "RLE Bits"
    ]
    
    row = [
        stats['name'],
        stats['com'],
        stats['total_voxels'],
        stats['surface_voxels'],
        stats['bits_raw'],
        stats['bits_rle']
    ]

    try:
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerow(row)
        print(f"CSV guardado en: {output_path}")
    except Exception as e:
        print(f"Error guardando el CSV: {e}")

if __name__ == "__main__":
    directory_path = "bintxt_samples/"
    if not os.path.exists(directory_path):
        print(f"Carpeta no econtrada: {directory_path}")
        pass
    
    for filename in os.listdir(directory_path):
        if not filename.endswith(".txt"):
            continue

        file_base_name = filename.split(".")[0]
        file_full_path = os.path.join(directory_path, filename)
        output_dir = os.path.dirname(file_full_path)

        print(f"Procesando: {file_base_name}")

        data = load_voxel_data(file_full_path, GRID_SIZE)
        if data is None:
            continue

        total_voxels = int(np.sum(data))

        surface_matrix = get_surface_matrix(data)
        surface_voxels_count = int(np.sum(surface_matrix)) 
        output_surface_filename = f"{file_base_name}_surface.txt"
        output_surface_path = os.path.join(output_dir, output_surface_filename)
    
        with open(output_surface_path, 'w') as f:
            for layer in surface_matrix:
                np.savetxt(f, layer, fmt='%d', delimiter=' ')
                f.write("\n")
                
        print(f"   -> Archivo de superficie guardado: {output_surface_filename}")

        com = calculate_center_of_mass(data)
        surface_voxels_count = count_surface_voxels(data)
        bits_raw = GRID_SIZE**3 
        bits_rle = calculate_rle_bits(data.flatten())

        stats = {
            'name': file_base_name,
            'com': com,
            'total_voxels': total_voxels,
            'surface_voxels': surface_voxels_count,
            'bits_raw': bits_raw,
            'bits_rle': bits_rle
        }

        csv_filename = f"report_final_{file_base_name}.csv"
        csv_path = os.path.join(output_dir, csv_filename)
        save_statistics(csv_path, stats)    