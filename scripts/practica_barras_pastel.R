# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Autor: Alejandro Villacís · IDSD422 · 2026-B
#
# Ejecutar desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Es el mismo análisis que la versión en Python. Para no sobrescribir las
# figuras de Python, las figuras de R se guardan en figuras/ con el sufijo _R.
#
# Reglas del buen gráfico aplicadas:
#   - título que dice qué se muestra y con qué base (días o dólares)
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - barras que arrancan en cero
#   - barras ordenadas y horizontales para nombres largos
#   - pastel solo con pocas categorías
#   - un color fijo por región en todas las figuras

suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(scales)
})

COLOR_REGION <- c(Sierra = "#205080", Costa = "#c0792b")
PERIODO <- "28/09–22/11/2026"
dir.create("figuras", showWarnings = FALSE)

tema <- theme_minimal(base_size = 11) +
  theme(plot.title = element_text(face = "bold"),
        panel.grid.minor = element_blank())

guardar <- function(p, nombre, width = 7, height = 4) {
  archivo <- file.path("figuras", paste0(nombre, "_R.png"))
  ggsave(archivo, p, width = width, height = height, dpi = 150, bg = "white")
  cat("  ->", archivo, "\n")
}

# --- Carga de datos: 280 filas = 5 sucursales x 56 días ----------------------
ventas <- read.csv("data/ventas_diarias.csv", encoding = "UTF-8")
cat("Dimensiones:", dim(ventas), "\n")
cat("Sucursales:", n_distinct(ventas$sucursal),
    "| Días por sucursal:", unique(table(ventas$sucursal)), "\n")

# --- Tarea 1: tablas de frecuencia (base: días) ------------------------------
cat("\n=== Tarea 1: tablas de frecuencia ===\n")
freq_region <- ventas |>
  count(region, name = "dias") |>
  mutate(frec_relativa = dias / sum(dias)) |>
  arrange(desc(dias))

freq_sucursal <- ventas |>
  count(sucursal, region, name = "dias") |>
  mutate(frec_relativa = dias / sum(dias))

print(freq_region)
print(freq_sucursal)

# Comprobación: ambas tablas deben cerrar en 280 y 1.0
stopifnot(sum(freq_region$dias) == 280, isTRUE(all.equal(sum(freq_region$frec_relativa), 1)))
stopifnot(sum(freq_sucursal$dias) == 280, isTRUE(all.equal(sum(freq_sucursal$frec_relativa), 1)))
cat("Las tablas cierran en 280 días y 1.0\n")

# --- Tarea 2: barras de días -------------------------------------------------
cat("\n=== Tarea 2: barras de días ===\n")
p <- ggplot(freq_region, aes(x = reorder(region, -dias), y = dias, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = paste(dias, "días")), vjust = -0.5) +
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  scale_y_continuous(limits = c(0, 195), expand = c(0, 0)) +   # desde cero
  labs(title = paste0("Días de venta registrados por región (", PERIODO, ")"),
       x = "Región", y = "Días registrados") +
  tema
guardar(p, "barras_dias_region")

p <- ggplot(freq_sucursal, aes(x = dias, y = reorder(sucursal, dias), fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = dias), hjust = -0.3) +
  scale_fill_manual(values = COLOR_REGION, name = "Región") +
  scale_x_continuous(limits = c(0, 65), expand = c(0, 0)) +
  labs(title = paste0("Días de venta registrados por sucursal (", PERIODO, ")"),
       x = "Días registrados", y = NULL) +
  tema
guardar(p, "barras_dias_sucursal")

# --- Tarea 3: volumen de ventas (base: dólares) -----------------------------
cat("\n=== Tarea 3: volumen de ventas ===\n")
vol_region <- ventas |>
  group_by(region) |>
  summarise(ventas_usd = sum(ventas), .groups = "drop") |>
  arrange(desc(ventas_usd))

vol_sucursal <- ventas |>
  group_by(sucursal, region) |>
  summarise(ventas_usd = sum(ventas), .groups = "drop") |>
  arrange(desc(ventas_usd))

print(vol_region)
print(vol_sucursal)

p <- ggplot(vol_region, aes(x = reorder(region, -ventas_usd), y = ventas_usd, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = paste("USD", comma(ventas_usd))), vjust = -0.5) +
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  scale_y_continuous(labels = label_comma(), limits = c(0, 310000), expand = c(0, 0)) +
  labs(title = paste0("Ventas totales por región (", PERIODO, ")"),
       x = "Región", y = "Ventas (USD)") +
  tema
guardar(p, "barras_volumen_region")

p <- ggplot(vol_sucursal, aes(x = ventas_usd, y = reorder(sucursal, ventas_usd), fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = comma(ventas_usd)), hjust = -0.15) +
  scale_fill_manual(values = COLOR_REGION, name = "Región") +
  scale_x_continuous(labels = label_comma(), limits = c(0, 155000), expand = c(0, 0)) +
  labs(title = paste0("Ventas totales por sucursal (", PERIODO, ")"),
       x = "Ventas (USD)", y = NULL) +
  tema
guardar(p, "barras_volumen_sucursal")

# --- Tarea 4: días vs. dólares ----------------------------------------------
cat("\n=== Tarea 4: días vs. volumen por región ===\n")
comparacion <- freq_region |>
  inner_join(vol_region, by = "region") |>
  mutate(pct_dias = 100 * frec_relativa,
         pct_volumen = 100 * ventas_usd / sum(ventas_usd),
         venta_media_dia = ventas_usd / dias) |>
  select(region, dias, pct_dias, ventas_usd, pct_volumen, venta_media_dia)

total <- tibble(region = "Total", dias = sum(comparacion$dias), pct_dias = 100,
                ventas_usd = sum(comparacion$ventas_usd), pct_volumen = 100,
                venta_media_dia = sum(comparacion$ventas_usd) / sum(comparacion$dias))
print(bind_rows(comparacion, total) |> mutate(across(where(is.numeric), \(x) round(x, 1))))
cat("Más días:", comparacion$region[which.max(comparacion$dias)],
    "| Mayor venta por día:", comparacion$region[which.max(comparacion$venta_media_dia)], "\n")

# --- Tarea 5: pastel de región (2 categorías, base días) --------------------
cat("\n=== Tarea 5: pastel de región ===\n")
p <- ggplot(freq_region, aes(x = "", y = dias, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar(theta = "y", direction = -1) +
  geom_text(aes(label = paste0(region, "\n", percent(frec_relativa, accuracy = 0.1))),
            position = position_stack(vjust = 0.5), color = "white", fontface = "bold") +
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  labs(title = "Proporción de días registrados por región", subtitle = "Base: 280 días") +
  theme_void(base_size = 11) +
  theme(plot.title = element_text(face = "bold", hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5))
guardar(p, "pastel_dias_region", width = 5, height = 4.5)

# --- Tarea 6: pastel de sucursal (5 categorías, base dólares) ---------------
cat("\n=== Tarea 6: pastel de sucursal ===\n")
tonos <- c("Guayaquil Centro" = "#c0792b", "Guayaquil Norte" = "#e0a868",
           "Quito Norte" = "#205080", "Quito Sur" = "#4f7fb0", "Cuenca" = "#8fb0d3")
part_sucursal <- vol_sucursal |>
  mutate(participacion = ventas_usd / sum(ventas_usd),
         sucursal = factor(sucursal, levels = sucursal))

p <- ggplot(part_sucursal, aes(x = "", y = ventas_usd, fill = sucursal)) +
  geom_col(width = 1, color = "white") +
  coord_polar(theta = "y", direction = -1) +
  geom_text(aes(label = percent(participacion, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), size = 3.5) +
  scale_fill_manual(values = tonos, name = "Sucursal") +
  labs(title = "Participación en ventas por sucursal",
       subtitle = paste0("Base: USD ", comma(sum(part_sucursal$ventas_usd)))) +
  theme_void(base_size = 11) +
  theme(plot.title = element_text(face = "bold", hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5))
guardar(p, "pastel_volumen_sucursal", width = 6, height = 4.5)

print(part_sucursal |> mutate(pct = round(100 * participacion, 1)) |> select(sucursal, pct))

cat("\nListo: revisa los gráficos en figuras/\n")
