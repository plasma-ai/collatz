---
name: theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence
title: Single-clock-edit evidence
desc: Exact finite canonical clock-edit checks, valuation fixtures and literal changed-map controls for insertion/deletion redundancy.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T23:39:47Z
---

# Single-clock-edit evidence

[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_index|..]]

[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence/main.py|main.py]]: ...

***

This evidence supports
[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_index|L8721's single insertion/deletion theorem]].
The unbounded result uses its written proof; the scan alone gives no
universal source cover or convergence assertion.

From the repository root, run either full invocation:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence/main.py
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence/main.py
```

Both perform the same checks; there is no reduced mode. Expected runtime is
under one minute. Arithmetic is exact integer arithmetic. Dependencies are
Python's standard library, the repository's `tools.Checker` and
`tools.evidence_parser`, and the local `util/arithmetic.py`. All exact
fixtures are literals in `main.py`; no private input, external mathematical
library, generated cache, network access, or neighboring evidence directory
is needed. The only product is deterministic `output/results.json`, and
bytecode writing is disabled. Explicit guards and harness checks remain
active under optimization. Deliberate failure cases reject a false
obligation, a nonnative word, and a nonpositive valuation.

## Declared finite domain

The scan uses all $33334$ positive canonical originals $R\le200000$
with $v_2(R)\ge2$. For each actual common-prefix clock $j=0,\ldots,80$,
it tries incoming insertion of $E$, incoming insertion of $O$, and deletion
of the actual next letter. These are $8100162$ candidates. The $26831$
native canonical incoming starts all edit $O$; none edits $E$.
There are $1388$ paying insertions and $19$ paying deletions. Every one
has the stated odd-only donor below the unchanged original rank.

All paying insertions in this finite domain have $k\ge i$; the code
does not claim a paying $k<i$ example. A separate empty-prefix check
uses $2\le i\le13$ and positive odd $w<1000$ coprime to $3$, giving
$3996$ originals and no canonical empty-prefix edit. These finite checks
illustrate the proof's exclusion; they do not replace its universal argument.

## Fixtures and changed-map controls

The paying insertion fixture has $R=484$, $U=1089$, $U'=705$, and
actual/incoming words $E^6$, $E^6O$. Its source has $Q=470$ and meets
at $17$. The odd-only donor $Q_*=8$ meets at that same actual clock $6$.
The paying deletion fixture has $R=8036$, $U=18081$, $U'=27297$,
and common prefix `EEEEEOEEEE`. Its source has $Q=5392$ and meets at
$80$; $Q_*=16$ reaches the earlier prefix state $53$ at actual clock $10$.

The nonpaying fixture $R=152$, $U=513$, $U'=321$, $A=E^6$ checks
the remaining insertion algebra $k=2<i=3$: $Q_*=4<Q=214$, but
$Q>R$. The nonpaying deletion fixture $R=20$, $U=45$, $U'=69$,
$A=E^2$ checks the excluded low-valuation price $Q=46>R$.
Every fixture is also replayed after an eight-letter common native suffix.

For the paying insertion fixture, $(3x-1)/2$ gives endpoints $17,16$
and $(5x+1)/2$ gives $17,28$, with both words still native. For the
paying deletion fixture, both changed maps violate the required parity
at zero-based position $6$ on both paths. These are controls on the
fixed inputs and words only; they assert no universal exclusion of
other changed-map identities.
