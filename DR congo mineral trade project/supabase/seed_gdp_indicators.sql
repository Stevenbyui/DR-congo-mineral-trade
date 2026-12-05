-- Add sourced 2024 GDP indicators for the dashboard.
-- Safe to run again: existing metric/year rows are updated; missing rows are inserted.

begin;

update public.country_indicators
set value = 70962190000,
    unit = 'USD',
    source = 'World Bank; GDP (current US$); indicator NY.GDP.MKTP.CD; DRC; 2024'
where metric = 'gdp_usd' and year = 2024;

insert into public.country_indicators (metric, year, value, unit, source)
select 'gdp_usd', 2024, 70962190000, 'USD',
       'World Bank; GDP (current US$); indicator NY.GDP.MKTP.CD; DRC; 2024'
where not exists (
    select 1 from public.country_indicators where metric = 'gdp_usd' and year = 2024
);

update public.country_indicators
set value = 19.7,
    unit = 'percent',
    source = 'WTO Trade Policy Review of the DRC, 2026; section 4.71; DRC authorities; mining share of GDP; 2024'
where metric = 'mining_share_gdp_pct' and year = 2024;

insert into public.country_indicators (metric, year, value, unit, source)
select 'mining_share_gdp_pct', 2024, 19.7, 'percent',
       'WTO Trade Policy Review of the DRC, 2026; section 4.71; DRC authorities; mining share of GDP; 2024'
where not exists (
    select 1 from public.country_indicators where metric = 'mining_share_gdp_pct' and year = 2024
);

commit;
