import sys
import duckdb

con = duckdb.connect("olist.duckdb", read_only=True)
con.sql(sys.argv[1]).show(max_rows=20)
