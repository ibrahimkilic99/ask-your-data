import sys
import duckdb

con = duckdb.connect("olist.duckdb", read_only=True)
sql = sys.argv[1]

if sql.endswith(".sql"):
    with open(sql, "r") as f:
        sql = f.read()

con.sql(sql).show(max_rows=20)
