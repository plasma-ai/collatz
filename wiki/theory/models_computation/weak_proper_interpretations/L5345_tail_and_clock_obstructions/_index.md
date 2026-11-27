---
name: theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions
desc: "Trailing-run charges and finite plateau clocks have explicit infinite families of weak-comparison failures."
tags: []
sources: []
id: L5345
statement: |
  Let L(n)=floor(log_2 n), r(n)=v_2(n+1), and d>=1 be integral. P_d=L+r^d is uniformly proper and satisfies every odd shortcut weak comparison, but fails halving at 2(2^K-1), K>=2, by K^d-1. Q_d=L+r(oddpart(n))^d satisfies every even comparison but fails at n=(2^(K+2)-5)/3 for every odd K>=3, also by K^d-1. For every integer B>=1, max(B,L(n)) fails at n=(2^(B+2)-(-1)^B)/3 with slack -1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:15:40Z
---

# theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/evidence/_index|evidence/]]: Exact tail matrices, weak-comparison failure families, and rational counter witnesses.

***

## Meaning

Each proposed repair proves one useful half of weakness, yet the other half fails on actual integer families. Finite exceptional patches cannot repair the tail-charge families. Exact finite-state matrix encodings and rational counter models retain the four comparison rows and the actual readout.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. No proof of orbit boundedness or refutation of it is claimed.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
