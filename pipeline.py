"""The whole pipeline, one command: python pipeline.py

Three steps - ingest the CSV into DuckDB, transform it with one SQL query,
export the derived table as a file. Every run is a full reload on purpose:
simple, repeatable, and idempotent. Your track builds everything else on
exactly this loop."""
import pathlib

import duckdb

HERE = pathlib.Path(__file__).parent
DB_FILE = HERE / "warehouse.duckdb"
SOURCE = HERE / "data" / "orders.csv"
EXPORT = HERE / "exports" / "daily_city_revenue.csv"


def main() -> None:
    con = duckdb.connect(str(DB_FILE))

    # 1. INGEST - the raw CSV lands in DuckDB exactly as it is. Full reload:
    # the table is rebuilt from scratch every run.
    con.execute(
        "CREATE OR REPLACE TABLE orders AS "
        "SELECT * FROM read_csv_auto(?)", [str(SOURCE)])
    loaded = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    print(f"[1/3] ingest    - {loaded} rows loaded into 'orders'")

    # 2. TRANSFORM - one SQL query over the loaded data produces the derived
    # table: revenue per city per day.
    con.execute(
        "CREATE OR REPLACE TABLE daily_city_revenue AS "
        "SELECT order_date, city, "
        "       COUNT(*) AS orders, "
        "       ROUND(SUM(quantity * unit_price), 2) AS revenue "
        "FROM orders "
        "GROUP BY order_date, city "
        "ORDER BY order_date, city")
    derived = con.execute("SELECT COUNT(*) FROM daily_city_revenue").fetchone()[0]
    print(f"[2/3] transform - {derived} rows in 'daily_city_revenue'")

    # 3. EXPORT - the derived table leaves the warehouse as a plain file
    # anything downstream can read.
    EXPORT.parent.mkdir(exist_ok=True)
    con.execute(f"COPY daily_city_revenue TO '{EXPORT.as_posix()}' (HEADER)")
    con.close()
    print(f"[3/3] export    - written to {EXPORT.relative_to(HERE)}")
    print("Pipeline finished.")


if __name__ == "__main__":
    main()
