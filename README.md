# Atlas urbano 1950–2020

Dashboard en Streamlit del proyecto **"Análisis de la distribución urbana alrededor del mundo"**
(ESCOM-IPN · Administración de Proyectos de TI · 7AV1).

## Cómo correrlo

```bash
pip install -r requirements.txt
streamlit run app.py
```

Se abre en http://localhost:8501

## Estructura

| Archivo | Qué hace |
|---|---|
| `app.py` | La interfaz: portada, 4 capítulos (uno por objetivo + el supuesto económico), Explorador y notas |
| `graficas.py` | Constructores de gráficas reutilizables (mapas, rankings, mancuernas, dispersiones, ciudades) |
| `datos.py` | Lee y limpia los CSV de Our World in Data que están en `data/` |
| `insights.py` | Calcula los hallazgos. Los textos del dashboard salen de aquí, así que se actualizan solos si cambian los datos |
| `estilo.py` | Paleta, tipografía, plantilla de Plotly y el mapa de calles de la portada |
| `data/` | Una carpeta por gráfica de OWID, tal como se descarga (CSV + metadata.json) |

## Explorador

Cinco modos: **Mapa** (cualquier indicador, cualquier año + ranking), **Comparar** (países y regiones en el tiempo),
**Cara a cara** (dos países, todos los indicadores), **Ciudades** (las 100 mayores en mapa, ranking y series) y
**Cruce de variables** (X contra Y con correlación).

## Agregar o actualizar datos

Descarga la gráfica desde OWID (botón *Download* → *Full data*), descomprímela y pon la carpeta en `data/`
con un **nombre corto** (Windows no acepta rutas de más de 260 caracteres). La pestaña *Notas* te dice qué nombre usar;
por ejemplo, saneamiento va en `data/saneamiento/`. Los archivos de adentro pueden llamarse como sea. **Cualquier carpeta nueva aparece sola en el Explorador** (tema "Otros datos de OWID").
Saneamiento (`data/saneamiento/`), combustibles para cocinar (`data/cocina/`) y desnutrición infantil
(`data/desnutricion/`) se integran solos al capítulo 03.

## Publicarlo con un link

1. Sube esta carpeta a un repositorio de GitHub.
2. Entra a https://share.streamlit.io, conecta el repo y elige `app.py`.
