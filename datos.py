"""
Carga y limpieza de los datos de Our World in Data (OWID) sobre urbanización.

Cada dataset vive en data/<slug>/ tal como se descarga de OWID
(CSV + metadata.json + readme.md). Este módulo no depende de Streamlit,
así que se puede probar con `python datos.py`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"

# --------------------------------------------------------------------------
# Catálogos
# --------------------------------------------------------------------------
REGIONES_ES = {
    "Africa": "África",
    "Asia": "Asia",
    "Europe": "Europa",
    "North America": "Norteamérica",
    "South America": "Sudamérica",
    "Oceania": "Oceanía",
    "World": "Mundo",
    "High-income countries": "Ingreso alto",
    "Upper-middle-income countries": "Ingreso medio-alto",
    "Lower-middle-income countries": "Ingreso medio-bajo",
    "Low-income countries": "Ingreso bajo",
}
CONTINENTES = ["África", "Asia", "Europa", "Norteamérica", "Sudamérica", "Oceanía"]
INGRESOS = ["Ingreso bajo", "Ingreso medio-bajo", "Ingreso medio-alto", "Ingreso alto"]

# Nombres en español de los países más consultados (el resto queda como en OWID)
PAISES_ES = {
    "Afghanistan": "Afganistán", "Algeria": "Argelia", "Angola": "Angola", "Argentina": "Argentina",
    "Australia": "Australia", "Austria": "Austria", "Bangladesh": "Bangladés", "Belgium": "Bélgica",
    "Bolivia": "Bolivia", "Botswana": "Botsuana", "Brazil": "Brasil", "Bulgaria": "Bulgaria",
    "Burkina Faso": "Burkina Faso", "Burundi": "Burundi", "Cambodia": "Camboya", "Cameroon": "Camerún",
    "Canada": "Canadá", "Central African Republic": "Rep. Centroafricana", "Chad": "Chad",
    "Chile": "Chile", "China": "China", "Colombia": "Colombia", "Congo": "Congo",
    "Costa Rica": "Costa Rica", "Cote d'Ivoire": "Costa de Marfil", "Cuba": "Cuba", "Czechia": "Chequia",
    "Democratic Republic of Congo": "R. D. del Congo", "Denmark": "Dinamarca",
    "Dominican Republic": "Rep. Dominicana", "Ecuador": "Ecuador", "Egypt": "Egipto",
    "El Salvador": "El Salvador", "Equatorial Guinea": "Guinea Ecuatorial", "Eswatini": "Esuatini",
    "Ethiopia": "Etiopía", "Finland": "Finlandia", "France": "Francia", "Gabon": "Gabón",
    "Gambia": "Gambia", "Germany": "Alemania", "Ghana": "Ghana", "Greece": "Grecia",
    "Guatemala": "Guatemala", "Guinea": "Guinea", "Haiti": "Haití", "Honduras": "Honduras",
    "Hungary": "Hungría", "Iceland": "Islandia", "India": "India", "Indonesia": "Indonesia",
    "Iran": "Irán", "Iraq": "Irak", "Ireland": "Irlanda", "Israel": "Israel", "Italy": "Italia",
    "Jamaica": "Jamaica", "Japan": "Japón", "Jordan": "Jordania", "Kazakhstan": "Kazajistán",
    "Kenya": "Kenia", "Kuwait": "Kuwait", "Laos": "Laos", "Lebanon": "Líbano", "Lesotho": "Lesoto",
    "Liberia": "Liberia", "Libya": "Libia", "Madagascar": "Madagascar", "Malawi": "Malaui",
    "Malaysia": "Malasia", "Mali": "Malí", "Mauritius": "Mauricio", "Mexico": "México",
    "Mongolia": "Mongolia", "Morocco": "Marruecos", "Mozambique": "Mozambique", "Myanmar": "Myanmar",
    "Namibia": "Namibia", "Nepal": "Nepal", "Netherlands": "Países Bajos", "New Zealand": "Nueva Zelanda",
    "Nicaragua": "Nicaragua", "Niger": "Níger", "Nigeria": "Nigeria", "North Korea": "Corea del Norte",
    "Norway": "Noruega", "Oman": "Omán", "Pakistan": "Pakistán", "Palestine": "Palestina",
    "Panama": "Panamá", "Papua New Guinea": "Papúa Nueva Guinea", "Paraguay": "Paraguay", "Peru": "Perú",
    "Philippines": "Filipinas", "Poland": "Polonia", "Portugal": "Portugal", "Qatar": "Catar",
    "Romania": "Rumania", "Russia": "Rusia", "Rwanda": "Ruanda", "Saudi Arabia": "Arabia Saudita",
    "Senegal": "Senegal", "Sierra Leone": "Sierra Leona", "Singapore": "Singapur", "Somalia": "Somalia",
    "South Africa": "Sudáfrica", "South Korea": "Corea del Sur", "South Sudan": "Sudán del Sur",
    "Spain": "España", "Sri Lanka": "Sri Lanka", "Sudan": "Sudán", "Sweden": "Suecia",
    "Switzerland": "Suiza", "Syria": "Siria", "Taiwan": "Taiwán", "Tajikistan": "Tayikistán",
    "Tanzania": "Tanzania", "Thailand": "Tailandia", "Togo": "Togo", "Tunisia": "Túnez",
    "Turkey": "Turquía", "Turkmenistan": "Turkmenistán", "Uganda": "Uganda", "Ukraine": "Ucrania",
    "United Arab Emirates": "Emiratos Árabes Unidos", "United Kingdom": "Reino Unido",
    "United States": "Estados Unidos", "Uruguay": "Uruguay", "Uzbekistan": "Uzbekistán",
    "Venezuela": "Venezuela", "Vietnam": "Vietnam", "Yemen": "Yemen", "Zambia": "Zambia",
    "Zimbabwe": "Zimbabue", "Azerbaijan": "Azerbaiyán", "Georgia": "Georgia", "Hong Kong": "Hong Kong",
    "Bahrain": "Baréin", "Belarus": "Bielorrusia", "Croatia": "Croacia", "Serbia": "Serbia",
}

CIUDADES_ES = {
    "Mexico City": "Ciudad de México", "New York City": "Nueva York", "Tokyo": "Tokio",
    "Beijing": "Pekín", "London": "Londres", "Moscow": "Moscú", "Cairo": "El Cairo",
    "New Delhi": "Nueva Delhi", "Sao Paulo": "São Paulo", "Bogota": "Bogotá",
    "Saint Petersburg": "San Petersburgo", "Paris": "París", "Istanbul": "Estambul",
    "Singapore": "Singapur", "Seoul": "Seúl", "Tehran": "Teherán", "Riyadh": "Riad",
    "Baghdad": "Bagdad", "Yaounde": "Yaundé", "Addis Ababa": "Adís Abeba", "Alexandria": "Alejandría",
    "Cape Town": "Ciudad del Cabo", "Hanoi": "Hanói", "Ho Chi Minh City": "Ciudad Ho Chi Minh",
    "Taipei": "Taipéi", "Khartoum": "Jartum", "Dubai": "Dubái", "Shanghai": "Shanghái",
    "Los Angeles": "Los Ángeles", "Kabul": "Kabul",
}

# Las 100 ciudades más pobladas (JRC/OWID) no traen país: se asigna a mano.
CIUDAD_PAIS = {
    "Abidjan": "CIV", "Accra": "GHA", "Addis Ababa": "ETH", "Ahmedabad": "IND",
    "Alexandria": "EGY", "Amman": "JOR", "Baghdad": "IRQ", "Bandung": "IDN",
    "Bangkok": "THA", "Beijing": "CHN", "Belo Horizonte": "BRA", "Bengaluru": "IND",
    "Bogota": "COL", "Buenos Aires": "ARG", "Cairo": "EGY", "Cape Town": "ZAF",
    "Casablanca": "MAR", "Chaozhou": "CHN", "Chattogram": "BGD", "Chengdu": "CHN",
    "Chennai": "IND", "Chongqing": "CHN", "Colombo": "LKA", "Dar es Salaam": "TZA",
    "Dhaka": "BGD", "Dubai": "ARE", "Faisalabad": "PAK", "Guangzhou": "CHN",
    "Hajipur": "IND", "Hangzhou": "CHN", "Hanoi": "VNM", "Harbin": "CHN",
    "Hefei": "CHN", "Ho Chi Minh City": "VNM", "Hong Kong": "HKG", "Hyderabad": "IND",
    "Islamabad": "PAK", "Istanbul": "TUR", "Jakarta": "IDN", "Johannesburg": "ZAF",
    "Kabul": "AFG", "Kampala": "UGA", "Kano": "NGA", "Kanpur": "IND",
    "Karachi": "PAK", "Khartoum": "SDN", "Kinshasa": "COD", "Kochi": "IND",
    "Kolkata": "IND", "Kozhikode": "IND", "Kuala Lumpur": "MYS", "Lagos": "NGA",
    "Lahore": "PAK", "Lima": "PER", "London": "GBR", "Los Angeles": "USA",
    "Luanda": "AGO", "Lucknow": "IND", "Madrid": "ESP", "Manila": "PHL",
    "Mashhad": "IRN", "Medan": "IDN", "Mexico City": "MEX", "Moscow": "RUS",
    "Mumbai": "IND", "Nagoya": "JPN", "Nairobi": "KEN", "Nanjing": "CHN",
    "New Delhi": "IND", "New York City": "USA", "Onitsha": "NGA", "Osaka": "JPN",
    "Paris": "FRA", "Pune": "IND", "Rio de Janeiro": "BRA", "Riyadh": "SAU",
    "Saint Petersburg": "RUS", "Santiago": "CHL", "Santo Domingo": "DOM",
    "Sao Paulo": "BRA", "Seoul": "KOR", "Shanghai": "CHN", "Shenyang": "CHN",
    "Shenzhen": "CHN", "Singapore": "SGP", "Surabaya": "IDN", "Surat": "IND",
    "Suzhou": "CHN", "Sydney": "AUS", "Taipei": "TWN", "Tehran": "IRN",
    "Tianjin": "CHN", "Tokyo": "JPN", "Toronto": "CAN", "Wenzhou": "CHN",
    "Wuhan": "CHN", "Xi'an": "CHN", "Yangon": "MMR", "Yaounde": "CMR",
    "Zhengzhou": "CHN",
}

# Coordenadas aproximadas (lat, lon) para el mapa de ciudades
CIUDAD_COORDS = {
    "Abidjan": (5.36, -4.01), "Accra": (5.60, -0.19), "Addis Ababa": (9.03, 38.74), "Ahmedabad": (23.02, 72.57),
    "Alexandria": (31.20, 29.92), "Amman": (31.95, 35.93), "Baghdad": (33.31, 44.36), "Bandung": (-6.91, 107.61),
    "Bangkok": (13.76, 100.50), "Beijing": (39.90, 116.40), "Belo Horizonte": (-19.92, -43.94), "Bengaluru": (12.97, 77.59),
    "Bogota": (4.71, -74.07), "Buenos Aires": (-34.60, -58.38), "Cairo": (30.04, 31.24), "Cape Town": (-33.92, 18.42),
    "Casablanca": (33.57, -7.59), "Chaozhou": (23.66, 116.62), "Chattogram": (22.36, 91.78), "Chengdu": (30.57, 104.07),
    "Chennai": (13.08, 80.27), "Chongqing": (29.56, 106.55), "Colombo": (6.93, 79.86), "Dar es Salaam": (-6.79, 39.21),
    "Dhaka": (23.81, 90.41), "Dubai": (25.20, 55.27), "Faisalabad": (31.42, 73.08), "Guangzhou": (23.13, 113.26),
    "Hajipur": (25.69, 85.21), "Hangzhou": (30.27, 120.16), "Hanoi": (21.03, 105.85), "Harbin": (45.80, 126.53),
    "Hefei": (31.82, 117.23), "Ho Chi Minh City": (10.82, 106.63), "Hong Kong": (22.32, 114.17), "Hyderabad": (17.39, 78.49),
    "Islamabad": (33.68, 73.05), "Istanbul": (41.01, 28.98), "Jakarta": (-6.21, 106.85), "Johannesburg": (-26.20, 28.05),
    "Kabul": (34.56, 69.21), "Kampala": (0.35, 32.58), "Kano": (12.00, 8.52), "Kanpur": (26.45, 80.33),
    "Karachi": (24.86, 67.01), "Khartoum": (15.50, 32.56), "Kinshasa": (-4.44, 15.27), "Kochi": (9.93, 76.27),
    "Kolkata": (22.57, 88.36), "Kozhikode": (11.25, 75.78), "Kuala Lumpur": (3.14, 101.69), "Lagos": (6.52, 3.38),
    "Lahore": (31.55, 74.34), "Lima": (-12.05, -77.04), "London": (51.51, -0.13), "Los Angeles": (34.05, -118.24),
    "Luanda": (-8.84, 13.23), "Lucknow": (26.85, 80.95), "Madrid": (40.42, -3.70), "Manila": (14.60, 120.98),
    "Mashhad": (36.30, 59.60), "Medan": (3.59, 98.67), "Mexico City": (19.43, -99.13), "Moscow": (55.76, 37.62),
    "Mumbai": (19.08, 72.88), "Nagoya": (35.18, 136.91), "Nairobi": (-1.29, 36.82), "Nanjing": (32.06, 118.80),
    "New Delhi": (28.61, 77.21), "New York City": (40.71, -74.01), "Onitsha": (6.14, 6.79), "Osaka": (34.69, 135.50),
    "Paris": (48.86, 2.35), "Pune": (18.52, 73.86), "Rio de Janeiro": (-22.91, -43.17), "Riyadh": (24.71, 46.68),
    "Saint Petersburg": (59.93, 30.34), "Santiago": (-33.45, -70.67), "Santo Domingo": (18.49, -69.93),
    "Sao Paulo": (-23.55, -46.63), "Seoul": (37.57, 126.98), "Shanghai": (31.23, 121.47), "Shenyang": (41.81, 123.43),
    "Shenzhen": (22.54, 114.06), "Singapore": (1.35, 103.82), "Surabaya": (-7.25, 112.75), "Surat": (21.17, 72.83),
    "Suzhou": (31.30, 120.58), "Sydney": (-33.87, 151.21), "Taipei": (25.03, 121.57), "Tehran": (35.69, 51.39),
    "Tianjin": (39.34, 117.36), "Tokyo": (35.68, 139.69), "Toronto": (43.65, -79.38), "Wenzhou": (28.00, 120.67),
    "Wuhan": (30.59, 114.31), "Xi'an": (34.34, 108.94), "Yangon": (16.84, 96.17), "Yaounde": (3.85, 11.50),
    "Zhengzhou": (34.75, 113.63),
}

# Slugs (nombre de carpeta) de cada dataset. Si un slug no existe, se omite.
SLUGS = {
    "asent_share": "share-of-population-living-in-cities-towns-and-villages",
    "asent_abs": "population-of-cities-towns-and-villages",
    "degurba": "share-of-people-living-in-urban-and-rural-areas-degurba",
    "urb_pib_nac": "urbanization-vs-gdp",
    "urb_pib_degurba": "share-of-the-population-living-in-urban-areas-vs-gdp-per-capita",
    "crec_300k": "annual-rate-of-change-in-urban-populations",
    "aglo_1m": "urban-agglomerations-more-than-1-million",
    "ciudades_pob": "population-of-the-worlds-largest-cities",
    "ciudades_dens": "population-density-by-city",
    "capital_share": "share-of-population-living-in-the-capital-city",
    "capital_pob": "number-of-people-living-in-the-capital-city-european-commission",
    "electricidad": "access-to-electricity-urban-vs-rural",
    "agua": "share-of-the-urban-and-rural-population-using-safely-managed-drinking-water-services",
    "agua_alt": "drinking-water",
    "saneamiento": "share-of-the-urban-and-rural-population-using-safely-managed-sanitation-services",
    "cocina": "share-of-the-rural-and-urban-population-with-access-to-clean-fuels-for-cooking",
    "desnutricion": "share-of-children-who-are-stunted-in-urban-and-rural-areas",
    "transporte": "share-of-city-residents-with-convenient-access-to-public-transport",
    "tugurios": "share-of-urban-population-living-in-slums",
    "vivienda": "share-of-urban-population-living-in-inadequate-housing",
    "agro_urb": "employment-in-agri-vs-urban-pop",
    "agro_rural": "employment-in-agriculture-vs-share-of-population-living-in-rural-areas",
    "umbral": "population-threshold-for-urban-area",
}


# Nombre corto de carpeta para cada dataset (Windows no acepta rutas de más de 260 caracteres).
# Puedes nombrar la carpeta con la clave corta (p. ej. data/saneamiento/) o con el nombre largo de OWID.
ALIAS = {slug: clave for clave, slug in SLUGS.items()}

# --------------------------------------------------------------------------
# Utilidades
# --------------------------------------------------------------------------
def es_pais(code: pd.Series) -> pd.Series:
    """True para códigos ISO de 3 letras (países); False para agregados OWID_*."""
    return code.fillna("").astype(str).str.fullmatch(r"[A-Z]{3}")


def _carpeta(slug: str) -> Path | None:
    """Busca la carpeta con nombre corto (clave) o con el nombre largo de OWID."""
    for nombre_ in (ALIAS.get(slug), slug):
        if nombre_ and (DATA / nombre_).is_dir():
            return DATA / nombre_
    return None


def _ruta_csv(slug: str) -> Path | None:
    carpeta = _carpeta(slug)
    if carpeta is not None:
        csvs = sorted(carpeta.glob("*.csv"))
        return csvs[0] if csvs else None
    for nombre_ in (ALIAS.get(slug), slug):
        if nombre_ and (DATA / f"{nombre_}.csv").exists():
            return DATA / f"{nombre_}.csv"
    return None


def leer(clave: str) -> pd.DataFrame | None:
    ruta = _ruta_csv(SLUGS[clave])
    if ruta is None:
        return None
    df = pd.read_csv(ruta)
    df["Code"] = df["Code"].astype("string")
    return df


def metadatos(clave: str) -> dict:
    carpeta = _carpeta(SLUGS[clave])
    if carpeta is None:
        return {}
    js = sorted(carpeta.glob("*.metadata.json"))
    if not js:
        return {}
    try:
        return json.loads(js[0].read_text(encoding="utf-8"))
    except Exception:
        return {}


def _combinar_proyeccion(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """Une 'X' con 'X (Projected)' en una sola columna y marca si es proyección."""
    df = df.copy()
    proyectado = pd.Series(False, index=df.index)
    for c in cols:
        pc = f"{c} (Projected)"
        if pc in df.columns:
            es_proy = df[c].isna() & df[pc].notna()
            df[c] = df[c].fillna(df[pc])
            proyectado |= es_proy
            df = df.drop(columns=pc)
    df["proyectado"] = proyectado
    return df


# --------------------------------------------------------------------------
# Regiones
# --------------------------------------------------------------------------
def mapa_regiones() -> pd.DataFrame:
    """Code ISO3 -> continente (en español), a partir de la columna de OWID."""
    piezas = []
    for clave in ("urb_pib_nac", "electricidad", "agro_urb", "urb_pib_degurba", "agua_alt"):
        df = leer(clave)
        if df is not None and "World region according to OWID" in df.columns:
            piezas.append(df[["Code", "World region according to OWID"]].dropna())
    if not piezas:
        return pd.DataFrame(columns=["Code", "region"])
    r = pd.concat(piezas)
    r = r[es_pais(r["Code"])]
    r = (r.groupby("Code")["World region according to OWID"]
           .agg(lambda s: s.mode().iloc[0]).rename("region").reset_index())
    r["region"] = r["region"].map(REGIONES_ES).fillna(r["region"])
    # Hong Kong y Taiwán a veces no traen región
    extra = pd.DataFrame({"Code": ["HKG", "TWN", "MAC"], "region": ["Asia"] * 3})
    r = pd.concat([r, extra[~extra["Code"].isin(r["Code"])]], ignore_index=True)
    return r


def _con_region(df: pd.DataFrame, regiones: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=["World region according to OWID"], errors="ignore")
    df = df.merge(regiones, on="Code", how="left")
    df["es_pais"] = es_pais(df["Code"])
    df["Entidad"] = df["Entity"].map(REGIONES_ES).fillna(df["Entity"].map(PAISES_ES)).fillna(df["Entity"])
    return df


# --------------------------------------------------------------------------
# Datasets limpios
# --------------------------------------------------------------------------
ASENT = {"Cities": "Ciudades", "Towns & suburbs": "Pueblos y suburbios", "Rural areas": "Áreas rurales"}


def cargar_todo() -> dict[str, pd.DataFrame]:
    reg = mapa_regiones()
    d: dict[str, pd.DataFrame] = {"regiones": reg}

    # 1. Distribución por tipo de asentamiento (DEGURBA), % y absolutos
    df = leer("asent_share")
    if df is not None:
        df = _combinar_proyeccion(df, list(ASENT))
        d["asent_share"] = _con_region(df.rename(columns=ASENT), reg)
    df = leer("asent_abs")
    if df is not None:
        d["asent_abs"] = _con_region(df.rename(columns=ASENT), reg)

    df = leer("degurba")
    if df is not None:
        df = _combinar_proyeccion(df, ["Urban settlements", "Rural settlements"])
        df = df.rename(columns={"Urban settlements": "Urbano", "Rural settlements": "Rural"})
        d["degurba"] = _con_region(df, reg)

    # 2. Urbanización (definición nacional) + PIB + población
    df = leer("urb_pib_nac")
    if df is not None:
        df = df.rename(columns={
            "Share of population living in urban areas": "urbano_pct",
            "GDP per capita": "pib_pc",
            "Population": "poblacion",
        })
        d["urb_nac"] = _con_region(df, reg)

    df = leer("urb_pib_degurba")
    if df is not None:
        df = df.rename(columns={
            "Urban areas (cities, towns and suburbs)": "urbano_pct",
            "GDP per capita": "pib_pc",
        })
        df = df[df["Year"] >= 1950]
        d["urb_degurba_pib"] = _con_region(df, reg)

    df = leer("crec_300k")
    if df is not None:
        df = _combinar_proyeccion(df, ["300,000 or more"]).rename(columns={"300,000 or more": "tasa_crec"})
        d["crec_300k"] = _con_region(df, reg)

    df = leer("aglo_1m")
    if df is not None:
        df = _combinar_proyeccion(df, ["1 million or more"]).rename(columns={"1 million or more": "pob_1m"})
        d["aglo_1m"] = _con_region(df, reg)

    # Ciudades más grandes
    pob = leer("ciudades_pob")
    if pob is not None:
        cp = "Population of the top 100 most populous cities"
        pob = _combinar_proyeccion(pob, [cp]).rename(columns={cp: "poblacion"})
        dens = leer("ciudades_dens")
        if dens is not None:
            cd = "Population density of the top 100 most populous cities"
            dens = _combinar_proyeccion(dens, [cd]).rename(columns={cd: "densidad"})
            pob = pob.merge(dens[["Entity", "Year", "densidad"]], on=["Entity", "Year"], how="left")
        pob["Code"] = pob["Entity"].map(CIUDAD_PAIS)
        pob = pob.merge(reg, on="Code", how="left").rename(columns={"Entity": "Ciudad"})
        pob["Nombre"] = pob["Ciudad"].map(CIUDADES_ES).fillna(pob["Ciudad"])
        pob["lat"] = pob["Ciudad"].map(lambda c: CIUDAD_COORDS.get(c, (np.nan, np.nan))[0])
        pob["lon"] = pob["Ciudad"].map(lambda c: CIUDAD_COORDS.get(c, (np.nan, np.nan))[1])
        pob["Pais"] = pob["Code"].map(_nombre_por_code())
        d["ciudades"] = pob

    # Capital
    df = leer("capital_share")
    if df is not None:
        c = "Share of total population living in the capital city"
        df = _combinar_proyeccion(df, [c]).rename(columns={c: "capital_pct"})
        df = df.drop(columns=[x for x in df.columns if x.startswith("Projected")], errors="ignore")
        d["capital"] = _con_region(df, reg)

    df = leer("capital_pob")
    if df is not None:
        c = "Population of the capital city"
        df["Population of the capital city"] = df[c].fillna(df.get("Projected population of the capital city (Projected)"))
        df["proyectado"] = df["Year"] > 2020
        d["capital_pob"] = _con_region(df.rename(columns={c: "capital_pob"}), reg)

    # 3. Servicios básicos: formato largo (Entity, Code, Year, servicio, ambito, valor)
    largos = []
    df = leer("electricidad")
    if df is not None:
        largos.append(_servicio(df, "Electricidad", {
            "Access to electricity, urban (% of urban population)": "Urbano",
            "Access to electricity, rural (% of rural population)": "Rural"}))
    df = leer("agua")
    if df is None:
        df = leer("agua_alt")
    if df is not None:
        largos.append(_servicio(df, "Agua potable segura", {
            "Urban": "Urbano", "Rural": "Rural", "Urban share": "Urbano", "Rural share": "Rural"}))
    for clave, nombre_sv in (("saneamiento", "Saneamiento seguro"),
                             ("cocina", "Combustibles limpios para cocinar"),
                             ("desnutricion", "Desnutrición crónica infantil")):
        df = leer(clave)
        if df is not None and _columnas_urb_rur(df):
            largos.append(_servicio(df, nombre_sv, _columnas_urb_rur(df)))
    if largos:
        d["servicios"] = _con_region(pd.concat(largos, ignore_index=True), reg)

    df = leer("transporte")
    if df is not None:
        df = df.rename(columns={df.columns[3]: "transporte_pct"})
        d["transporte"] = _con_region(df, reg)

    df = leer("tugurios")
    if df is not None:
        df = df.rename(columns={"Proportion of urban population living in slums (%)": "tugurios_pct"})
        d["tugurios"] = _con_region(df, reg)

    df = leer("vivienda")
    if df is not None:
        df = df.rename(columns={df.columns[3]: "vivienda_inadecuada_pct"})
        d["vivienda"] = _con_region(df, reg)

    # 4. Empleo agrícola
    df = leer("agro_urb")
    if df is not None:
        df = df.rename(columns={"Employment in agriculture": "agro_pct",
                                "Share of the population living in urban areas": "urbano_pct"})
        d["agro"] = _con_region(df, reg)

    # Notas: umbral para "área urbana"
    df = leer("umbral")
    if df is not None:
        df = df.rename(columns={"Urban area threshold": "umbral"})
        d["umbral"] = _con_region(df, reg)

    return d


def _nombre_por_code() -> dict:
    df = leer("urb_pib_nac")
    if df is None:
        return {}
    x = df[es_pais(df["Code"])].drop_duplicates("Code")
    return {c: PAISES_ES.get(e, e) for c, e in zip(x["Code"], x["Entity"])}


def _columnas_urb_rur(df: pd.DataFrame) -> dict:
    m = {}
    for c in df.columns[3:]:
        lc = c.lower()
        if "urban" in lc:
            m[c] = "Urbano"
        elif "rural" in lc:
            m[c] = "Rural"
    return m


def _servicio(df: pd.DataFrame, nombre: str, columnas: dict) -> pd.DataFrame:
    cols = [c for c in columnas if c in df.columns]
    largo = df.melt(id_vars=["Entity", "Code", "Year"], value_vars=cols,
                    var_name="col", value_name="valor").dropna(subset=["valor"])
    largo["ambito"] = largo["col"].map(columnas)
    largo["servicio"] = nombre
    return largo.drop(columns="col")


def fuentes() -> pd.DataFrame:
    """Tabla de datasets: título, cita, años y número de países."""
    filas = []
    for clave, slug in SLUGS.items():
        ruta = _ruta_csv(slug)
        if ruta is None:
            continue
        df = pd.read_csv(ruta)
        valores = [c for c in df.columns[3:] if c != "World region according to OWID"]
        df = df.dropna(subset=valores, how="all") if clave != "urb_pib_degurba" else df.dropna(subset=valores)
        meta = metadatos(clave).get("chart", {})
        if clave.startswith("ciudades"):
            cobertura = f"{df['Entity'].nunique()} ciudades"
        else:
            cobertura = f"{int(es_pais(df['Code'].astype('string')).groupby(df['Entity']).any().sum())} países"
        filas.append({
            "Dataset": meta.get("title") or slug,
            "Fuente": meta.get("citation", ""),
            "Años": f"{int(df['Year'].min())}–{int(df['Year'].max())}",
            "Cobertura": cobertura,
            "Archivo": slug,
        })
    return pd.DataFrame(filas)


OPCIONALES = ("agua_alt", "agro_rural", "cocina", "desnutricion")
SERVICIOS_NEGATIVOS = {"Desnutrición crónica infantil"}  # más alto = peor

# Gráficas de la página de OWID que no venían en el zip y aportarían más hallazgos
RECOMENDADAS = {
    "share-of-the-urban-and-rural-population-using-safely-managed-sanitation-services": "Saneamiento urbano vs. rural (objetivo 3)",
    "share-of-the-rural-and-urban-population-with-access-to-clean-fuels-for-cooking": "Combustibles limpios para cocinar, urbano vs. rural",
    "share-of-children-who-are-stunted-in-urban-and-rural-areas": "Desnutrición infantil urbano vs. rural",
    "population-in-the-largest-city": "% de la población urbana en la ciudad más grande",
    "long-term-urban-population-region": "Población urbana de largo plazo por región",
    "share-employment-agriculture-industry-services": "Empleo por sector (agricultura, industria, servicios)",
}


def faltantes() -> list[str]:
    return [slug for clave, slug in SLUGS.items()
            if _ruta_csv(slug) is None and clave not in OPCIONALES]


def recomendadas_faltantes() -> dict:
    return {k: v for k, v in RECOMENDADAS.items() if _ruta_csv(k) is None}


def carpeta_sugerida(slug: str) -> str:
    """Nombre corto con el que conviene guardar la carpeta en data/."""
    otros = {"population-in-the-largest-city": "ciudad_mayor",
             "long-term-urban-population-region": "urbano_largo_plazo",
             "share-employment-agriculture-industry-services": "empleo_sector"}
    return ALIAS.get(slug) or otros.get(slug) or slug[:24]


if __name__ == "__main__":
    datos = cargar_todo()
    for k, v in datos.items():
        print(f"{k:16s} {v.shape}")
    print("Faltan:", faltantes())


# --------------------------------------------------------------------------
# Catálogo unificado de indicadores (para el Explorador)
# --------------------------------------------------------------------------
def _pieza(df, col, clave, proyectado=None):
    x = df[["Entity", "Code", "Year", col]].rename(columns={col: "valor"}).dropna(subset=["valor"])
    x["ind"] = clave
    x["proyectado"] = df.loc[x.index, "proyectado"] if (proyectado is None and "proyectado" in df) else False
    return x


def catalogo(d: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Devuelve (largo, meta):
      largo: Entity, Code, Year, ind, valor, proyectado, region, es_pais, Entidad
      meta:  ind, nombre, grupo, unidad, sentido (+1 alto=mejor, -1 alto=peor, 0 neutro), fuente
    """
    piezas, meta = [], []

    def reg(clave, nombre, grupo, unidad, sentido, fuente, df, col):
        if df is None or col not in df.columns:
            return
        piezas.append(_pieza(df, col, clave))
        meta.append(dict(ind=clave, nombre=nombre, grupo=grupo, unidad=unidad, sentido=sentido, fuente=fuente))

    jrc, onu = "European Commission, JRC (2025)", "UN DESA, World Urbanization Prospects 2025"
    a, ab = d.get("asent_share"), d.get("asent_abs")
    reg("ciu_pct", "Población en ciudades", "Distribución", "%", 0, jrc, a, "Ciudades")
    reg("pue_pct", "Población en pueblos y suburbios", "Distribución", "%", 0, jrc, a, "Pueblos y suburbios")
    reg("rur_pct", "Población en áreas rurales", "Distribución", "%", 0, jrc, a, "Áreas rurales")
    reg("ciu_abs", "Personas en ciudades", "Distribución", "personas", 0, jrc, ab, "Ciudades")
    reg("rur_abs", "Personas en áreas rurales", "Distribución", "personas", 0, jrc, ab, "Áreas rurales")
    reg("urb_deg", "Población urbana (DEGURBA)", "Urbanización", "%", 0, jrc, d.get("degurba"), "Urbano")
    u = d.get("urb_nac")
    reg("urb_nac", "Población urbana (definición nacional)", "Urbanización", "%", 0, onu, u, "urbano_pct")
    reg("crec_300k", "Cambio anual en ciudades de 300 mil+", "Urbanización", "% anual", 0, jrc, d.get("crec_300k"), "tasa_crec")
    ag = d.get("aglo_1m")
    reg("pob_1m", "Personas en ciudades de más de 1 millón", "Urbanización", "personas", 0, jrc, ag, "pob_1m")
    if ag is not None and u is not None:
        x = ag.drop(columns=["Code"]).merge(u[["Entity", "Code", "Year", "poblacion"]], on=["Entity", "Year"], how="inner")
        x["pct_1m"] = x["pob_1m"] / x["poblacion"] * 100
        x = x[x["pct_1m"] <= 100]
        reg("pct_1m", "Población en ciudades de más de 1 millón", "Urbanización", "%", 0, jrc, x, "pct_1m")
    reg("capital", "Población que vive en la capital", "Urbanización", "%", 0, jrc, d.get("capital"), "capital_pct")
    reg("capital_pob", "Habitantes de la capital", "Urbanización", "personas", 0, jrc, d.get("capital_pob"), "capital_pob")

    s = d.get("servicios")
    if s is not None:
        for sv in sorted(s["servicio"].unique()):
            sent = -1 if sv in SERVICIOS_NEGATIVOS else 1
            w = s[s["servicio"] == sv].pivot_table(index=["Entity", "Code", "Year"], columns="ambito",
                                                    values="valor").reset_index()
            for amb in ("Urbano", "Rural"):
                reg(f"{sv}|{amb}", f"{sv} · {amb.lower()}", "Servicios y condiciones de vida", "%", sent,
                    "World Bank · WHO/UNICEF", w, amb)
            if {"Urbano", "Rural"} <= set(w.columns):
                w["brecha"] = w["Urbano"] - w["Rural"]
                reg(f"{sv}|brecha", f"{sv} · brecha urbano − rural", "Servicios y condiciones de vida", "pp",
                    -sent, "Cálculo propio", w, "brecha")
    reg("transporte", "Acceso conveniente a transporte público", "Servicios y condiciones de vida", "%", 1,
        "UN-Habitat", d.get("transporte"), "transporte_pct")
    reg("tugurios", "Población urbana en tugurios", "Servicios y condiciones de vida", "%", -1,
        "UN-Habitat", d.get("tugurios"), "tugurios_pct")
    reg("vivienda", "Población urbana en vivienda inadecuada", "Servicios y condiciones de vida", "%", -1,
        "UN-Habitat", d.get("vivienda"), "vivienda_inadecuada_pct")
    reg("pib_pc", "PIB per cápita (US$ internacionales 2021)", "Economía y población", "US$", 1,
        "World Bank", u, "pib_pc")
    reg("poblacion", "Población total", "Economía y población", "personas", 0, "HYDE · UN WPP", u, "poblacion")
    reg("agro", "Empleo en agricultura", "Economía y población", "%", 0, "ILO", d.get("agro"), "agro_pct")

    # Cualquier otra carpeta que agregues a data/ entra sola aquí
    conocidas = set(SLUGS.values()) | set(SLUGS)
    for carpeta in sorted(p for p in DATA.iterdir() if p.is_dir() and p.name not in conocidas):
        csvs = sorted(carpeta.glob("*.csv"))
        if not csvs:
            continue
        try:
            df = pd.read_csv(csvs[0])
            df["Code"] = df["Code"].astype("string")
        except Exception:
            continue
        cols = [c for c in df.columns[3:] if c != "World region according to OWID"
                and not c.endswith("(Projected)") and pd.api.types.is_numeric_dtype(df[c])]
        df = _combinar_proyeccion(df, cols)
        mjs = sorted(carpeta.glob("*.metadata.json"))
        mcols = json.loads(mjs[0].read_text(encoding="utf-8")).get("columns", {}) if mjs else {}
        for c in cols:
            m = mcols.get(c, {})
            reg(f"x|{carpeta.name}|{c}", m.get("titleShort") or c, "Otros datos de OWID",
                m.get("shortUnit") or m.get("unit") or "", 0, m.get("citationShort", "OWID"), df, c)

    largo = pd.concat(piezas, ignore_index=True)
    largo["Code"] = largo["Code"].astype("string")
    largo = _con_region(largo, d["regiones"])
    meta = pd.DataFrame(meta).drop_duplicates("ind").set_index("ind")
    return largo, meta
