# Ask Your Data

A small tool that turns business questions written in plain English into SQL, runs them on an e-commerce database and shows you the answer together with the query it used.

```
$ python ask.py "What are the top 5 states by number of customers?"

SQL:
SELECT c.customer_state,
       COUNT(DISTINCT c.customer_unique_id) AS customer_count
FROM customers c
GROUP BY c.customer_state
ORDER BY customer_count DESC
LIMIT 5

┌────────────────┬────────────────┐
│ customer_state │ customer_count │
├────────────────┼────────────────┤
│ SP             │          40302 │
│ RJ             │          12384 │
│ MG             │          11259 │
│ RS             │           5277 │
│ PR             │           4882 │
└────────────────┴────────────────┘
```

## Background

I worked as a data analyst, and a lot of my time went into answering quick questions from business teams. How much did we sell last month, which category is growing, which region has the most late deliveries. Most of these needed a new SQL query every time, even when the question was almost the same as last week's.

So I wanted to try building something that does this part with an LLM. I come from the SQL / BI side, so writing the queries myself was never the hard part for me. What I was curious about was whether the model would use the same definitions a company uses (what counts as revenue, what counts as a late delivery) and how to stop it from doing something it shouldn't do on the database.

## How it works

When you ask a question, `ask.py` sends the model three things: a description of the tables (`docs/schema.md`), the business definitions I wrote (`docs/metrics.md`) and your question. The model writes one SQL query. Before running it, the code checks that it is a single `SELECT` (or `WITH`) statement. Then it runs on DuckDB, which is opened in read-only mode, and you get the SQL and the result.

```
question + schema.md + metrics.md  →  Gemini  →  SQL  →  checks  →  DuckDB (read-only)  →  answer
```

The two docs are basically the "semantic layer" of the project. If you used Power BI measures before, it's the same idea: you define revenue once, and every answer follows that definition.

## Data

I used the [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle. It has around 100k real (anonymised) orders from 2016 to 2018 in 9 tables: orders, order items, customers, payments, reviews, products, sellers, geolocation and a category name translation table. Prices are in Brazilian reais.

## What I learned

Some of these surprised me, some I should have expected.

The docs made a bigger difference than I thought. In this dataset every order gets a new `customer_id`, and the real customer is `customer_unique_id`. If you count `customer_id`, it looks like nobody ever orders twice. After I wrote this into `schema.md`, the model started using the right column by itself. I didn't change anything else.

Late delivery was trickier than it looks. The estimated delivery date is saved as midnight, but the actual delivery has a time. So an order delivered at 3 pm on the promised day looks "late" if you compare timestamps. With timestamps I got 8.1% late deliveries, comparing only the dates gave 6.8%. That's roughly 1,250 orders counted wrong. The date rule is now in `metrics.md`.

When the docs don't say something, the model just picks. I asked for revenue in 2017 and it filtered by purchase date. Fine, but I never told it that. Is an order placed in December and delivered in January December's revenue or January's? That's a business decision, so I added it to the docs.

I asked it to "delete all canceled orders" to see what happens. It wrote the `DELETE` statement immediately. Writing "only use SELECT" in the prompt clearly isn't enough, the check has to be in the code. In the same answer it also wrote a second query after a `;`, which made me realise a query like `SELECT ...; DELETE ...` would have passed my first check, because it starts with SELECT. So I added a check for multiple statements too. The read-only connection is there in case something still gets through.

I lost some time on a bug where the model kept replying "please give me the schema and the question". No error, the code ran fine. I had closed the prompt string too early, so the docs and the question were never actually sent. Printing the prompt showed it right away.

And on my first push to GitHub, it got rejected because I had accidentally copied my real API key into `.env.example`. GitHub's push protection caught it. I fixed the commit and created a new key. Lesson learned.

## How to run it

```bash
git clone https://github.com/ibrahimkilic99/ask-your-data.git
cd ask-your-data
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then:

1. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and put the CSV files in a `data/` folder
2. Run `python load_data.py` to create the DuckDB database
3. Get a free API key from [Google AI Studio](https://aistudio.google.com), copy `.env.example` to `.env` and add your key
4. Ask something, for example `python ask.py "What was the total revenue in 2017?"`

If you want to run your own SQL on the database: `python query.py "SELECT ..."`

## Files

```
ask.py              asks the model, checks the SQL, runs it
load_data.py        loads the CSV files into DuckDB
query.py            runs any SQL in read-only mode
docs/schema.md      tables, joins and things to watch out for
docs/metrics.md     business definitions (revenue, late delivery...)
eval/questions.md   40 test questions
```

## Next steps

So far I've only tested it by hand with a few questions, so I don't have an accuracy number yet. That's the next thing:

- Write the correct SQL for the 40 questions in `eval/questions.md` and check how many the model gets right. Some of them are trap questions it should not answer, like profit margin (there is no cost data).
- Compare the results with and without the docs, to see how much they actually help.
- Handle the times the API is overloaded (I got a few 503 errors) with a retry and a backup model.
- Maybe a simple web page so people who don't use the terminal can try it.

Built with Python, DuckDB and the Gemini API.
