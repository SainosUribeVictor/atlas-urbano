# Share of population living in cities, towns and suburbs vs. GDP per capita - Data package

This data package contains the data that powers the chart ["Share of population living in cities, towns and suburbs vs. GDP per capita"](https://ourworldindata.org/grapher/share-of-the-population-living-in-urban-areas-vs-gdp-per-capita?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website.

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


### Share of population living in urban areas – DEGURBA
Estimated share of the population living in urban areas (the sum of cities and towns and suburbs). Urban areas are identified using satellite imagery and population data, applying the same definitions across countries.
Last updated: December 10, 2025  
Next expected update: December 2026  
Date range: 1950–2020  
Unit: %  
Source: European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data  

#### How to cite this data

European Commission, Joint Research Centre (JRC) (2025) – with major processing by Our World in Data

#### What you should know about this data
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) classifies areas as cities, towns and suburbs, or rural areas based on population density and settlement size rather than administrative boundaries. Developed by six international organizations and endorsed by the UN Statistical Commission in 2020, it provides consistent definitions for comparing urbanization across countries.
- Urban areas include both cities (at least 1,500 people per km², 50,000 total) and towns and suburbs (at least 300 people per km², 5,000 total).
- The classification uses 1 km² grid cells, combining satellite imagery with census data to map where people actually live.
- For 1950–1975, estimates use UN national statistics. From 1975 onwards, population is mapped to 1 km² grid cells using the [Global Human Settlement Layer](https://human-settlement.emergency.copernicus.eu/).
- The [Degree of Urbanization](https://human-settlement.emergency.copernicus.eu/degurba.php) applies a single global standard, so urbanization rates may differ from country-reported figures, which use varying national definitions.
- For small countries, values can change sharply when an entire area shifts from one classification to another.

#### Notes on our processing step for this indicator
Shares were calculated by dividing the area or population of each settlement type by the total, then multiplying by 100.


### GDP per capita – Long-run data in constant international-$ – Maddison Project Database
Average economic output per person in a country or region per year. This data is adjusted for inflation and differences in living costs between countries.
Last updated: April 26, 2024  
Next expected update: April 2027  
Date range: 1–2022  
Unit: international-$ in 2011 prices  
Source: Bolt and van Zanden – Maddison Project Database 2023 – with minor processing by Our World in Data  

#### How to cite this data

Bolt and van Zanden – Maddison Project Database 2023 – with minor processing by Our World in Data

#### What you should know about this data
- GDP per capita is a comprehensive measure of people's average income. It helps compare income levels across countries and track how they change over time. It is especially useful for understanding trends in economic growth and living standards.
- GDP per capita is calculated as the value of all final goods and services produced each year in a country (the gross domestic product), divided by the population. It represents the average economic output per person.
- This indicator shows the large inequality between people in different countries. In the poorest countries, average incomes are below $1,000 per year; in rich countries, they are more than 50 times higher.
- This data comes from the [Maddison Project Database](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023), which provides GDP per capita estimates for the _very long run_. Some country series extend as far back as 1 CE, and regional estimates start in 1820.
- This work builds on the efforts of many researchers who have carefully reconstructed historical data on economic growth and population for individual countries. You can find the full list of sources in [the original dataset](https://dataverse.nl/api/access/datafile/421302).
- This data is expressed in constant international dollars at 2011 prices to adjust for inflation and differences in living costs between countries. Read more in our article, [What are international dollars?](https://ourworldindata.org/international-dollars)
- This dataset combines multiple purchasing power parity (PPP) benchmarks to ensure historical consistency and comparability over time. 1990 PPPs are used up to 1990, and 2011 PPPs are used from 2011 onward. For the years in between, they adjust the series to smoothly connect the two benchmarks. This approach preserves consistency with the original long-run estimates calculated by Angus Maddison.
- Time series for former countries and territories are calculated forward by estimating values based on their last official borders.
- For more frequently updated estimates since 1990, explore our chart of GDP per capita from the [World Bank](https://ourworldindata.org/grapher/gdp-per-capita-worldbank).

#### How this data is described by its producers
Real GDP per capita in 2011$

In two ways, this analysis leads to departures from the original Maddison approach and closer to the multiple benchmark approach as developed by the PWT. There is, to begin with, no doubt that the 2011 PPPs and the related estimates of GDP per capita reflect the relative levels of GDP per capita in the world economy today better than the combination of the 1990 benchmark and growth rates of GDP per capita according to national accounts. This information should be taken into account. At the same time, the underlying rule within the current Maddison Database is that economic growth rates of countries in the dataset should be identical or as close as possible to growth rates according to the national accounts (which is also the case for the pre 1990 period). For the post-1990 period we therefore decided to integrate the 2011 benchmarks by adapting the growth rates of GDP per capita in the period 1990–2011 to align the two (1990 and 2011) benchmarks. We estimated the difference between the combination of the 1990 benchmark and the growth rates of GDP (per capita) between 1990 and 2011 according to the national accounts, and annual growth rate from the 1990 benchmark to the 2011 benchmark. This difference is then evenly distributed to the growth rate of GDP per capita between 1990 and 2011; in other words, we added a country specific correction (constant for all years between 1990 and 2011) to the annual national account rate of growth to connect the 1990 benchmark to the 2011 benchmark. Growth after 2011 is, in the current update, exclusively based on the growth rates of GDP per capita according to national accounts.

We also use the collected set of historical benchmark estimates to fine tune the dataset for the pre-1940 period, but only in those cases where the quality of the benchmark was high and there were multiple benchmarks to support a revision. The most important correction concerns the US/UK comparison. The conventional picture, based on the original 1990 Maddison estimates, indicated that the US overtook the UK as the world leader in the early years of the 20th century. This finding was first criticized by Ward and Devereux (2003), who argued, based on alternative measures of PPP-adjusted benchmarks between 1870 and 1930, that the United States was already leading the United Kingdom in terms of GDP per capita in the 1870s. This conclusion was criticized by Broadberry (2003).

New evidence, however, suggests a more complex picture: in the 18th century, real incomes in the US (settler colonies only, not including indigenous populations) were probably higher than those in the UK (Lindert & Williamson, 2016a). Until about 1870, growth was both exten- sive (incorporating newly settled territory) and intensive (considering the growth of cities and industry at the east coast), but on balance, the US may—in terms of real income—have lagged behind the UK. After 1870, intensive growth becomes more important, and the US slowly gets the upper hand. This pattern is consistent with direct benchmark comparison of the income of both countries for the period 1907–1909 (Woltjer, 2015). This shows that GDP per capita for the United States in those years was 26% higher than in the United Kingdom. We have used Woltjer’s (2015) benchmark to correct the GDP series of the two countries. Projecting this benchmark into the 19th century with the series of GDP per capita of both countries results in the two countries achieving parity in 1880. This is close to Prados de la Escosura’s conjecture based on his short- cut method (Prados de la Escosura, 2000), and even closer to the Lindert and Williamson (2016a) results.

Changing the US/UK ratio on the basis of the new research by Woltjer (2015) raises the question of which country’s GDP estimates should be adapted. In the current PWT approach, the growth of GDP per capita in the United States is the anchor for the entire system. For the 19th century, however, it is more logical to take the United Kingdom as the anchor, because it was the productivity leader, and because most research focused on creating historical benchmarks takes the United Kingdom as reference point. We have therefore adapted the UK series for the period 1908–1950 to fit the 1907–09 (Woltjer, 2015) benchmark in our view the best available benchmark for this period. The reason is that there are doubts about the accuracy of price changes and deflators for the UK for the period 1908–1950, given that it was characterized by two significant waves of inflation (during the two World Wars) and by large swings in relative prices and exchange rates (as documented in the detailed analysis by Stohr (2016) for Switzerland). Future research will have to assess whether this choice is justified.

This new version of the MPD extends GDP per capita series to 2022 and includes all new historical estimates of GDP per capita over time that have become available since the 2013 update (Bolt & Van Zanden, 2014). As new work on historical national accounts appears regularly, a frequent update to include new work is important, as it provides us with new insights in long-term global development. Furthermore, we have incorporated all available annual estimates for the pre-1820 period instead of estimates per half-century, as was usual in the previous datasets.

A general “warning” is in place here. For the period before 1900 (and for parts of the world such as Sub-Saharan Africa before 1950), there are no official statistics that fully cover the various components of GDP; and the more one moves back in time, the more a scarcity of basic statistics becomes a problem for scholars trying to chart the development of real income and output. The statistics needed for reconstructing GDP are often produced in parallel to the process of state formation, but even large bureaucratic states such as China or the Ottoman Empire only rarely collected the data that allow us to estimate levels of output and income. Much of the work on pre-industrial economies makes use of the “indirect method,” which links data on real wages and levels of urbanization to estimates of GDP per capita. But a few countries, during the Medieval and Early Modern periods, did collect the (tax) data to estimate GDP in the “proper” way (Tuscany in 1427, Holland in 1514, and England in 1086). These benchmarks, in combination with the many “indirect” estimates, allow us to create a tapestry of estimates which becomes—with the increase of the number of studies—increasingly robust. Where the original Maddison dataset included 158 observations for the pre 1820 period, the current 2023 MPD includes close to 2800 data points for the preindustrial period.

For the recent period, the most important new work is Harry Wu’s reconstruction of Chinese economic growth since 1950. Inspired by Maddison, Wu’s model produces state of the art estimates of GDP and its components for this important modern economy (Wu, 2014). Given the large role China plays in any reconstruction of global inequality, this is a major addition to the dataset. Moreover, as we will see below, Wu’s revised estimates of annual growth are generally lower than the official estimates. Lower growth rates between 1952 and the present, however, substantially increases the estimates of the absolute level of Chinese GDP in the 1950s (given the fact that the absolute level is determined by a benchmark in 1990 or 2011). This helps to solve a problem that arises in switching from the 1990 to the 2011 benchmark: namely, that when using the official growth estimates, the estimated levels of GDP per capita between 1890 and the early 1950s are substantially below subsistence level, and therefore too low. Including the new series as constructed by Wu (2014) gives a much more plausible long-run series for China.

Often, studies producing very early per capita GDP estimates—particularly work on the early modern period (1500–1800)—make use of indirect methods. The “model” or framework for making such estimates is based on the relationship between real wages, the demand for foodstuffs, and agricultural output (Álvarez-Nogal & De La Escosura, 2013; Malanima, 2011 among others). This model has now also been applied to Poland (Malinowski & van Zanden, 2017), Spanish America (Abad & van Zanden, 2016), and France (Ridolfi, 2017; Ridolfi & Nuvolari, 2021). In this update, we have now included annual estimates of GDP per capita in the period before 1800 for these countries.

For some countries during a period before 1870 or 1800, we only have series of a certain province or similar entity. The British series links to estimates for only England for the period before 1700; the series for the Netherlands links to estimates for only Holland for the period before 1807. The switch from the national to the “partial” series is clearly indicated in the dataset, and the “correction” in terms of GDP per capita is indicated.

Finally, we have extended the national income estimates up to 2022 for all countries in the database. For this we use various sources. The most important is the Total Economy Database (TED) published by the Conference Board, which includes GDP per capita estimates for a large majority of the countries included in the Maddison Project Database. The 2013 MPD update took the same approach (Bolt & van Zanden, 2014). For countries unavailable through TED, we relied on UN national accounts estimates to extend the GDP per capita series. To extend the population estimates up to 2022, we used the TED and the US Census Bureau’s International Database 2022.18 The TED revised their China estimates from 1950 onwards based on Wu (2014). As discussed above, we also included Wu (2014)’s new estimates in this update. Finally, we have extended the series for the former Czechoslovakia, the former Soviet Union, and former Yugoslavia, based on GDP and population data for their successor states.


### World region according to OWID
Regions defined by Our World in Data, which are used in OWID charts and maps.
Last updated: January 1, 2023  
Date range: 2023–2023  
Source: Our World in Data  

#### How to cite this data

Our World in Data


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

### Bolt and van Zanden – Maddison Project Database

The Maddison Project Database provides information on comparative economic growth and income levels over the very long run. The 2023 version of this database covers 169 countries and the period up to 2022. The new estimates are presented and discussed in Bolt and Van Zanden (2024), "Maddison style estimates of the evolution of the world economy: A new 2023 update", Journal of Economic Surveys, 1–41.

Producer: Bolt and van Zanden  
Published: 2024-04-26  
Retrieved on: 2024-04-26  
Retrieved from: https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023  
Direct download: https://dataverse.nl/api/access/datafile/421302  
License: CC BY 4.0 (https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)  

Citation: - Bolt, Jutta and Jan Luiten van Zanden (2024), "Maddison style estimates of the evolution of the world economy: A new 2023 update", Journal of Economic Surveys, 1–41. DOI: 10.1111/joes.12618.
- The Maddison Project Database builds on the efforts of many researchers who have carefully reconstructed historical data on economic growth and population for individual countries. You can find the full list of sources in [the original dataset](https://dataverse.nl/api/access/datafile/421302).

### Our World in Data – Regions

Producer: Our World in Data  

    