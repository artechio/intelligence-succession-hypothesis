# Data

**Status:** 🟡 Schema and preparation script drafted (pre-registration v0.4); no data collected (waiting for the lock)

- [`SCHEMA.md`](SCHEMA.md): the raw files, the validity-check form, and what the preparation script does.
- [`templates/`](templates/): empty raw files with their headers. At lock they are copied to `raw/`.
- [`scripts/prepare.py`](scripts/prepare.py): applies sections 3 and 5 of the pre-registration and freezes the data (`--freeze` writes `processed/MANIFEST.json`).

Rules:
- Raw data goes in `raw/` and is never edited by hand after entry. A corrected figure is a new record.
- Processed data goes in `processed/` and is produced only by scripts in `scripts/`.
- Every record has a source URL. Every inclusion and exclusion decision is logged by the script in `processed/inclusion_log.csv`.
