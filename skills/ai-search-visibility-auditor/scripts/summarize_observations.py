#!/usr/bin/env python3
"""Summarize a manual AI-search observation CSV using descriptive counts only."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {
    "observation_id", "observed_at", "platform", "model_or_mode", "market",
    "language", "prompt_id", "exact_prompt", "valid_response",
    "brand_mentioned", "brand_recommended", "owned_domain_cited", "source_urls",
}
BINARY_UNKNOWN = {"yes", "no", "unknown"}


def rate(rows: list[dict[str, str]], key: str) -> tuple[int, int, int]:
    yes = sum(row[key].strip().lower() == "yes" for row in rows)
    no = sum(row[key].strip().lower() == "no" for row in rows)
    unknown = sum(row[key].strip().lower() == "unknown" for row in rows)
    return yes, yes + no, unknown


def fmt_rate(values: tuple[int, int, int]) -> str:
    yes, denominator, unknown = values
    if denominator == 0:
        result = "n/d (0 casos sí/no)"
    else:
        result = f"{yes}/{denominator} ({100 * yes / denominator:.1f}%)"
    if unknown:
        result += f"; desconocidos: {unknown}"
    return result


def domains(rows: list[dict[str, str]]) -> list[str]:
    found: set[str] = set()
    for row in rows:
        for raw in row.get("source_urls", "").split(";"):
            value = raw.strip()
            if not value:
                continue
            candidate = value if "://" in value else f"https://{value}"
            host = urlparse(candidate).hostname
            if host:
                found.add(host.lower().removeprefix("www."))
    return sorted(found)


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = sorted(REQUIRED - fields)
        if missing:
            raise ValueError("Faltan columnas obligatorias: " + ", ".join(missing))
        rows = list(reader)

    ids: set[str] = set()
    for line_no, row in enumerate(rows, start=2):
        for key in REQUIRED:
            row[key] = (row.get(key) or "").strip()
        observation_id = row["observation_id"]
        if not observation_id:
            raise ValueError(f"Fila {line_no}: observation_id vacío")
        if observation_id in ids:
            raise ValueError(f"Fila {line_no}: observation_id duplicado: {observation_id}")
        ids.add(observation_id)
        if row["valid_response"].lower() not in {"yes", "no"}:
            raise ValueError(f"Fila {line_no}: valid_response debe ser yes o no")
        if row["valid_response"].lower() == "yes":
            for key in ("brand_mentioned", "brand_recommended", "owned_domain_cited"):
                if row[key].lower() not in BINARY_UNKNOWN:
                    raise ValueError(
                        f"Fila {line_no}: {key} debe ser yes, no o unknown"
                    )
        if not row["platform"]:
            raise ValueError(f"Fila {line_no}: platform vacío")
    return rows


def build_report(rows: list[dict[str, str]]) -> str:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        if row["valid_response"].lower() == "yes":
            grouped[row["platform"]].append(row)

    lines = [
        "# Resumen descriptivo de observaciones",
        "",
        "> Tasas de esta muestra manual; no representan cuota de mercado, share of voice general ni tendencia.",
        "",
        f"Filas registradas: {len(rows)}. Respuestas válidas: {sum(map(len, grouped.values()))}.",
        "",
        "| Plataforma | Respuestas válidas | Mención de marca | Recomendación | Cita de dominio propio | IDs de consulta | Dominios fuente visibles |",
        "|---|---:|---:|---:|---:|---|---|",
    ]
    if not grouped:
        lines.append("| — | 0 | n/d | n/d | n/d | — | — |")
    for platform in sorted(grouped, key=str.casefold):
        platform_rows = grouped[platform]
        prompt_ids = sorted({row["prompt_id"] for row in platform_rows if row["prompt_id"]})
        source_domains = domains(platform_rows)
        lines.append(
            f"| {platform} | {len(platform_rows)} | "
            f"{fmt_rate(rate(platform_rows, 'brand_mentioned'))} | "
            f"{fmt_rate(rate(platform_rows, 'brand_recommended'))} | "
            f"{fmt_rate(rate(platform_rows, 'owned_domain_cited'))} | "
            f"{', '.join(prompt_ids) or '—'} | "
            f"{', '.join(source_domains) or 'ninguno registrado'} |"
        )
    dates = sorted({row["observed_at"][:10] for row in rows if row["observed_at"]})
    lines.extend(["", "Desconocidos se excluyen del denominador y se muestran aparte. No se calcula significación estadística."])
    if dates:
        lines.append(f"Fechas declaradas: {dates[0]}–{dates[-1]}.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Resume tasas descriptivas de un CSV de observaciones manuales."
    )
    parser.add_argument("csv_file", type=Path, help="CSV basado en templates/observations.csv")
    parser.add_argument("--output", type=Path, help="Escribir el resumen Markdown en esta ruta")
    args = parser.parse_args()
    try:
        report = build_report(load_rows(args.csv_file))
        if args.output:
            args.output.write_text(report, encoding="utf-8")
        else:
            sys.stdout.write(report)
        return 0
    except (OSError, csv.Error, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
