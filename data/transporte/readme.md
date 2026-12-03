# Share of city residents with convenient access to public transport - Data package

This data package contains the data that powers the chart ["Share of city residents with convenient access to public transport"](https://ourworldindata.org/grapher/share-of-city-residents-with-convenient-access-to-public-transport?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on December 2, 2026.

### Active Filters

A filtered subset of the full data was downloaded. The following filters were applied:

## CSV structure

Each row is an observation for an entity (usually a country or region) at a timepoint.

- "Entity" — the name of the entity, e.g. "United States".
- "Code" — our internal entity code. For most countries this is the [ISO alpha-3](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) code, e.g. "USA"; historical and other non-standard entities get a custom code.
- "Year" or "Day" — the timepoint. Annual data has a "Year" column holding an integer year; otherwise a "Day" column holds a date string in the form "YYYY-MM-DD".
- The final column is the data column — the time series that powers the chart. Downloaded with the "full data" option it corresponds to the time series below; with "only selected data visible in the chart" it is transformed depending on the chart type, so the correspondence may be less direct.


## Metadata.json structure

The .metadata.json file contains metadata about the data package. The "charts" key contains information to recreate the chart, like the title, subtitle etc. The "columns" key contains information about each of the columns in the csv, like the unit, timespan covered, citation for the data etc.

## How we process data at Our World in Data

Our World in Data is almost never the original producer of the data - almost all of the data we use has been compiled by others. If you want to re-use data, it is your responsibility to ensure that you adhere to the sources' license and to credit them correctly. Please note that a single time series may have more than one source - e.g. when we stitch together data from different time periods by different producers or when we calculate per capita metrics using population data from a second source.

Preparing this data involves several processing steps. Depending on the data, this can include standardizing country names and world region definitions, converting units, calculating derived indicators such as per capita measures, as well as adding or adapting metadata such as the name or the description given to an indicator.
[Read about our data pipeline](https://docs.owid.io/projects/etl/).

## Detailed information about the data


### Share of city residents with convenient access to public transport (population-weighted)
Share of people in cities who live within a short walk of a public transport stop — 500 meters for buses and trams, 1,000 meters for higher-capacity services like metro and rail.
Last updated: March 2, 2026  
Next expected update: March 2027  
Date range: 2020–2020  
Unit: %  
Source: United Nations Human Settlements Programme (2025) – with major processing by Our World in Data  

#### How to cite this data

United Nations Human Settlements Programme (2025) – with major processing by Our World in Data

#### What you should know about this data
- This indicator measures the share of people in cities who live within a short walk of a public transport stop — 500 meters for buses and trams, 1,000 meters for metro and rail. Distances are measured along the street network, not in a straight line. The higher threshold for metro and rail reflects that people are willing to walk further for faster, more reliable services.
- This tells us whether people can physically reach a stop — not whether the service is actually good. A bus that runs twice a day counts the same as one that runs every five minutes.
- In many cities, informal transport fills a large share of daily travel needs. Because these networks are often not fully mapped, actual access may be higher than the figures suggest.
- Stop locations come from a mix of sources — OpenStreetMap, GTFS feeds, Google Maps, TomTom, and others. European cities use Eurostat data; some countries report their own figures from surveys or administrative records. This means the numbers are not always directly comparable across countries.
- Country figures are averages across cities, weighted by population. Larger cities count for more, which better reflects where most people actually live.
- City boundaries follow the [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurbaDefinitions.php) standard and may not match official administrative boundaries.

#### Notes on our processing step for this indicator
Administrative regions (167 entries) were excluded from the original SDG dataset to focus on actual cities. Country values are calculated as population-weighted averages across all cities with available population data. City populations are sourced from the Global Human Settlement Layer (GHSL) Urban Centers database (2020 values). Cities are matched with GHSL data using multiple strategies: normalized name matching (removes diacritics, handles alternative names), substring matching, compound name handling (e.g., "City, Province" → "City"), prefix matching, and 59 manual mappings for cities with transliteration differences or alternative names (e.g., "Casablanca" → "Dar-el-Beida", "Luxembourg-Ville" → "Luxembourg (Lëtzebuerg)").


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### United Nations Human Settlements Programme – SDG Indicator 11.2.1 – Access to Public Transport

SDG Indicator 11.2.1 measures the proportion of the population that has convenient access to public transport, disaggregated by sex, age and persons with disabilities.

Producer: United Nations Human Settlements Programme  
Published: 2025  
Retrieved on: 2026-03-02  
Retrieved from: https://data.unhabitat.org/pages/access-to-basic-services-in-cities-and-urban-areas  
Direct download: https://guo-un-habitat.maps.arcgis.com/sharing/rest/content/items/62b0629736c44068bcf4ce2cbce03f8f/data  
License: CC BY 4.0  

Citation: United Nations Human Settlements Programme (UN-Habitat). 2025. SDG Indicator 11.2.1 – Access to Public Transport. Urban Indicators Database.

    