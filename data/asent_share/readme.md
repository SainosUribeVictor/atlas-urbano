# Share of population living in cities, towns and rural areas - Data package

This data package contains the data that powers the chart ["Share of population living in cities, towns and rural areas"](https://ourworldindata.org/grapher/share-of-population-living-in-cities-towns-and-villages?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website.

### Active Filters

A filtered subset of the full data was downloaded. The following filters were applied:

## CSV structure

Each row is an observation for an entity (usually a country or region) at a timepoint.

- "Entity" — the name of the entity, e.g. "United States".
- "Code" — our internal entity code. For most countries this is the [ISO alpha-3](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) code, e.g. "USA"; historical and other non-standard entities get a custom code.
- "Year" or "Day" — the timepoint. Annual data has a "Year" column holding an integer year; otherwise a "Day" column holds a date string in the form "YYYY-MM-DD".
- Every remaining column is a data column, each one a time series. Downloaded with the "full data" option each corresponds to one time series below; with "only selected data visible in the chart" they are transformed depending on the chart type, so the correspondence may be less direct.


## Metadata.json structure

The .metadata.json file contains metadata about the data package. The "charts" key contains information to recreate the chart, like the title, subtitle etc. The "columns" key contains information about each of the columns in the csv, like the unit, timespan covered, citation for the data etc.

## How we process data at Our World in Data

Our World in Data is almost never the original producer of the data - almost all of the data we use has been compiled by others. If you want to re-use data, it is your responsibility to ensure that you adhere to the sources' license and to credit them correctly. Please note that a single time series may have more than one source - e.g. when we stitch together data from different time periods by different producers or when we calculate per capita metrics using population data from a second source.

Preparing this data involves several processing steps. Depending on the data, this can include standardizing country names and world region definitions, converting units, calculating derived indicators such as per capita measures, as well as adding or adapting metadata such as the name or the description given to an indicator.
[Read about our data pipeline](https://docs.owid.io/projects/etl/).

## Detailed information about each time series


### Share of population living in cities – DEGURBA
Estimated share of the population living in cities. Cities are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 1950–2020  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Cities are defined as densely populated areas with a minimum density of 1,500 people per square kilometer and at least 50,000 people in total.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- For 1950–1975, estimates use UN national statistics. From 1975 onwards, population is mapped to 1 km² grid cells using the [Global Human Settlement Layer](https://human-settlement.emergency.copernicus.eu/).
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### Share of population living in towns – DEGURBA
Estimated share of the population living in towns and suburbs. Towns and suburbs are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 1950–2020  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Towns and suburbs are settlements outside cities where people live at moderate density. They have at least 300 people per square kilometer and at least 5,000 people in total. This includes smaller towns, suburban areas, and peri-urban areas around cities.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- For 1950–1975, estimates use UN national statistics. From 1975 onwards, population is mapped to 1 km² grid cells using the [Global Human Settlement Layer](https://human-settlement.emergency.copernicus.eu/).
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### Share of population living in rural areas – DEGURBA
Estimated share of the population living in rural areas. Rural areas are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 1950–2020  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Rural areas are places with less than 300 people per km² or a total population of less than 5,000.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- For 1950–1975, estimates use UN national statistics. From 1975 onwards, population is mapped to 1 km² grid cells using the [Global Human Settlement Layer](https://human-settlement.emergency.copernicus.eu/).
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### Projected share of population living in cities – DEGURBA
Projected share of the population living in cities. Cities are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 2020–2100  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Cities are defined as densely populated areas with a minimum density of 1,500 people per square kilometer and at least 50,000 people in total.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- Projections use the [CRISP spatial model](https://www.researchgate.net/publication/384062691_Calibration_of_the_CRISP_model_A_global_assessment_of_local_built-up_area_presence) at 1 km² resolution, following the UN World Population Prospects 2024 medium scenario.
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### Projected share of population living in towns – DEGURBA
Projected share of the population living in towns and suburbs. Towns and suburbs are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 2020–2100  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Towns and suburbs are settlements outside cities where people live at moderate density. They have at least 300 people per square kilometer and at least 5,000 people in total. This includes smaller towns, suburban areas, and peri-urban areas around cities.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- Projections use the [CRISP spatial model](https://www.researchgate.net/publication/384062691_Calibration_of_the_CRISP_model_A_global_assessment_of_local_built-up_area_presence) at 1 km² resolution, following the UN World Population Prospects 2024 medium scenario.
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### Projected share of population living in rural areas – DEGURBA
Projected share of the population living in rural areas. Rural areas are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 2020–2100  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Rural areas are places with less than 300 people per km² or a total population of less than 5,000.
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- Projections use the [CRISP spatial model](https://www.researchgate.net/publication/384062691_Calibration_of_the_CRISP_model_A_global_assessment_of_local_built-up_area_presence) at 1 km² resolution, following the UN World Population Prospects 2024 medium scenario.
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### European Commission, Joint Research Centre (JRC) – Global Human Settlement Layer Dataset

The dataset includes population projections by degree of urbanization and at the city level.

For every country and territory in the world, the authors estimated their population from 1950 to 2100 in cities, towns and semi-dense areas, and rural areas. It relies on the UN-endorsed Degree of Urbanisation methodology. As a result, the definitions used in each country are fully harmonized; while national definitions vary considerably.

The long time series consists of three parts:

- From 1950 to 1970, it is based on backcasting by blending data using national definitions of urban and rural areas with data using the Degree of Urbanisation.
- From 1975 to 2020, it is based on the Global Human Settlement Layer (GHSL), because it has the longest time series and uses a transparent and reproducible method.
- From 2020 to 2100, it relies on a new model, "Cities and Rural Integrated Spatial Projections" (CRISP).

The CRISP model estimates population and built-up area change for a global grid of 1 km2 cells in an evidence-based, three-step process. First, the authors estimate population and built-up area change for roughly 1000 functional areas based on past trends and national population projections. Second, they allocate new built-up area to grid cells considering distance to settlements, roads, water, current share of built-up area and other characteristics. Finally, they add population to newly built-up areas and more suitable locations and reduce it in less suitable locations to capture internal migration and natural population decline.

Beyond population, the dataset also delivers maps showing the evolving spatial extent of cities, towns and rural areas. For every city in the world, it also provides updated boundaries, land area and built-up area at five-year intervals from 1975 to 2100.

Producer: European Commission, Joint Research Centre (JRC)  
Published: 2025  
Retrieved on: 2025-12-10  
Retrieved from: https://human-settlement.emergency.copernicus.eu/ghs_wup2025.php  
Direct download: https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_WUP_COUNTRY_STATS_GLOBE_R2025A/V1-0/GHS_WUP_COUNTRY_STATS_GLOBE_R2025A_V1_0.zip  
License: European Union, 1995-2025 (https://human-settlement.emergency.copernicus.eu/GHSLhowToCite.php)  

Citation: Schiavina, Marcello; Alessandrini, Alfredo; Melchiorri, Michele; Jacobs-Crisioni, Chris; Dijkstra Lewis, (2025): GHS-WUP-COUNTRY-STATS R2025A – GHS-WUP country statistics by Degree of Urbanisation classes, multitemporal (1950-2100). European Commission, Joint Research Centre (JRC). PID: http://data.europa.eu/89h/ee52f334-aaee-4b9e-aa00-d38ecf6c11a9 , doi: 10.2905/ee52f334-aaee-4b9e-aa00-d38ecf6c11a9

Jacobs-Crisioni, C., Schiavina, M., Alessandrini, A., Dijkstra, L. (2025) Population by degree of urbanization and by urban agglomeration from 1950 to 2100: Analyses supporting the United Nations World Urbanization Prospects report. Publications Office of the European Union, Luxembourg, 2025, JRC144219

    