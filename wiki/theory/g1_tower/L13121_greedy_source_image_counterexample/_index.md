---
name: theory/g1_tower/L13121_greedy_source_image_counterexample
title: "Greedy source rounding can falsely report emptiness"
desc: "A four-block ordinary source has an admissible complete CRT path although exact nearest-coset greedy rounding cannot continue."
tags: []
sources: []
id: L13121
statement: |
  In K=Q(eta), eta^2+eta+3=0, take the source C=28 from x0=27,
  complete even blocks3 through6, full prefix4708/6561, initial binary
  clock10, two new binary digits and one good-prime digit per block,
  and real budget five times each literal deposit. Greedy minimum-modulus
  correction, breaking ties by lexicographically least integer shift
  in the basis1,eta of the full coset difference lattice, fails at its
  fourth update: the squared minimum25/3 exceeds1638400/531441.
  Nevertheless the corrections (12,16/3),(1,7/3),(0,0),(-1,2/3)
  in the basis1,eta satisfy all four original constraints. They give the
  primitive J=[9390287888,10022418504,3486784401] with
  J(28)=11*2^38, least phase denominator3^18 and entire content3^16.
  Thus this greedy failure does not certify full-image emptiness.
status: proved
tier: 0
depends_on: [L13120]
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:19:30Z
---

# Greedy source rounding can falsely report emptiness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13121_greedy_source_image_counterexample/_proof|_proof]]: Complete author argument with original source, full content and explicit scope limits.

***

**Standing and verification record.** Author-recorded, tier 0. The
complete [proof](_proof.md) and retained exact tests support the stated
scope. No independent whole-statement review, formal verification or
solution of L527 is claimed.

**Role.** This refutes a specific feasibility surrogate and preserves the full intermediate-image repair, with all original corrections exhibited.

**Dependency roles.** [[theory/g1_tower/L13120_complete_source_crt_guarantee/_index|L13120 supplies the complete local coset and its paid covering bound]].

**How to verify.** Read the proof and its explicit premises, then run
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|shared exact evidence contract]]
states the finite domains, full source witnesses, arithmetic and limits.
The infinite deductions rest on their written proofs, not finite tests.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/source_image_prices|complete source-image price sketch]]
keeps the cofinal original-price estimate open at its exact scope.
