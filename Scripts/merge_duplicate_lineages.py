#!/usr/bin/env python
"""
merge_duplicate_lineages.py

Upstream pre-processor for pipesnake sample sheets.

pipesnake (both `main` and `dev` branches, workflows/pipesnake.nf) requires the
`lineage` column to be unique per sample_id across the whole sample sheet:

    ERROR nextflow.Nextflow - Looks like the sample sheet has duplicate
    lineages, Lineage column should be unique!

This has always been the behaviour -- pipesnake has never merged rows across
different sample_ids on the basis of a shared lineage. It DOES already merge
multiple rows that share the same sample_id (e.g. multiple sequencing lanes),
via a groupTuple()/CONCATENATE_RAW step. This script uses that same mechanism:
it rewrites the sample sheet so that rows sharing a lineage also share a
sample_id, letting pipesnake's existing multi-file concatenation logic do the
actual read merging.

IMPORTANT SAFETY CHECK
-----------------------
When adapter trimming is enabled (the default), pipesnake also requires that
adaptor1, adaptor2, barcode1, and barcode2 be identical across every row that
shares a sample_id. If two samples being merged under a shared lineage have
different barcodes/adaptors, merging them would just trade the "duplicate
lineage" error for a downstream "Adaptor1/barcode should be unique" error.
So this script checks that up front, and refuses to merge (with a clear
report) any lineage group whose adaptor/barcode values disagree, unless you
pass --force (which drops the conflicting adaptor/barcode values and requires
--disable-adapter-trimming downstream) or --disable-adapter-trimming (which
tells the script those columns aren't relevant, matching the pipesnake
`--disable_adapter_trimming` run mode).

Usage
-----
    python merge_duplicate_lineages.py samplesheet.csv merged_samplesheet.csv

    # Preview merges without writing anything:
    python merge_duplicate_lineages.py samplesheet.csv merged_samplesheet.csv --dry-run

    # If you're running pipesnake with --disable_adapter_trimming, tell the
    # script so it doesn't expect adaptor/barcode columns:
    python merge_duplicate_lineages.py samplesheet.csv merged_samplesheet.csv --disable-adapter-trimming

The output sample sheet keeps one row per original FASTQ pair. Rows that
shared a lineage will share a sample_id (the sample_id is set to the
lineage's original sample_id list, joined, unless --canonical-name is used).
An extra `original_sample_id` column is added for traceability; pipesnake
reads columns by name and ignores columns it doesn't recognise, so this is
harmless to pass through.
"""

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path


ADAPTER_COLS = ("adaptor1", "adaptor2", "barcode1", "barcode2")
REQUIRED_COLS = ("sample_id", "read1", "read2", "lineage")


def load_rows(path: Path) -> list[dict]:
    with path.open(newline="") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED_COLS if c not in reader.fieldnames]
        if missing:
            sys.exit(
                f"ERROR: input sample sheet is missing required column(s): {', '.join(missing)}\n"
                f"Found columns: {', '.join(reader.fieldnames)}"
            )
        return list(reader), reader.fieldnames


def group_by_lineage(rows: list[dict]) -> dict[str, list[dict]]:
    groups = defaultdict(list)
    for row in rows:
        groups[row["lineage"]].append(row)
    return groups


def adapter_values_agree(rows: list[dict], check_adapters: bool) -> tuple[bool, dict]:
    """Return (ok, offending_columns) for whether adaptor/barcode columns
    agree across all rows in a merge group."""
    if not check_adapters:
        return True, {}
    offending = {}
    for col in ADAPTER_COLS:
        if col not in rows[0]:
            continue
        values = {r.get(col, "") for r in rows}
        if len(values) > 1:
            offending[col] = values
    return (len(offending) == 0), offending


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file_in", type=Path, help="Input pipesnake sample sheet (CSV)")
    parser.add_argument("file_out", type=Path, help="Output merged sample sheet (CSV)")
    parser.add_argument(
        "--disable-adapter-trimming",
        action="store_true",
        help="Match pipesnake's --disable_adapter_trimming mode: don't require adaptor/barcode columns to agree.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Merge lineage groups even if adaptor/barcode values disagree "
        "(drops those columns' per-row values -- only safe if you also run "
        "pipesnake with --disable_adapter_trimming).",
    )
    parser.add_argument(
        "--canonical-name",
        choices=["lineage", "first-sample"],
        default="lineage",
        help="How to name the merged sample_id: the lineage name itself (default), "
        "or the first sample_id encountered in each group.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report what would be merged without writing an output file.",
    )
    args = parser.parse_args()

    rows, fieldnames = load_rows(args.file_in)
    groups = group_by_lineage(rows)

    check_adapters = not args.disable_adapter_trimming
    merged_rows = []
    report_lines = []
    blocked = False

    for lineage, group_rows in groups.items():
        sample_ids = sorted({r["sample_id"] for r in group_rows})

        if len(sample_ids) == 1:
            # Nothing to merge -- already a single sample, just pass through.
            for r in group_rows:
                r.setdefault("original_sample_id", r["sample_id"])
            merged_rows.extend(group_rows)
            continue

        ok, offending = adapter_values_agree(group_rows, check_adapters)

        if not ok and not args.force:
            blocked = True
            report_lines.append(
                f"[BLOCKED] lineage '{lineage}' spans sample_ids {sample_ids} "
                f"but these column(s) disagree across rows: "
                + "; ".join(f"{col}={sorted(vals)}" for col, vals in offending.items())
                + ". Not merging -- fix the sheet, pass --force, or pass "
                "--disable-adapter-trimming if these columns don't matter for your run."
            )
            for r in group_rows:
                r.setdefault("original_sample_id", r["sample_id"])
            merged_rows.extend(group_rows)  # leave unmerged; pipesnake will still error, correctly
            continue

        # Safe to merge (or forced).
        canonical = lineage if args.canonical_name == "lineage" else sample_ids[0]
        note = "merged" if ok else "FORCE-merged (adaptor/barcode values dropped -- disagreed)"
        report_lines.append(
            f"[{note.upper()}] lineage '{lineage}': sample_ids {sample_ids} -> sample_id '{canonical}' "
            f"({len(group_rows)} read-pair rows combined)"
        )
        for r in group_rows:
            r["original_sample_id"] = r["sample_id"]
            r["sample_id"] = canonical
            if not ok:  # forced merge with disagreeing values -- blank them out
                for col in offending:
                    r[col] = ""
        merged_rows.extend(group_rows)

    print("\n".join(report_lines) if report_lines else "No duplicate lineages found -- nothing to merge.")

    if blocked and not args.force:
        print(
            "\nOne or more lineage groups could not be safely merged (see [BLOCKED] above). "
            "No unmerged groups were altered. Re-run with --force or --disable-adapter-trimming "
            "once you've decided how to handle them.",
            file=sys.stderr,
        )

    if args.dry_run:
        print("\n(dry run -- no file written)")
        return

    out_fields = list(fieldnames)
    if "original_sample_id" not in out_fields:
        out_fields.append("original_sample_id")

    args.file_out.parent.mkdir(parents=True, exist_ok=True)
    with args.file_out.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=out_fields)
        writer.writeheader()
        for r in merged_rows:
            writer.writerow(r)

    print(f"\nWrote merged sample sheet to {args.file_out}")


if __name__ == "__main__":
    main()
