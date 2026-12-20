"""Load, validate, list and render the Ophthalmic-Benchmark registry."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Callable, Sequence

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "benchmarks"
README_PATH = ROOT / "README.md"

STATUSES = ("peer_reviewed", "preprint")
FOCUS_AREAS = (
    "anomaly-detection",
    "clinical-reasoning",
    "cross-modal-learning",
    "dataset",
    "fine-grained-understanding",
    "general-medical",
    "hallucination",
    "image-quality",
    "knowledge",
    "model-generalization",
    "multimodal-vqa",
    "ophthalmic-diagnosis",
    "retinal-screening",
)
FOCUS_LABELS = {
    "anomaly-detection": "Anomaly detection",
    "clinical-reasoning": "Clinical reasoning",
    "cross-modal-learning": "Cross-modal learning",
    "dataset": "Dataset",
    "fine-grained-understanding": "Fine-grained understanding",
    "general-medical": "General medical",
    "hallucination": "Hallucination",
    "image-quality": "Image quality",
    "knowledge": "Knowledge",
    "model-generalization": "Model generalization",
    "multimodal-vqa": "Multimodal VQA",
    "ophthalmic-diagnosis": "Ophthalmic diagnosis",
    "retinal-screening": "Retinal screening",
}
LINK_KEYS = (
    "paper",
    "arxiv",
    "doi",
    "code",
    "dataset",
    "leaderboard",
    "project",
    "proceedings",
    "video",
)
REQUIRED_FIELDS = (
    "id",
    "name",
    "full_name",
    "year",
    "status",
    "venue",
    "focus",
    "modalities",
    "evaluation",
    "scope",
    "why_it_matters",
    "links",
    "last_verified",
)

_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

BENCHMARK_START = "<!-- BENCHMARKS:START -->"
BENCHMARK_END = "<!-- BENCHMARKS:END -->"
STATS_START = "<!-- STATS:START -->"
STATS_END = "<!-- STATS:END -->"


def _is_non_empty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_string_list(value: Any, field: str, errors: list[str]) -> None:
    if not isinstance(value, list) or not value:
        errors.append(f"'{field}' must be a non-empty array")
        return
    if any(not _is_non_empty_string(item) for item in value):
        errors.append(f"'{field}' items must be non-empty strings")
        return
    if len(set(value)) != len(value):
        errors.append(f"'{field}' items must be unique")


def validate_record(record: Any, filename: str | None = None) -> list[str]:
    """Return human-readable validation errors for one benchmark record."""
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]

    for field in REQUIRED_FIELDS:
        if field not in record:
            errors.append(f"missing required field '{field}'")
    extra_fields = sorted(set(record) - set(REQUIRED_FIELDS))
    if extra_fields:
        errors.append(f"unknown field(s): {', '.join(extra_fields)}")

    for field in ("name", "full_name", "venue", "scope", "why_it_matters"):
        if field in record and not _is_non_empty_string(record[field]):
            errors.append(f"'{field}' must be a non-empty string")
    for field in ("scope", "why_it_matters"):
        value = record.get(field)
        if isinstance(value, str) and value.strip() and len(value.strip()) < 20:
            errors.append(f"'{field}' must be at least 20 characters")

    record_id = record.get("id")
    if not _is_non_empty_string(record_id) or not _ID_RE.fullmatch(record_id):
        errors.append("'id' must be lowercase kebab-case (a-z, 0-9, '-')")
    elif filename is not None and filename != f"{record_id}.json":
        errors.append(f"'id' must match the filename '{filename}'")

    year = record.get("year")
    if type(year) is not int or not (1990 <= year <= 2100):
        errors.append("'year' must be an integer between 1990 and 2100")

    if record.get("status") not in STATUSES:
        errors.append(f"'status' must be one of: {', '.join(STATUSES)}")

    focus = record.get("focus")
    _validate_string_list(focus, "focus", errors)
    if isinstance(focus, list):
        unknown_focus = sorted(
            {
                item
                for item in focus
                if isinstance(item, str) and item not in FOCUS_AREAS
            }
        )
        if unknown_focus:
            errors.append(f"unknown focus tag(s): {', '.join(unknown_focus)}")

    for field in ("modalities", "evaluation"):
        _validate_string_list(record.get(field), field, errors)

    links = record.get("links")
    if not isinstance(links, dict) or not links:
        errors.append("'links' must be a non-empty object")
    else:
        for key, value in links.items():
            if key not in LINK_KEYS:
                errors.append(f"unknown link key '{key}'")
            if not isinstance(value, str) or not value.startswith("https://"):
                errors.append(f"links.{key} must be an https:// URL")
        if "paper" not in links and "arxiv" not in links:
            errors.append("'links' must include a 'paper' or 'arxiv' link")

    last_verified = record.get("last_verified")
    if not isinstance(last_verified, str) or not _DATE_RE.fullmatch(last_verified):
        errors.append("'last_verified' must be an ISO date (YYYY-MM-DD)")
    else:
        try:
            date.fromisoformat(last_verified)
        except ValueError:
            errors.append("'last_verified' is not a valid calendar date")

    return errors


def validate_registry(data_dir: Path | str | None = None) -> list[str]:
    """Validate all JSON records in a directory and report errors."""
    if data_dir is None:
        directory = DATA_DIR
    elif isinstance(data_dir, (str, Path)):
        directory = Path(data_dir)
    else:
        directory = data_dir
    if not directory.is_dir():
        return [f"data directory not found: {directory}"]

    paths = sorted(directory.glob("*.json"))
    if not paths:
        return [f"no benchmark records found in {directory}"]

    errors: list[str] = []
    seen: dict[str, str] = {}
    for path in paths:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"{path.name}: could not parse JSON ({exc})")
            continue
        errors.extend(f"{path.name}: {error}" for error in validate_record(record, path.name))
        if isinstance(record, dict) and isinstance(record.get("id"), str):
            record_id = record["id"]
            if record_id in seen:
                errors.append(
                    f"{path.name}: duplicate id '{record_id}' (also in {seen[record_id]})"
                )
            else:
                seen[record_id] = path.name
    return errors


def load_benchmarks(data_dir: Path | str | None = None) -> list[dict[str, Any]]:
    """Load benchmark records in filename order."""
    directory = Path(data_dir) if data_dir is not None else DATA_DIR
    records: list[dict[str, Any]] = []
    for path in sorted(directory.glob("*.json")):
        with path.open(encoding="utf-8") as handle:
            records.append(json.load(handle))
    return records


def _md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def render_table(records: Sequence[dict[str, Any]]) -> str:
    """Render the benchmark overview table, sorted by year and name."""
    lines = [
        "| Benchmark | Year | Venue | Focus | Modalities | Scope |",
        "| --- | ---: | --- | --- | --- | --- |",
    ]
    ordered = sorted(records, key=lambda item: (-item["year"], item["name"].casefold()))
    for record in ordered:
        name = f"[{_md_escape(record['name'])}](benchmarks/{record['id']}.json)"
        focus = " · ".join(FOCUS_LABELS[tag] for tag in record["focus"])
        modalities = "; ".join(_md_escape(item) for item in record["modalities"])
        cells = [
            name,
            str(record["year"]),
            _md_escape(record["venue"]),
            focus,
            modalities,
            _md_escape(record["scope"]),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def render_stats(records: Sequence[dict[str, Any]]) -> str:
    """Render the one-line registry summary shown in the README."""
    peer_reviewed = sum(record["status"] == "peer_reviewed" for record in records)
    preprints = len(records) - peer_reviewed
    years = sorted({record["year"] for record in records})
    return (
        f"**{len(records)} benchmarks** · **{peer_reviewed} peer-reviewed** · "
        f"**{preprints} preprints** · publication years **{years[0]}–{years[-1]}**"
    )


def _replace_block(text: str, start_marker: str, end_marker: str, body: str) -> str:
    start = text.find(start_marker)
    if start == -1:
        raise ValueError(f"missing README marker: {start_marker}")
    end = text.find(end_marker, start + len(start_marker))
    if end == -1:
        raise ValueError(f"missing README marker: {end_marker}")
    return f"{text[:start]}{start_marker}\n{body}\n{text[end:]}"


def render_readme(text: str, records: Sequence[dict[str, Any]]) -> str:
    """Return README text with the generated stats and table blocks updated."""
    updated = _replace_block(text, STATS_START, STATS_END, render_stats(records))
    return _replace_block(updated, BENCHMARK_START, BENCHMARK_END, render_table(records))


def _report_errors(errors: list[str]) -> None:
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)


def _open_valid_records(args: argparse.Namespace) -> list[dict[str, Any]] | None:
    errors = validate_registry()
    if errors:
        _report_errors(errors)
        print("Registry validation failed.", file=sys.stderr)
        return None
    return load_benchmarks()


def _cmd_validate(args: argparse.Namespace) -> int:
    records = _open_valid_records(args)
    if records is None:
        return 1
    print(f"OK: {len(records)} benchmark record(s) valid.")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    records = _open_valid_records(args)
    if records is None:
        return 1
    current = README_PATH.read_text(encoding="utf-8")
    rendered = render_readme(current, records)
    if args.check:
        if rendered != current:
            print(
                "README.md is out of date. Run: python -m ophbench render",
                file=sys.stderr,
            )
            return 1
        print("README.md is up to date.")
        return 0
    README_PATH.write_bytes(rendered.encode("utf-8"))
    print(f"Rendered README.md from {len(records)} record(s).")
    return 0


def _cmd_list(args: argparse.Namespace) -> int:
    records = load_benchmarks()
    selected = [
        record
        for record in records
        if args.focus is None or args.focus in record["focus"]
    ]
    for record in sorted(selected, key=lambda item: (-item["year"], item["name"].casefold())):
        print(
            f"{record['name']} ({record['year']}) — {record['venue']} "
            f"[{', '.join(record['focus'])}]"
        )
    if not selected:
        print(f"No benchmarks with focus area '{args.focus}'.", file=sys.stderr)
        return 1
    print(f"{len(selected)} benchmark(s).")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ophbench",
        description="Validate and render the Ophthalmic-Benchmark registry.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser(
        "validate", help="validate every benchmark record"
    )
    validate_parser.set_defaults(func=_cmd_validate)

    render_parser = subparsers.add_parser(
        "render", help="regenerate the generated blocks in README.md"
    )
    render_parser.add_argument(
        "--check",
        action="store_true",
        help="fail instead of writing if README.md is out of date",
    )
    render_parser.set_defaults(func=_cmd_render)

    list_parser = subparsers.add_parser("list", help="list benchmark records")
    list_parser.add_argument("--focus", choices=FOCUS_AREAS, help="filter by focus tag")
    list_parser.set_defaults(func=_cmd_list)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler: Callable[[argparse.Namespace], int] = args.func
    return handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
