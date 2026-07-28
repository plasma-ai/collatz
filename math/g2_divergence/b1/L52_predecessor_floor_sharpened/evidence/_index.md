---
name: g2_divergence/b1/L52_predecessor_floor_sharpened/evidence
desc: |
  Machine evidence for L52: term tables re-derived from the map,
  own certified weights (one-sided-safe), all six Perron-certificate
  inequalities and the c_* certification in exact rationals, the
  feasibility frontier (28/64 and 273/640 must and do fail), the
  3n-1 mirror with bit-identical margins, Step A's designated
  non-cycle child, Lemma F's recursion against exact backward-BFS
  box-closure counts (184 pairs, 0 violations), and the end-to-end
  floor at real-x resolution. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T20:37:38Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L52_predecessor_floor_sharpened/evidence

[[g2_divergence/b1/L52_predecessor_floor_sharpened/_index|..]]

[[g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/main.py|main.py]]:
Eleven-leg exact verifier (int/Fraction only, exit 0 = green, ~15 s
full / ~1 s --quick): term tables re-derived from the map, the
delta = 1/16 truncation rule, own certified one-sided-safe weights,
the six Perron-certificate inequalities and the c_* constant as pure
integer power inequalities, the feasibility frontier (28/64 and
273/640 must fail), the 3n-1 mirror with bit-identical margins,
Step A's designated children, Lemma F's recursion against exact
backward-BFS box-closure counts, and the end-to-end floor
P_m(x) >= c_* (x/m)^{27/64} at real-x resolution.

[[g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/verify/_index|verify/]]:
Second-route check for L52, preserved from the fresh-context adversarial
verification round: TRUE-SUP two-sided weight enclosures (exact Fractions from
post-hoc-certified integer roots, width exactly 2^-prec) for the SL certificate
margins -- feasibility at 27/64 re-proved against the least favorable weights,
both frontier failures (273/640, 28/64) re-proved genuine against the most
favorable weights, an enclosure-adequacy guard, and mutation teeth. Exit 0 = all
five checks green.

***

`main.py` (exact integer/rational arithmetic, deterministic, exit 0 =
green; `--quick` ~1 s, full ~15 s) checks, in order: the six term
tables re-derived from the map against the pinned rows (smax = 12);
the exact truncation rule at delta = 1/16 (3^16 > 2^15, 3^16 < 2^31);
weight soundness with the script's OWN rational weights, certified as
integer power inequalities (never the historical table -- lower
bounds are one-sided-safe); the six certificate inequalities with
strictly positive margins; min-normalization and the cmin
identities; the Step F constant certification
(c_* c_max)^64 2^486 <= 3^27 and Step B's c_*^64 2^162 <= 3^27; the
feasibility frontier (theta = 28/64 fails in every class,
273/640 = 0.4265625 fails already -- a too-high exponent is rejected);
the 3n-1 mirror (term tables are the exact negation relabeling,
certificate margins bit-identical); Step A's designated fertile
non-cycle child for every fertile root up to the battery bound plus
the worked trivial-cycle instances; Lemma F's recursion inequality
against exact backward-BFS box-closure counts (full: 184 (w, y)
pairs, 0 violations); and the theorem end-to-end at real-x
resolution via the arrival-point reduction on odd, even, and
trivial-cycle roots.
