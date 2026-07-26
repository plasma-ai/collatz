---
name: g2_divergence/b2/L437_tao_grade_boundary/evidence/verify
desc: |
  Second-route check for L437, preserved from the fresh-context
  adversarial verification round: enumeration-route S_W(m) facts at
  untested m in {4, 7, 12}, the S* forced-deviation floor at full
  depth k = ceil(log2 N), the (1,1,0) beta-2 kill with _proof.md's
  explicit constants, and an extended convention-bridge sweep.
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/b2/L437_tao_grade_boundary/evidence/verify

[[g2_divergence/b2/L437_tao_grade_boundary/evidence/_index|..]]

[[g2_divergence/b2/L437_tao_grade_boundary/evidence/verify/main.py|main.py]]: Four
legs, all exact integer/Fraction arithmetic: the S_W(m) full-grade
facts at the untested m in {4, 7, 12} by an enumeration route
independent of the evidence's closed-form make_swm; the S*
forced-deviation floor at full depth k = ceil(log2 N) with exact
cross-multiplied powers; the beta-2 kill for the non-trivial word
u = (1, 1, 0) with _proof.md's explicit constants (D_u <= 81/8,
K = 81); and the convention bridge extended to n <= 20000. Only the
enumeration sizes shrink under --quick; every leg keeps its full
logical structure.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/Tao band during L437's adversarial verification round and
is committed verbatim except a three-line quick gate added on
filing (`--quick` shrinks only the enumeration sizes: leg A's
segment 40000 -> 8000, leg B's N 10^6 -> 10^4, leg C keeps only
N = 10^4, leg D's bridge horizon 20000 -> 2000; all four legs keep
their full logical structure, and under `--quick` leg C's ray walk
stops at 10^4 so its start count is a strict undercount -- the
floor check only gets harder). It is fully independent of the
primary
[[g2_divergence/b2/L437_tao_grade_boundary/evidence/_index|evidence]]
harness: U_G/U_F by residue filter instead of closed-form make_swm,
phi by order enumeration, conjugacy via dicts.

**What it closes.** Leg A establishes the S_W(m) full-grade facts
at UNTESTED m in {4, 7, 12} (the primary evidence tests odd m in
{3, 5} only) by an enumeration route, cross-checking _proof.md's
closed forms and growth bounds against the enumeration, with Ax5
joint boxes including the untested pair (5, 1). Leg B proves the S*
forced-deviation floor at FULL depth k = ceil(log2 N) (the evidence
samples k <= 9 only), the power comparison exact by
cross-multiplication. Leg C runs the beta-2 kill for the
non-trivial word u = (1, 1, 0) (a = 2, p = 3, q = 9/8) with the
_proof.md's explicit constants (D_u <= 81/8, K = 81): Ax2-legal
expanding-ray block-start floor, tight-CRT N-part consumption
|npart - N/8| <= 3, and the union deviation floor at depth 3.
Leg D extends the convention-bridge sweep to n <= 20000 (evidence:
2000).

**Running it.** `python3 main.py` (~1 s on this machine, ~40 s
quoted by its author; `--quick` ~0.1 s shrinks only the enumeration
sizes; exit 0 = green).
