"""Generate SHA256 fingerprints for BankIQ simulation outputs."""
import argparse
import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path

import polars as pl

import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from config.simulation import SimulationConfig
from pipeline.simulate import run_simulation


def dataframe_sha256(df: pl.DataFrame) -> str:
    """Return SHA256 fingerprint of a DataFrame's serialized data."""
    return hashlib.sha256(df.serialize()).hexdigest()


def schema_sha256(df: pl.DataFrame) -> str:
    """Return SHA256 fingerprint of DataFrame schema."""
    schema_data = [
        (column, str(dtype))
        for column, dtype in df.schema.items()
    ]

    payload = json.dumps(
        schema_data,
        separators=(",", ":"),
    ).encode("utf-8")

    return hashlib.sha256(payload).hexdigest()
def generate_report(config: SimulationConfig, jobs: int = 1) -> Path:
    """Run simulation and generate a Markdown fingerprint report."""

    results = run_simulation(
        config,
        streaming=False,
        jobs=jobs,
    )

    generated_at = datetime.now(timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )

    report_lines = [
        "# BankIQ Simulation Output Fingerprint Report",
        "",
        f"**Generated at:** {generated_at}",
        "",
        "## Simulation Configuration",
        "",
        f"- Customers: {config.n_customers:,}",
        f"- Simulation Start: {config.sim_start}",
        f"- Simulation Months: {config.sim_months}",
        f"- Simulation End: {config.sim_end}",
        f"- Random Seed: {config.seed}",
        f"- Worker Processes: {jobs}",
        "",
        "## Table Fingerprints",
        "",
        "| Table Name | Rows | Columns | Data SHA256 | Schema SHA256 |",
        "|---|---:|---:|---|---|",
    ]

    for table_name, df in results.items():
        data_hash = dataframe_sha256(df)
        schema_hash = schema_sha256(df)

        report_lines.append(
            f"| {table_name} | {df.height:,} | {df.width} "
            f"| `{data_hash}` | `{schema_hash}` |"
        )

    report_lines.extend([
        "",
        f"**Total Tables:** {len(results)}",
        "",
        "## Notes",
        "",
        "- Data SHA256 represents the serialized DataFrame.",
        "- Schema SHA256 represents ordered column names and data types.",
        "- Zero-row tables are included in this report.",
    ])

    report_path = (
        Path(__file__).resolve().parents[1]
        / "05_Testing"
        / "Simulation_Fingerprints"
        / "BankIQ_Simulation_Fingerprint_Report.md"
    )

    report_path.parent.mkdir(parents=True, exist_ok=True)

    report_path.write_text(
        "\n".join(report_lines) + "\n",
        encoding="utf-8",
    )

    print(f"Fingerprint report generated: {report_path}")
    print(f"Total tables fingerprinted: {len(results)}")

    return report_path

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate BankIQ simulation fingerprint report."
    )

    parser.add_argument("--customers", type=int, default=2000)
    parser.add_argument("--months", type=int, default=24)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--sim-start", default="2024-01-01")
    parser.add_argument("--jobs", type=int, default=1)

    args = parser.parse_args()

    config = SimulationConfig(
        n_customers=args.customers,
        sim_months=args.months,
        seed=args.seed,
        sim_start=date.fromisoformat(args.sim_start),
    )

    generate_report(config, jobs=args.jobs)


if __name__ == "__main__":
    main()