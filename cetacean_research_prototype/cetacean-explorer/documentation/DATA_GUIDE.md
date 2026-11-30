# Species data guide

`data/species.csv` is the editable starter table. Keep one species per row and preserve the column names.

- `common_name`: preferred English common name
- `scientific_name`: binomial or currently accepted scientific name; unique key
- `suborder`, `family`, `genus`: classification fields
- `max_length_m`, `max_mass_kg`: maximum reported values; enter numeric values only
- `diet`, `feeding_strategy`, `habitat`, `distribution`, `social_behavior`: concise summaries
- `conservation_status`, `population_trend`: assessment values with scope/date recorded in source notes
- `notes`: natural history and caveats
- `source`: source citation or URL plus access/assessment date

Recommended future fields: taxonomy_authority, taxonomy_version, assessment_year, population_scope, measurement_basis, data_confidence, source_url, source_accessed.

Do not fill unknown values with guessed numbers. Leave them blank and cite sources.
