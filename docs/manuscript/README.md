# RSV Forecast Hub reader guide

Start with the [authored reader guide](01_reader_guide.md) to locate
the CDC hub's released aggregate observations, submitted forecasts,
and model metadata. The guide describes the fork snapshot at
[ef859811aa](https://github.com/docxology/rsv-forecast-hub/tree/ef859811aa36aee6fedfe77a0ecf4ef7e47948a7).
For current hub information, use the [CDC upstream repository](https://github.com/CDCgov/rsv-forecast-hub).
The CDC Center for Forecasting and Outbreak Analytics operates the hub.
See the [documentation index](../README.md) for its attribution contact.

## Render the guide

The [render settings](config.yaml) enable PDF and HTML. Use a clean checkout
named `rsv-forecast-hub` and the
[pinned Template revision](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2)
with its [system dependencies](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/startup-and-setup.md#phase-0-prerequisites).
From the Template root, register the checkout and run the documentation stages.

```sh
uv sync --locked --no-dev --python 3.14
mkdir -p projects/working
ln -s /absolute/path/to/rsv-forecast-hub projects/working/rsv-forecast-hub
TEMPLATE_SKIP_LINK_SYNC=1 uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/rsv-forecast-hub
TEMPLATE_SKIP_LINK_SYNC=1 uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/rsv-forecast-hub
```

The checkout receives `output/pdf/rsv-forecast-hub_combined.pdf`,
`output/web/index.html`, and validation reports under `output/reports/`.
Review the source links and attribution in both editions before sharing.
