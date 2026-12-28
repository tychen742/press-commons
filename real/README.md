# Real Datasets

Real public data shared by the ThinkPress books. Plan and choices: `press/docs/DATASETS.md`. Rules: `book-authoring` skill, Datasets.

Each dataset has a folder with its builder script and the file it writes. The script records the source, terms, and every change. Books copy the file into their own `data/` folder and never depend on this repository when they build.

| Dataset | File | Rows | Source and terms | Used by |
|---|---|---:|---|---|
| Earthquakes of magnitude 4.5 or more, 2025 | `earthquakes/earthquakes_2025.csv` | 8,502 | U.S. Geological Survey, ANSS Comprehensive Earthquake Catalog; USGS-produced data, U.S. public domain; retrieved 2026-12-28 | cscs |

The committed file is the reference. The source is revised over time, so a rebuild can change counts that books print and grade; rebuild only on purpose.

On a Mac where Python has no certificates, run a builder with `SSL_CERT_FILE=/etc/ssl/cert.pem`.
