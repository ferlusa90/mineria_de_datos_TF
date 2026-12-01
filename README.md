# Minería de Datos en Streaming

**¿Cómo se relacionan el plan, el tiempo de visualización y los tickets de soporte?** Este proyecto académico de Fernando Sánchez Luna analiza una muestra de usuarios de streaming. El recorrido incluye diagnóstico, limpieza, análisis exploratorio, PCA y visualización interactiva.

[Demo en Streamlit](https://mineriadedatostf-a4hvlnmrwzjjvazcprcx7q.streamlit.app/) · [Informe académico en PDF](reports/informe_final.pdf) · [Notebooks y metodología](notebooks) · [Diccionario y procedencia](docs/datos.md)

![Captura de Streamlit con navegación entre Dataset, EDA, PCA y Conclusiones](docs/figuras/streamlit.png)

## Tres hallazgos

### 1. La limpieza conservó el 98,04 % de los registros

La base pasó de **8.160 a 8.000 filas**. Se eliminaron 126 filas idénticas y 34 registros adicionales con ID repetido. La salida quedó sin nulos, filas duplicadas ni IDs repetidos. La ausencia de nulos refleja en parte el uso de imputaciones. [Registro ETL](logs/pipeline_log.csv) · [Notebook de limpieza](notebooks/02_calidad_y_limpieza.ipynb)

![Registros conservados y evolución de las celdas vacías](docs/figuras/calidad.png)

### 2. El consumo cambia por plan; el soporte medio es parecido

La mediana mensual fue **554 minutos en Básico, 841 en Estándar y 1.124 en Premium**. El promedio de tickets quedó entre **0,82 y 0,85 por usuario**. Las diferencias de consumo son descriptivas: los grupos tienen tamaños distintos, incluyen valores imputados y no se ajustaron por otros factores. El intervalo de observación de los tickets no está documentado. [Tabla por plan](docs/figuras/planes.csv) · [Notebook de análisis exploratorio](notebooks/03_eda.ipynb)

![Mediana de minutos y media de tickets por plan, con cantidad de usuarios](docs/figuras/planes.png)

### 3. Dos componentes retienen el 66,94 % de la varianza

La proyección bidimensional combina edad, minutos y tickets estandarizados en dos ejes. Facilita comparar visualmente los perfiles. Deja fuera el **33,06 %** que aporta el tercer eje y muestra planes superpuestos. Para contrastar métricas por plan, conviene consultar las distribuciones del EDA. [Varianza por componente](docs/figuras/pca.csv) · [Proyección y cargas en el notebook](notebooks/04_pca.ipynb)

![Aporte similar de PC1, PC2 y PC3 a la varianza](docs/figuras/pca.png)

## Efecto de imputar y limitar extremos

Para comparar las reglas sobre la misma base deduplicada, se midieron tres etapas. Los promedios de la primera etapa se calculan con los valores disponibles de cada variable. Después de imputar y limitar al P99, se calculan sobre los 8.000 usuarios.

| Indicador | Antes de imputar | Tras imputar | Tras aplicar P99 |
|---|---:|---:|---:|
| Media de minutos al mes | 1.106,44 | 1.103,43 | 809,03 |
| Mediana de minutos al mes | 759,60 | 772,45 | 772,45 |
| Media de tickets por usuario | 1,831 | 1,828 | 0,836 |
| Mediana de tickets por usuario | 1 | 1 | 1 |

El recorte de extremos redujo las medias mucho más que la imputación. La estabilidad de las medianas después del recorte ayuda a distinguir el comportamiento típico de la cola. Los tickets pasaron de un máximo observado de 150 a un límite de 5; esa decisión afecta especialmente cualquier interpretación sobre usuarios con mucho contacto de soporte. [Datos del comparativo](logs/impacto_limpieza.csv)

## Reproducir el trabajo

Probado con **Python 3.13.5**. Desde la raíz del repositorio, instalá las dependencias en un entorno virtual y ejecutá:

```bash
python -m venv .venv
```

Activá el entorno con `.venv\Scripts\Activate.ps1` en PowerShell o `source .venv/bin/activate` en macOS/Linux. Luego ejecutá:

```bash
python -m pip install -r requirements.txt
python scripts/reproducir.py
```

El script ejecuta los cinco notebooks en orden, regenera los datos procesados, los registros y los gráficos del README, y comprueba las filas, el esquema, los faltantes y los duplicados. El JSON original se conserva. Para abrir la aplicación local:

```bash
python -m streamlit run app/Home.py
```

## Cómo se tomaron las decisiones de limpieza

- Para IDs repetidos, se priorizó la calidad del registro según la validez de la fecha, la plausibilidad y cercanía al consumo típico, la recencia y la completitud.
- Se unificaron categorías y se marcaron valores imposibles. La edad y el consumo se imputaron con medianas por plan y país cuando estaban disponibles. El notebook documenta las reglas para tickets, fecha y género favorito.
- Los formatos de fecha y el criterio para fechas ambiguas están especificados. Se registran las decisiones y sus resultados en el [log de limpieza](logs/pipeline_log.csv).

El [diccionario de datos](docs/datos.md) documenta el archivo y su trazabilidad. La fuente anterior a la entrega académica, su licencia y el carácter real o sintético de los registros no están confirmados. Las conclusiones se limitan a esta muestra.
