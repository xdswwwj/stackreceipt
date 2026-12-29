"""Model rate exports derived from the ledger without changing verification dates."""
from __future__ import annotations

import csv
from datetime import date
from io import StringIO
import re
from urllib.parse import urlsplit

BASELINE = "2026-12-18"
ARCHIVE = f"model-rates-{BASELINE}.csv"
REVISION = "3ce014368380fda254c1ef4804775f751bcd6f3f"
PAGE_UPDATED = "2026-12-29"
FIELDS = ("id", "provider", "name", "input_per_m", "cached_input_per_m",
          "output_per_m", "batch_discount", "source_url", "model_checked_on")
AMOUNTS = FIELDS[3:7]


def export_models(models: list[dict]) -> str:
    out = StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=FIELDS, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    seen = set()
    for model in sorted(models, key=lambda m: m["id"]):
        key = model["id"]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", key) or key in seen:
            raise ValueError("Every model needs a unique ID")
        seen.add(key)
        source = urlsplit(model["source_url"])
        if source.scheme != "https" or not source.hostname or source.username:
            raise ValueError(f"{key} needs a public HTTPS source")
        if any(not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", str(model[field])) for field in AMOUNTS):
            raise ValueError(f"Invalid numeric rate for {key}")
        for field in ("name", "provider"):
            if not model[field].strip() or re.match(r"\s*[=+@-]", model[field]):
                raise ValueError(f"Invalid {field} for {key}")
        writer.writerow(model)
    return out.getvalue()


def current_rates(pricing: dict, archive: str) -> str:
    """A partial edit needs row evidence. Never infer a check date from a build or commit."""
    baseline = {row["id"]: row for row in csv.DictReader(StringIO(archive))}
    if not baseline:
        raise ValueError("Missing archived rates")
    current = export_models(pricing["llm_apis"])
    for row in csv.DictReader(StringIO(current)):
        previous = baseline.get(row["id"])
        checked = row["model_checked_on"]
        modified = not previous or any(previous[k] != row[k] for k in (*AMOUNTS, "source_url"))
        if checked and date.fromisoformat(checked).isoformat() != checked:
            raise ValueError("Expected an ISO model check date")
        if modified and (not checked or checked < BASELINE):
            raise ValueError(f"Record model_checked_on for {row['id']} after checking its source")
    return current
