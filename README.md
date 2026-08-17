# start-dataeng-python-duckdb

The starting point for the ingrid.fyi roadmap track that begins from a
running local data pipeline. This is the *before* state your track assumes:
one command that ingests a CSV into DuckDB, transforms it with SQL, and
exports a derived table — and nothing more. The track teaches everything
else.

**Everything here runs locally. No accounts, no sign-ups, no cloud** — and
this one needs no network at all: the source data ships in the repository.

**What's inside:** `data/orders.csv` (223 orders across 90 days, the raw
source), `pipeline.py` (ingest → one SQL transformation → export, a full
reload every run), and a `Makefile` documenting the schedule with the cron
line a machine would use.

## Run it

You need one thing installed:

1. **Python 3.10 or newer** — check with `python --version`.

Then, from the repository root:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt        # Windows: .venv\Scripts\pip
.venv/bin/python pipeline.py                     # Windows: .venv\Scripts\python
```

That's it — no configuration, no environment variables, no server. The
warehouse is a single file, `warehouse.duckdb`, created on first run.

## You're ready when

- One command runs the whole pipeline and prints its three steps.
- `warehouse.duckdb` exists and holds two tables — `orders` (raw) and
  `daily_city_revenue` (derived by one SQL query).
- `exports/daily_city_revenue.csv` exists and opens as a plain file.
- Running it **again** works and lands in the same state — every run is a
  full, idempotent reload. That repeatability is what your track builds on.

That's the whole starting point. Open your track and take the first
checkpoint.

## Deliberately not included

So that your checkpoints have their work to do, this starter ships **no
orchestrator UI or dependency graph, no incremental or change-data loads
(every run is a full reload), no cloud warehouse, and no data-quality
tests**. One source, one transformation, one export. Your first checkpoint
changes that.

---

Built for [ingrid.fyi](https://ingrid.fyi). MIT licensed — fork it, break
it, rebuild it; that is what it is for.
