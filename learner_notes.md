# Integration 9A — Query Suite Notes

## Q1 — Authors at NeurIPS

**Intent:** Find every author who has at least one paper published at the NeurIPS venue.

**Result:** 17 authors.

First 5 rows:

* `:author000`
* `:author001`
* `:author004`
* `:author005`
* `:author022`

## Q2 — Papers per topic

**Intent:** Count how many papers are assigned to each research topic so the graph can show topic-level publication distribution.

**Result:** 24 topics.

First 5 rows:

* `:topic_vision-transformers`, `n=8`
* `:topic_language-models`, `n=6`
* `:topic_knowledge-graphs`, `n=5`
* `:topic_multimodal`, `n=5`
* `:topic_self-supervised`, `n=5`

## Q3 — Canonical coauthor pairs

**Intent:** Identify unique unordered coauthor relationships between authors who share at least one paper.

**Result:** 215 canonical coauthor pairs.

First 5 rows:

* `a=:author000`, `b=:author001`
* `a=:author000`, `b=:author004`
* `a=:author000`, `b=:author005`
* `a=:author000`, `b=:author022`
* `a=:author000`, `b=:author035`

## Q4 — Papers and DOIs

**Intent:** List every paper and include its DOI when available, without dropping papers that do not have a DOI.

**Result:** 80 papers.

First 5 rows:

* `paper=:paper000`, `doi=10.1000/p000`
* `paper=:paper001`, DOI unbound
* `paper=:paper002`, DOI unbound
* `paper=:paper003`, `doi=10.1000/p003`
* `paper=:paper004`, DOI unbound

## Q5 — Prolific authors (ASK)

**Intent:** Check whether the publications graph contains at least one author with more than 10 papers.

**Result:** `true`

## Q6 — 2023 papers with authors (CONSTRUCT)

**Intent:** Extract a subgraph of papers published in 2023 and their `:authoredBy` relationships.

**Result:** CONSTRUCT graph emitted 2023 paper-author triples. The snapshot script reported approximately 15 non-prefix Turtle output lines.

Preview:

* `:paper059 :authoredBy :author035 , :author005 .`
* `:paper041 :authoredBy :author089 , :author059 .`
* `:paper034 :authoredBy :author062 , :author028 .`
* `:paper033 :authoredBy :author061 , :author045 , :author038 , :author000 .`
* `:paper026 :authoredBy :author117 , :author071 , :author031 , :author006 .`

## Q7 — Top 5 most-cited

**Intent:** Find the five papers with the highest citation counts using the literal `:citationCount` property.

**Result:** 5 papers.

Rows:

* `paper=:paper063`, `cc=485`
* `paper=:paper043`, `cc=475`
* `paper=:paper004`, `cc=473`
* `paper=:paper007`, `cc=470`
* `paper=:paper048`, `cc=470`

## Q8 — "Hinton" via SKOS

**Intent:** Resolve the surface form `"Hinton"` through the SKOS label pattern and return all matching author resources.

**Result:** 2 authors matched the SKOS label pattern for `"Hinton"`.

Rows:

* `:author000`
* `:author007`
