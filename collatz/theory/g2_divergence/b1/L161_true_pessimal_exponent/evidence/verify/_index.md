---
name: theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/verify
desc: |
  Second-route check for L161 from the fresh-context adversarial
  round: the six surviving mass certificates re-proved with an
  independent bracket engine, the refutation's per-period gap
  lifted to an exact coefficient identity in Q[z], an exhaustive
  placement sandwich over all 3^9 placements of the first nine
  triples, theta*_min pinned to width 2^-13 inside the claimed
  sub-inventory bracket, and the strict ordering of the two
  crossings reconfirmed. Exit 0 = all legs pass.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/verify

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/_index|..]]

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 pessimal-pair band during L161's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim -- the sibling of L150's second route, sharing its
independent bracket engine (float-proposed, exactly-verified dyadic
brackets, no decimal module) and nothing with the primary
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/_index|evidence]]
harness.

**What it closes.** Both halves of this page's standing get an
independent leg. Refutation side: the per-period gap
z^4 (1 - z^4)/(1 - z^6) is verified as an exact polynomial
coefficient identity in Q[z] (the primary checks it pointwise), and
the strict ordering of the two pinned crossings -- the refutation's
core disjointness -- is reconfirmed from independent pins. Survivor
side: all six mass certificates re-proved by the independent engine;
the grouping-agnostic sandwich checked exhaustively over all 3^9
placements of the first NINE triples (one deeper than the primary's
eight), both groupings, both bracket endpoints -- 78,732 placement
evaluations, zero violations; and theta*_min independently pinned to
(2346/8192, 2347/8192), width 2^-13, inside the claimed
sub-inventory bracket.

**Running it.** `python3 main.py` (~3 s; flags ignored -- quick and
full are identical; exit 0 = green).
