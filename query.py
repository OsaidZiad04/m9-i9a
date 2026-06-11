"""SPARQL CLI Dispatcher for the Module 9 Week A publications graph.

This tool maps a fixed set of natural-language intents to SPARQL queries
from queries.py and executes them against the local Fuseki publications
endpoint.
"""

import argparse
import sys
from typing import Callable

from SPARQLWrapper import JSON, TURTLE, SPARQLWrapper

import queries


ENDPOINT = "http://localhost:3030/publications/sparql"
PUBLICATIONS_PREFIX = "http://aispire.example.org/publications/"


INTENTS: dict[str, Callable[[], str]] = {
    "list authors at NeurIPS": queries.q1,
    "papers per topic": queries.q2,
    "coauthor pairs": queries.q3,
    "papers and dois": queries.q4,
    "prolific authors": queries.q5,
    "2023 papers with authors": queries.q6,
    "top 5 cited": queries.q7,
    "hinton authors": queries.q8,
}


def short_value(value: str) -> str:
    """Render publication URIs as compact :localName values."""
    if value.startswith(PUBLICATIONS_PREFIX):
        return ":" + value.replace(PUBLICATIONS_PREFIX, "")
    return value


def query_form(query: str) -> str:
    """Detect SELECT, ASK, or CONSTRUCT even when PREFIX lines come first."""
    for line in query.strip().splitlines():
        stripped = line.strip()

        if not stripped:
            continue

        if stripped.upper().startswith("PREFIX"):
            continue

        upper = stripped.upper()

        if upper.startswith("SELECT"):
            return "SELECT"

        if upper.startswith("ASK"):
            return "ASK"

        if upper.startswith("CONSTRUCT"):
            return "CONSTRUCT"

    return "UNKNOWN"


def run_json_query(query: str):
    sparql = SPARQLWrapper(ENDPOINT)
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    return sparql.query().convert()


def run_construct_query(query: str) -> str:
    sparql = SPARQLWrapper(ENDPOINT)
    sparql.setQuery(query)
    sparql.setReturnFormat(TURTLE)
    result = sparql.query().convert()

    if isinstance(result, bytes):
        return result.decode("utf-8")

    return str(result)


def print_select_result(result: dict) -> None:
    bindings = result["results"]["bindings"]

    for row in bindings:
        values = []

        for variable in row:
            values.append(short_value(row[variable]["value"]))

        print(" ".join(values))


def print_ask_result(result: dict) -> None:
    print(str(result["boolean"]).lower())


def print_construct_result(result: str) -> None:
    for line in result.splitlines():
        stripped = line.strip()

        if not stripped:
            continue

        print(stripped)


def dispatch(intent: str) -> int:
    if intent not in INTENTS:
        print(f"Unknown intent: {intent}", file=sys.stderr)
        print("", file=sys.stderr)
        print("Supported intents:", file=sys.stderr)

        for supported_intent in INTENTS:
            print(f"  - {supported_intent}", file=sys.stderr)

        return 2

    query = INTENTS[intent]()
    form = query_form(query)

    if form == "SELECT":
        result = run_json_query(query)
        print_select_result(result)
        return 0

    if form == "ASK":
        result = run_json_query(query)
        print_ask_result(result)
        return 0

    if form == "CONSTRUCT":
        result = run_construct_query(query)
        print_construct_result(result)
        return 0

    print(f"Unsupported SPARQL query form for intent: {intent}", file=sys.stderr)
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Dispatch a fixed natural-language intent to a SPARQL query."
    )

    parser.add_argument(
        "intent",
        nargs="?",
        choices=sorted(INTENTS.keys()),
        help="Natural-language intent to execute.",
    )

    parser.add_argument(
        "--list-intents",
        action="store_true",
        help="Print supported intents and exit.",
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.list_intents:
        for intent in INTENTS:
            print(intent)
        return 0

    if args.intent is None:
        parser.print_usage(sys.stderr)
        print("error: missing intent", file=sys.stderr)
        return 2

    return dispatch(args.intent)


if __name__ == "__main__":
    raise SystemExit(main())