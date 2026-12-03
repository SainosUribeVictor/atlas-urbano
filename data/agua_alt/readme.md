# Share of the population using safely managed drinking water in urban vs. rural areas - Data package

This data package contains the data that powers the chart ["Share of the population using safely managed drinking water in urban vs. rural areas"](https://ourworldindata.org/grapher/drinking-water?v=1&csvType=full&useColumnShortNames=false&metric=share_of_population&residence=urban_vs_rural&service_level=safely_managed) on the Our World in Data website.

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


### Urban share
Share of people using an improved drinking water source that is located on premises, available when needed, and free from fecal and priority chemical contamination.
Last updated: December 8, 2025  
Next expected update: December 2027  
Date range: 2000–2024  
Unit: %  
Source: WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (2025) – processed by Our World in Data  

#### How to cite this data

WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (2025) – processed by Our World in Data

#### What you should know about this data
- Easy and reliable access to drinking water is fundamental to human health and well-being. Improved drinking water sources reduce the risk of contamination and the spread of waterborne diseases.
- Having access to water on premises and when needed reduces the time and effort spent collecting water, which frees up time for education, work, and participation in community life.
- Safely managed drinking water services are defined as an improved drinking water source that is located on premises, available when needed, and free from fecal and priority chemical contamination.
- This is the highest level of drinking water service and indicates reliable access to safe drinking water.
- This data is provided by the WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (JMP). They compile data from nationally representative household surveys and censuses, administrative data, and service provider data. To learn more, see the [JMP Methodology](https://washdata.org/topics/methods/data-sources).
- This data reflects actual service use, which is directly linked to health outcomes and can be consistently measured across countries using household surveys. It is possible to have access to water and sanitation infrastructure but not use it for daily needs. Therefore we refer to “use” or “using” rather than “access” to better reflect the underlying data.

#### How this data is described by its producers
Use of safely managed drinking water services.


### Rural share
Share of people using an improved drinking water source that is located on premises, available when needed, and free from fecal and priority chemical contamination.
Last updated: December 8, 2025  
Next expected update: December 2027  
Date range: 2000–2024  
Unit: %  
Source: WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (2025) – processed by Our World in Data  

#### How to cite this data

WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (2025) – processed by Our World in Data

#### What you should know about this data
- Easy and reliable access to drinking water is fundamental to human health and well-being. Improved drinking water sources reduce the risk of contamination and the spread of waterborne diseases.
- Having access to water on premises and when needed reduces the time and effort spent collecting water, which frees up time for education, work, and participation in community life.
- Safely managed drinking water services are defined as an improved drinking water source that is located on premises, available when needed, and free from fecal and priority chemical contamination.
- This is the highest level of drinking water service and indicates reliable access to safe drinking water.
- This data is provided by the WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (JMP). They compile data from nationally representative household surveys and censuses, administrative data, and service provider data. To learn more, see the [JMP Methodology](https://washdata.org/topics/methods/data-sources).
- This data reflects actual service use, which is directly linked to health outcomes and can be consistently measured across countries using household surveys. It is possible to have access to water and sanitation infrastructure but not use it for daily needs. Therefore we refer to “use” or “using” rather than “access” to better reflect the underlying data.

#### How this data is described by its producers
Use of safely managed drinking water services.


### World region according to OWID
Regions defined by Our World in Data, which are used in OWID charts and maps.
Last updated: January 1, 2023  
Date range: 2023–2023  
Source: Our World in Data  

#### How to cite this data

Our World in Data


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### World Health Organization/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene – WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (JMP)

The WHO/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (JMP) has reported country, regional and global estimates of progress on drinking water, sanitation and hygiene (WASH) since 1990. The JMP maintains an extensive global database and has become the leading source of comparable estimates of progress at national, regional and global levels.

Producer: World Health Organization/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene  
Published: 2025-08-01  
Retrieved on: 2025-12-08  
Retrieved from: https://washdata.org/data/downloads#WLD  
License: CC BY-NC-SA 3.0 IGO (https://data.unicef.org/resources/jmp-report-2025/)  

Citation: World Health Organization/UNICEF Joint Monitoring Programme for Water Supply, Sanitation and Hygiene (2025). Estimates for drinking water, sanitation and hygiene services by country (2000-2024), https://washdata.org/data

### Our World in Data – Regions

Producer: Our World in Data  

    