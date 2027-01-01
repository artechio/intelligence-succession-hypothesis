# Data

**Status:** 🟡 Schema and preparation script drafted (pre-registration v0.9); no data collected (waiting for the lock, target 2027-01-05)

- [`SCHEMA.md`](SCHEMA.md): the raw files, the validity-check form, and what the preparation script does.
- [`templates/`](templates/): empty raw files with their headers. At lock they are copied to `raw/`.
- [`public_dates.csv`](public_dates.csv): the first public day of the models that decide the lists at the lock, with sources ([rule](../00-preregistration/hypothesis.md), §5.2). No capability figures.
- [`scripts/lock_files.py`](scripts/lock_files.py): writes the raw files that belong to the lock ([steps](../00-preregistration/LOCK_DAY.md)).
- [`scripts/calibrate_secondary.py`](scripts/calibrate_secondary.py): measures how Epoch's index relates to METR's time horizon, once, at the lock.
- [`scripts/prepare.py`](scripts/prepare.py): applies sections 3 and 5 of the pre-registration and freezes the data (`--freeze` writes `processed/MANIFEST.json`).

Rules:
- Raw data goes in `raw/` and is never edited by hand after entry. A corrected figure is a new record.
- Processed data goes in `processed/` and is produced only by scripts in `scripts/`.
- Every record has a source URL. Every inclusion and exclusion decision is logged by the script in `processed/inclusion_log.csv`.
