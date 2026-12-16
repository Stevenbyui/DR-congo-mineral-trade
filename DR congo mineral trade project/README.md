# DRC mineral discovery

A student-friendly Streamlit website about the Democratic Republic of the Congo's mineral resources, their uses in everyday technology, reported exports, and career paths.

## What students can explore

- Start here — connect minerals to familiar products.
- Mineral lab — learn about copper, cobalt, and coltan (an ore that can contain tantalum and niobium minerals).
- Everyday technology — explore stages from ore to products and recycling.
- Careers & quiz — match interests to possible study and career fields, then check understanding.
- Mineral news — open curated reporting and research on mine sites and workers.
- Trade & exports — compare DRC import/export partners, the national export product mix, and selected mineral export trends.
- Trade routes — learn why a reported trade partner does not always describe a product's entire journey.

The educational pages work without a database connection. Trade-partner figures and the selected mineral export series are read from the project's CSV files. The news page links to publisher pages and is curated rather than live-updating.

## Run locally on Windows

From this project folder in PowerShell:

~~~powershell
.\.venv\Scripts\streamlit.exe run app.py
~~~

The site opens at the local address printed in the terminal, usually http://localhost:8501.

## Trade data files

- `trade_partners_2023.csv` contains 2023 reported goods imports and exports by partner/market.
- `drc_exports_by_product_2023.csv` contains the 2023 national export product mix.
- `mineral_exports.csv` contains selected mineral-category export values by year.

Partner and product summaries are sourced from the WTO Tariff & Trade Data DRC profile, which cites UN Comtrade. The product mix is national, not a product-by-destination table. Partner reporting does not trace physical shipment routes. Sources and year labels are shown in the app.

## Learning sources

- USGS: Congo (Kinshasa) mineral industry — https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa
- USGS: Copper statistics and information — https://www.usgs.gov/centers/national-minerals-information-center/copper-statistics-and-information
- USGS: Cobalt Mineral Commodity Summary — https://pubs.usgs.gov/publication/sir20255021/full
- USGS: Niobium and tantalum statistics — https://www.usgs.gov/centers/national-minerals-information-center/niobium-and-tantalum-statistics-and-information
- EITI: Democratic Republic of the Congo — https://eiti.org/countries/democratic-republic-congo

The app labels the year and source for time-sensitive production facts. Product examples are described as possible uses because material composition varies by product and model.
