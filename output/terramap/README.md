# Terramap static maps

This directory contains optional, self-contained Terramap map builders for Germany GBIF records of *Vespa crabro* and *Vespa velutina*. It is intentionally isolated under `output/terramap/` so it does not affect the existing dashboard, Streamlit prototype, or research scripts.

Generated HTML files are reproducible outputs and are ignored by default. Raw GBIF CSV snapshots are downloaded into `data/raw/` and should not be committed.

## Setup

```bash
cd output/terramap
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Build maps

```bash
python scripts/download_azure_gbif_data.py
python scripts/build_sightings_map.py
python scripts/build_ratio_map.py
python scripts/build_hex_ratio_map.py
```

Outputs are written to `maps/`:

- `sightings_timeline.html`: monthly *V. velutina* sightings timeline
- `ratio_choropleth.html`: Landkreis-level *V. velutina* / *V. crabro* ratio
- `ratio_hexbin.html`: yearly H3 hexbin ratio map

The ratio maps use *V. crabro* as an observer-effort control. Low-signal denominator regions are filtered before ratios are displayed.

## Data layout

```text
data/
  geo/      # small supporting geography files committed with this workflow
  raw/      # downloaded GBIF CSV snapshots, ignored
maps/       # generated HTML files, ignored
scripts/    # map builders and shared prep code
```
