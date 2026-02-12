# Voxelización y Análisis de Objetos 3D

## Descripción General

Este repositorio contiene un sistema de procesamiento de datos 3D diseñado para la conversión, voxelización y análisis de mallas volumétricas. El proyecto implementa un flujo de trabajo (pipeline) que transforma modelos en formatos estándar (**STL**, **PLY**) hacia representaciones binarias y de texto (**BNVX**, **BINTXT**), facilitando el análisis geométrico y computacional de objetos tridimensionales.

Es un trabajo académico para la materia **Nuevos Paradigmas Tecnológicos** del programa de Posgrado.

## Objetivos

- Automatizar la conversión de mallas 3D (STL/PLY) a representaciones de voxeles.
- Implementar un pipeline de procesamiento utilizando Python y Blender.
- Generar formatos de datos optimizados (BINTXT) para el análisis de momentos en 3D o entrenamiento de modelos.
- Organizar y categorizar muestras de superficies y volúmenes para experimentación académica.

## 📁 Estructura del Proyecto

```
├── main.py                    # Script principal que coordina el pipeline 3D
├── stl_2_bnvx.py              # Convertidor de mallas STL a formato de voxel binario (BNVX)
├── bnvx_2_bintxt.py           # Conversión de voxeles binarios a formato de texto procesable
├── voxel_pipeline.blend       # Archivo de Blender configurado para la generación de voxeles
├── .gitignore                 # Configuración de archivos excluidos de Git
├── README.md                  # Documentación del proyecto
├── surfaces/                  # Salidas de procesamiento de superficies
├── images/                    # Visualizaciones o renders de los modelos procesados
├── reports/                   # Reportes generados y documentación técnica
├── stl_samples/               # Modelos originales en formato STL
├── ply_samples/               # Modelos originales en formato PLY
├── bv_samples/                # Archivos intermedios de volumen binario
└── bintxt_samples/            # Archivos finales en formato de texto binario
```

## Módulos Principales

### `main.py`
El punto de entrada del sistema. Se encarga de:
1. Orquestar la lectura de archivos desde `stl_samples` o `ply_samples`.
2. Ejecutar las llamadas a los scripts de conversión.
3. Gestionar el flujo de salida hacia las carpetas de resultados.

### `stl_2_bnvx.py`
Este módulo realiza la transición del dominio de **mallas (surfaces)** al dominio de **volúmenes (voxels)**. Utiliza algoritmos de particionamiento espacial para determinar qué celdas del espacio están ocupadas por la geometría original.

### `bnvx_2_bintxt.py`
Transforma la representación binaria compacta en un formato de texto (`.txt`) estructurado. Esto permite que los datos sean fácilmente importables en entornos de análisis matemático (como NumPy o MATLAB) para el cálculo de momentos de imagen 3D o descriptores de forma.

### `voxel_pipeline.blend`
Archivo de soporte de Blender que contiene la configuración de la escena, modificadores de remesh o scripts internos de Python para la manipulación avanzada de la geometría antes de la exportación.

## Uso

### Requisitos
- **Python 3.x**
- **Blender** (instalado y accesible mediante línea de comandos para el pipeline)
- Librerías adicionales:
```bash
pip install numpy
```

### Ejecución
Para procesar los modelos de la carpeta de muestras y generar los archivos de texto finales:

```bash
python main.py
```

## Flujo de Trabajo (Pipeline)

1. **Input**: Se colocan archivos `.stl` o `.ply` en sus respectivas carpetas de `samples`.
2. **Voxelización**: El sistema procesa la malla para crear una rejilla de voxeles.
3. **Conversión Binaria**: Se genera un archivo `.bnvx` con la información volumétrica.
4. **Exportación**: Se traduce a `.bintxt` para facilitar la lectura humana y el análisis de datos.

## Licencia

Este proyecto está licenciado bajo la **MIT License** - ver el archivo [LICENSE](LICENSE) para más detalles.

---

**Autor**: Enrique Anel Gómez Linares  
**Institución**: Universidad Autónoma de Aguascalientes (UAA)  
**Programa**: MCCMA - Nuevos Paradigmas Tecnológicos  
**Semestre**: Segundo Semestre  
**Fecha**: Febrero 2026