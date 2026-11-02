# Scripts

- `BPA_process_metadata_OMG.py` – builds sample sheets from BPA package metadata (`--pmf`) and resource metadata (`--rmf`) files.
- `merge_duplicate_lineages.py` – pre-processor for pipesnake sample sheets. pipesnake requires a unique `lineage` per sample; this rewrites rows sharing a lineage to share a `sample_id` so their reads are concatenated. It checks that adaptors/barcodes agree before merging (override with `--force`).
