# Module 9 Week A Stretch — SPARQL CLI Dispatcher

This project implements a small command-line dispatcher that maps a fixed set of natural-language intents to SPARQL queries over the publications knowledge graph.

The dispatcher reuses the Integration 9A publications ontology and query suite, then exposes selected queries through a simple CLI interface.

## What It Does

The CLI accepts a fixed natural-language intent, selects the matching SPARQL query from `queries.py`, executes it against the local Fuseki `/publications` endpoint, and prints the result.

Example:

```bash
python query.py "top 5 cited"
```

Output:

```text
:paper063 485
:paper043 475
:paper004 473
:paper007 470
:paper048 470
```

## Intent to SPARQL Mapping

| Intent                     | Backing Query  | SPARQL Form | Purpose                                                |
| -------------------------- | -------------- | ----------- | ------------------------------------------------------ |
| `list authors at NeurIPS`  | `queries.q1()` | `SELECT`    | Lists authors who published at `:NeurIPS`.             |
| `papers per topic`         | `queries.q2()` | `SELECT`    | Counts papers grouped by topic.                        |
| `coauthor pairs`           | `queries.q3()` | `SELECT`    | Lists canonical coauthor pairs.                        |
| `papers and dois`          | `queries.q4()` | `SELECT`    | Lists papers and optional DOI values.                  |
| `prolific authors`         | `queries.q5()` | `ASK`       | Checks whether any author has more than 10 papers.     |
| `2023 papers with authors` | `queries.q6()` | `CONSTRUCT` | Builds a graph of 2023 papers and their authors.       |
| `top 5 cited`              | `queries.q7()` | `SELECT`    | Lists the top 5 papers by `:citationCount`.            |
| `hinton authors`           | `queries.q8()` | `SELECT`    | Finds authors matching `"Hinton"` through SKOS labels. |

## Setup

Start Fuseki:

```bash
docker compose up -d
```

Verify Fuseki is running:

```bash
curl -s http://localhost:3030/$/ping
```

Load the publications dataset:

```bash
python load_dataset.py
```

Verify the dataset:

```bash
curl -G http://localhost:3030/publications/sparql --data-urlencode "query=ASK { ?s ?p ?o }" -H "Accept: application/json"
```

## Usage

List supported intents:

```bash
python query.py --list-intents
```

Run a SELECT intent:

```bash
python query.py "list authors at NeurIPS"
```

Run an aggregation intent:

```bash
python query.py "papers per topic"
```

Run an ASK intent:

```bash
python query.py "prolific authors"
```

Run a CONSTRUCT intent:

```bash
python query.py "2023 papers with authors"
```

Run a ranking intent:

```bash
python query.py "top 5 cited"
```

Unknown intents fail with a non-zero exit code and show the supported choices through the argparse usage banner.

## Design Notes

The dispatcher intentionally uses a fixed-vocabulary mapping instead of free-form natural language parsing. This keeps the NL-to-SPARQL reduction deterministic and testable.

The implementation separates responsibilities:

* `queries.py` owns the SPARQL query strings.
* `query.py` owns CLI parsing, intent dispatch, query-form detection, Fuseki execution, and result formatting.
* `tests/test_dispatcher.py` verifies that supported intents map to the correct SPARQL forms and that unknown intents fail cleanly.

The CLI supports `SELECT`, `ASK`, and `CONSTRUCT` query forms. `SELECT` and `ASK` results are retrieved as JSON, while `CONSTRUCT` results are retrieved as Turtle.

## Local Test Status

```text
35 passed
```
