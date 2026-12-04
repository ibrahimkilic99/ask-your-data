import os
import sys
import duckdb
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()  # Load environment variables from .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

schema = Path("docs/schema.md").read_text()
metrics = Path("docs/metrics.md").read_text()

question = sys.argv[1] 

prompt = f"""You are a data analyst and. Write ONE DuckDB SQL query to anser the question, only the tables and columns described below. Follow the business metric definitions exactly. Return only the SQL. No explanation, no markdown code fences. Round monetary results to 2 decimals.
 
{schema}
{metrics}
{question}
"""

response = client.models.generate_content(model = MODEL, contents=prompt)
sql = response.text.strip()
if not sql.upper().startswith(("SELECT","WITH")):
    print("Blocked: The generated SQL does not start with SELECT or WITH.")
    print(sql)
    sys.exit(1)

if ";" in sql.rstrip(";"):
    print("Blocked: only one SQL statement is allowed.")
    print(sql)
    sys.exit()

print("SQL:")
print(sql)
print()

con=duckdb.connect("olist.duckdb", read_only=True)
con.sql(sql).show()
