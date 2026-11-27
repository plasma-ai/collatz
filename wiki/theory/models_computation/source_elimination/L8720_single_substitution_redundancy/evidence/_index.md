---
name: theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence
title: Single-substitution evidence
desc: Exact finite negative-anchor, canonical-source, original-rank and changed-map checks for the one-letter substitution theorem.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T23:39:47Z
---

# Single-substitution evidence

[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_index|..]]

[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence/main.py|main.py]]: ...

***

This evidence supports
[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_index|L8720's one-letter classification]].
The unbounded result uses its written proof. A finite scan supplies no
universal source cover or convergence conclusion.

From the repository root, run either full invocation:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence/main.py
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence/main.py
```

Both perform the same checks; there is no reduced mode. Expected runtime is
under one minute. Arithmetic is exact integer arithmetic. The dependencies
are Python's standard library, the repository's `tools.Checker` and
`tools.evidence_parser`, and the local `util/arithmetic.py`. All exact fixtures
are literals in `main.py`. No private input, cache, network access, external
mathematical library, or neighboring evidence directory is needed.
The only product is deterministic `output/results.json`. Bytecode writing is
disabled. Every obligation uses an explicit guard or a harness check, so
optimization does not remove it. Three deliberate failure cases verify that
false obligations, nonnative words and nonpositive valuations are rejected.

## Declared finite domains

The formal check visits all $32767$ first-$E$ words of lengths $1$ through
$15$. It finds one zero anchor, $386$ positive integral anchors and $32380$
nonintegral anchors. Every positive integral anchor is replayed as the
claimed negative path, including its final-letter form and magnitude bound.

The first original scan uses every positive canonical $R\le30000$ with
$v_2(R)\ge2$: $5000$ originals. It examines changes at zero-based endpoint
positions $1$ through $63$, retaining the first $E$. The $315000$
substitutions admit $6915$ native canonical incoming starts and $2574$
paying sources. Of these, $2499$ are the `EE`/`EO` exception; the remaining
$75$ are $E\to O$ substitutions, with $26$ in the $k<i$ branch and $49$
in the $k\ge i$ branch. The code verifies the literal meetings and exact
donor bounds, rather than accepting the counts alone.

The second scan uses $2\le i\le13$, positive odd $w<1000$ not divisible
by $3$, and positions $1$ through $79$. Its $3996$ originals give
$315684$ substitutions, $5527$ native canonical starts, and $2011$ paying
sources: $1998$ exceptions and $13$ with the earlier odd-only donor.
These two domains overlap and their counts are not combined.

## Exact fixtures and controls

The fixtures retain the exception at $R=4$; low-valuation $E\to O$ at
$R=152$ with $Q=86$, $Q_*=4$; high-valuation $E\to O$ at $R=1252$
with $Q=598$, $Q_*=20$; and high-valuation $O\to E$ at $R=7223524$
with $Q=6489952$, $Q_*=28$. Each is one ordinary positive original
and one literal incoming canonical source. The last fixture supplies a
paying direction absent from the two bounded scans. Each meeting is also
replayed with an eight-letter common native suffix.

On the $R=152$ fixture, the same words under $(3x-1)/2$ end at $2,1$
and under $(5x+1)/2$ at $2,3$. On the $O\to E$ fixture, the endpoints
are respectively $46,47$ and $78,47$. Both words remain native in these
four controls. These failures are specific to the retained inputs and words;
they do not rule out different identities for either changed map.
