"""Regenera las figuras y tablas de evidencia del README."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


COLOR = "#12655f"
HIGHLIGHT = "#2979a7"


def guardar(fig, carpeta, nombre):
    fig.savefig(carpeta / f"{nombre}.png", dpi=140, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def generar_figuras(raiz, datos):
    carpeta = raiz / "docs/figuras"
    carpeta.mkdir(parents=True, exist_ok=True)
    log = pd.read_csv(raiz / "logs/pipeline_log.csv")
    filas = log["Filas"].iloc[:3].tolist()
    nulos = log["Nulos"].iloc[[0, 4, 5]].tolist()

    fig, (ax_filas, ax_nulos) = plt.subplots(1, 2, figsize=(9, 3.2), layout="constrained")
    ax_filas.bar(["Entrada", "Sin filas\nidénticas", "Un registro\npor ID"], filas, color=COLOR)
    ax_filas.bar_label(ax_filas.containers[0], padding=3)
    ax_filas.set(ylim=(0, 9600), ylabel="Registros", title="Conservación de registros")
    ax_nulos.bar(["Entrada", "Tras marcar\ninconsistencias", "Tras imputar"], nulos, color=HIGHLIGHT)
    ax_nulos.bar_label(ax_nulos.containers[0], padding=3)
    ax_nulos.set(ylim=(0, 1200), ylabel="Celdas vacías", title="Tratamiento de faltantes")
    guardar(fig, carpeta, "calidad")

    agrupado = datos.groupby("subscription_plan", sort=True)
    resumen = agrupado.agg(
        usuarios=("user_id", "size"),
        mediana_minutos=("monthly_watch_time_mins", "median"),
        media_tickets=("customer_support_tickets", "mean"),
    )
    resumen.to_csv(carpeta / "planes.csv", float_format="%.6f")
    etiquetas_plan = {"Basico": "Básico", "Estandar": "Estándar"}
    etiquetas = [f"{etiquetas_plan.get(plan, plan)}\n(n={n})" for plan, n in resumen["usuarios"].items()]
    fig, (ax_consumo, ax_soporte) = plt.subplots(1, 2, figsize=(9, 3.3), layout="constrained")
    for eje, columna, unidad, color in (
        (ax_consumo, "mediana_minutos", "Mediana de minutos al mes", COLOR),
        (ax_soporte, "media_tickets", "Media de tickets por usuario", HIGHLIGHT),
    ):
        valores = resumen[columna]
        barras = eje.bar(etiquetas, valores, color=color)
        eje.bar_label(barras, fmt="%.2f" if columna == "media_tickets" else "%.0f", padding=3)
        eje.set(ylim=(0, valores.max() * 1.18), ylabel=unidad)
    guardar(fig, carpeta, "planes")

    variables = ["age", "monthly_watch_time_mins", "customer_support_tickets"]
    modelo = PCA(n_components=3).fit(StandardScaler().fit_transform(datos[variables]))
    varianza = pd.Series(modelo.explained_variance_ratio_, index=["PC1", "PC2", "PC3"])
    varianza.to_csv(carpeta / "pca.csv", header=["varianza_explicada"], float_format="%.8f")
    fig, ax = plt.subplots(figsize=(6.5, 3), layout="constrained")
    barras = ax.bar(varianza.index, 100 * varianza, color=[COLOR, COLOR, "#78848f"])
    ax.bar_label(barras, fmt="%.1f%%", padding=3)
    ax.set(ylim=(0, 42), ylabel="Varianza explicada (%)", title="Aporte de los tres componentes")
    guardar(fig, carpeta, "pca")
