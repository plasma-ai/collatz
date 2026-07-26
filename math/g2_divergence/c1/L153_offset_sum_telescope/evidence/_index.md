---
name: g2_divergence/c1/L153_offset_sum_telescope/evidence
desc: |
  Machine evidence for L153: the telescoping identity and the
  on-lattice dichotomy verified on every enumerated backward chain
  of both signs (8,448 chains in full mode), every explicit relation
  and 3-power-tail counterexample re-built step by step with
  integrality checks, and the cycle boxes for clause (d) -- the +1
  search box with its -1 control returning exactly the known
  cycles. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T21:29:56Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/c1/L153_offset_sum_telescope/evidence

[[g2_divergence/c1/L153_offset_sum_telescope/_index|..]]

[[g2_divergence/c1/L153_offset_sum_telescope/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~5 s full /
under 1 s --quick): the telescoping identity and the on-lattice
dichotomy on every enumerated backward chain of both signs (8,448
chains in full mode), the explicit -1 relations ({5, 7} cycle at 9/8,
the 17-cycle at 2187/2048) and 3-power tails rebuilt with per-step
integrality, and the clause-(d) cycle boxes -- the +1 box finds no
returning odd n <= 10^6 while the -1 control returns exactly the
known cycle member sets.

[[g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/_index|verify/]]:
Second-route check for L153 from the fresh-context adversarial round: a fresh
a = 2 tail witness (endpoint 9 = 3^2, product exactly 3^8/2^13) testing the
dichotomy class the pinned a = 1 tails skip, an independent enumeration 3.5x
larger than the filed one (29,920 chains, both signs), and a cycle census to
10^5 both signs by a different method. Exit 0 = all attacks survived.

***

`main.py` re-checks the whole claim in exact integer/Fraction
arithmetic: [A] the telescoping identity on every enumerated
backward chain (both signs; full mode: seeds {1, 5, 7, 11, 13},
length <= 6, m <= 8 -- 8,448 chains; --quick shrinks the box), [B]
the lattice dichotomy on the same enumeration with the
closed-XOR-tail split of the on-lattice chains, [C] the explicit
relations of the -1 family
(roots, the {5, 7} cycle at 9/8, the 17-cycle at 2187/2048) with
per-step integrality, [D] the 3-power tails of both signs, and [E]
the cycle boxes for clause (d): the +1 box (least odd member
<= 10^6, 40 odd steps; a hit would be a nontrivial 3n+1 cycle) and
the -1 control box that returns exactly the known cycle member
sets. Deterministic; full mode runs in about five seconds.
