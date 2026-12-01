# Datos y criterios de limpieza

## Procedencia y alcance

La fuente de trabajo es el [archivo original del proyecto académico](../data/raw/streaming_users_dirty.json), incorporado en el [primer commit del repositorio](https://github.com/ferlusa90/mineria_de_datos_TF/commit/cc3dba7). El historial disponible permite rastrear este archivo hasta la entrega de Minería de Datos de ITSE. La procedencia anterior, la plataforma, el método de recolección, la licencia original y si los registros son reales o sintéticos no están acreditados en la documentación disponible. El análisis se limita al archivo del caso académico. La licencia del código, si se añade, debe distinguirse de los permisos sobre los datos.

La entrada contiene 8.160 filas. El grano analítico tras la limpieza es un registro por usuario, según el identificador incluido en el archivo. No hay historial de eventos por usuario ni seguimiento longitudinal. El intervalo de los tickets de soporte no está especificado.

## Diccionario

| Columna | Tipo en la salida | Definición y tratamiento |
|---|---|---|
| `user_id` | Identificador | Clave del usuario. En caso de repetición se conserva una fila mediante el orden de calidad documentado en el notebook. |
| `age` | Entero | Edad en años. Se considera plausible el intervalo de 13 a 100. Se imputan faltantes con mediana por plan y país cuando está disponible. |
| `subscription_plan` | Categoría | Plan de suscripción. Se unifican abreviaturas y variantes de escritura. |
| `monthly_watch_time_mins` | Decimal | Tiempo mensual de visualización en minutos. Los negativos se tratan como faltantes. Se imputa con mediana por plan y país cuando está disponible y se limita la cola superior al P99. |
| `country` | Categoría | País registrado. Se unifican variantes de escritura. |
| `favorite_genre` | Categoría | Género de contenido registrado como favorito. Se unifican variantes y se imputan faltantes con la moda del grupo, con respaldo global. |
| `last_login_date` | Fecha ISO | Último acceso registrado. Se aceptan ISO con guiones, año/mes/día y formatos con año al final. Ante una fecha ambigua con año al final se prioriza día-mes-año, como en el criterio original. Se descartan fechas inválidas o posteriores al 28/06/2026 y se imputan con la fecha mediana. |
| `customer_support_tickets` | Entero | Cantidad de tickets registrados por usuario. Los negativos se tratan como faltantes. Se imputa la mediana global y se aplica un límite superior en el P99. |

## Cómo leer el impacto

[El CSV de impacto](../logs/impacto_limpieza.csv) resume consumo y soporte en tres etapas. La primera parte de los mismos usuarios deduplicados, con valores imposibles ya marcados como faltantes. La segunda incluye los valores imputados. La tercera se calcula tras limitar al P99 y antes del redondeo final de la exportación. La media, mediana y máximo excluyen faltantes por variable. Las diferencias entre etapas describen el efecto mecánico de las reglas sobre esta muestra. La imputación puede reducir variabilidad y el cap reduce la influencia de valores extremos, incluidos los que podrían ser genuinos.

El [registro ETL](../logs/pipeline_log.csv) documenta las ocho etapas y el [notebook de limpieza](../notebooks/02_calidad_y_limpieza.ipynb) conserva las reglas y controles.
