import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import query


def test_supported_intents_cover_required_query_forms():
    assert len(query.INTENTS) >= 5

    forms = {query.query_form(fn()) for fn in query.INTENTS.values()}

    assert "SELECT" in forms
    assert "ASK" in forms
    assert "CONSTRUCT" in forms


def test_known_intents_map_to_expected_query_forms():
    expected_forms = {
        "list authors at NeurIPS": "SELECT",
        "papers per topic": "SELECT",
        "coauthor pairs": "SELECT",
        "papers and dois": "SELECT",
        "prolific authors": "ASK",
        "2023 papers with authors": "CONSTRUCT",
        "top 5 cited": "SELECT",
        "hinton authors": "SELECT",
    }

    for intent, expected_form in expected_forms.items():
        sparql = query.INTENTS[intent]()
        assert query.query_form(sparql) == expected_form


def test_select_queries_contain_expected_sparql_structure():
    q1 = query.INTENTS["list authors at NeurIPS"]()
    q2 = query.INTENTS["papers per topic"]()
    q7 = query.INTENTS["top 5 cited"]()

    assert "SELECT DISTINCT ?author" in q1
    assert ":publishedIn :NeurIPS" in q1

    assert "COUNT(?paper)" in q2
    assert "GROUP BY ?topic" in q2

    assert ":citationCount ?cc" in q7
    assert "ORDER BY DESC(?cc)" in q7
    assert "LIMIT 5" in q7


def test_ask_intent_contains_ask_and_having():
    sparql = query.INTENTS["prolific authors"]()

    assert query.query_form(sparql) == "ASK"
    assert "ASK" in sparql
    assert "HAVING" in sparql
    assert "COUNT(?paper) > 10" in sparql


def test_construct_intent_contains_construct_graph_pattern():
    sparql = query.INTENTS["2023 papers with authors"]()

    assert query.query_form(sparql) == "CONSTRUCT"
    assert "CONSTRUCT" in sparql
    assert "?paper :authoredBy ?author" in sparql
    assert ":year 2023" in sparql


def test_unknown_intent_exits_nonzero_with_usage_banner():
    result = subprocess.run(
        [sys.executable, "query.py", "wrong intent"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )

    assert result.returncode != 0
    assert "usage:" in result.stderr.lower()
    assert "invalid choice" in result.stderr.lower()
    assert "list authors at NeurIPS" in result.stderr
    assert "top 5 cited" in result.stderr


def test_list_intents_cli_exits_zero():
    result = subprocess.run(
        [sys.executable, "query.py", "--list-intents"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert "list authors at NeurIPS" in result.stdout
    assert "papers per topic" in result.stdout
    assert "top 5 cited" in result.stdout