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


def tarea2_barras_dias(freq_region, freq_sucursal):
    """Tarea 2: barras de días por región (vertical) y por sucursal (horizontal)."""
    print("\n=== Tarea 2: barras de días ===")
    # Región: 2 categorías, barras verticales ordenadas de mayor a menor
    datos = freq_region["dias"].sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 3.6))
    barras = ax.bar(datos.index, datos.values, color=[COLOR_REGION[r] for r in datos.index], width=0.55)
    ax.bar_label(barras, labels=[f"{v} días" for v in datos.values], padding=3)
    ax.set_title(f"Días de venta registrados por región ({PERIODO})")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, datos.max() * 1.15)  # escala desde cero
    guardar(fig, "barras_dias_region")

    # Sucursal: nombres largos -> barras horizontales; ordenadas por días
    datos = freq_sucursal.sort_values(["dias", "region"], ascending=[True, True])
    fig, ax = plt.subplots(figsize=(6, 3.6))
    barras = ax.barh(datos.index, datos["dias"], color=datos["region"].map(COLOR_REGION), height=0.6)
    ax.bar_label(barras, padding=3)
    ax.set_title(f"Días de venta registrados por sucursal ({PERIODO})")
    ax.set_xlabel("Días registrados")
    ax.set_xlim(0, 65)  # escala desde cero
    leyenda_regiones(ax, fuera=True)
    guardar(fig, "barras_dias_sucursal")


def leyenda_regiones(ax, fuera=False):
    """Leyenda de color por región, común a los gráficos por sucursal."""
    from matplotlib.patches import Patch
    manijas = [Patch(color=c, label=r) for r, c in COLOR_REGION.items()]
    if fuera:  # cuando las barras llenan el eje, la leyenda va a la derecha
        ax.legend(handles=manijas, title="Región", frameon=False,
                  loc="center left", bbox_to_anchor=(1.01, 0.5))
    else:
        ax.legend(handles=manijas, title="Región", frameon=False, loc="lower right")


def tarea3_volumen(ventas, region_de):
    """Tarea 3: ventas totales (USD) por región y por sucursal, con barras ordenadas."""
    print("\n=== Tarea 3: volumen de ventas (base: dólares) ===")
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    print(vol_region)
    print(vol_sucursal)

    fig, ax = plt.subplots(figsize=(6, 3.6))
    barras = ax.bar(vol_region.index, vol_region.values,
                    color=[COLOR_REGION[r] for r in vol_region.index], width=0.55)
    ax.bar_label(barras, labels=[f"USD {v:,.0f}" for v in vol_region.values], padding=3)
    ax.set_title(f"Ventas totales por región ({PERIODO})")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, vol_region.max() * 1.15)
    ax.yaxis.set_major_formatter(FMT_MILES)
    guardar(fig, "barras_volumen_region")

    # Horizontales y ordenadas: la sucursal que más vende queda arriba
    datos = vol_sucursal.sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(6, 3.6))
    barras = ax.barh(datos.index, datos.values, color=datos.index.map(region_de).map(COLOR_REGION), height=0.6)
    ax.bar_label(barras, labels=[f"{v:,.0f}" for v in datos.values], padding=3)
    ax.set_title(f"Ventas totales por sucursal ({PERIODO})")
    ax.set_xlabel("Ventas (USD)")
    ax.set_xlim(0, datos.max() * 1.18)
    ax.xaxis.set_major_formatter(FMT_MILES)
    leyenda_regiones(ax)
    guardar(fig, "barras_volumen_sucursal")
    return vol_region, vol_sucursal


def tarea4_comparacion(freq_region, vol_region):
    """Tarea 4: tabla días vs. dólares y venta media por día."""
    print("\n=== Tarea 4: días vs. volumen por región ===")
    comp = pd.DataFrame({
        "dias": freq_region["dias"],
        "pct_dias": 100 * freq_region["frec_relativa"],
    })
    comp["ventas_usd"] = vol_region
    comp["pct_volumen"] = 100 * comp["ventas_usd"] / comp["ventas_usd"].sum()
    comp["venta_media_dia"] = comp["ventas_usd"] / comp["dias"]
    total = pd.DataFrame({
        "dias": [comp["dias"].sum()], "pct_dias": [100.0],
        "ventas_usd": [comp["ventas_usd"].sum()], "pct_volumen": [100.0],
        "venta_media_dia": [comp["ventas_usd"].sum() / comp["dias"].sum()],
    }, index=["Total"])
    comp = pd.concat([comp, total])
    print(comp.round(1))

    mas_dias = freq_region["dias"].idxmax()
    mejor_dia = comp.drop("Total")["venta_media_dia"].idxmax()
    print(f"Más días: {mas_dias} | Mayor venta por día: {mejor_dia}")
    return comp


def tarea5_pastel_region(freq_region):
    """Tarea 5: pastel de días por región (2 categorías: el pastel es aceptable)."""
    print("\n=== Tarea 5: pastel de región (base: días) ===")
    datos = freq_region["dias"]
    fig, ax = plt.subplots(figsize=(4.8, 4))
    _, _, porcentajes = ax.pie(
        datos.values, labels=datos.index, colors=[COLOR_REGION[r] for r in datos.index],
        autopct=lambda p: f"{p:.1f} %", startangle=90, counterclock=False,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    for texto in porcentajes:  # porcentajes en blanco sobre cada porción
        texto.set_color("white")
        texto.set_fontweight("bold")
    ax.set_title("Proporción de días registrados por región\n(base: 280 días)")
    ax.axis("equal")
    guardar(fig, "pastel_dias_region")


def tarea6_pastel_sucursal(vol_sucursal, region_de):
    """Tarea 6: pastel de participación en ventas por sucursal (5 categorías)."""
    print("\n=== Tarea 6: pastel de sucursal (base: dólares) ===")
    datos = vol_sucursal.sort_values(ascending=False)
    # tonos de la región: oscuro para la mayor, más claro para las siguientes
    tonos = {"Costa": ["#c0792b", "#e0a868"], "Sierra": ["#205080", "#4f7fb0", "#8fb0d3"]}
    usados = {"Costa": 0, "Sierra": 0}
    colores = []
    for suc in datos.index:
        reg = region_de[suc]
        colores.append(tonos[reg][usados[reg]])
        usados[reg] += 1
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    ax.pie(datos.values, labels=datos.index, colors=colores,
           autopct=lambda p: f"{p:.1f} %", startangle=90, counterclock=False,
           pctdistance=0.72, wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    ax.set_title("Participación en ventas por sucursal\n(base: USD 514,576)")
    ax.axis("equal")
    guardar(fig, "pastel_volumen_sucursal")

    part = 100 * datos / datos.sum()
    print(part.round(1))
    print(f"Diferencia entre 2.ª y 3.ª porción: {part.iloc[1] - part.iloc[2]:.1f} puntos")


def main():
    # Carga de datos: 280 filas = 5 sucursales x 56 días
    ventas = pd.read_csv("data/ventas_diarias.csv", parse_dates=["fecha"])
    print("Dimensiones:", ventas.shape)
    print("Sucursales:", ventas["sucursal"].nunique(), "| Días por sucursal:",
          ventas.groupby("sucursal")["fecha"].nunique().unique())
    freq_region, freq_sucursal, region_de = tarea1_frecuencias(ventas)
    tarea2_barras_dias(freq_region, freq_sucursal)
    vol_region, vol_sucursal = tarea3_volumen(ventas, region_de)
    tarea4_comparacion(freq_region, vol_region)
    tarea5_pastel_region(freq_region)
    tarea6_pastel_sucursal(vol_sucursal, region_de)

    print(f"\nListo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
