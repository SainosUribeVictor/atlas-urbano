"""
Constructores de gráficas reutilizables (capítulos + Explorador).
Todas devuelven una figura de Plotly ya con el estilo del atlas.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

import estilo as E

PALETA = [E.AQUA, E.LILA, E.CIELO, E.ROSA, E.CORAL, E.ARENA]


def rgba(hex_: str, a: float) -> str:
    h = hex_.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


def cdata(*cols) -> np.ndarray:
    """customdata para Plotly sin que numpy convierta todo a texto."""
    return np.array(list(zip(*[pd.Series(c).tolist() for c in cols])), dtype=object)


def fmt_valor(v: float, unidad: str) -> str:
    if v is None or pd.isna(v):
        return "—"
    if unidad == "personas":
        if abs(v) >= 1e9:
            return f"{v / 1e9:,.2f} mil M"
        if abs(v) >= 1e6:
            return f"{v / 1e6:,.1f} M"
        return f"{v:,.0f}"
    if unidad == "US$":
        return f"${v:,.0f}"
    if unidad in ("%", "pp", "% anual"):
        return f"{v:,.1f}{'%' if unidad == '%' else (' pp' if unidad == 'pp' else '%')}"
    return f"{v:,.2f} {unidad}".strip()


def _sufijo(unidad: str) -> str:
    return "%" if unidad in ("%", "% anual") else (" pp" if unidad == "pp" else "")


def etiqueta_eje(code: str, texto: str, foco: str) -> str:
    return f'<span style="color:{E.FOCO}"><b>{texto}</b></span>' if code == foco else texto


# --------------------------------------------------------------------------
# Mapas
# --------------------------------------------------------------------------
def coropleta(df: pd.DataFrame, col: str, foco: str, sentido: int = 1, unidad: str = "%",
              rango=None, nombre_col: str = "Entidad") -> go.Figure:
    escala = E.ESCALA_MALA if sentido < 0 else E.ESCALA_BUENA
    if unidad in ("personas", "US$"):
        z = np.log10(df[col].clip(lower=1))
        tick = [v for v in range(0, 12) if z.min() - 1 <= v <= z.max() + 1]
        cb = dict(tickvals=tick, ticktext=[fmt_valor(10 ** v, unidad) for v in tick], title="")
    else:
        z = df[col]
        cb = dict(ticksuffix=_sufijo(unidad), title="")
    fig = go.Figure(go.Choropleth(
        locations=df["Code"], z=z, colorscale=escala, marker_line_color=E.FONDO, marker_line_width=0.4,
        zmin=rango[0] if rango else None, zmax=rango[1] if rango else None,
        customdata=cdata(df[nombre_col], [fmt_valor(v, unidad) for v in df[col]]),
        hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]}<extra></extra>",
        colorbar=dict(thickness=10, len=0.6, outlinewidth=0, **cb)))
    if foco:
        fig.add_trace(go.Choropleth(locations=[foco], z=[1], showscale=False, hoverinfo="skip",
                                    colorscale=[[0, "rgba(0,0,0,0)"], [1, "rgba(0,0,0,0)"]],
                                    marker_line_color=E.FOCO, marker_line_width=2.2))
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    return fig


def mapa_ciudades(df: pd.DataFrame, tam_col: str, color_col: str, foco: str, color_titulo: str = "",
                  sufijo_color: str = "%") -> go.Figure:
    """Burbujas de las 100 mayores ciudades sobre el mapa."""
    df = df.dropna(subset=[tam_col, "lat", "lon"])
    ref = 2.0 * df[tam_col].max() / (46 ** 2) if len(df) else 1
    fig = go.Figure()
    fig.add_trace(go.Scattergeo(
        lat=df["lat"], lon=df["lon"], mode="markers",
        marker=dict(size=df[tam_col], sizemode="area", sizeref=ref, sizemin=3,
                    color=df[color_col], colorscale=E.ESCALA_BUENA, opacity=0.85,
                    line=dict(width=[2.5 if c == foco else 0.5 for c in df["Code"]],
                              color=[E.FOCO if c == foco else E.FONDO for c in df["Code"]]),
                    colorbar=dict(thickness=10, len=0.6, outlinewidth=0, ticksuffix=sufijo_color,
                                  title=dict(text=color_titulo, font=dict(size=11, color=E.TENUE)))),
        customdata=cdata(df["Nombre"], df["Pais"], df[tam_col] / 1e6, df[color_col]),
        hovertemplate="<b>%{customdata[0]}</b> · %{customdata[1]}<br>%{customdata[2]:.1f} M hab."
                      f"<br>{color_titulo}: %{{customdata[3]:.1f}}{sufijo_color}<extra></extra>"))
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    return fig


# --------------------------------------------------------------------------
# Barras, líneas, mancuernas
# --------------------------------------------------------------------------
def ranking(df: pd.DataFrame, col: str, foco: str, unidad: str = "%", n: int = 10,
            nombre_col: str = "Entidad", sentido: int = 1) -> go.Figure:
    """Top n y bottom n en una sola gráfica, con el país foco siempre visible."""
    df = df.dropna(subset=[col]).sort_values(col)
    if len(df) > 2 * n:
        parte = pd.concat([df.head(n), df.tail(n)])
        fx = df[(df["Code"] == foco) & ~df["Code"].isin(parte["Code"])]
        df = pd.concat([parte, fx]).sort_values(col)
    bueno, malo = (E.AQUA, E.CORAL) if sentido >= 0 else (E.CORAL, E.AQUA)
    med = df[col].median()
    colores = [E.FOCO if c == foco else (bueno if v >= med else malo) for c, v in zip(df["Code"], df[col])]
    y = [etiqueta_eje(c, t, foco) for c, t in zip(df["Code"], df[nombre_col])]
    fig = go.Figure(go.Bar(x=df[col], y=y, orientation="h", marker_color=colores,
                           text=[fmt_valor(v, unidad) for v in df[col]], textposition="outside",
                           textfont=dict(family=E.FUENTE_MONO, size=10, color=E.TENUE),
                           cliponaxis=False, hovertemplate="%{y}: %{text}<extra></extra>"))
    fig.update_yaxes(tickfont=dict(size=11, color=E.TINTA))
    fig.update_xaxes(showticklabels=False, showgrid=False)
    if unidad in ("personas", "US$"):
        fig.update_xaxes(type="log")
    fig.update_layout(margin=dict(l=10, r=60, t=10, b=10), bargap=0.25)
    return fig


def lineas(df: pd.DataFrame, x: str, y: str, grupo: str, nombre_col: str, foco_val=None,
           mundo_val="World", unidad: str = "%", etiquetas_final: bool = True) -> go.Figure:
    fig = go.Figure()
    for i, (g_id, g) in enumerate(df.dropna(subset=[y]).groupby(grupo, sort=False)):
        g = g.sort_values(x)
        es_foco, es_mundo = g_id == foco_val, g_id == mundo_val
        color = E.FOCO if es_foco else (E.TINTA if es_mundo else PALETA[i % len(PALETA)])
        nom = str(g[nombre_col].iloc[0])
        fig.add_scatter(x=g[x], y=g[y], mode="lines", name=nom,
                        line=dict(color=color, width=4 if es_foco else 2.2, dash="dot" if es_mundo else "solid"),
                        customdata=[fmt_valor(v, unidad) for v in g[y]],
                        hovertemplate=f"{nom}: %{{customdata}}<extra>%{{x}}</extra>")
        if etiquetas_final:
            fig.add_annotation(x=g[x].iloc[-1], y=g[y].iloc[-1], text=nom, showarrow=False, xanchor="left",
                               xshift=6, font=dict(color=color, size=11))
    fig.update_yaxes(ticksuffix=_sufijo(unidad))
    if unidad in ("personas", "US$"):
        fig.update_yaxes(type="log")
    fig.update_layout(showlegend=not etiquetas_final, hovermode="x unified")
    return fig


def mancuerna(df: pd.DataFrame, ini: str, fin: str, foco: str, unidad: str = "%",
              nombre_col: str = "Entidad", etiqueta_ini: str = "inicio", etiqueta_fin: str = "final",
              color_ini: str | None = None, color_fin: str = E.AQUA, mostrar_dif: bool = True) -> go.Figure:
    df = df.assign(_dif=df[fin] - df[ini]).sort_values("_dif")
    y = [etiqueta_eje(c, t, foco) for c, t in zip(df["Code"], df[nombre_col])]
    fig = go.Figure()
    xs, ys = [], []
    for a, b, yy in zip(df[ini], df[fin], y):
        xs += [a, b, None]
        ys += [yy, yy, None]
    fig.add_scatter(x=xs, y=ys, mode="lines", showlegend=False, hoverinfo="skip",
                    line=dict(color="rgba(241,245,242,.22)", width=5))
    fig.add_scatter(x=df[ini], y=y, mode="markers", name=etiqueta_ini,
                    marker=dict(size=10, color=color_ini or E.FONDO, line=dict(color=color_ini or E.TENUE, width=2)),
                    customdata=[fmt_valor(v, unidad) for v in df[ini]],
                    hovertemplate=f"%{{y}}<br>{etiqueta_ini}: %{{customdata}}<extra></extra>")
    fig.add_scatter(x=df[fin], y=y, mode="markers+text" if mostrar_dif else "markers", name=etiqueta_fin,
                    marker=dict(size=12, color=[E.FOCO if c == foco else color_fin for c in df["Code"]]),
                    text=[f"{v:+.0f}" for v in df["_dif"]], textposition="middle right",
                    textfont=dict(family=E.FUENTE_MONO, size=10, color=E.TENUE),
                    customdata=[fmt_valor(v, unidad) for v in df[fin]],
                    hovertemplate=f"%{{y}}<br>{etiqueta_fin}: %{{customdata}}<extra></extra>")
    fig.update_xaxes(ticksuffix=_sufijo(unidad), side="top")
    fig.update_yaxes(tickfont=dict(size=12, color=E.TINTA))
    if unidad in ("personas", "US$"):
        fig.update_xaxes(type="log")
    return fig


def dispersion(df: pd.DataFrame, x: str, y: str, foco: str, sel: list[str], logx: bool = False,
               unidad_x: str = "", unidad_y: str = "", tam: str | None = None,
               tendencia: bool = True, n_etiquetas: int = 3) -> tuple[go.Figure, dict]:
    """Dispersión por región con línea de tendencia; devuelve también r y pendiente."""
    df = df.dropna(subset=[x, y])
    if logx:
        df = df[df[x] > 0]
    fig = go.Figure()
    for reg_, g in df.dropna(subset=["region"]).groupby("region"):
        if tam and tam in g:
            s = np.sqrt(g[tam].fillna(g[tam].median()) / 1e6) * 2.2 + 4
            s = s.clip(5, 46)
        else:
            s = 9
        fig.add_scatter(x=g[x], y=g[y], mode="markers", name=reg_,
                        marker=dict(size=s, color=E.REGION_COLORES.get(reg_, E.TENUE), opacity=0.72,
                                    line=dict(width=0.6, color=E.FONDO)),
                        customdata=cdata(g["Entidad"], [fmt_valor(v, unidad_x) for v in g[x]],
                                         [fmt_valor(v, unidad_y) for v in g[y]]),
                        hovertemplate="<b>%{customdata[0]}</b><br>X: %{customdata[1]}<br>Y: %{customdata[2]}"
                                      "<extra></extra>")
    stats = {"r": np.nan, "n": len(df)}
    if tendencia and len(df) >= 8:
        lx = np.log10(df[x]) if logx else df[x]
        b, a = np.polyfit(lx, df[y], 1)
        stats.update(r=np.corrcoef(lx, df[y])[0, 1], pendiente=b)
        xs = np.linspace(lx.min(), lx.max(), 50)
        fig.add_scatter(x=10 ** xs if logx else xs, y=a + b * xs, mode="lines", showlegend=False,
                        hoverinfo="skip", line=dict(color=E.TINTA, width=2, dash="dash"))
        res = df[y] - (a + b * lx)
        marcar = pd.concat([df.loc[res.nlargest(n_etiquetas).index], df.loc[res.nsmallest(n_etiquetas).index],
                            df[df["Code"].isin(sel)]]).drop_duplicates("Code")
    else:
        marcar = df[df["Code"].isin(sel)]
    fig.add_scatter(x=marcar[x], y=marcar[y], mode="text", text=marcar["Entidad"], textposition="top center",
                    showlegend=False, hoverinfo="skip",
                    textfont=dict(size=11, color=[E.FOCO if c == foco else E.TINTA for c in marcar["Code"]]))
    fx = df[df["Code"] == foco]
    if len(fx):
        fig.add_scatter(x=fx[x], y=fx[y], mode="markers", showlegend=False, hoverinfo="skip",
                        marker=dict(size=20, color="rgba(0,0,0,0)", line=dict(color=E.FOCO, width=3)))
    if logx:
        fig.update_xaxes(type="log")
    fig.update_xaxes(ticksuffix=_sufijo(unidad_x), tickprefix="$" if unidad_x == "US$" else "")
    fig.update_yaxes(ticksuffix=_sufijo(unidad_y), tickprefix="$" if unidad_y == "US$" else "")
    if unidad_y in ("personas", "US$"):
        fig.update_yaxes(type="log")
    return fig, stats


def area_composicion(sx: pd.DataFrame, proy_desde: int | None = None, cruce: float | None = None,
                     leyenda: bool = True) -> go.Figure:
    fig = go.Figure()
    for col in ["Ciudades", "Pueblos y suburbios", "Áreas rurales"]:
        fig.add_scatter(x=sx["Year"], y=sx[col], name=col, stackgroup="uno", mode="lines",
                        line=dict(width=0.6, color=E.ASENT_COLORES[col]),
                        fillcolor=rgba(E.ASENT_COLORES[col], 0.85),
                        hovertemplate=f"{col}: %{{y:.1f}}%<extra>%{{x}}</extra>")
    if cruce:
        fig.add_vline(x=cruce, line=dict(color=E.TINTA, width=1, dash="dot"))
        fig.add_annotation(x=cruce, y=97, text=f"ciudades > rural · ≈{cruce:.0f}", showarrow=False,
                           xanchor="left", xshift=6, font=dict(family=E.FUENTE_MONO, size=11, color=E.TINTA))
    if proy_desde and len(sx) and sx["Year"].max() > proy_desde:
        fig.add_vrect(x0=proy_desde, x1=sx["Year"].max(), fillcolor=E.FONDO, opacity=0.45, line_width=0)
    fig.update_yaxes(range=[0, 100], ticksuffix="%")
    fig.update_layout(hovermode="x unified", showlegend=leyenda)
    return fig


def multiples_composicion(s: pd.DataFrame, entidades: list[tuple[str, str]], a0: int, a1: int,
                          columnas: int = 3) -> go.Figure:
    """Pequeños múltiplos: una mini gráfica de composición por entidad."""
    filas = int(np.ceil(len(entidades) / columnas))
    fig = make_subplots(rows=filas, cols=columnas, shared_xaxes=True, shared_yaxes=True,
                        subplot_titles=[n for _, n in entidades], vertical_spacing=0.12, horizontal_spacing=0.03)
    for i, (ent, _) in enumerate(entidades):
        r, c = i // columnas + 1, i % columnas + 1
        sx = s[(s["Entity"] == ent) & s["Year"].between(a0, a1)].dropna(subset=["Ciudades"]).sort_values("Year")
        for col in ["Ciudades", "Pueblos y suburbios", "Áreas rurales"]:
            fig.add_trace(go.Scatter(x=sx["Year"], y=sx[col], name=col, stackgroup=f"g{i}", mode="lines",
                                     line=dict(width=0.4, color=E.ASENT_COLORES[col]),
                                     fillcolor=rgba(E.ASENT_COLORES[col], 0.85), showlegend=(i == 0),
                                     legendgroup=col, hovertemplate=f"{col}: %{{y:.0f}}%<extra>%{{x}}</extra>"),
                          row=r, col=c)
    fig.update_yaxes(range=[0, 100], ticksuffix="%", dtick=50)
    fig.update_xaxes(dtick=20)
    fig.update_annotations(font=dict(family=E.FUENTE_TITULO, size=13, color=E.TINTA))
    fig.update_layout(hovermode="x unified")
    return fig


def burbujas_animadas(df: pd.DataFrame, x: str, y: str, tam: str, foco: str, sel: list[str],
                      logx: bool = True, unidad_x: str = "US$", unidad_y: str = "%", n_etiquetas: int = 22,
                      cuadro_ms: int = 450) -> go.Figure:
    """Burbujas por país animadas por año (estilo OWID), con línea de tendencia y r en cada cuadro."""
    df = df.dropna(subset=[x, y]).copy()
    if logx:
        df = df[df[x] > 0]
    df[tam] = df[tam].fillna(df[tam].median())
    años = sorted(int(a) for a in df["Year"].unique())
    if not años:
        return go.Figure()
    regiones = [r for r in E.REGION_COLORES if r in set(df["region"].dropna())]
    ref = 2.0 * df[tam].max() / (58 ** 2) if len(df) else 1
    ultimo = df[df["Year"] == años[-1]] if años else df
    etiquetas = set(ultimo.nlargest(n_etiquetas, tam)["Code"]) | set(sel)

    def cuadro(a):
        d = df[df["Year"] == a]
        trazas = []
        for reg_ in regiones:
            g = d[d["region"] == reg_]
            trazas.append(go.Scatter(
                x=g[x], y=g[y], mode="markers", name=reg_, ids=g["Code"].tolist(),
                marker=dict(size=g[tam], sizemode="area", sizeref=ref, sizemin=3,
                            color=E.REGION_COLORES[reg_], opacity=0.78,
                            line=dict(width=[3 if c == foco else 0.6 for c in g["Code"]],
                                      color=[E.FOCO if c == foco else E.FONDO for c in g["Code"]])),
                customdata=cdata(g["Entidad"], [fmt_valor(v, unidad_x) for v in g[x]],
                                 [fmt_valor(v, unidad_y) for v in g[y]], [fmt_valor(v, "personas") for v in g[tam]]),
                hovertemplate="<b>%{customdata[0]}</b><br>PIB pc: %{customdata[1]}<br>Urbano: %{customdata[2]}"
                              "<br>Población: %{customdata[3]}<extra></extra>"))
        lab = d[d["Code"].isin(etiquetas)]
        trazas.append(go.Scatter(
            x=lab[x], y=lab[y], mode="text", text=lab["Entidad"], ids=lab["Code"].tolist(), textposition="top center",
            showlegend=False, hoverinfo="skip",
            textfont=dict(size=[14 if c == foco else 11 for c in lab["Code"]],
                          color=[E.FOCO if c == foco else E.TINTA for c in lab["Code"]])))
        r = np.nan
        xs = ys = []
        if len(d) >= 8:
            lx = np.log10(d[x]) if logx else d[x]
            b, a0 = np.polyfit(lx, d[y], 1)
            r = np.corrcoef(lx, d[y])[0, 1]
            xr = np.linspace(lx.min(), lx.max(), 30)
            xs, ys = (10 ** xr if logx else xr), a0 + b * xr
        trazas.append(go.Scatter(x=xs, y=ys, mode="lines", showlegend=False, hoverinfo="skip",
                                 line=dict(color=E.TINTA, width=1.6, dash="dash")))
        nota = dict(x=0.01, y=0.99, xref="paper", yref="paper", xanchor="left", yanchor="top", showarrow=False,
                    text=f"<b>{a}</b>   r = {r:.2f}" if not np.isnan(r) else f"<b>{a}</b>",
                    font=dict(family=E.FUENTE_MONO, size=22, color=E.TENUE))
        return trazas, nota

    inicial, nota_ini = cuadro(años[-1])
    fig = go.Figure(data=inicial)
    frames = []
    for a in años:
        tr, nota = cuadro(a)
        frames.append(go.Frame(data=tr, name=str(a), layout=go.Layout(annotations=[nota])))
    fig.frames = frames
    fig.update_layout(annotations=[nota_ini])

    xv = df[x]
    if logx:
        fig.update_xaxes(type="log", range=[np.log10(xv.min() * 0.8), np.log10(xv.max() * 1.25)], tickprefix="$")
    else:
        fig.update_xaxes(range=[xv.min(), xv.max()])
    fig.update_yaxes(range=[-3, 105], ticksuffix=_sufijo(unidad_y))

    animar = dict(frame=dict(duration=cuadro_ms, redraw=False), transition=dict(duration=cuadro_ms * 0.7, easing="linear"),
                  fromcurrent=True, mode="immediate")
    fig.update_layout(
        updatemenus=[dict(type="buttons", direction="left", x=0, y=-0.12, xanchor="left", yanchor="top",
                          showactive=False, bgcolor=E.PANEL, bordercolor=E.LINEA, font=dict(color=E.TINTA, size=13),
                          pad=dict(r=8, t=0),
                          buttons=[dict(label="▶  Reproducir", method="animate", args=[None, animar]),
                                   dict(label="❚❚", method="animate",
                                        args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate",
                                                           transition=dict(duration=0))])])],
        sliders=[dict(active=len(años) - 1, x=0.2, y=-0.08, len=0.8, xanchor="left", yanchor="top",
                      pad=dict(t=0, b=0), bgcolor=E.PANEL, activebgcolor=E.AQUA, bordercolor=E.LINEA,
                      tickcolor=E.TENUE, font=dict(family=E.FUENTE_MONO, size=10, color=E.TENUE),
                      currentvalue=dict(visible=False),
                      steps=[dict(label=str(a) if (a % 5 == 0 or a in (años[0], años[-1])) else "", method="animate",
                                  args=[[str(a)], dict(frame=dict(duration=0, redraw=False), mode="immediate",
                                                       transition=dict(duration=0))]) for a in años])],
        margin=dict(l=10, r=20, t=30, b=90),
        legend=dict(orientation="h", y=1.06, x=0, yanchor="bottom"))
    return fig
