---
name: g2_divergence/b2/L436_forced_phase_procedure/evidence
desc: |
  Machine evidence for L436: exact re-runs of both refutation
  certificates ((1,5) killed at the edge 7 -> 13 via v3(25) = 0,
  (1,7) at 25 -> 38 via v3(83) = 0), forced-tree BFS with exact
  rational phase propagation reproducing the first contradiction in
  BFS order at the certificate edges, and the depth-25 sweep
  statistics as documented observations.
tags: []
sources: []
created: 2026-07-23T22:27:15Z
updated: 2026-07-24T01:29:44Z
---

# g2_divergence/b2/L436_forced_phase_procedure/evidence

[[g2_divergence/b2/L436_forced_phase_procedure/_index|..]]

[[g2_divergence/b2/L436_forced_phase_procedure/evidence/main.py|main.py]]:
Exact-rational replay of both refutation certificates -- the (1, 5) and (1, 7)
instances with their forced chains and v3 refutation valuations -- plus the
forced-tree BFS at both instances confirming contradictions exist and the
certificate edge is the first in BFS order. `--quick` ~0.05 s (depth 12), full
~0.3 s (depth 25, the documented sweep depth).

[[g2_divergence/b2/L436_forced_phase_procedure/evidence/verify/_index|verify/]]:
Second-route check for L436, preserved from the fresh-context adversarial
verification round: an independent forced-tree BFS (exact Fractions) re-deciding
both certificates, positive controls the primary evidence lacks -- compliant
constant menus (1,1), (5,5), (7,7) contradiction-free to depth 18 -- and a mixed
(1,11) instance killed as predicted. Exit 0 = all checks green.

***

One entry point. `main.py` re-runs both certificates and the decision
procedure in exact integer/rational arithmetic (no floats): the
forward-orbit and branch bookkeeping of each certificate, the cycle
{1, 2} with its forced values, the forced chains (q = id up to 13 for
(1, 5); q(19) = 21, q(38) = 42 for (1, 7)), the refutation valuations
v3(25) = 0 and v3(83) = 0, and a BFS of each forced tree propagating
exact rational phases (zero numerators booked as LEGAL, never as
contradictions) whose first contradiction in BFS order is the
certificate edge (y = 7 resp. y = 25). The default run reproduces the
documented depth-25 sweep statistics exactly -- (1,5): 99
contradiction edges among 1815 forced nodes; (1,7): 742 among 3603 --
as observations, not load-bearing facts. Runtime ~0.05 s (--quick,
depth 12) / ~0.3 s (default, depth 25); deterministic; exit 0 iff
every check passes.
