# DRC mineral discovery

A student-friendly Streamlit website about the Democratic Republic of the Congo's mineral resources, their uses in everyday technology, reported exports, and career paths.

## What students can explore

- Start here — connect minerals to familiar products.
- Mineral lab — learn about copper, cobalt, and coltan (an ore that can contain tantalum and niobium minerals).
- Everyday technology — explore stages from ore to products and recycling.
- Careers & quiz — match interests to possible study and career fields, then check understanding.
- Mineral exports and Trade & exports — explore sourced export records from Supabase.
- Trade routes — learn why a reported trade partner does not always describe a product's entire journey.

The Economy and Reports sections were replaced with learning activities. The educational pages work without a database connection. Export pages need the Supabase table described below.

## Run locally on Windows

From this project folder in PowerShell:

~~~powershell
.\.venv\Scripts\streamlit.exe run app.py
~~~

The site opens at the local address printed in the terminal, usually http://localhost:8501.

## Supabase setup for export pages

Create a secrets.toml file inside the .streamlit folder with your project's URL and publishable key:

~~~toml
SUPABASE_URL = "your-supabase-project-url"
SUPABASE_PUBLISHABLE_KEY = "your-supabase-publishable-key"
~~~

Keep this file private; it is excluded by .gitignore. The mineral_exports table should contain mineral, year, export_value_usd_billions, and source. The app does not invent values when the table is empty or unavailable.

For Streamlit Community Cloud, set the same values in the app's Secrets settings rather than committing secrets.toml.

## Learning sources

- USGS: Congo (Kinshasa) mineral industry — https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa
- USGS: Copper statistics and information — https://www.usgs.gov/centers/national-minerals-information-center/copper-statistics-and-information
- USGS: Cobalt Mineral Commodity Summary — https://pubs.usgs.gov/publication/sir20255021/full
- USGS: Niobium and tantalum statistics — https://www.usgs.gov/centers/national-minerals-information-center/niobium-and-tantalum-statistics-and-information
- EITI: Democratic Republic of the Congo — https://eiti.org/countries/democratic-republic-congo

The app labels the year and source for time-sensitive production facts. Product examples are described as possible uses because material composition varies by product and model.