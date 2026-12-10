# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence (Alejandro Villacís) · **Fecha:** 10/12/2026
**Curso:** IDSD422 Estadística y Programación para Ciencia de Datos I · **Docente:** Christian Suárez · **Repositorio:** <https://github.com/altas123linux/IDSD422-lab4a-bis-barras-pastel>

## Resumen ejecutivo

Se contó la variable *región* de dos formas sobre los 280 registros (5 sucursales × 56 días, 28/09–22/11/2026): por **días registrados** y por **dólares vendidos**. En días domina la Sierra (60 %), pero eso refleja solo que tiene 3 de las 5 tiendas. En dólares la brecha casi desaparece (51.8 % frente a 48.2 %) y, **por día, la Costa vende USD 2,212 frente a USD 1,588 de la Sierra (+39 %)**. Para metas y asignación de recursos, gerencia debería mirar la venta por día, no el número de días.

## 1. Tablas de frecuencia

| Región | Frecuencia absoluta (días) | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

| Sucursal (región) | Frecuencia absoluta (días) | Frecuencia relativa |
|---|---:|---:|
| Quito Norte (Sierra) | 56 | 0.20 |
| Quito Sur (Sierra) | 56 | 0.20 |
| Cuenca (Sierra) | 56 | 0.20 |
| Guayaquil Centro (Costa) | 56 | 0.20 |
| Guayaquil Norte (Costa) | 56 | 0.20 |
| **Total** | **280** | **1.00** |

Ambas tablas cierran: las absolutas suman 280 y las relativas 1.0 (el script lo comprueba con `assert` en Python y `stopifnot` en R). La frecuencia de días mide **cuántas observaciones aporta cada categoría**, o sea, la cobertura del registro; **no mide ventas**. Como cada tienda reporta los mismos 56 días, la frecuencia por región depende únicamente del número de tiendas.

## 2. Barras de días

<table><tr>
<td><img src="figuras/barras_dias_region.png" width="100%"><br><b>Figura 1.</b> Días por región (base: días).</td>
<td><img src="figuras/barras_dias_sucursal.png" width="100%"><br><b>Figura 2.</b> Días por sucursal (base: días).</td>
</tr></table>

**Figura 1 (base: días).** La Sierra suma 168 días y la Costa 112; la razón 168/112 = 1.5 es exactamente la razón de tiendas 3/2. Título con periodo, eje «Días registrados», escala desde cero y etiqueta con el valor en cada barra.

**Figura 2 (base: días).** Las cinco barras horizontales llegan a 56: la cobertura es completa y no hay sucursal con días faltantes. Al haber empate el orden no altera la lectura; se agruparon por región con el mismo color (azul = Sierra, naranja = Costa) que en todas las figuras.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día (USD) |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266,792 | 51.8 % | 1,588.0 |
| Costa | 112 | 40.0 % | 247,784 | 48.2 % | 2,212.4 |
| **Total** | **280** | **100 %** | **514,576** | **100 %** | **1,837.8** |

La región con **más días es la Sierra** (60 %), pero la que **más vende por día es la Costa** (USD 2,212.4 frente a USD 1,588.0, unos USD 624 más por día-tienda). No coinciden porque cada base responde a una pregunta distinta: los días cuentan *cuántas veces aparece* la región en la tabla y los dólares *cuánto se vendió*. La Sierra gana en días por tener una tienda más, pero cada una vende menos; por eso su peso cae de 60 % (días) a 51.8 % (dólares).

## 4. Barras de volumen

<table><tr>
<td><img src="figuras/barras_volumen_region.png" width="100%"><br><b>Figura 3.</b> Ventas por región (base: USD).</td>
<td><img src="figuras/barras_volumen_sucursal.png" width="100%"><br><b>Figura 4.</b> Ventas por sucursal (base: USD).</td>
</tr></table>

**Figura 3 (base: dólares).** Sierra USD 266,792 y Costa USD 247,784: una diferencia de USD 19,008 (3.7 % del total), muy inferior a la brecha de 20 puntos en días. Eje «Ventas (USD)» con separador de miles y desde cero, para no inflar visualmente la diferencia.

**Figura 4 (base: dólares).** Barras horizontales (nombres largos) ordenadas de mayor a menor para leer el ranking de arriba abajo: Guayaquil Centro 130,917; Guayaquil Norte 116,867; Quito Norte 108,537; Quito Sur 85,784; Cuenca 72,471. Las dos tiendas de la Costa ocupan los dos primeros puestos y Cuenca vende 45 % menos que Guayaquil Centro.

## 5. Pasteles

<table><tr>
<td><img src="figuras/pastel_dias_region.png" width="90%"><br><b>Figura 5.</b> Proporción de días por región (base: días).</td>
<td><img src="figuras/pastel_volumen_sucursal.png" width="95%"><br><b>Figura 6.</b> Participación en ventas por sucursal (base: USD).</td>
</tr></table>

- **Pastel por región (Figura 5, base: días).** Muestra 60 % Sierra y 40 % Costa. Con dos porciones se lee sin esfuerzo, pero **no aporta información nueva** frente a la Figura 1: es el mismo dato con otra forma, útil solo si el mensaje es «qué parte del total».
- **Pastel por sucursal (Figura 6, base: dólares).** Con cinco porciones el ojo tiene que comparar ángulos, y eso es impreciso: Guayaquil Norte (22.7 %) y Quito Norte (21.1 %) difieren en 1.6 puntos y parecen iguales; sin los porcentajes impresos no se sabría cuál es mayor. **En su lugar usaría las barras horizontales ordenadas de la Figura 4**, donde la diferencia se ve por longitud sobre una escala común.

## 6. Interpretación para gerencia

Si contamos **días**, gana la Sierra (168 días, 60 %), pero solo porque tiene tres tiendas contra dos. Si contamos **dólares por día**, gana la Costa: USD 2,212 frente a USD 1,588, y sus dos tiendas lideran el ranking. Antes de afirmar «qué región vende más» hay que preguntar: **¿qué estamos contando, días o dólares?** Recomendación: fijar metas con la venta media por día y revisar por qué Cuenca y Quito Sur venden menos que el resto.

**Reproducibilidad.** Desde la raíz: `python scripts/practica_barras_pastel.py` y `Rscript scripts/practica_barras_pastel.R`. Ambos leen `data/ventas_diarias.csv`, imprimen las tablas y guardan las figuras en `figuras/` (las de R con sufijo `_R`).

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.
