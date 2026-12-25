#!/usr/bin/env python3
"""Check that submitted forecast files include the mandatory quantile target.

The RSV Forecast Hub requires quantile predictions for weekly RSV hospital
admissions (`wk inc rsv hosp`) for every submitted location and forecast
horizon. Hubverse cannot enforce that requirement through required task-id
values because location, horizon, and reference date are optional task IDs, so
this script checks each changed model-output file explicitly.
"""

from __future__ import annotations

import csv
import os
import sys
from pathlib import Path

REQUIRED_TARGET = "wk inc rsv hosp"
REQUIRED_OUTPUT_TYPE = "quantile"
REQUIRED_COLUMNS = (
    "reference_date",
    "location",
    "horizon",
    "target",
    "output_type",
)


def key(row: dict) -> tuple[str, str, str]:
    return (
        str(row["reference_date"]),
        str(row["location"]),
        str(row["horizon"]),
    )


def read_rows(path: Path):
    if path.suffix.lower() == ".parquet":
        import pyarrow.parquet as pq

        table = pq.read_table(path, columns=list(REQUIRED_COLUMNS))
        yield from table.to_pylist()
        return

    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        missing = set(REQUIRED_COLUMNS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                f"{path}: missing required column(s): {', '.join(sorted(missing))}"
            )
        yield from reader


def check_file(path: Path) -> list[str]:
    submitted: set[tuple[str, str, str]] = set()
    required: set[tuple[str, str, str]] = set()

    for row in read_rows(path):
        submitted.add(key(row))
        if (
            row["target"] == REQUIRED_TARGET
            and row["output_type"] == REQUIRED_OUTPUT_TYPE
        ):
            required.add(key(row))

    missing = sorted(submitted - required)
    if not missing:
        return []

    examples = ", ".join(
        f"(reference_date={date}, location={location}, horizon={horizon})"
        for date, location, horizon in missing[:5]
    )
    suffix = " ..." if len(missing) > 5 else ""
    return [
        f"{path}: missing required '{REQUIRED_TARGET}' "
        f"'{REQUIRED_OUTPUT_TYPE}' predictions for {len(missing)} submitted "
        f"location/horizon combination(s): {examples}{suffix}"
    ]


def main() -> int:
    changed = os.environ.get("CHANGED_FILES", "")
    paths = [
        Path(name.strip())
        for name in changed.splitlines()
        if name.strip()
    ]
    paths = [
        path
        for path in paths
        if path.suffix.lower() in {".csv", ".parquet"} and path.exists()
    ]

    failures: list[str] = []
    for path in paths:
        failures.extend(check_file(path))

    if failures:
        print("Mandatory hospital-admissions quantile check failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(
        f"Checked {len(paths)} model-output file(s): every submitted "
        f"location and horizon includes '{REQUIRED_TARGET}' quantiles."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
