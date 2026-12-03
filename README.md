# mapas-tavera

Proyecto para elaborar mapas con Python: procesamiento de datos vectoriales y ráster, clasificación temática y generación de mapas estáticos e interactivos.

## Mapas publicados

Los mapas interactivos se publican con GitHub Pages:

- [Principales ciudades del Perú por población](https://joaquinarriaga.github.io/mapas-tavera/mapas/ciudades_peru.html) — generado por `scripts/ejemplo_ciudades_peru.py`

![Principales ciudades del Perú por población](mapas/ciudades_peru.png)

## Estructura

```
mapas-tavera/
├── datos/            # Datos de entrada (no se versionan, ver .gitignore)
├── scripts/          # Código Python
├── mapas/            # Mapas generados (PNG, HTML, etc.)
├── requirements.txt  # Dependencias con versiones exactas
└── README.md
```

## Librerías principales

| Librería | Uso |
|---|---|
| [geopandas](https://geopandas.org/) | Datos vectoriales (shapefiles, GeoJSON, GeoPackage) |
| [rasterio](https://rasterio.readthedocs.io/) | Lectura y escritura de datos ráster |
| [rasterstats](https://pythonhosted.org/rasterstats/) | Estadísticas zonales de un ráster sobre polígonos |
| [mapclassify](https://pysal.org/mapclassify/) | Esquemas de clasificación para mapas temáticos |
| [matplotlib](https://matplotlib.org/) | Mapas estáticos |
| [folium](https://python-visualization.github.io/folium/) | Mapas web interactivos |

## Instalación

Requiere Python 3.13. En Windows (PowerShell):

```powershell
git clone https://github.com/JOAQUINARRIAGA/mapas-tavera.git
cd mapas-tavera
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS o Linux, reemplaza las dos líneas del entorno por:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

## Datos

La carpeta `datos/` no se sube a GitHub. Para ejecutar los scripts, coloca allí los archivos de entrada antes de correrlos.

## Uso

Con el entorno activado, ejecuta los scripts desde la raíz del proyecto:

```powershell
python scripts/nombre_del_script.py
```

Los resultados se guardan en `mapas/`.
