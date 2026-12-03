"""
Identidad visual del dashboard: "atlas urbano".
Toma la paleta de la presentación (verde petróleo + aqua de mapa de calles)
y la lleva a un formato editorial: tipografía pesada, números monoespaciados,
nada de tarjetas con sombra ni degradados.
"""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import plotly.io as pio

# --------------------------------------------------------------------------
# Paleta
# --------------------------------------------------------------------------
FONDO = "#0B3B3F"
PANEL = "#0F4A4F"
TINTA = "#F1F5F2"
TENUE = "#9EC3BE"
LINEA = "rgba(241,245,242,0.10)"

AQUA = "#5EEAD4"
LILA = "#B9A7F5"
CORAL = "#FF8A65"
CIELO = "#7CC4FF"
ARENA = "#EAD7A2"
ROSA = "#F78FB3"
FOCO = "#FFC857"  # país foco: siempre ámbar

ASENT_COLORES = {"Ciudades": AQUA, "Pueblos y suburbios": LILA, "Áreas rurales": CORAL}
REGION_COLORES = {
    "África": CORAL, "Asia": AQUA, "Europa": CIELO,
    "Norteamérica": LILA, "Sudamérica": ROSA, "Oceanía": ARENA,
}
AMBITO_COLORES = {"Urbano": AQUA, "Rural": CORAL}

ESCALA_BUENA = ["#0E4C52", "#11666A", "#1F8F86", "#3CC1AE", "#5EEAD4", "#D6FFF5"]
ESCALA_MALA = ["#0E4C52", "#4F4A5E", "#8E5563", "#C9675F", "#FF8A65", "#FFD3BE"]
ESCALA_DIVERGENTE = [[0, CORAL], [0.5, "#123F43"], [1, AQUA]]

FUENTE_TITULO = "Archivo Black, Archivo, sans-serif"
FUENTE_TEXTO = "Archivo, sans-serif"
FUENTE_MONO = "JetBrains Mono, ui-monospace, monospace"

# --------------------------------------------------------------------------
# Plantilla de Plotly
# --------------------------------------------------------------------------
_eje = dict(
    gridcolor=LINEA, zerolinecolor=LINEA, linecolor=LINEA,
    tickfont=dict(family=FUENTE_MONO, size=11, color=TENUE),
    title=dict(font=dict(family=FUENTE_TEXTO, size=12, color=TENUE)),
    showline=False, ticks="",
)
pio.templates["atlas"] = go.layout.Template(
    layout=dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FUENTE_TEXTO, color=TINTA, size=13),
        colorway=[AQUA, CORAL, LILA, CIELO, ROSA, ARENA],
        margin=dict(l=10, r=20, t=20, b=10),
        xaxis=_eje, yaxis=_eje,
        legend=dict(orientation="h", y=1.08, x=0, yanchor="bottom",
                    font=dict(size=12, color=TENUE), bgcolor="rgba(0,0,0,0)", title=dict(text="")),
        hoverlabel=dict(bgcolor="#062A2D", bordercolor=AQUA,
                        font=dict(family=FUENTE_TEXTO, color=TINTA, size=13)),
        geo=dict(bgcolor="rgba(0,0,0,0)", showframe=False, showcoastlines=False,
                 landcolor="#134E53", showland=True, showocean=False, showlakes=False,
                 projection=dict(type="natural earth"), lataxis=dict(range=[-58, 85])),
        coloraxis=dict(colorbar=dict(
            thickness=10, len=0.6, outlinewidth=0,
            tickfont=dict(family=FUENTE_MONO, size=10, color=TENUE),
            title=dict(font=dict(size=11, color=TENUE)))),
    )
)
pio.templates.default = "atlas"


# --------------------------------------------------------------------------
# Arte del encabezado: un mapa de calles generado (guiño a la portada)
# --------------------------------------------------------------------------
def mapa_calles_svg(seed: int = 7, w: int = 620, h: int = 420) -> str:
    rng = np.random.default_rng(seed)
    trazos = []

    def poly(pts, ancho, opacidad):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        return (f'<polyline points="{d}" fill="none" stroke="{AQUA}" '
                f'stroke-width="{ancho}" stroke-opacity="{opacidad}" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')

    # Barrios: cuadrículas giradas con calles ligeramente torcidas
    for _ in range(9):
        cx, cy = rng.uniform(0, w), rng.uniform(0, h)
        ang = rng.uniform(0, np.pi)
        paso = rng.uniform(11, 22)
        tam = rng.uniform(70, 150)
        u = np.array([np.cos(ang), np.sin(ang)])
        v = np.array([-u[1], u[0]])
        for eje, otro in ((u, v), (v, u)):
            for k in np.arange(-tam, tam, paso):
                if rng.random() < 0.18:
                    continue
                a = np.array([cx, cy]) + otro * k - eje * tam * rng.uniform(0.6, 1)
                b = np.array([cx, cy]) + otro * k + eje * tam * rng.uniform(0.6, 1)
                medio = (a + b) / 2 + otro * rng.normal(0, 2.5)
                trazos.append(poly([a, medio, b], 0.8, 0.35))

    # Avenidas principales: curvas largas
    for _ in range(6):
        x0, y0 = rng.uniform(-50, w), rng.choice([-20, h + 20])
        pts, ang = [], rng.uniform(0, 2 * np.pi)
        x, y = x0, y0
        dirigido = np.arctan2(h / 2 - y0, w / 2 - x0)
        ang = dirigido
        for _ in range(40):
            pts.append((x, y))
            ang += rng.normal(0, 0.12)
            x += np.cos(ang) * 22
            y += np.sin(ang) * 22
        trazos.append(poly(pts, 2.6, 0.85))

    # Río
    xs = np.linspace(-20, w + 20, 60)
    ys = h * 0.55 + 60 * np.sin(xs / 95) + 25 * np.sin(xs / 37)
    trazos.append(poly(list(zip(xs, ys)), 7, 0.9))

    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'preserveAspectRatio="xMidYMid slice" class="mapa-calles">'
            f'{"".join(trazos)}</svg>')


# --------------------------------------------------------------------------
# CSS
# --------------------------------------------------------------------------
CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"], .stApp, .stMarkdown, p, li, label, span {{
  font-family: {FUENTE_TEXTO};
}}
.stApp {{ background: {FONDO}; }}
header[data-testid="stHeader"] {{ background: transparent; }}
#MainMenu, footer {{ visibility: hidden; }}
.block-container {{ padding-top: 1.2rem; max-width: 1280px; }}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {{
  background: #072E31; border-right: 1px solid {LINEA};
}}
section[data-testid="stSidebar"] .kicker {{ margin-top: .4rem; }}

/* ---------- Tipografía base ---------- */
.kicker {{
  font-family: {FUENTE_TEXTO}; font-weight: 700; letter-spacing: .22em;
  text-transform: uppercase; font-size: .72rem; color: {AQUA};
}}
.muted {{ color: {TENUE}; }}
.mono {{ font-family: {FUENTE_MONO}; }}

/* ---------- Portada ---------- */
.hero {{
  position: relative; display: grid; grid-template-columns: 1.15fr .85fr;
  min-height: 330px; border-bottom: 1px solid {LINEA}; margin-bottom: 0;
  overflow: hidden;
}}
.hero-texto {{ padding: 1.4rem 0 1.8rem 0; z-index: 2; }}
.hero h1 {{
  font-family: {FUENTE_TITULO}; font-weight: 400; color: {TINTA};
  font-size: clamp(2.4rem, 5.4vw, 4.6rem); line-height: .92; letter-spacing: -.01em;
  margin: .6rem 0 1rem 0; text-transform: uppercase;
}}
.hero h1 em {{ font-style: normal; color: {AQUA}; }}
.hero p.lead {{ color: {TENUE}; font-size: 1.05rem; max-width: 36rem; line-height: 1.5; }}
.hero-arte {{ position: relative; }}
.hero-arte svg {{ position: absolute; inset: -10px -60px -10px 0; width: 120%; height: 115%; }}
.hero-arte::before {{
  content: ""; position: absolute; inset: 0; z-index: 1;
  background: linear-gradient(90deg, {FONDO} 0%, rgba(11,59,63,0) 35%);
}}
.equipo {{ font-size: .8rem; color: {TENUE}; margin-top: 1.2rem; letter-spacing: .04em; }}
.equipo b {{ color: {TINTA}; font-weight: 600; }}

/* ---------- Marcador de cifras ---------- */
.marcador {{
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 0;
  border-bottom: 1px solid {LINEA}; margin: 0 0 1.6rem 0;
}}
.cifra {{ padding: 1.1rem 1.2rem 1.2rem 0; border-right: 1px solid {LINEA}; }}
.cifra:not(:first-child) {{ padding-left: 1.2rem; }}
.cifra:last-child {{ border-right: none; }}
.cifra .num {{
  font-family: {FUENTE_MONO}; font-weight: 600; font-size: 2.3rem; color: {TINTA};
  line-height: 1.05; margin: .35rem 0 .3rem 0; white-space: nowrap;
}}
.cifra .num small {{ font-size: 1.1rem; color: {TENUE}; margin-left: .15rem; }}
.cifra .det {{ font-size: .86rem; color: {TENUE}; line-height: 1.35; }}
.flecha {{ color: {AQUA}; }}

/* ---------- Pestañas como índice de capítulos ---------- */
div[data-baseweb="tab-list"] {{
  gap: 0; border-bottom: 1px solid {LINEA}; flex-wrap: wrap;
}}
button[data-baseweb="tab"] {{
  background: transparent !important; padding: .9rem 1.3rem .8rem 0 !important;
  margin-right: 1.4rem; border-radius: 0 !important;
}}
button[data-baseweb="tab"] p {{
  font-family: {FUENTE_TITULO} !important; font-size: .95rem !important;
  text-transform: uppercase; letter-spacing: .03em; color: {TENUE};
}}
button[data-baseweb="tab"][aria-selected="true"] p {{ color: {TINTA}; }}
div[data-baseweb="tab-highlight"] {{ background-color: {AQUA} !important; height: 3px !important; }}
div[data-baseweb="tab-border"] {{ display: none; }}

/* ---------- Encabezado de capítulo ---------- */
.capitulo {{
  display: grid; grid-template-columns: auto 1fr; gap: 1.6rem; align-items: end;
  margin: 1.6rem 0 1.4rem 0;
}}
.capitulo .n {{
  font-family: {FUENTE_TITULO}; font-size: clamp(4rem, 9vw, 7.5rem); line-height: .8;
  color: transparent; -webkit-text-stroke: 1.5px {AQUA};
}}
.capitulo h2 {{
  font-family: {FUENTE_TITULO}; font-weight: 400; text-transform: uppercase;
  font-size: clamp(1.6rem, 3vw, 2.5rem); line-height: 1; margin: .3rem 0 .6rem 0; color: {TINTA};
}}
.objetivo {{
  border-left: 3px solid {AQUA}; padding: .1rem 0 .1rem .9rem; color: {TENUE};
  font-size: .98rem; max-width: 52rem; line-height: 1.5;
}}
.objetivo b {{ color: {TINTA}; font-weight: 600; }}

/* ---------- Hallazgos ---------- */
.hallazgos {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.6rem; margin: .4rem 0 2rem 0; }}
.hallazgo {{ border-top: 2px solid {AQUA}; padding-top: .8rem; }}
.hallazgo .et {{ font-family: {FUENTE_MONO}; font-size: .72rem; color: {AQUA}; letter-spacing: .1em; }}
.hallazgo .dato {{
  font-family: {FUENTE_TITULO}; font-size: 2.1rem; line-height: 1.05; margin: .35rem 0 .45rem 0;
  color: {TINTA};
}}
.hallazgo .dato span {{ color: {AQUA}; }}
.hallazgo p {{ color: {TENUE}; font-size: .93rem; line-height: 1.45; margin: 0; }}
.hallazgo p b {{ color: {TINTA}; font-weight: 600; }}

/* ---------- Bloques de gráfica ---------- */
.g-titulo {{
  font-family: {FUENTE_TEXTO}; font-weight: 700; font-size: 1.18rem; color: {TINTA};
  margin: 1.4rem 0 .15rem 0; line-height: 1.25;
}}
.g-sub {{ color: {TENUE}; font-size: .9rem; margin-bottom: .3rem; }}
.g-fuente {{
  font-family: {FUENTE_MONO}; font-size: .68rem; color: #6F9C97; margin: -.2rem 0 1rem 0;
}}
.lectura {{
  background: {PANEL}; padding: .9rem 1.1rem; margin: .4rem 0 1.4rem 0;
  font-size: .95rem; line-height: 1.5; color: {TINTA}; border-radius: 2px;
}}
.lectura::before {{ content: "↳ LECTURA  "; font-family: {FUENTE_MONO}; font-size: .72rem; color: {FOCO}; letter-spacing: .08em; }}
.foco {{ color: {FOCO}; font-weight: 700; }}
.aviso {{
  border: 1px dashed {CORAL}; color: {TINTA}; padding: .7rem 1rem; font-size: .9rem;
  margin: .6rem 0 1.2rem 0;
}}
.aviso b {{ color: {CORAL}; }}
.separador {{ border-top: 1px solid {LINEA}; margin: 2.2rem 0 .4rem 0; }}

/* ---------- Tabla supuestos ---------- */
.supuestos {{ width: 100%; border-collapse: collapse; margin: .6rem 0 1.4rem 0; font-size: .92rem; }}
.supuestos th {{
  text-align: left; font-family: {FUENTE_MONO}; font-size: .7rem; letter-spacing: .1em;
  color: {AQUA}; text-transform: uppercase; border-bottom: 1px solid {LINEA}; padding: .5rem .6rem .5rem 0;
}}
.supuestos td {{ border-bottom: 1px solid {LINEA}; padding: .75rem .8rem .75rem 0; vertical-align: top; color: {TENUE}; }}
.supuestos td:first-child {{ color: {TINTA}; font-weight: 600; width: 18%; }}
.veredicto {{ font-family: {FUENTE_MONO}; font-size: .75rem; padding: .1rem .45rem; white-space: nowrap; }}
.v-si {{ background: rgba(94,234,212,.15); color: {AQUA}; }}
.v-parcial {{ background: rgba(255,200,87,.15); color: {FOCO}; }}
.v-no {{ background: rgba(255,138,101,.15); color: {CORAL}; }}

/* ---------- Widgets ---------- */
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div {{
  background: {PANEL}; border-color: {LINEA};
}}
span[data-baseweb="tag"] {{ background: rgba(94,234,212,.18) !important; }}
span[data-baseweb="tag"] span {{ color: {TINTA} !important; }}
div[data-testid="stRadio"] label p, div[data-testid="stCheckbox"] label p {{ font-size: .9rem; }}

/* ---------- Mini marcador y cara a cara ---------- */
.mini {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin: .2rem 0 .8rem 0; }}
.mini div {{ border-top: 1px solid {LINEA}; padding-top: .45rem; }}
.mini .k {{ font-family: {FUENTE_MONO}; font-size: .66rem; color: {TENUE}; letter-spacing: .08em; text-transform: uppercase; }}
.mini .v {{ font-family: {FUENTE_MONO}; font-size: 1.35rem; font-weight: 600; color: {TINTA}; }}
.mini .v.f {{ color: {FOCO}; }}
.cara {{ width: 100%; border-collapse: collapse; font-size: .9rem; margin: .4rem 0 1rem 0; }}
.cara th {{ font-family: {FUENTE_TITULO}; font-weight: 400; font-size: 1.05rem; text-transform: uppercase;
  padding: .4rem .6rem; border-bottom: 1px solid {LINEA}; }}
.cara td {{ padding: .42rem .6rem; border-bottom: 1px solid {LINEA}; vertical-align: middle; }}
.cara td.ind {{ color: {TENUE}; text-align: center; width: 30%; font-size: .85rem; }}
.cara td.a {{ text-align: right; width: 35%; }}
.cara td.b {{ text-align: left; width: 35%; }}
.cara .bar {{ display: inline-block; height: 9px; vertical-align: middle; border-radius: 1px; }}
.cara .num {{ font-family: {FUENTE_MONO}; color: {TINTA}; margin: 0 .5rem; font-size: .88rem; }}
.cara .gana {{ font-weight: 700; }}

@media (max-width: 900px) {{
  .hero {{ grid-template-columns: 1fr; }}
  .hero-arte {{ display: none; }}
  .marcador {{ grid-template-columns: repeat(2, 1fr); }}
  .cifra {{ border-right: none; padding-left: 0 !important; }}
  .hallazgos {{ grid-template-columns: 1fr; }}
}}
</style>
"""
