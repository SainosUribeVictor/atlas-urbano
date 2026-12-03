"""
Cálculo de hallazgos (insights). Todo se calcula a partir de los datos,
así que si actualizas los CSV, los textos del dashboard cambian solos.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

AÑO_INI, AÑO_FIN = 1950, 2020


# --------------------------------------------------------------------------
# Formato (estilo México: punto decimal, coma de miles)
# --------------------------------------------------------------------------
def pct(x: float, dec: int = 0) -> str:
    return "—" if pd.isna(x) else f"{x:,.{dec}f}%"


def pp(x: float, dec: int = 0) -> str:
    return "—" if pd.isna(x) else f"{x:+,.{dec}f} pp"


def pob(n: float) -> str:
    if pd.isna(n):
        return "—"
    if n >= 1e9:
        return f"{n / 1e9:,.2f} mil millones"
    if n >= 1e6:
        return f"{n / 1e6:,.1f} millones"
    if n >= 1e3:
        return f"{n / 1e3:,.0f} mil"
    return f"{n:,.0f}"


def num(x: float, dec: int = 0) -> str:
    return "—" if pd.isna(x) else f"{x:,.{dec}f}"


# --------------------------------------------------------------------------
# Auxiliares
# --------------------------------------------------------------------------
def poblacion(d: dict, año: int = 2020) -> pd.Series:
    u = d.get("urb_nac")
    if u is None:
        return pd.Series(dtype=float)
    x = u[(u["Year"] == año) & u["es_pais"]].dropna(subset=["poblacion"])
    return x.set_index("Code")["poblacion"]


def paises_validos(d: dict, min_pob: float) -> set[str]:
    """Países con al menos `min_pob` habitantes en 2020 (evita microestados en rankings)."""
    p = poblacion(d)
    return set(p[p >= min_pob].index)


def año_cruce(años, a, b) -> float | None:
    """Primer año (interpolado) en que la serie a supera a la serie b."""
    años, dif = np.asarray(años, float), np.asarray(a, float) - np.asarray(b, float)
    for i in range(1, len(dif)):
        if dif[i - 1] <= 0 < dif[i]:
            return años[i - 1] + (años[i] - años[i - 1]) * (-dif[i - 1]) / (dif[i] - dif[i - 1])
    return None


def regresion_log(x: pd.Series, y: pd.Series) -> dict:
    lx = np.log10(x)
    b, a = np.polyfit(lx, y, 1)
    r = np.corrcoef(lx, y)[0, 1]
    rs = pd.Series(x.rank()).corr(pd.Series(y.rank()))
    return {"pendiente": b, "intercepto": a, "r": r, "rho": rs, "residuo": y - (a + b * lx)}


def _valor(df, entidad, año, col):
    x = df[(df["Entity"] == entidad) & (df["Year"] == año)][col]
    return x.iloc[0] if len(x) else np.nan


# --------------------------------------------------------------------------
# Objetivo 1 – distribución por tipo de asentamiento
# --------------------------------------------------------------------------
def objetivo1(d: dict, validos: set[str], a0: int = AÑO_INI, a1: int = AÑO_FIN) -> dict:
    s = d["asent_share"]
    s = s[~s["proyectado"]]
    w = s[s["Entity"] == "World"].sort_values("Year")
    r = {}
    for col, k in (("Ciudades", "ciu"), ("Pueblos y suburbios", "pue"), ("Áreas rurales", "rur")):
        r[f"{k}_ini"] = _valor(w, "World", a0, col)
        r[f"{k}_fin"] = _valor(w, "World", a1, col)
    r["cruce"] = año_cruce(w["Year"], w["Ciudades"], w["Áreas rurales"])

    a = d.get("asent_abs")
    if a is not None:
        r["rur_abs_ini"] = _valor(a, "World", a0, "Áreas rurales")
        r["rur_abs_fin"] = _valor(a, "World", a1, "Áreas rurales")
        r["ciu_abs_ini"] = _valor(a, "World", a0, "Ciudades")
        r["ciu_abs_fin"] = _valor(a, "World", a1, "Ciudades")

    from datos import CONTINENTES
    cont = s[s["Entidad"].isin(CONTINENTES) & (s["Year"] == a1)].set_index("Entidad")
    r["cont_max"] = cont["Ciudades"].idxmax()
    r["cont_max_v"] = cont["Ciudades"].max()
    r["cont_min"] = cont["Ciudades"].idxmin()
    r["cont_min_v"] = cont["Ciudades"].min()
    r["africa"] = cont["Ciudades"].get("África", np.nan)
    r["europa"] = cont["Ciudades"].get("Europa", np.nan)

    p = s[s["es_pais"] & s["Code"].isin(validos)].pivot_table(index="Entity", columns="Year", values="Áreas rurales")
    r["mayoria_rural_ini"] = int((p[a0] > 50).sum())
    r["mayoria_rural_fin"] = int((p[a1] > 50).sum())
    r["n_paises"] = int(p[a1].notna().sum())
    return r


def foco_asentamientos(d: dict, entidad: str, a0: int = AÑO_INI, a1: int = AÑO_FIN) -> dict:
    s = d["asent_share"]
    s = s[(s["Entity"] == entidad) & ~s["proyectado"]].dropna(subset=["Ciudades"]).sort_values("Year")
    if s.empty:
        return {}
    ini = s[s["Year"] >= a0].iloc[0] if (s["Year"] >= a0).any() else s.iloc[0]
    fin = s[s["Year"] <= a1].iloc[-1] if (s["Year"] <= a1).any() else s.iloc[-1]
    return {
        "ciu_ini": ini["Ciudades"], "ciu_fin": fin["Ciudades"],
        "rur_ini": ini["Áreas rurales"], "rur_fin": fin["Áreas rurales"],
        "cruce": año_cruce(s["Year"], s["Ciudades"], s["Áreas rurales"]),
        "año_ini": int(ini["Year"]), "año_fin": int(fin["Year"]),
    }


# --------------------------------------------------------------------------
# Objetivo 2 – tendencias y crecimiento de las grandes ciudades
# --------------------------------------------------------------------------
def cambio_urbano(d: dict, validos: set[str], a0=AÑO_INI, a1=AÑO_FIN) -> pd.DataFrame:
    u = d["urb_nac"]
    u = u[u["es_pais"] & u["Code"].isin(validos)]
    t = u.pivot_table(index=["Entity", "Entidad", "Code", "region"], columns="Year", values="urbano_pct")
    t = t[[a0, a1]].dropna().rename(columns={a0: "ini", a1: "fin"}).reset_index()
    t["cambio"] = t["fin"] - t["ini"]
    return t.sort_values("cambio", ascending=False)


def tabla_ciudades(d: dict, a0: int = 1975, a1: int = AÑO_FIN) -> pd.DataFrame:
    if a1 <= a0:
        a0 = a1 - 5
    c = d["ciudades"]
    c = c[~c["proyectado"]]
    p = c.pivot_table(index="Ciudad", columns="Year", values="poblacion")
    info = c.drop_duplicates("Ciudad").set_index("Ciudad")[["Nombre", "Code", "region"]]
    t = pd.DataFrame({"ini": p.get(a0), "fin": p.get(a1), "p1950": p.get(1950)}).join(info)
    t["tcca"] = ((t["fin"] / t["ini"]) ** (1 / (a1 - a0)) - 1) * 100
    t["multiplo_1950"] = t["fin"] / t["p1950"]
    if "densidad" in c.columns:
        dens = c[c["Year"] == a1].set_index("Ciudad")["densidad"]
        t["densidad"] = dens
    t["rango"] = t["fin"].rank(ascending=False).astype("Int64")
    return t.reset_index()


def objetivo2(d: dict, validos: set[str], a0: int = AÑO_INI, a1: int = AÑO_FIN) -> dict:
    r = {}
    u = d["urb_nac"]
    w = u[u["Entity"] == "World"].set_index("Year")["urbano_pct"].dropna()
    r["mundo_ini"], r["mundo_fin"] = w.get(a0), w.get(a1)
    r["año_mayoria"] = int(w[w > 50].index.min()) if (w > 50).any() else None

    cu = cambio_urbano(d, validos, a0, a1)
    r["top_pais"], r["top_cambio"] = cu.iloc[0]["Entidad"], cu.iloc[0]["cambio"]
    r["top_ini"], r["top_fin"] = cu.iloc[0]["ini"], cu.iloc[0]["fin"]
    r["mediana_cambio"] = cu["cambio"].median()
    r["n_mas_30"] = int((cu["cambio"] >= 30).sum())
    r["n_paises"] = len(cu)

    tc = tabla_ciudades(d, max(a0, 1975) if a1 - a0 >= 15 else a0, a1).dropna(subset=["tcca"])
    r["ciu_a0"] = max(a0, 1975) if a1 - a0 >= 15 else a0
    r["ciudad_rapida"], r["ciudad_rapida_v"] = tc.loc[tc["tcca"].idxmax(), ["Nombre", "tcca"]]
    r["ciudad_lenta"], r["ciudad_lenta_v"] = tc.loc[tc["tcca"].idxmin(), ["Nombre", "tcca"]]
    c = d["ciudades"]
    c = c[~c["proyectado"]]
    tot = c.groupby("Year")["poblacion"].sum()
    r["top100_ini"], r["top100_fin"] = tot.get(a0), tot.get(a1)
    r["n_africa_asia_top20_rapidas"] = int(tc.nlargest(20, "tcca")["region"].isin(["África", "Asia"]).sum())

    a = d.get("aglo_1m")
    if a is not None:
        a = a[~a["proyectado"]]
        r["mill_ini"] = _valor(a, "World", a0, "pob_1m")
        r["mill_fin"] = _valor(a, "World", a1, "pob_1m")
    return r


# --------------------------------------------------------------------------
# Objetivo 3 – condiciones de vida y servicios
# --------------------------------------------------------------------------
def brechas(d: dict, servicio: str, año: int, validos: set[str]) -> pd.DataFrame:
    s = d["servicios"]
    s = s[(s["servicio"] == servicio) & (s["Year"] == año) & s["es_pais"] & s["Code"].isin(validos)]
    t = s.pivot_table(index=["Entity", "Code", "region"], columns="ambito", values="valor")
    t = t.dropna(subset=[c for c in ("Urbano", "Rural") if c in t.columns]).reset_index()
    if {"Urbano", "Rural"} <= set(t.columns):
        t["brecha"] = t["Urbano"] - t["Rural"]
    return t


def objetivo3(d: dict, validos: set[str], a1: int = AÑO_FIN) -> dict:
    AÑO_FIN = max(min(a1, 2024), 2005)
    r = {"año": AÑO_FIN}
    s = d.get("servicios")
    if s is not None:
        w = s[s["Entity"] == "World"].pivot_table(index="Year", columns=["servicio", "ambito"], values="valor")
        for sv, k in (("Electricidad", "ele"), ("Agua potable segura", "agua"), ("Saneamiento seguro", "san")):
            if (sv, "Urbano") not in w.columns:
                continue
            serie_u, serie_r = w[(sv, "Urbano")].dropna(), w[(sv, "Rural")].dropna()
            r[f"{k}_u_fin"], r[f"{k}_r_fin"] = serie_u.get(AÑO_FIN), serie_r.get(AÑO_FIN)
            r[f"{k}_u_ini"], r[f"{k}_r_ini"] = serie_u.iloc[0], serie_r.iloc[0]
            r[f"{k}_año_ini"] = int(serie_u.index[0])
            b = brechas(d, sv, AÑO_FIN, validos)
            if "brecha" in b:
                med = b.groupby("region")["brecha"].median()
                r[f"{k}_region_brecha"], r[f"{k}_region_brecha_v"] = med.idxmax(), med.max()
                r[f"{k}_n"] = len(b)
    t = d.get("tugurios")
    if t is not None:
        r["tug_ini"] = _valor(t, "World", 2000, "tugurios_pct")
        r["tug_fin"] = _valor(t, "World", AÑO_FIN, "tugurios_pct")
        r["tug_ssa"] = _valor(t, "Sub-Saharan Africa (UN SDG)", AÑO_FIN, "tugurios_pct")
        tp = t[t["es_pais"] & t["Code"].isin(validos) & (t["Year"] == AÑO_FIN)]
        r["tug_mas_50"] = int((tp["tugurios_pct"] > 50).sum())
        r["tug_n"] = len(tp)
    tr = d.get("transporte")
    if tr is not None:
        tp = tr[tr["es_pais"] & tr["Code"].isin(validos)]
        r["trans_mediana"] = tp["transporte_pct"].median()
        med = tp.groupby("region")["transporte_pct"].median()
        r["trans_region_max"], r["trans_region_max_v"] = med.idxmax(), med.max()
        r["trans_region_min"], r["trans_region_min_v"] = med.idxmin(), med.min()
    return r


# --------------------------------------------------------------------------
# Objetivo 4 (supuesto) – urbanización y PIB per cápita
# --------------------------------------------------------------------------
def tabla_pib(d: dict, definicion: str, validos: set[str]) -> pd.DataFrame:
    clave = "urb_nac" if definicion == "nacional" else "urb_degurba_pib"
    g = d[clave]
    g = g[g["es_pais"] & g["Code"].isin(validos)].dropna(subset=["urbano_pct", "pib_pc"])
    g = g[(g["Year"] >= AÑO_INI) & (g["pib_pc"] > 0)]
    if "poblacion" not in g.columns:
        p = d["urb_nac"][["Code", "Year", "poblacion"]]
        g = g.merge(p, on=["Code", "Year"], how="left")
    return g


def correlacion_por_año(d: dict, definicion: str, validos: set[str]) -> pd.DataFrame:
    g = tabla_pib(d, definicion, validos)
    filas = []
    for año, x in g.groupby("Year"):
        if len(x) >= 30 and año % 5 == 0:
            rg = regresion_log(x["pib_pc"], x["urbano_pct"])
            filas.append({"Year": año, "r": rg["r"], "n": len(x)})
    return pd.DataFrame(filas, columns=["Year", "r", "n"])


def objetivo4(d: dict, validos: set[str], a0: int = AÑO_INI, a1: int = AÑO_FIN) -> dict:
    r = {}
    AÑO_FIN = max(a1, 1990)
    r["año"] = AÑO_FIN
    for defin in ("nacional", "degurba"):
        c = correlacion_por_año(d, defin, validos).set_index("Year")["r"]
        c = c[(c.index >= a0) & (c.index <= AÑO_FIN)] if defin == "degurba" else c[c.index <= AÑO_FIN]
        r[f"r_{defin}_fin"] = c.iloc[-1] if len(c) else np.nan
        r[f"r_{defin}_ini"] = c.iloc[0] if len(c) else np.nan
        r[f"r_{defin}_año_ini"] = int(c.index[0]) if len(c) else None
    g = tabla_pib(d, "nacional", validos)
    x = g[g["Year"] == AÑO_FIN].copy()
    rg = regresion_log(x["pib_pc"], x["urbano_pct"])
    x["residuo"] = rg["residuo"]
    r["pendiente"] = rg["pendiente"]
    reg = x.groupby("region")["residuo"].mean()
    r["region_mas"], r["region_mas_v"] = reg.idxmax(), reg.max()
    r["region_menos"], r["region_menos_v"] = reg.idxmin(), reg.min()
    ag = d.get("agro")
    if ag is not None:
        a = ag[ag["es_pais"] & ag["Code"].isin(validos) & (ag["Year"] == AÑO_FIN)].dropna(subset=["agro_pct", "urbano_pct"])
        r["r_agro"] = np.corrcoef(a["agro_pct"], a["urbano_pct"])[0, 1]
    return r


def residuos(d: dict, definicion: str, año: int, validos: set[str]) -> tuple[pd.DataFrame, dict]:
    """Devuelve (tabla con residuo y valor esperado, estadísticos de la regresión)."""
    g = tabla_pib(d, definicion, validos)
    x = g[g["Year"] == año].copy()
    if len(x) < 3:
        return x.assign(residuo=np.nan, esperado=np.nan), {"r": np.nan, "pendiente": np.nan, "intercepto": np.nan}
    rg = regresion_log(x["pib_pc"], x["urbano_pct"])
    x["residuo"] = rg.pop("residuo")
    x["esperado"] = x["urbano_pct"] - x["residuo"]
    return x, rg


# --------------------------------------------------------------------------
# Notas – definiciones
# --------------------------------------------------------------------------
def umbrales(d: dict) -> dict:
    t = d.get("umbral")
    if t is None:
        return {}
    t = t.dropna(subset=["umbral"])
    mn, mx = t.loc[t["umbral"].idxmin()], t.loc[t["umbral"].idxmax()]
    return {"min_pais": mn["Entidad"], "min_v": mn["umbral"], "max_pais": mx["Entidad"], "max_v": mx["umbral"],
            "moda": t["umbral"].mode().iloc[0], "n": len(t)}


if __name__ == "__main__":
    import datos
    d = datos.cargar_todo()
    v = paises_validos(d, 1e6)
    for f in (objetivo1(d, v), objetivo2(d, v), objetivo3(d, v), objetivo4(d, v), umbrales(d),
              objetivo1(d, v, 1980, 2000), objetivo2(d, v, 1980, 2000), objetivo4(d, v, 1980, 2000)):
        print({k: (round(x, 2) if isinstance(x, float) else x) for k, x in f.items()}, "\n")
    print(foco_asentamientos(d, "Mexico"))
