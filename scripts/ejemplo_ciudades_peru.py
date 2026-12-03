"""
Mapa de ejemplo: principales ciudades del Perú según su población.

No necesita archivos en datos/: los puntos se definen aquí mismo.
Genera dos mapas en mapas/:
  - ciudades_peru.png   mapa estático (matplotlib)
  - ciudades_peru.html  mapa interactivo (folium), se abre en el navegador

Uso (desde la raíz del proyecto, con el entorno activado):
    python scripts/ejemplo_ciudades_peru.py
"""

from pathlib import Path

import folium
import geopandas as gpd
import mapclassify
import matplotlib

matplotlib.use("Agg")  # solo guardamos imágenes; no se abre ninguna ventana
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "mapas"
SALIDA.mkdir(exist_ok=True)

# --- 1. Datos -----------------------------------------------------------
# Población urbana aproximada (en miles), redondeada a partir del Censo 2017.
# Las cifras son solo ilustrativas para el ejemplo.
ciudades = pd.DataFrame(
    [
        ("Lima", -12.046, -77.043, 9500),
        ("Arequipa", -16.409, -71.537, 1010),
        ("Trujillo", -8.112, -79.029, 920),
        ("Chiclayo", -6.771, -79.841, 550),
        ("Piura", -5.195, -80.633, 470),
        ("Huancayo", -12.065, -75.205, 460),
        ("Cusco", -13.532, -71.967, 430),
        ("Iquitos", -3.749, -73.254, 410),
        ("Chimbote", -9.075, -78.594, 370),
        ("Pucallpa", -8.379, -74.554, 310),
        ("Tacna", -18.014, -70.253, 290),
        ("Ica", -14.068, -75.729, 280),
        ("Juliaca", -15.500, -70.133, 280),
        ("Cajamarca", -7.164, -78.500, 200),
        ("Huánuco", -9.930, -76.242, 200),
        ("Ayacucho", -13.163, -74.224, 180),
        ("Puno", -15.840, -70.022, 130),
    ],
    columns=["ciudad", "lat", "lon", "poblacion_miles"],
)

# Convertir la tabla en una capa geográfica (WGS84, EPSG:4326)
gdf = gpd.GeoDataFrame(
    ciudades,
    geometry=gpd.points_from_xy(ciudades["lon"], ciudades["lat"]),
    crs="EPSG:4326",
)

# --- 2. Clasificación ---------------------------------------------------
# Cortes naturales (Jenks) en 4 clases con mapclassify
clasif = mapclassify.NaturalBreaks(gdf["poblacion_miles"], k=4)
gdf["clase"] = clasif.yb
etiquetas = []
limite_inf = gdf["poblacion_miles"].min()
for limite_sup in clasif.bins:
    etiquetas.append(f"{limite_inf:,.0f} – {limite_sup:,.0f} mil")
    limite_inf = limite_sup
tamanos = [40, 120, 300, 700]  # tamaño del punto por clase
colores = ["#fdd49e", "#fc8d59", "#d7301f", "#7f0000"]

# --- 3. Mapa estático (matplotlib) -------------------------------------
# Reproyectar a UTM 18S (EPSG:32718) para trabajar en metros
gdf_utm = gdf.to_crs(32718)

fig, ax = plt.subplots(figsize=(7, 9))
for k in range(4):
    sub = gdf_utm[gdf_utm["clase"] == k]
    sub.plot(
        ax=ax,
        markersize=tamanos[k],
        color=colores[k],
        edgecolor="black",
        linewidth=0.5,
        label=etiquetas[k],
        zorder=2,
    )
for _, fila in gdf_utm.iterrows():
    ax.annotate(
        fila["ciudad"],
        (fila.geometry.x, fila.geometry.y),
        xytext=(6 + 4 * fila["clase"], 4 + 3 * fila["clase"]),  # más lejos si el punto es grande
        textcoords="offset points",
        fontsize=8,
    )

ax.set_title("Principales ciudades del Perú\npor población (aprox., Censo 2017)")
ax.legend(title="Población", loc="lower left", labelspacing=1.4, borderpad=1)
ax.set_xlabel("Este (m) – UTM 18S")
ax.set_ylabel("Norte (m)")
ax.ticklabel_format(style="plain")
ax.tick_params(labelsize=7)
ax.grid(linestyle=":", linewidth=0.5, zorder=0)
ax.set_aspect("equal")
fig.tight_layout()

png = SALIDA / "ciudades_peru.png"
fig.savefig(png, dpi=150)
plt.close(fig)
print(f"Mapa estático guardado en {png.relative_to(RAIZ)}")

# --- 4. Mapa interactivo (folium) --------------------------------------
mapa = folium.Map(location=[-9.5, -75.0], zoom_start=5, tiles="OpenStreetMap")
for _, fila in gdf.iterrows():
    folium.CircleMarker(
        location=[fila["lat"], fila["lon"]],
        radius=4 + 4 * fila["clase"],
        color="black",
        weight=1,
        fill=True,
        fill_color=colores[fila["clase"]],
        fill_opacity=0.85,
        tooltip=f"{fila['ciudad']}: {fila['poblacion_miles']:,} mil hab.",
    ).add_to(mapa)

html = SALIDA / "ciudades_peru.html"
mapa.save(html)
print(f"Mapa interactivo guardado en {html.relative_to(RAIZ)}")
