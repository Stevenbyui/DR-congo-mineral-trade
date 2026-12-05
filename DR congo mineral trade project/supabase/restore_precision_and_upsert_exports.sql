-- Restore the full precision in the existing UN Comtrade export rows.
-- This is safe to run again: (mineral, year) rows are upserted, not duplicated.
-- Cobalt HS 2605 has no reported 2022 row in the dataset, so none is inserted.

begin;

alter table public.mineral_exports
    alter column export_value_usd_billions type numeric(16, 9);

insert into public.mineral_exports
    (mineral, year, export_value_usd_billions, source)
values
    ('Diamonds (HS 7102)', 2020, 0.116052342, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7102; 2020'),
    ('Diamonds (HS 7102)', 2021, 0.150719952, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7102; 2021'),
    ('Diamonds (HS 7102)', 2022, 0.133354663, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7102; 2022'),
    ('Diamonds (HS 7102)', 2023, 0.079748784, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7102; 2023'),
    ('Diamonds (HS 7102)', 2024, 0.089870055, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7102; 2024'),
    ('Cobalt ores and concentrates (HS 2605)', 2020, 0.013857638, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2605; 2020'),
    ('Cobalt ores and concentrates (HS 2605)', 2021, 0.010627658, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2605; 2021'),
    ('Cobalt ores and concentrates (HS 2605)', 2023, 0.000000146, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2605; 2023'),
    ('Cobalt ores and concentrates (HS 2605)', 2024, 0.000000020, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2605; 2024'),
    ('Copper ores and concentrates (HS 2603)', 2020, 0.820466037, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2603; 2020'),
    ('Copper ores and concentrates (HS 2603)', 2021, 1.580127541, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2603; 2021'),
    ('Copper ores and concentrates (HS 2603)', 2022, 0.000011983, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2603; 2022'),
    ('Copper ores and concentrates (HS 2603)', 2023, 2.158079077, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2603; 2023'),
    ('Copper ores and concentrates (HS 2603)', 2024, 2.708566742, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 2603; 2024'),
    ('Gold (HS 7108)', 2020, 0.003959114, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7108; 2020'),
    ('Gold (HS 7108)', 2021, 0.002325365, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7108; 2021'),
    ('Gold (HS 7108)', 2022, 0.002663727, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7108; 2022'),
    ('Gold (HS 7108)', 2023, 1.327514937, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7108; 2023'),
    ('Gold (HS 7108)', 2024, 1.793095146, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 7108; 2024'),
    ('Niobium, tantalum, vanadium ores (includes coltan; HS 261590)', 2020, 0.020207194, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 261590; 2020'),
    ('Niobium, tantalum, vanadium ores (includes coltan; HS 261590)', 2021, 0.013840117, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 261590; 2021'),
    ('Niobium, tantalum, vanadium ores (includes coltan; HS 261590)', 2022, 0.005174900, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 261590; 2022'),
    ('Niobium, tantalum, vanadium ores (includes coltan; HS 261590)', 2023, 0.026207727, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 261590; 2023'),
    ('Niobium, tantalum, vanadium ores (includes coltan; HS 261590)', 2024, 0.026869221, 'UN Comtrade; DRC reporter; World partner; exports; annual; HS 261590; 2024')
on conflict (mineral, year) do update set
    export_value_usd_billions = excluded.export_value_usd_billions,
    source = excluded.source;

commit;
