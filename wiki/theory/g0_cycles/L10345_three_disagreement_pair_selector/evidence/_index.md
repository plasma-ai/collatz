---
name: theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence
desc: |
  Exhaust the marked sets, displacements and exponent assignments
  below the period cutoff. Recompute the two sharp maxima and the
  example with five disagreements by direct cyclic sums.
tags: []
sources: []
created: 2026-12-22T21:07:38Z
updated: 2026-12-22T21:09:56Z
---

# theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|..]]

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence/main.py --quick
~~~

Allow tens of seconds for the full run. The [program](main.py)
uses Python integers, exact fractions and the repository checker.
It reads no external data. Both modes compare every pair on the
four words in the [proof](../_proof.md), including the positions
of all pairs below the threshold one on the four-cut extremizer.

The search takes $m<K<2048$, $3^K<2^E<4^K$. It uses (5) and
then (4) from the proof to select the marked sets, and all
displacements from one through $\lfloor K/2\rfloor$. The counts
retain multiplicities until rotation classes are compared.

| $m$ | Threshold | Triples | Assignments | Qualifying | At or above threshold | Classes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 to 3 | $7/13$ | 185 | 4,518 | 4,324 | 14 | 2 |
| 4 | $5043041/5077565$ | 1,280 | 646,680 | 645,347 | 3 | 1 |

Quick mode omits the second search. For a nonzero difference $a$,
its bit length $r$ bounds both valuations, so the checker divides
$|a|$ by $\gcd(a,6^r)$. The inequalities reducing the search to
these sets and the use of L328 are mathematical steps outside the
program.
