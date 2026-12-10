# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Autor: Alejandro Villacís · IDSD422 · 2026-B
#
# Ejecutar desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Idea central de la práctica: la misma categoría (region, sucursal) se puede
# contar por DÍAS (frecuencia de registros) o por DÓLARES (suma de ventas).
# Cada gráfico declara en su título qué base usa.
#
# Reglas del buen gráfico aplicadas en todas las figuras:
#   - título que dice qué se muestra y con qué base
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - barras que arrancan en cero
#   - barras ordenadas por magnitud y horizontales para nombres largos
#   - pastel solo cuando hay pocas categorías
#   - sin 3D ni degradados; un color fijo por región en todas las figuras
#   - todo se guarda en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # backend sin ventana: el script corre en cualquier terminal

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

# Colores fijos por región (se repiten en todos los gráficos)
COLOR_REGION = {"Sierra": "#205080", "Costa": "#c0792b"}
PERIODO = "28/09–22/11/2026"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)

# Formato de miles para los ejes en dólares: 120000 -> 120,000
FMT_MILES = FuncFormatter(lambda valor, _pos: f"{valor:,.0f}")

plt.rcParams.update({
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.titlesize": 11,
})


def guardar(fig, nombre):
    """Guarda la figura en figuras/<nombre>.png y la cierra."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  -> figuras/{nombre}.png")


def tabla_frecuencia(serie):
    """Devuelve una tabla con frecuencia absoluta (días) y relativa."""
    absoluta = serie.value_counts()
    tabla = pd.DataFrame({"dias": absoluta, "frec_relativa": absoluta / absoluta.sum()})
    return tabla


def tarea1_frecuencias(ventas):
    """Tarea 1: tablas de frecuencia por región y por sucursal."""
    print("\n=== Tarea 1: tablas de frecuencia (base: días) ===")
    freq_region = tabla_frecuencia(ventas["region"])
    freq_sucursal = tabla_frecuencia(ventas["sucursal"])
    # región a la que pertenece cada sucursal (para colorear después)
    region_de = ventas.drop_duplicates("sucursal").set_index("sucursal")["region"]
    freq_sucursal.insert(0, "region", region_de)

    print(freq_region.round(3))
    print(freq_sucursal.round(3))

    # Comprobación: deben cerrar en 280 días y 1.0
    for nombre, tabla in [("región", freq_region), ("sucursal", freq_sucursal)]:
        total_abs = tabla["dias"].sum()
        total_rel = tabla["frec_relativa"].sum()
        assert total_abs == len(ventas) == 280, f"la tabla por {nombre} no suma 280"
        assert abs(total_rel - 1) < 1e-9, f"la tabla por {nombre} no suma 1.0"
        print(f"Tabla por {nombre}: suma {total_abs} días y {total_rel:.1f} -> cierra")
    return freq_region, freq_sucursal, region_de


def main():
    # Carga de datos: 280 filas = 5 sucursales x 56 días
    ventas = pd.read_csv("data/ventas_diarias.csv", parse_dates=["fecha"])
    print("Dimensiones:", ventas.shape)
    print("Sucursales:", ventas["sucursal"].nunique(), "| Días por sucursal:",
          ventas.groupby("sucursal")["fecha"].nunique().unique())
    freq_region, freq_sucursal, region_de = tarea1_frecuencias(ventas)

    print(f"\nListo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
