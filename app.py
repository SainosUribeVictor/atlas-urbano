"""
ATLAS URBANO 1950–2020
Dashboard del proyecto "Análisis de la distribución urbana alrededor del mundo"
(ESCOM-IPN · Administración de Proyectos de TI · 7AV1)

Ejecutar:  streamlit run app.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import datos
import estilo as E
import graficas as G
import insights as ins

st.set_page_config(page_title="Atlas urbano 1950–2020", page_icon="🗺️",
                   layout="wide", initial_sidebar_state="expanded")
st.markdown(E.CSS, unsafe_allow_html=True)

ST_NUEVO = tuple(int(p) for p in st.__version__.split(".")[:2] if p.isdigit()) >= (1, 50)


# ==========================================================================
# Datos
# ==========================================================================
@st.cache_data(show_spinner="Cargando datos de Our World in Data…")
def cargar():
    d = datos.cargar_todo()
    largo, meta = datos.catalogo(d)
    return d, largo, meta, datos.fuentes(), datos.faltantes(), datos.recomendadas_faltantes()


D, CAT, META, FUENTES, FALTANTES, RECOMENDADAS = cargar()

_base = D["asent_share"]
_paises = (_base[_base["es_pais"]].drop_duplicates("Code")
           .set_index("Code")[["Entity", "Entidad"]].sort_values("Entidad"))
NOMBRE = _paises["Entidad"].to_dict()
ENTITY = _paises["Entity"].to_dict()
REGION_DE = D["regiones"].set_index("Code")["region"].to_dict()
ES_A_EN = {v: k for k, v in datos.REGIONES_ES.items()}


def nombre(code: str) -> str:
    return NOMBRE.get(code, code)


# ==========================================================================
# Componentes
# ==========================================================================
def html(s: str):
    st.markdown(s, unsafe_allow_html=True)


def grafica(fig: go.Figure, alto: int = 420, key: str | None = None):
    fig.update_layout(height=alto)
    cfg = {"displayModeBar": False}
    if ST_NUEVO:
        st.plotly_chart(fig, width="stretch", theme=None, config=cfg, key=key)
    else:
        st.plotly_chart(fig, use_container_width=True, theme=None, config=cfg, key=key)


def capitulo(n: str, titulo: str, objetivo: str):
    html(f'<div class="capitulo"><div class="n">{n}</div><div><h2>{titulo}</h2>'
         f'<div class="objetivo">{objetivo}</div></div></div>')


def hallazgos(items: list[tuple[str, str]]):
    bloques = "".join(f'<div class="hallazgo"><div class="et">HALLAZGO {i:02d}</div><div class="dato">{dato}</div>'
                      f'<p>{txt}</p></div>' for i, (dato, txt) in items)
    html(f'<div class="hallazgos">{bloques}</div>')


def titulo(t: str, sub: str | None = None):
    html(f'<div class="g-titulo">{t}</div>' + (f'<div class="g-sub">{sub}</div>' if sub else ""))


def fuente(t: str):
    html(f'<div class="g-fuente">FUENTE · {t} · vía Our World in Data</div>')


def lectura(t: str):
    html(f'<div class="lectura">{t}</div>')


def separador():
    html('<div class="separador"></div>')


def foco_html(t: str) -> str:
    return f'<span class="foco">{t}</span>'


def mini(items: list[tuple[str, str, bool]]):
    html('<div class="mini">' + "".join(
        f'<div><div class="k">{k}</div><div class="v{" f" if f else ""}">{v}</div></div>' for k, v, f in items)
        + "</div>")


# ==========================================================================
# Filtros globales
# ==========================================================================
with st.sidebar:
    html('<div class="kicker">Filtros</div>')
    codigos = list(NOMBRE)
    foco = st.selectbox("País foco", codigos, index=codigos.index("MEX") if "MEX" in codigos else 0,
                        format_func=nombre, help="Se resalta en ámbar en todas las gráficas.")
    sugeridos = [c for c in ["USA", "BRA", "CHN", "IND", "NGA"] if c in codigos and c != foco]
    comparar = st.multiselect("Comparar con", [c for c in codigos if c != foco], default=sugeridos,
                              format_func=nombre)
    a0, a1 = st.select_slider("Periodo", options=list(range(1950, 2021, 5)), value=(1950, 2020))
    if a1 - a0 < 5:
        a0 = a1 - 5
    regiones_sel = st.multiselect("Regiones", datos.CONTINENTES, default=datos.CONTINENTES,
                                  help="Filtra rankings, mapas y dispersiones.")
    min_pob = st.select_slider(
        "Tamaño mínimo de país", options=[0, 100_000, 1_000_000, 5_000_000, 10_000_000], value=1_000_000,
        format_func=lambda v: "todos" if v == 0 else ins.pob(v), help="Evita que microestados dominen los rankings.")
    proy = st.toggle("Incluir proyecciones", value=False, help="Proyecciones de la fuente hasta 2050.")

regiones_sel = regiones_sel or datos.CONTINENTES
VALIDOS = (ins.paises_validos(D, min_pob) if min_pob else set(NOMBRE))
VALIDOS = {c for c in VALIDOS if REGION_DE.get(c) in regiones_sel}
SEL = [foco] + comparar
AÑO_MAX = 2050 if proy else a1

TODOS = ins.paises_validos(D, min_pob) if min_pob else set(NOMBRE)


def seguro(f, *args):
    """Si la selección es muy chica para calcular un hallazgo, se usa el universo completo."""
    try:
        if len(VALIDOS) < 15:
            raise ValueError("selección pequeña")
        return f(D, VALIDOS, *args)
    except Exception:
        return f(D, TODOS, *args)


I1 = seguro(ins.objetivo1, a0, a1)
I2 = seguro(ins.objetivo2, a0, a1)
I3 = seguro(ins.objetivo3, a1)
I4 = seguro(ins.objetivo4, a0, a1)
IU = ins.umbrales(D)

# ==========================================================================
# Portada
# ==========================================================================
html(f"""
<div class="hero">
  <div class="hero-texto">
    <div class="kicker">Atlas urbano · {a0}–{a1} · Our World in Data</div>
    <h1>¿Dónde vive<br><em>el mundo?</em></h1>
    <p class="lead">Ciudades, pueblos y campo: cómo se repartió la población, quién se urbanizó más rápido,
    cómo se vive en la ciudad y qué tiene que ver con la riqueza.</p>
    <div class="equipo">ESCOM · IPN · Administración de Proyectos de TI · 7AV1<br>
    <b>Díaz Morales Zaira Monserrat · Sainos Uribe Victor Miguel · Trejo Salinas Jared</b></div>
  </div>
  <div class="hero-arte">{E.mapa_calles_svg()}</div>
</div>
<div class="marcador">
  <div class="cifra"><div class="kicker">Vive en ciudades</div>
    <div class="num">{I1['ciu_ini']:.0f}<small>%</small> <span class="flecha">→</span> {I1['ciu_fin']:.0f}<small>%</small></div>
    <div class="det">población mundial, {a0} → {a1}</div></div>
  <div class="cifra"><div class="kicker">Personas en ciudades</div>
    <div class="num">×{I1['ciu_abs_fin'] / I1['ciu_abs_ini']:.1f}</div>
    <div class="det">{ins.pob(I1['ciu_abs_ini'])} → {ins.pob(I1['ciu_abs_fin'])}</div></div>
  <div class="cifra"><div class="kicker">Mayoría urbana desde</div>
    <div class="num">{I2['año_mayoria']}</div>
    <div class="det">según definiciones nacionales (ONU)</div></div>
  <div class="cifra"><div class="kicker">Las 100 mayores ciudades</div>
    <div class="num">×{I2['top100_fin'] / I2['top100_ini']:.1f}</div>
    <div class="det">{ins.pob(I2['top100_ini'])} → {ins.pob(I2['top100_fin'])} hab.</div></div>
</div>
""")

tabs = st.tabs(["01 · Distribución", "02 · Tendencias", "03 · Condiciones de vida",
                "04 · Riqueza", "✦ Explorador", "Notas"])

ASENT = ["Ciudades", "Pueblos y suburbios", "Áreas rurales"]

# ==========================================================================
# 01 · Distribución
# ==========================================================================
with tabs[0]:
    capitulo("01", "Ciudades, pueblos y campo",
             "<b>Objetivo 1 ·</b> ¿Cómo se reparte la población entre ciudades, pueblos y áreas rurales?")
    cruce = I1["cruce"]
    hallazgos([
        (1, (f"{I1['ciu_ini']:.0f}% <span>→</span> {I1['ciu_fin']:.0f}%",
             f"vive en <b>ciudades</b> ({a0}–{a1}). Lo rural bajó a <b>{I1['rur_fin']:.0f}%</b>.")),
        (2, (f"≈{cruce:.0f}" if cruce else "—",
             f"las ciudades <b>superan a lo rural</b> en el mundo. Países mayoritariamente rurales: "
             f"{I1['mayoria_rural_ini']} → <b>{I1['mayoria_rural_fin']}</b>.")),
        (3, (f"+{(I1['rur_abs_fin'] - I1['rur_abs_ini']) / 1e6:,.0f}<span> M</span>",
             "personas más en el campo: su proporción cae, pero <b>lo rural no se vacía</b>.")),
    ])

    opciones_ent = ["World"] + datos.CONTINENTES + datos.INGRESOS + [ENTITY[c] for c in SEL]
    etiq = lambda e: datos.REGIONES_ES.get(e, datos.PAISES_ES.get(e, e))  # noqa: E731
    c0, _ = st.columns([1, 2])
    with c0:
        ent = st.selectbox("Ver", opciones_ent, format_func=etiq, key="ent_comp", label_visibility="collapsed")
    ent_en = ES_A_EN.get(ent, ent)

    s = D["asent_share"]
    c1, c2 = st.columns([1.3, 1], gap="large")
    with c1:
        titulo(f"{etiq(ent)}: reparto de la población", "% por tipo de asentamiento")
        sx = s[(s["Entity"] == ent_en) & s["Year"].between(a0, AÑO_MAX)].dropna(subset=["Ciudades"]).sort_values("Year")
        fc = ins.foco_asentamientos(D, ent_en, a0, a1).get("cruce")
        grafica(G.area_composicion(sx, a1 if proy else None, fc if fc and a0 <= fc <= AÑO_MAX else None),
                380, key="comp_area")
        fuente("European Commission, JRC (2025)")
    with c2:
        ax = D["asent_abs"]
        ax = ax[(ax["Entity"] == ent_en) & ax["Year"].between(a0, a1)].dropna(subset=["Ciudades"]).sort_values("Year")
        esc, uni = (1e9, "mil millones") if len(ax) and ax[ASENT].max().max() > 2e9 else (1e6, "millones")
        titulo("En números absolutos", f"personas ({uni})")
        largo_abs = ax.melt(id_vars=["Year"], value_vars=ASENT, var_name="tipo", value_name="v")
        largo_abs["v"] = largo_abs["v"] / esc
        fig = go.Figure()
        for col in ASENT:
            g = largo_abs[largo_abs["tipo"] == col]
            fig.add_scatter(x=g["Year"], y=g["v"], mode="lines", name=col, line=dict(width=3, color=E.ASENT_COLORES[col]),
                            hovertemplate=f"{col}: %{{y:,.2f}}<extra>%{{x}}</extra>")
            if len(g):
                fig.add_annotation(x=g["Year"].iloc[-1], y=g["v"].iloc[-1], text=col.split(" ")[0], showarrow=False,
                                   xanchor="left", xshift=6, font=dict(color=E.ASENT_COLORES[col], size=12))
        fig.update_xaxes(range=[a0, a1 + (a1 - a0) * 0.18])
        fig.update_layout(showlegend=False, hovermode="x unified")
        grafica(fig, 380, key="comp_abs")
        fuente("European Commission, JRC (2025)")

    F = ins.foco_asentamientos(D, ENTITY[foco], a0, a1)
    if F:
        lectura(f"{foco_html(nombre(foco))}: ciudades {F['ciu_ini']:.0f}% → <b>{F['ciu_fin']:.0f}%</b>, "
                f"rural {F['rur_ini']:.0f}% → <b>{F['rur_fin']:.0f}%</b>"
                + (f" · cruce ≈{F['cruce']:.0f} (mundo ≈{cruce:.0f})" if F["cruce"] and cruce else ""))

    separador()
    titulo("Cada continente, a su ritmo", f"Composición {a0}–{a1}: aqua = ciudades · lila = pueblos · coral = rural")
    ents = [(ES_A_EN[c], c) for c in datos.CONTINENTES]
    grafica(G.multiples_composicion(s, ents, a0, a1), 470, key="multiples")
    fuente("European Commission, JRC (2025)")

    separador()
    titulo("El mapa de la distribución")
    m1, m2 = st.columns([1, 1.4])
    with m1:
        cat = st.radio("Categoría", ASENT, horizontal=True, label_visibility="collapsed", key="cat_mapa")
    with m2:
        años_mapa = [y for y in sorted(s["Year"].unique()) if a0 <= y <= AÑO_MAX]
        año_mapa = st.select_slider("Año", años_mapa, value=a1, key="año_mapa", label_visibility="collapsed")
    mx = s[s["es_pais"] & (s["Year"] == año_mapa)].dropna(subset=[cat])
    cm1, cm2 = st.columns([1.7, 1], gap="medium")
    with cm1:
        grafica(G.coropleta(mx[mx["Code"].isin(VALIDOS) | (mx["Code"] == foco)], cat, foco,
                            -1 if cat == "Áreas rurales" else 1, "%", (0, 100)), 430, key="mapa_asent")
    with cm2:
        grafica(G.ranking(mx[mx["Code"].isin(VALIDOS)], cat, foco, "%", n=8), 430, key="rank_asent")
    fuente(f"European Commission, JRC (2025) · {cat} · {año_mapa}")

    separador()
    titulo(f"{a0} contra {a1}, por región", f"barra tenue = {a0} · barra sólida = {a1}")
    filas = ["World"] + [ES_A_EN[c] for c in datos.CONTINENTES + datos.INGRESOS] + [ENTITY[c] for c in SEL]
    rx = s[s["Entity"].isin(filas) & s["Year"].isin([a0, a1])].drop_duplicates(["Entity", "Year"]).copy()
    orden = rx[rx["Year"] == a1].sort_values("Ciudades")["Entidad"].drop_duplicates().tolist()
    rx = rx[rx["Entidad"].isin(orden)]
    # cada fila necesita un texto único: los espacios de ancho cero no se ven pero evitan que se fusionen
    rx["fila"] = [f"<b>{e}</b>  <span style='color:{E.TENUE}'>{y}</span>" if y == a1
                  else f"<span style='color:{E.TENUE}'>{y}</span>" + "\u200b" * (i + 1)
                  for i, (e, y) in enumerate(zip(rx["Entidad"], rx["Year"]))]
    rx["_o"] = rx["Entidad"].map({e: i for i, e in enumerate(orden)}) * 2 + (rx["Year"] == a1)
    rx = rx.sort_values("_o")
    fig = go.Figure()
    for col in ASENT:
        fig.add_bar(y=rx["fila"], x=rx[col], name=col, orientation="h",
                    marker=dict(color=E.ASENT_COLORES[col], opacity=np.where(rx["Year"] == a0, 0.45, 1.0)),
                    customdata=rx["Entidad"], hovertemplate=f"%{{customdata}} · {col}: %{{x:.1f}}%<extra></extra>")
    fig.update_layout(barmode="stack", bargap=0.18, legend=dict(traceorder="normal"),
                      margin=dict(l=10, r=20, t=40, b=10))
    fig.update_xaxes(range=[0, 100], ticksuffix="%", side="top")
    fig.update_yaxes(tickfont=dict(size=12, color=E.TINTA), automargin=True, type="category")
    grafica(fig, max(420, 40 * len(orden) + 60), key="barras_regiones")
    fuente("European Commission, JRC (2025)")

# ==========================================================================
# 02 · Tendencias
# ==========================================================================
with tabs[1]:
    capitulo("02", "Quién se urbanizó y qué tan rápido",
             "<b>Objetivo 2 ·</b> ¿Qué países y ciudades cambiaron más y a qué velocidad?")
    hallazgos([
        (4, (f"{I2['mundo_ini']:.0f}% <span>→</span> {I2['mundo_fin']:.0f}%",
             f"población urbana mundial (definición nacional), {a0}–{a1}.")),
        (5, (f"+{I2['top_cambio']:.0f}<span> pp</span>",
             f"<b>{I2['top_pais']}</b>, el que más se urbanizó. Mediana de los países: +{I2['mediana_cambio']:.0f} pp.")),
        (6, (f"{I2['ciudad_rapida_v']:.1f}%<span>/año</span>",
             f"creció <b>{I2['ciudad_rapida']}</b> ({I2['ciu_a0']}–{a1}), la gran ciudad más rápida. "
             f"{I2['n_africa_asia_top20_rapidas']} de las 20 más rápidas están en Asia o África.")),
    ])

    u = D["urb_nac"]
    titulo("Trayectorias de urbanización", "% de población urbana · definición nacional")
    ux = u[u["Entity"].isin(["World"] + [ENTITY[c] for c in SEL]) & u["Year"].between(a0, a1)]
    fig = G.lineas(ux, "Year", "urbano_pct", "Entity", "Entidad", ENTITY[foco])
    fig.add_hline(y=50, line=dict(color=E.LINEA, width=1))
    fig.update_yaxes(range=[0, 100])
    fig.update_xaxes(range=[a0, a1 + (a1 - a0) * 0.2])
    grafica(fig, 420, key="trayectorias")
    fuente("UN DESA, World Urbanization Prospects 2025")

    separador()
    cu = ins.cambio_urbano(D, VALIDOS, a0, a1)
    t1, t2 = st.columns([1, 1])
    with t1:
        modo = st.radio("Orden", ["Más cambio", "Menos cambio"], horizontal=True, label_visibility="collapsed",
                        key="modo_dumbbell")
    with t2:
        n_top = st.slider("Países", 10, 30, 15, key="n_dumbbell", label_visibility="collapsed")
    base = cu.head(n_top) if modo == "Más cambio" else cu.tail(n_top)
    dd = pd.concat([base, cu[cu["Code"].isin(SEL) & ~cu["Code"].isin(base["Code"])]])
    titulo(f"Cuánto cambió la proporción urbana, {a0} → {a1}", "hueco = inicio · sólido = final · número = pp")
    grafica(G.mancuerna(dd, "ini", "fin", foco, "%", etiqueta_ini=str(a0), etiqueta_fin=str(a1)),
            max(380, 26 * len(dd) + 60), key="dumbbell")
    fuente("UN DESA, World Urbanization Prospects 2025")

    separador()
    tc = ins.tabla_ciudades(D, I2["ciu_a0"], a1)
    tcv = tc.dropna(subset=["tcca", "fin"])
    tcv = tcv.merge(D["ciudades"].drop_duplicates("Ciudad")[["Ciudad", "lat", "lon", "Pais"]], on="Ciudad", how="left")
    tcv = tcv[tcv["region"].isin(regiones_sel)]
    titulo(f"Las 100 mayores ciudades: dónde están y qué tan rápido crecen",
           f"tamaño = habitantes {a1} · color = crecimiento anual {I2['ciu_a0']}–{a1}")
    grafica(G.mapa_ciudades(tcv, "fin", "tcca", foco, "crec. anual"), 470, key="mapa_ciudades")
    fuente("European Commission, JRC (2025)")

    titulo("Tamaño contra velocidad", "eje X en escala log · líneas = medianas")
    etiquetar = set(tcv.nlargest(8, "tcca")["Ciudad"]) | set(tcv.nlargest(6, "fin")["Ciudad"]) | \
        set(tcv.nsmallest(3, "tcca")["Ciudad"]) | set(tcv[tcv["Code"].isin(SEL)]["Ciudad"])
    fig = go.Figure()
    for reg_, g in tcv.groupby("region"):
        fig.add_scatter(x=g["fin"], y=g["tcca"], mode="markers", name=reg_,
                        marker=dict(size=11, color=E.REGION_COLORES.get(reg_, E.TENUE), opacity=0.85),
                        customdata=G.cdata(g["Nombre"], g["ini"] / 1e6, g["fin"] / 1e6, g["densidad"]),
                        hovertemplate=f"<b>%{{customdata[0]}}</b><br>{I2['ciu_a0']}: %{{customdata[1]:.1f}} M · {a1}: "
                                      "%{customdata[2]:.1f} M<br>%{y:.2f}% anual<br>%{customdata[3]:,.0f} hab/km²"
                                      "<extra></extra>")
    lab = tcv[tcv["Ciudad"].isin(etiquetar)]
    fig.add_scatter(x=lab["fin"], y=lab["tcca"], mode="text", text=lab["Nombre"], textposition="top center",
                    textfont=dict(size=11, color=[E.FOCO if c == foco else E.TINTA for c in lab["Code"]]),
                    showlegend=False, hoverinfo="skip")
    if len(tcv):
        fig.add_hline(y=tcv["tcca"].median(), line=dict(color=E.LINEA, dash="dot"))
        fig.add_vline(x=tcv["fin"].median(), line=dict(color=E.LINEA, dash="dot"))
    fig.update_xaxes(type="log", title=f"Habitantes {a1}")
    fig.update_yaxes(ticksuffix="%", title="Crecimiento anual")
    grafica(fig, 480, key="ciudades_scatter")
    fuente("European Commission, JRC (2025)")

    separador()
    c1, c2 = st.columns([1.1, 1], gap="large")
    with c1:
        nombres_c = dict(zip(tc["Ciudad"], tc["Nombre"]))
        ciudades_foco = tc[tc["Code"].isin(SEL)]["Ciudad"].tolist()
        defecto = list(dict.fromkeys(["Tokyo", "Jakarta", "Dhaka", "Lagos", "Kinshasa"] + ciudades_foco[:3]))
        elegidas = st.multiselect("Ciudades", sorted(tc["Ciudad"], key=lambda c: nombres_c[c]), default=defecto,
                                  format_func=lambda c: nombres_c[c], key="ciudades_sel", label_visibility="collapsed")
        titulo("Cómo crecieron, una por una", "millones de habitantes")
        cc = D["ciudades"]
        cc = cc[cc["Ciudad"].isin(elegidas) & cc["Year"].between(a0, AÑO_MAX)].assign(m=lambda x: x["poblacion"] / 1e6)
        fig = G.lineas(cc, "Year", "m", "Ciudad", "Nombre",
                       foco_val=cc.loc[cc["Code"] == foco, "Ciudad"].iloc[0] if (cc["Code"] == foco).any() else None,
                       mundo_val=None, unidad="")
        fig.update_xaxes(range=[a0, AÑO_MAX + (AÑO_MAX - a0) * 0.22])
        grafica(fig, 420, key="ciudades_lineas")
    with c2:
        cr = D["crec_300k"]
        cr = cr[cr["Entidad"].isin(datos.CONTINENTES + ["Mundo"]) & cr["Year"].between(a0, AÑO_MAX)]
        hm = cr.pivot_table(index="Entidad", columns="Year", values="tasa_crec")
        hm = hm.reindex([r for r in ["Mundo"] + datos.CONTINENTES if r in hm.index])
        titulo("Velocidad de la urbanización", "cambio anual (%) del peso de ciudades de 300 mil+")
        lim = float(np.nanpercentile(np.abs(hm.values), 95)) if hm.size else 1
        fig = go.Figure(go.Heatmap(z=hm.values, x=hm.columns, y=hm.index, zmid=0, zmin=-lim, zmax=lim,
                                   colorscale=E.ESCALA_DIVERGENTE, xgap=2, ygap=2,
                                   text=np.round(hm.values, 1), texttemplate="%{text}",
                                   textfont=dict(family=E.FUENTE_MONO, size=9),
                                   colorbar=dict(ticksuffix="%", thickness=8),
                                   hovertemplate="%{y} · %{x}: %{z:.2f}%<extra></extra>"))
        fig.update_xaxes(dtick=10, showgrid=False)
        fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(size=12, color=E.TINTA))
        grafica(fig, 420, key="heatmap_crec")
    fuente("European Commission, JRC (2025)")

    separador()
    c1, c2 = st.columns(2, gap="large")
    with c1:
        titulo("¿Cuánta gente vive en ciudades de +1 millón?", "% de la población total")
        pm = CAT[(CAT["ind"] == "pct_1m") & CAT["Year"].between(a0, a1) & ~CAT["proyectado"]]
        pm = pm[pm["Entity"].isin(["World"] + [ES_A_EN[c] for c in datos.CONTINENTES] + [ENTITY[foco]])]
        fig = G.lineas(pm, "Year", "valor", "Entity", "Entidad", ENTITY[foco])
        fig.update_xaxes(range=[a0, a1 + (a1 - a0) * 0.22])
        grafica(fig, 400, key="pct_1m")
        fuente("European Commission, JRC (2025) · cálculo propio con población total")
    with c2:
        cap = D["capital"]
        cap = cap[cap["es_pais"] & cap["Code"].isin(VALIDOS | set(SEL)) & cap["Year"].isin([a0, a1])]
        cp = cap.pivot_table(index=["Code", "Entidad"], columns="Year", values="capital_pct")
        if a0 in cp and a1 in cp:
            cp = cp.dropna().rename(columns={a0: "ini", a1: "fin"}).reset_index()
            top_cap = pd.concat([cp.nlargest(12, "fin"), cp[cp["Code"].isin(SEL)]]).drop_duplicates("Code")
            titulo("Países que viven en su capital", f"% de la población en la capital, {a0} → {a1}")
            grafica(G.mancuerna(top_cap, "ini", "fin", foco, "%", etiqueta_ini=str(a0), etiqueta_fin=str(a1),
                                color_fin=E.LILA), 400, key="capital")
            fuente("European Commission, JRC (2025)")

# ==========================================================================
# 03 · Condiciones de vida
# ==========================================================================
with tabs[2]:
    capitulo("03", "Cómo se vive en la ciudad",
             "<b>Objetivo 3 ·</b> ¿Quién tiene agua, saneamiento, electricidad y transporte?")
    sv_disp = sorted(D["servicios"]["servicio"].unique()) if "servicios" in D else []
    html('<div class="aviso"><b>Ojo:</b> los datos de servicios empiezan en 1990–2000; transporte solo tiene 2020.'
         + ("" if "Saneamiento seguro" in sv_disp else " Falta saneamiento (ver Notas).") + "</div>")
    año3 = I3["año"]
    hallazgos([
        (7, (f"{I3['ele_u_fin']:.0f}% <span>vs</span> {I3['ele_r_fin']:.0f}%",
             f"electricidad urbana vs. rural ({año3}). Brecha mediana en {I3['ele_region_brecha']}: "
             f"<b>{I3['ele_region_brecha_v']:.0f} pp</b>.")),
        (8, (f"{I3['agua_u_ini']:.0f}% <span>→</span> {I3['agua_u_fin']:.0f}%",
             f"agua segura en ciudades: <b>estancada</b> desde {I3['agua_año_ini']}; la rural subió "
             f"{I3['agua_r_ini']:.0f}% → {I3['agua_r_fin']:.0f}%.")),
        (9, (f"{I3['tug_fin']:.0f}%",
             f"de la población urbana vive en <b>tugurios</b> ({año3}). África subsahariana: {I3['tug_ssa']:.0f}%.")),
    ])

    titulo(f"{nombre(foco)} frente al mundo", "raya = un país · rombo = mundo · círculo ámbar = país foco")
    año_ficha = st.select_slider("Año", list(range(2000, 2025)), value=año3, key="año_ficha",
                                 label_visibility="collapsed")

    def ultimo(df, col, filtro=None):
        x = df[df["Year"] <= año_ficha]
        if filtro is not None:
            x = x[filtro(x)]
        return x.sort_values("Year").groupby("Code").tail(1).set_index("Code")[col]

    filas_ficha = []
    S = D.get("servicios")
    for sv in sv_disp:
        for amb in ["Urbano", "Rural"]:
            filas_ficha.append((f"{sv} · {amb.lower()}" + (" ↓" if sv in datos.SERVICIOS_NEGATIVOS else ""),
                                ultimo(S, "valor", lambda x: (x["servicio"] == sv) & (x["ambito"] == amb))))
    if "transporte" in D:
        filas_ficha.append(("Transporte público cercano", D["transporte"].set_index("Code")["transporte_pct"]))
    if "tugurios" in D:
        filas_ficha.append(("Población urbana en tugurios ↓", ultimo(D["tugurios"], "tugurios_pct")))
    if "vivienda" in D:
        filas_ficha.append(("Vivienda inadecuada ↓", ultimo(D["vivienda"], "vivienda_inadecuada_pct")))
    fig = go.Figure()
    for i, (et, serie) in enumerate(filas_ficha):
        y = len(filas_ficha) - i
        mundo = serie.get("OWID_WRL", np.nan)
        pv = serie[serie.index.isin(VALIDOS)].dropna()
        fig.add_scatter(x=pv.values, y=[y] * len(pv), mode="markers", showlegend=False,
                        marker=dict(symbol="line-ns", size=18, line=dict(width=1.3, color="rgba(158,195,190,.45)")),
                        customdata=[nombre(c) for c in pv.index], hovertemplate="%{customdata}: %{x:.1f}%<extra></extra>")
        if not pd.isna(mundo):
            fig.add_scatter(x=[mundo], y=[y], mode="markers", showlegend=False,
                            marker=dict(symbol="diamond", size=12, color=E.TINTA),
                            hovertemplate=f"Mundo: %{{x:.1f}}%<extra>{et}</extra>")
        vf = serie.get(foco, np.nan)
        if not pd.isna(vf):
            fig.add_scatter(x=[vf], y=[y], mode="markers+text", showlegend=False, text=[f"{vf:.0f}%"],
                            textposition="top center", textfont=dict(family=E.FUENTE_MONO, color=E.FOCO, size=12),
                            marker=dict(size=15, color=E.FOCO, line=dict(color=E.FONDO, width=2)),
                            hovertemplate=f"{nombre(foco)}: %{{x:.1f}}%<extra>{et}</extra>")
        else:
            fig.add_annotation(x=101, y=y, text="sin dato", showarrow=False, xanchor="left",
                               font=dict(size=10, color=E.TENUE, family=E.FUENTE_MONO))
    fig.update_yaxes(tickvals=list(range(len(filas_ficha), 0, -1)), ticktext=[f[0] for f in filas_ficha],
                     tickfont=dict(size=12, color=E.TINTA), showgrid=False, range=[0.4, len(filas_ficha) + 0.7])
    fig.update_xaxes(range=[-2, 118], ticksuffix="%", tickvals=[0, 25, 50, 75, 100], side="top")
    grafica(fig, 80 + 58 * len(filas_ficha), key="ficha")
    fuente("World Bank · WHO/UNICEF JMP · UN-Habitat")

    separador()
    sv_sel = st.radio("Servicio", sv_disp, horizontal=True, key="sv_sel", label_visibility="collapsed")
    c1, c2 = st.columns([1.15, 1], gap="large")
    with c1:
        años_sv = sorted(S.loc[S["servicio"] == sv_sel, "Year"].unique())
        año_sv = año3 if año3 in años_sv else años_sv[-1]
        bx = ins.brechas(D, sv_sel, año_sv, VALIDOS)
        if "brecha" in bx:
            bx["Entidad"] = bx["Entity"].map(lambda e: datos.PAISES_ES.get(e, e))
            orden_b = bx.reindex(bx["brecha"].abs().sort_values(ascending=False).index)
            bb = pd.concat([orden_b.head(18), bx[bx["Code"].isin(SEL)]]).drop_duplicates("Code")
            titulo(f"Dónde es mayor la brecha ciudad–campo ({año_sv})", "coral = rural · aqua = urbano · número = pp")
            grafica(G.mancuerna(bb, "Rural", "Urbano", foco, "%", etiqueta_ini="Rural", etiqueta_fin="Urbano",
                                color_ini=E.CORAL), max(420, 26 * len(bb) + 70), key="brechas")
    with c2:
        titulo("Evolución urbano vs. rural", f"Mundo y {nombre(foco)} (ámbar) · punteado = rural")
        fig = go.Figure()
        for ent_, color in (("World", None), (ENTITY[foco], E.FOCO)):
            for amb in ["Urbano", "Rural"]:
                g = S[(S["Entity"] == ent_) & (S["servicio"] == sv_sel) & (S["ambito"] == amb)].sort_values("Year")
                if g.empty:
                    continue
                nom = f"{'Mundo' if ent_ == 'World' else nombre(foco)} · {amb.lower()}"
                fig.add_scatter(x=g["Year"], y=g["valor"], mode="lines", name=nom,
                                line=dict(color=color or (E.AQUA if amb == "Urbano" else E.CORAL), width=3,
                                          dash="solid" if amb == "Urbano" else "dot"),
                                hovertemplate=f"{nom}: %{{y:.1f}}%<extra>%{{x}}</extra>")
        fig.update_yaxes(range=[0, 102], ticksuffix="%")
        fig.update_layout(legend=dict(orientation="h", y=-0.15, yanchor="top"))
        grafica(fig, 420, key="serv_lineas")
    fuente("World Bank · WHO/UNICEF JMP")

    separador()
    titulo("Mapa de servicios", "elige la variable, el ámbito y el año · el filtro deja en el mapa solo a los países que cumplen")
    opciones_sm = list(sv_disp)
    extra_sm = {"Transporte público": ("transporte", "transporte_pct", 1),
                "Población urbana en tugurios": ("tugurios", "tugurios_pct", -1),
                "Vivienda inadecuada": ("vivienda", "vivienda_inadecuada_pct", -1)}
    opciones_sm += [k for k, (clave, _, _) in extra_sm.items() if clave in D]
    c = st.columns([1.25, 1.1, 1.2, 1.45])
    with c[0]:
        var_sm = st.selectbox("Variable", opciones_sm, key="sm_var")
    es_sv = var_sm in sv_disp
    with c[1]:
        amb_sm = st.radio("Ámbito", ["Urbano", "Rural", "Brecha"], horizontal=True, key="sm_amb", disabled=not es_sv,
                          help="Brecha = urbano − rural, en puntos porcentuales.")
    if es_sv:
        base_sm = (S[S["servicio"] == var_sm].pivot_table(index=["Code", "Year"], columns="ambito", values="valor")
                   .reset_index())
        if amb_sm == "Brecha":
            base_sm["v"] = base_sm.get("Urbano") - base_sm.get("Rural")
            sent_sm, uni_sm, rango_sm = -1, "pp", None
        else:
            base_sm["v"] = base_sm.get(amb_sm)
            sent_sm, uni_sm, rango_sm = (-1 if var_sm in datos.SERVICIOS_NEGATIVOS else 1), "%", (0, 100)
    else:
        clave_sm, col_sm, sent_sm = extra_sm[var_sm]
        base_sm = D[clave_sm][["Code", "Year", col_sm]].rename(columns={col_sm: "v"})
        uni_sm, rango_sm = "%", (0, 100)
    base_sm = base_sm.dropna(subset=["v"])
    nombres_sm = pd.Series(NOMBRE, name="Entidad")
    base_sm = base_sm.merge(nombres_sm, left_on="Code", right_index=True, how="left")
    mundo_sm = base_sm[base_sm["Code"] == "OWID_WRL"].set_index("Year")["v"]
    base_sm = base_sm[base_sm["Code"].isin(NOMBRE)]
    conteo_sm = base_sm.groupby("Year").size()
    años_sm = [int(a) for a in conteo_sm[conteo_sm >= 30].index] or [int(a) for a in conteo_sm.index]
    with c[2]:
        año_sm = st.select_slider("Año", años_sm, value=min(años_sm, key=lambda v: abs(v - año3)), key="sm_año")
    ysm = base_sm[(base_sm["Year"] == año_sm) & (base_sm["Code"].isin(VALIDOS) | (base_sm["Code"] == foco))]
    lo_sm, hi_sm = (0.0, 100.0) if rango_sm else (float(np.floor(ysm["v"].min())), float(np.ceil(ysm["v"].max())))
    if lo_sm >= hi_sm:
        hi_sm = lo_sm + 1
    with c[3]:
        if sent_sm > 0:
            corte = st.slider("Mostrar solo países por debajo de", lo_sm, hi_sm, hi_sm, key=f"sm_corte_{var_sm}_{amb_sm}",
                              format="%.0f")
            filtro_sm = ysm["v"] <= corte
        else:
            corte = st.slider("Mostrar solo países por encima de", lo_sm, hi_sm, lo_sm, key=f"sm_corte_{var_sm}_{amb_sm}",
                              format="%.0f")
            filtro_sm = ysm["v"] >= corte
    vis = ysm[filtro_sm]
    vf_sm = ysm.loc[ysm["Code"] == foco, "v"]
    mini([("Países en el mapa", f"{int(vis['Code'].isin(VALIDOS).sum())} de {int(ysm['Code'].isin(VALIDOS).sum())}", False),
          ("Mundo", G.fmt_valor(mundo_sm.get(año_sm, np.nan), uni_sm), False),
          (nombre(foco), G.fmt_valor(vf_sm.iloc[0], uni_sm) if len(vf_sm) else "sin dato", True)])
    cm1, cm2 = st.columns([1.7, 1], gap="medium")
    with cm1:
        grafica(G.coropleta(vis, "v", foco, sent_sm, uni_sm, rango_sm), 450, key="mapa_servicios")
    with cm2:
        grafica(G.ranking(vis[vis["Code"].isin(VALIDOS)], "v", foco, uni_sm, n=9, sentido=sent_sm), 450,
                key="rank_servicios")
    fuente("World Bank · WHO/UNICEF JMP · UN-Habitat")

    separador()
    if "tugurios" in D:
        T = D["tugurios"]
        c1, c2 = st.columns([1.35, 1], gap="large")
        with c1:
            conteo = T[T["es_pais"]].groupby("Year").size()
            años_t = list(conteo[conteo >= 100].index)
            año_t = st.select_slider("Año tugurios", años_t, value=año3 if año3 in años_t else años_t[-1],
                                     key="año_tug", label_visibility="collapsed")
            titulo("Vivir en la ciudad no siempre es vivir bien", f"% de la población urbana en tugurios, {año_t}")
            tx = T[T["es_pais"] & (T["Year"] == año_t) & (T["Code"].isin(VALIDOS) | (T["Code"] == foco))]
            grafica(G.coropleta(tx, "tugurios_pct", foco, -1, "%", (0, 100)), 400, key="mapa_tug")
        with c2:
            titulo("Tugurios por región", "% de la población urbana")
            tr_ = T[T["Entity"].str.contains("UN SDG", na=False) | (T["Entity"] == "World")].copy()
            tr_["Entidad"] = (tr_["Entidad"].str.replace(" (UN SDG)", "", regex=False)
                              .replace({"Sub-Saharan Africa": "África subsahariana",
                                        "Central and Southern Asia": "Asia central y meridional",
                                        "Eastern and South-Eastern Asia": "Asia oriental y sudoriental",
                                        "Latin America and the Caribbean": "América Latina y Caribe",
                                        "Northern Africa and Western Asia": "África norte y Asia occ.",
                                        "Europe and Northern America": "Europa y Norteamérica",
                                        "Oceania": "Oceanía", "Australia and New Zealand": "Australia y NZ"}))
            fig = G.lineas(tr_[tr_["Year"] <= max(a1, 2005)], "Year", "tugurios_pct", "Entity", "Entidad", None)
            fig.update_xaxes(range=[2000, max(a1, 2005) + 9])
            grafica(fig, 400, key="tug_regiones")
        fuente("UN-Habitat")

    if "transporte" in D:
        separador()
        tr = D["transporte"]
        tr = tr[tr["es_pais"] & tr["Code"].isin(VALIDOS | {foco})].dropna(subset=["region"])
        titulo("¿Hay transporte público cerca?", "% de residentes urbanos con acceso conveniente, 2020 · raya = mediana")
        orden_r = tr.groupby("region")["transporte_pct"].median().sort_values().index.tolist()
        fig = go.Figure()
        rng = np.random.default_rng(3)
        for k, reg_ in enumerate(orden_r):
            g = tr[tr["region"] == reg_]
            fig.add_scatter(x=g["transporte_pct"], y=k + rng.uniform(-0.25, 0.25, len(g)), mode="markers",
                            showlegend=False, marker=dict(size=8, color=E.REGION_COLORES.get(reg_, E.TENUE), opacity=0.75),
                            customdata=g["Entidad"], hovertemplate="%{customdata}: %{x:.0f}%<extra></extra>")
            med = g["transporte_pct"].median()
            fig.add_scatter(x=[med, med], y=[k - 0.38, k + 0.38], mode="lines", showlegend=False, hoverinfo="skip",
                            line=dict(color=E.TINTA, width=2))
        ft = tr[tr["Code"] == foco]
        if len(ft):
            fig.add_scatter(x=ft["transporte_pct"], y=[orden_r.index(ft["region"].iloc[0])], mode="markers+text",
                            text=[nombre(foco)], textposition="top center", showlegend=False,
                            textfont=dict(color=E.FOCO, size=12),
                            marker=dict(size=15, color=E.FOCO, line=dict(color=E.FONDO, width=2)), hoverinfo="skip")
        fig.update_yaxes(tickvals=list(range(len(orden_r))), ticktext=orden_r, showgrid=False,
                         tickfont=dict(size=12, color=E.TINTA))
        fig.update_xaxes(range=[0, 103], ticksuffix="%")
        grafica(fig, 380, key="transporte")
        fuente("UN-Habitat (2025)")

# ==========================================================================
# 04 · Riqueza
# ==========================================================================
with tabs[3]:
    capitulo("04", "¿Urbanizarse es hacerse rico?",
             "<b>Supuesto ·</b> la urbanización se asocia con el PIB per cápita (sin implicar causalidad).")
    hallazgos([
        (10, (f"r = {I4['r_nacional_fin']:.2f}",
              f"urbano vs. PIB per cápita ({I4['año']}, def. nacional). Ingreso ×10 ≈ <b>+{I4['pendiente']:.0f} pp</b> urbanos.")),
        (11, (f"{I4['r_degurba_ini']:.2f} <span>→</span> {I4['r_degurba_fin']:.2f}",
              "con DEGURBA la relación es <b>débil y va a la baja</b>: hoy se urbaniza sin enriquecerse.")),
        (12, (f"+{I4['region_mas_v']:.0f}<span> pp</span>",
              f"<b>{I4['region_mas']}</b> es más urbana de lo que su ingreso predice.")),
    ])
    c1, _ = st.columns([1, 1.3])
    with c1:
        defin = st.radio("Definición", ["nacional", "degurba"], horizontal=True, key="defin",
                         format_func=lambda x: "Nacional (ONU)" if x == "nacional" else "Armonizada (DEGURBA)",
                         label_visibility="collapsed")
    tp = ins.tabla_pib(D, defin, VALIDOS)
    BASE_PIB = VALIDOS if tp["Code"].nunique() >= 8 else TODOS
    if BASE_PIB is TODOS:
        tp = ins.tabla_pib(D, defin, TODOS)
        html('<div class="aviso">Tu selección tiene muy pocos países para este capítulo: se muestran todos.</div>')
    conteo_p = tp.groupby("Year").size()
    umbral_p = max(3, int(conteo_p.max() * 0.6)) if len(conteo_p) else 3
    años_p = sorted(int(a) for a, n in conteo_p.items() if n >= umbral_p and a % 5 == 0 and a <= a1)
    años_p = años_p or sorted(int(a) for a, n in conteo_p.items() if n >= umbral_p and a % 5 == 0)[:1]
    titulo("Más ingreso, más ciudad", "burbuja = país (tamaño = población) · eje X log · dale ▶ para ver la evolución")
    anim = tp[tp["Year"].between(a0, max(a1, 2025) if defin == "nacional" and a1 == 2020 else a1)]
    if defin != "nacional":
        anim = anim[anim["Year"] % 5 == 0]
    if anim.empty:
        anim = tp if defin == "nacional" else tp[tp["Year"] % 5 == 0]
        html(f'<div class="aviso">Con esta definición el PIB empieza en {int(tp["Year"].min())}: '
             'se muestran todos los años disponibles.</div>')
    grafica(G.burbujas_animadas(anim, "pib_pc", "urbano_pct", "poblacion", foco, SEL), 620, key="burbujas_pib")
    fuente("UN DESA WUP 2025 + World Bank (nacional) · JRC 2025 + Maddison Project 2023 (DEGURBA)")
    separador()
    c1, _ = st.columns([1, 1.3])
    with c1:
        año_p = st.select_slider("Año del análisis", años_p, value=años_p[-1], key="año_pib")
    rx, rg = ins.residuos(D, defin, año_p, BASE_PIB)
    fx = rx[rx["Code"] == foco]
    if len(fx):
        rf = fx["residuo"].iloc[0]
        lectura(f"{foco_html(nombre(foco))}: {fx['urbano_pct'].iloc[0]:.0f}% urbano; su ingreso predice "
                f"{fx['esperado'].iloc[0]:.0f}% → <b>{abs(rf):.0f} pp {'arriba' if rf > 0 else 'abajo'}</b>.")

    c1, c2 = st.columns(2, gap="large")
    with c1:
        titulo("La relación se debilita", "correlación r entre % urbano y log(PIB per cápita)")
        fig = go.Figure()
        for de, color, nom in (("nacional", E.AQUA, "Nacional"), ("degurba", E.CORAL, "DEGURBA")):
            cr_ = ins.correlacion_por_año(D, de, BASE_PIB)
            cr_ = cr_[cr_["Year"].between(a0, a1)]
            fig.add_scatter(x=cr_["Year"], y=cr_["r"], mode="lines+markers", name=nom, line=dict(color=color, width=3),
                            marker=dict(size=7), customdata=cr_["n"],
                            hovertemplate=f"{nom} %{{x}}: r = %{{y:.2f}} (%{{customdata}} países)<extra></extra>")
        fig.update_yaxes(range=[0, 1])
        grafica(fig, 360, key="r_tiempo")
    with c2:
        titulo("¿Más o menos urbana de lo esperado?", f"diferencia promedio por región ({año_p}), pp")
        rr = rx.dropna(subset=["region"]).groupby("region")["residuo"].mean().sort_values()
        fig = go.Figure(go.Bar(x=rr.values, y=rr.index, orientation="h",
                               marker_color=[E.AQUA if v > 0 else E.CORAL for v in rr.values],
                               text=[f"{v:+.1f}" for v in rr.values], textposition="outside",
                               textfont=dict(family=E.FUENTE_MONO, size=11, color=E.TINTA),
                               hovertemplate="%{y}: %{x:+.1f} pp<extra></extra>"))
        lim = max(abs(rr.min()), abs(rr.max()), 1) * 1.35 if len(rr) else 10
        fig.update_xaxes(range=[-lim, lim], ticksuffix=" pp", zeroline=True, zerolinecolor=E.TENUE)
        fig.update_yaxes(tickfont=dict(size=12, color=E.TINTA))
        grafica(fig, 360, key="residuo_region")
    fuente("Cálculo propio con datos de OWID")

    if "agro" in D:
        separador()
        ag = D["agro"]
        año_ag = min(max(a1, 1991), 2025)
        ag = ag[ag["es_pais"] & ag["Code"].isin(BASE_PIB) & (ag["Year"] == año_ag)].dropna(subset=["agro_pct", "urbano_pct"])
        fig, st_ag = G.dispersion(ag, "urbano_pct", "agro_pct", foco, SEL, unidad_x="%", unidad_y="%")
        titulo(f"Menos campo, menos empleo agrícola: r = {st_ag['r']:.2f}", f"% urbano vs. % del empleo en agricultura, {año_ag}")
        grafica(fig, 420, key="agro")
        fuente("ILO vía World Bank · UN DESA WUP 2025")

# ==========================================================================
# ✦ Explorador
# ==========================================================================
GRUPOS = list(dict.fromkeys(META["grupo"]))


def elegir_indicador(clave: str, defecto: str, solo_pct: bool = False, columnas=None) -> str:
    m = META if not solo_pct else META[META["unidad"].isin(["%", "pp"])]
    grupo_def = m.loc[defecto, "grupo"] if defecto in m.index else m["grupo"].iloc[0]
    grupos = [g for g in GRUPOS if g in set(m["grupo"])]
    cols = columnas or st.columns([1, 1.6])
    with cols[0]:
        grp = st.selectbox("Tema", grupos, index=grupos.index(grupo_def), key=f"{clave}_g")
    opciones = list(m[m["grupo"] == grp].index)
    with cols[1]:
        return st.selectbox("Indicador", opciones, index=opciones.index(defecto) if defecto in opciones else 0,
                            format_func=lambda i: META.loc[i, "nombre"], key=f"{clave}_i")


def serie_ind(ind: str) -> pd.DataFrame:
    x = CAT[CAT["ind"] == ind]
    if not proy:
        x = x[~x["proyectado"]]
    return x[x["Year"] <= AÑO_MAX]


def años_con_datos(x: pd.DataFrame, minimo: int = 20) -> list[int]:
    n = x[x["es_pais"]].groupby("Year").size()
    a = sorted(n[n >= minimo].index) or sorted(n.index)
    return [int(v) for v in a]


with tabs[4]:
    capitulo("✦", "Explorador", "Elige variables, países y ciudades. Todo respeta los filtros del panel lateral.")
    modos = ["Mapa", "Comparar", "Cara a cara", "Ciudades", "Cruce de variables"]
    if hasattr(st, "segmented_control"):
        modo_x = st.segmented_control("Modo", modos, default="Mapa", key="modo_x", label_visibility="collapsed")
    else:
        modo_x = st.radio("Modo", modos, horizontal=True, key="modo_x", label_visibility="collapsed")
    modo_x = modo_x or "Mapa"

    # ---------------- Mapa ----------------
    if modo_x == "Mapa":
        c = st.columns([1, 1.6, 1.4])
        ind = elegir_indicador("map", "urb_nac", columnas=c[:2])
        x = serie_ind(ind)
        años = años_con_datos(x)
        with c[2]:
            año = st.select_slider("Año", años, value=min(años, key=lambda v: abs(v - a1)), key="map_año")
        mt = META.loc[ind]
        xm = x[(x["Year"] == año) & x["es_pais"]]
        xv = xm[xm["Code"].isin(VALIDOS) | (xm["Code"] == foco)]
        mundo = x[(x["Entity"] == "World") & (x["Year"] == año)]["valor"]
        fv = xm[xm["Code"] == foco]["valor"]
        rk = xv[xv["Code"].isin(VALIDOS)].sort_values("valor", ascending=mt["sentido"] < 0).reset_index(drop=True)
        pos = rk.index[rk["Code"] == foco]
        mini([("Mundo", G.fmt_valor(mundo.iloc[0], mt["unidad"]) if len(mundo) else "—", False),
              ("Mediana de países", G.fmt_valor(xv["valor"].median(), mt["unidad"]), False),
              (nombre(foco) + (f" · #{pos[0] + 1} de {len(rk)}" if len(pos) else ""),
               G.fmt_valor(fv.iloc[0], mt["unidad"]) if len(fv) else "sin dato", True)])
        c1, c2 = st.columns([1.7, 1], gap="medium")
        rango = (0, 100) if mt["unidad"] == "%" else None
        with c1:
            grafica(G.coropleta(xv, "valor", foco, mt["sentido"], mt["unidad"], rango), 470, key="x_mapa")
        with c2:
            grafica(G.ranking(xv[xv["Code"].isin(VALIDOS)], "valor", foco, mt["unidad"], n=9,
                              sentido=mt["sentido"] or 1), 470, key="x_rank")
        fuente(f"{mt['fuente']} · {mt['nombre']} · {año}")

    # ---------------- Comparar ----------------
    elif modo_x == "Comparar":
        c = st.columns([1, 1.6])
        ind = elegir_indicador("cmp", "ciu_pct", columnas=c)
        mt = META.loc[ind]
        x = serie_ind(ind)
        x = x.assign(Code=x["Code"].fillna(x["Entity"]))
        ent_opts = (["World"] + [ES_A_EN[r] for r in datos.CONTINENTES if ES_A_EN[r] in set(x["Entity"])]
                    + [ENTITY[c_] for c_ in NOMBRE if ENTITY[c_] in set(x["Entity"])])
        etq = lambda e: datos.REGIONES_ES.get(e, datos.PAISES_ES.get(e, e))  # noqa: E731
        defecto = [e for e in ["World"] + [ENTITY[c_] for c_ in SEL] if e in ent_opts]
        ents = st.multiselect("Países o regiones", ent_opts, default=defecto, format_func=etq, key="cmp_ents")
        xs = x[x["Entity"].isin(ents)]
        años_x = sorted(xs["Year"].unique())
        if len(años_x) > 1:
            titulo(mt["nombre"], f"{mt['unidad']} · {mt['fuente']}")
            fig = G.lineas(xs[xs["Year"].between(min(a0, años_x[-1]), AÑO_MAX)], "Year", "valor", "Entity", "Entidad",
                           ENTITY[foco], unidad=mt["unidad"])
            lo, hi = xs["Year"].between(a0, AÑO_MAX).pipe(lambda m: (xs.loc[m, "Year"].min(), xs.loc[m, "Year"].max()))
            if pd.notna(lo):
                fig.update_xaxes(range=[lo, hi + (hi - lo) * 0.22 + 1])
            grafica(fig, 440, key="cmp_lineas")
        # cambio en el periodo
        ini_a = max(a0, años_x[0]) if años_x else a0
        piv = xs.pivot_table(index=["Entity", "Entidad", "Code"], columns="Year", values="valor", dropna=False)
        ca, cb = st.columns(2, gap="large")
        if len(piv.columns):
            fin_a = max(y for y in piv.columns if y <= AÑO_MAX)
            ult = piv.apply(lambda r: r.dropna().iloc[-1] if r.notna().any() else np.nan, axis=1).rename("valor")
            ult = ult.reset_index().dropna(subset=["valor"])
            with ca:
                titulo("Último dato disponible")
                grafica(G.ranking(ult, "valor", foco, mt["unidad"], n=30, sentido=mt["sentido"] or 1),
                        max(260, 34 * len(ult) + 40), key="cmp_ult")
            ini_cols = [y for y in piv.columns if y >= ini_a]
            if len(ini_cols) > 1:
                y0 = ini_cols[0]
                dd = piv[[y0, fin_a]].dropna().rename(columns={y0: "ini", fin_a: "fin"}).reset_index()
                with cb:
                    titulo(f"Cambio {y0} → {fin_a}")
                    if len(dd):
                        grafica(G.mancuerna(dd, "ini", "fin", foco, mt["unidad"], etiqueta_ini=str(y0),
                                            etiqueta_fin=str(fin_a)), max(260, 34 * len(dd) + 60), key="cmp_cambio")

    # ---------------- Cara a cara ----------------
    elif modo_x == "Cara a cara":
        c = st.columns([1, 1, 1.2])
        with c[0]:
            pa = st.selectbox("País A", codigos, index=codigos.index(foco), format_func=nombre, key="cc_a")
        with c[1]:
            otros = [k for k in codigos if k != pa]
            pb_def = comparar[0] if comparar and comparar[0] in otros else ("USA" if "USA" in otros else otros[0])
            pb = st.selectbox("País B", otros, index=otros.index(pb_def), format_func=nombre, key="cc_b")
        with c[2]:
            año_cc = st.select_slider("Hasta el año", list(range(1950, 2025)), value=max(a1, 2020), key="cc_año")
        inds = [i for i in ["poblacion", "pib_pc", "urb_nac", "ciu_pct", "pue_pct", "rur_pct", "pct_1m", "capital",
                            "crec_300k", "agro", "Electricidad|Urbano", "Electricidad|Rural",
                            "Agua potable segura|Urbano", "Agua potable segura|Rural",
                            "Saneamiento seguro|Urbano", "Saneamiento seguro|Rural", "transporte", "tugurios"]
                if i in META.index]
        sub = CAT[CAT["ind"].isin(inds) & CAT["Code"].isin([pa, pb]) & (CAT["Year"] <= año_cc) & ~CAT["proyectado"]]
        ult = sub.sort_values("Year").groupby(["ind", "Code"]).tail(1).set_index(["ind", "Code"])
        filas_html = []
        for i in inds:
            va = ult["valor"].get((i, pa), np.nan)
            vb = ult["valor"].get((i, pb), np.nan)
            if pd.isna(va) and pd.isna(vb):
                continue
            mt = META.loc[i]
            mx_ = np.nanmax([abs(va), abs(vb)]) or 1
            wa = 0 if pd.isna(va) else abs(va) / mx_ * 100
            wb = 0 if pd.isna(vb) else abs(vb) / mx_ * 100
            gana_a = mt["sentido"] != 0 and not pd.isna(va) and not pd.isna(vb) and (va - vb) * mt["sentido"] > 0
            gana_b = mt["sentido"] != 0 and not pd.isna(va) and not pd.isna(vb) and (vb - va) * mt["sentido"] > 0
            ya = int(ult["Year"].get((i, pa), 0) or 0)
            yb = int(ult["Year"].get((i, pb), 0) or 0)
            filas_html.append(
                f'<tr><td class="a"><span class="num{" gana" if gana_a else ""}" title="{ya}">{G.fmt_valor(va, mt["unidad"])}</span>'
                f'<span class="bar" style="width:{wa * 0.55:.0f}%;background:{E.CORAL if va < 0 else E.FOCO}"></span></td>'
                f'<td class="ind">{mt["nombre"]}</td>'
                f'<td class="b"><span class="bar" style="width:{wb * 0.55:.0f}%;background:{E.CORAL if vb < 0 else E.AQUA}"></span>'
                f'<span class="num{" gana" if gana_b else ""}" title="{yb}">{G.fmt_valor(vb, mt["unidad"])}</span></td></tr>')
        html(f'<table class="cara"><tr><th style="text-align:right;color:{E.FOCO}">{nombre(pa)}</th><th></th>'
             f'<th style="text-align:left;color:{E.AQUA}">{nombre(pb)}</th></tr>{"".join(filas_html)}</table>')
        html('<div class="g-fuente">Último dato disponible hasta el año elegido · negritas = mejor valor cuando aplica</div>')
        c1, c2, c3 = st.columns(3, gap="medium")
        for col_, code, k in ((c1, pa, "cc_ca"), (c2, pb, "cc_cb")):
            with col_:
                titulo(nombre(code), "ciudades · pueblos · rural")
                sx = s[(s["Entity"] == ENTITY[code]) & s["Year"].between(a0, min(año_cc, 2020))].dropna(subset=["Ciudades"])
                grafica(G.area_composicion(sx.sort_values("Year"), leyenda=False), 300, key=k)
        with c3:
            titulo("% urbano (def. nacional)")
            ux = u[u["Entity"].isin([ENTITY[pa], ENTITY[pb], "World"]) & u["Year"].between(a0, año_cc)].copy()
            fig = go.Figure()
            for ent_, color, dash in ((ENTITY[pa], E.FOCO, "solid"), (ENTITY[pb], E.AQUA, "solid"), ("World", E.TINTA, "dot")):
                g = ux[ux["Entity"] == ent_].dropna(subset=["urbano_pct"]).sort_values("Year")
                fig.add_scatter(x=g["Year"], y=g["urbano_pct"], mode="lines", name=g["Entidad"].iloc[0] if len(g) else ent_,
                                line=dict(color=color, width=3, dash=dash), hovertemplate="%{y:.1f}%<extra>%{x}</extra>")
            fig.update_yaxes(range=[0, 100], ticksuffix="%")
            fig.update_layout(legend=dict(orientation="h", y=-0.2, yanchor="top"))
            grafica(fig, 300, key="cc_urb")

    # ---------------- Ciudades ----------------
    elif modo_x == "Ciudades":
        cd = D["ciudades"]
        cd = cd[cd["region"].isin(regiones_sel)]
        if not proy:
            cd = cd[~cd["proyectado"]]
        cd = cd[cd["Year"] <= AÑO_MAX]
        c = st.columns([1.2, 1, 1.2])
        with c[0]:
            metrica = st.radio("Métrica", ["Población", "Densidad", "Crecimiento"], horizontal=True, key="cd_met")
        with c[1]:
            paises_c = sorted(cd["Code"].dropna().unique(), key=nombre)
            pais_c = st.multiselect("País", paises_c, format_func=nombre, key="cd_pais", placeholder="Todos")
        with c[2]:
            años_c = sorted(cd.dropna(subset=["densidad"] if metrica == "Densidad" else ["poblacion"])["Year"].unique())
            año_c = st.select_slider("Año", años_c, value=min(años_c, key=lambda v: abs(v - a1)), key="cd_año")
        if pais_c:
            cd = cd[cd["Code"].isin(pais_c)]
        piv = cd.pivot_table(index="Ciudad", columns="Year", values="poblacion")
        base_a = max(a0, 1975) if año_c - max(a0, 1975) >= 5 else año_c - 5
        tabla = cd[cd["Year"] == año_c].drop_duplicates("Ciudad").set_index("Ciudad")
        if base_a in piv and año_c in piv:
            tabla["crec"] = ((piv[año_c] / piv[base_a]) ** (1 / (año_c - base_a)) - 1) * 100
        else:
            tabla["crec"] = np.nan
        tabla = tabla.reset_index()
        col_m, uni_m = {"Población": ("poblacion", "personas"), "Densidad": ("densidad", ""),
                        "Crecimiento": ("crec", "% anual")}[metrica]
        c1, c2 = st.columns([1.6, 1], gap="medium")
        with c1:
            titulo(f"{metrica} de las mayores ciudades, {año_c}",
                   "tamaño = habitantes · color = " + {"Población": "densidad (hab/km²)", "Densidad": "densidad (hab/km²)",
                                                       "Crecimiento": f"crecimiento anual desde {base_a}"}[metrica])
            color_col = "crec" if metrica == "Crecimiento" else "densidad"
            grafica(G.mapa_ciudades(tabla.dropna(subset=[color_col]), "poblacion", color_col, foco,
                                    "crec." if metrica == "Crecimiento" else "hab/km²",
                                    "%" if metrica == "Crecimiento" else ""), 450, key="cd_mapa")
        with c2:
            titulo(f"Top 15 · {metrica.lower()}")
            rk = tabla.dropna(subset=[col_m]).nlargest(15, col_m)
            grafica(G.ranking(rk.assign(Code=rk["Code"]), col_m, foco, uni_m, n=15, nombre_col="Nombre"), 450, key="cd_rank")
        nombres_c = dict(zip(cd["Ciudad"], cd["Nombre"]))
        top5 = tabla.nlargest(5, "poblacion")["Ciudad"].tolist()
        elegidas = st.multiselect("Ciudades a comparar", sorted(nombres_c, key=nombres_c.get), default=top5,
                                  format_func=nombres_c.get, key="cd_sel")
        if elegidas:
            col_t = "densidad" if metrica == "Densidad" else "poblacion"
            ct = cd[cd["Ciudad"].isin(elegidas) & cd["Year"].between(a0, AÑO_MAX)].dropna(subset=[col_t])
            titulo(f"{'Densidad (hab/km²)' if col_t == 'densidad' else 'Habitantes'} en el tiempo")
            fig = G.lineas(ct, "Year", col_t, "Ciudad", "Nombre", None, None, "personas" if col_t == "poblacion" else "")
            fig.update_yaxes(type="linear")
            if len(ct):
                fig.update_xaxes(range=[ct["Year"].min(), ct["Year"].max() + (ct["Year"].max() - ct["Year"].min()) * 0.2 + 1])
            grafica(fig, 400, key="cd_lineas")
        fuente("European Commission, JRC (2025) · ciudades definidas con imágenes satelitales")

    # ---------------- Cruce ----------------
    else:
        c = st.columns([1, 1.6])
        ind_x = elegir_indicador("cx", "pib_pc", columnas=c)
        c = st.columns([1, 1.6])
        ind_y = elegir_indicador("cy", "Electricidad|Urbano" if "Electricidad|Urbano" in META.index else "urb_nac",
                                 columnas=c)
        mx_, my_ = META.loc[ind_x], META.loc[ind_y]
        x_ = serie_ind(ind_x)
        y_ = serie_ind(ind_y)
        comunes = sorted(set(años_con_datos(x_, 15)) & set(años_con_datos(y_, 15)))
        if not comunes:
            html('<div class="aviso">Estas dos variables no tienen años en común. Prueba otra combinación.</div>')
        else:
            c = st.columns([1.4, 1, 1])
            with c[0]:
                año_x = st.select_slider("Año", comunes, value=min(comunes, key=lambda v: abs(v - a1)), key="cx_año")
            with c[1]:
                logx = st.toggle("Eje X logarítmico", value=mx_["unidad"] in ("US$", "personas"), key="cx_log")
            with c[2]:
                tam_pob = st.toggle("Tamaño = población", value=True, key="cx_tam")
            xy = (x_[(x_["Year"] == año_x) & x_["es_pais"]][["Code", "Entidad", "region", "valor"]].rename(columns={"valor": "X"})
                  .merge(y_[(y_["Year"] == año_x) & y_["es_pais"]][["Code", "valor"]].rename(columns={"valor": "Y"}), on="Code"))
            xy = xy[xy["Code"].isin(VALIDOS)].merge(
                D["urb_nac"].loc[D["urb_nac"]["Year"] == min(max(año_x, 1950), 2025), ["Code", "poblacion"]], on="Code", how="left")
            fig, stt = G.dispersion(xy, "X", "Y", foco, SEL, logx=logx, unidad_x=mx_["unidad"], unidad_y=my_["unidad"],
                                    tam="poblacion" if tam_pob else None)
            fuerza = "fuerte" if abs(stt["r"]) >= 0.6 else ("moderada" if abs(stt["r"]) >= 0.3 else "débil")
            signo = "positiva" if stt["r"] > 0 else "negativa"
            titulo(f"{my_['nombre']} vs. {mx_['nombre'].lower()}",
                   f"{año_x} · {stt['n']} países · r = {stt['r']:.2f} (relación {fuerza} y {signo})"
                   if not pd.isna(stt["r"]) else f"{año_x} · {stt['n']} países")
            fig.update_xaxes(title=mx_["nombre"])
            fig.update_yaxes(title=my_["nombre"])
            grafica(fig, 540, key="cx_fig")
            fuente(f"{mx_['fuente']} · {my_['fuente']} · correlación no implica causalidad")

# ==========================================================================
# Notas
# ==========================================================================
with tabs[5]:
    capitulo("✎", "Notas y método", "Supuestos, definiciones y fuentes.")
    titulo("Supuestos del proyecto vs. datos")
    html(f"""
<table class="supuestos">
<tr><th>Supuesto</th><th>Lo que muestran los datos</th><th>Veredicto</th></tr>
<tr><td>Datos y cobertura</td><td>Población: 1950–2020 casi completa. Servicios: desde 1990–2000; agua segura con
{I3.get('agua_n', '—')} países; transporte solo 2020.</td><td><span class="veredicto v-no">No se cumple</span></td></tr>
<tr><td>Análisis descriptivo</td><td>Tablas, gráficas y comparaciones bastan para ver patrones claros.</td>
<td><span class="veredicto v-si">Se cumple</span></td></tr>
<tr><td>Consistencia temporal</td><td>DEGURBA usa el mismo criterio siempre. Las definiciones nacionales no: el umbral
urbano va de {ins.num(IU.get('min_v'))} hab. ({IU.get('min_pais')}) a {ins.num(IU.get('max_v'))} ({IU.get('max_pais')}).</td>
<td><span class="veredicto v-parcial">Parcial</span></td></tr>
<tr><td>Relación económica</td><td>r = {I4['r_nacional_fin']:.2f} (nacional) pero {I4['r_degurba_fin']:.2f} con DEGURBA, y
bajando. Asociación, no causalidad.</td><td><span class="veredicto v-parcial">Parcial</span></td></tr>
</table>""")

    c1, c2 = st.columns([1, 1.25], gap="large")
    with c1:
        titulo("Dos formas de medir lo urbano")
        html(f"""<p class="muted" style="line-height:1.6;font-size:.93rem">
<b style="color:{E.TINTA}">Nacional (ONU):</b> cada país define qué es urbano. Oficial, pero no comparable.<br><br>
<b style="color:{E.TINTA}">DEGURBA:</b> una sola regla satelital para todos. <b>Ciudades</b> ≥50 mil hab. y ≥1,500 hab/km²;
<b>pueblos y suburbios</b> ≥5 mil hab. y ≥300 hab/km²; <b>rural</b>, el resto.</p>""")
    with c2:
        if "umbral" in D:
            um = D["umbral"].dropna(subset=["umbral"]).reset_index(drop=True)
            titulo(f"Lo «urbano» empieza en {ins.num(IU['min_v'])} hab. en {IU['min_pais']} y en "
                   f"{ins.num(IU['max_v'])} en {IU['max_pais']}", f"umbral urbano nacional, {IU['n']} países")
            yj = np.random.default_rng(5).uniform(-1, 1, len(um))
            fig = go.Figure()
            fig.add_scatter(x=um["umbral"], y=yj, mode="markers", showlegend=False,
                            marker=dict(size=9, color=[E.REGION_COLORES.get(r, E.TENUE) for r in um["region"]], opacity=0.8),
                            customdata=um["Entidad"], hovertemplate="%{customdata}: %{x:,.0f} hab.<extra></extra>")
            lab = um[um["Code"].isin(SEL) | um["umbral"].isin([um["umbral"].min(), um["umbral"].max()])]
            fig.add_scatter(x=lab["umbral"], y=yj[lab.index], mode="markers+text", text=lab["Entidad"],
                            textposition="top center", showlegend=False, hoverinfo="skip",
                            textfont=dict(size=11, color=[E.FOCO if c == foco else E.TINTA for c in lab["Code"]]),
                            marker=dict(size=12, color="rgba(0,0,0,0)",
                                        line=dict(width=2, color=[E.FOCO if c == foco else E.TINTA for c in lab["Code"]])))
            fig.update_xaxes(type="log", tickvals=[100, 1000, 10000, 100000], ticktext=["100", "1,000", "10,000", "100,000"])
            fig.update_yaxes(visible=False, range=[-1.6, 1.8])
            grafica(fig, 300, key="umbral")
            fuente("UN DESA, World Urbanization Prospects 2018")

    if RECOMENDADAS:
        titulo("Datos que sumarían hallazgos",
               "Descárgalos de OWID, descomprímelos y renombra la carpeta con el nombre corto (Windows no acepta rutas largas)")
        html("<ul class='muted' style='font-size:.88rem;line-height:1.7'>" + "".join(
            f"<li><b style='color:{E.TINTA}'>{v}</b> → guárdala como "
            f"<span class='mono' style='color:{E.AQUA}'>data/{datos.carpeta_sugerida(k)}/</span>"
            f"<br><span class='mono' style='font-size:.72rem'>gráfica de OWID: {k}</span></li>"
            for k, v in RECOMENDADAS.items()) + "</ul>")
    titulo("Datasets utilizados")
    st.dataframe(FUENTES, hide_index=True)
    if FALTANTES:
        html(f'<div class="aviso"><b>No encontrado en data/:</b> {", ".join(FALTANTES)}</div>')
