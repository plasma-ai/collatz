---
name: models_computation/L141_threshold_boundary_resolved/evidence
desc: |
  Machine evidence for L141: the descent-certificate identity
  re-verified against direct T iteration (all parity words to
  j = 10), the threshold equivalence in both directions, the
  absorption bookkeeping on a concrete M = 64 form, the DC1 sign
  layer (rho' <= 0; the uncovered D' cycle to j = 60), and mutation
  probes for each. Exact integer arithmetic; quick about 0.1 s,
  full about 0.2 s.
tags: []
sources: []
created: 2026-07-23T18:49:24Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L141_threshold_boundary_resolved/evidence

[[models_computation/L141_threshold_boundary_resolved/_index|..]]

[[models_computation/L141_threshold_boundary_resolved/evidence/main.py|main.py]]:
Exact-integer checks of the descent-certificate identity for all parity words
to j = 10 with the two-sided threshold equivalence T^j(n) < n iff n >= N_p, the
absorption bookkeeping on a concrete M = 64 threshold form, the DC1 sign layer
(rho'_p <= 0 for every word; the T' cycle minimum escapes every valid
certificate), and three mutation probes showing each leg can fail. Quick about
0.1 s, full about 0.2 s.

***

One evidence program: `main.py --quick` for the fast gate, bare
`main.py` for the full ranges; both exit 0 iff every leg passes.
