---
name: theory/g0_cycles/L2842_virtual_unit_phase_separation
desc: "A sign-preserving virtual unit pair with positive complementary sum has phase below zero or above two."
tags: []
sources: []
id: L2842
statement: |
  Let e,f be positive words of length t and totals a+h,a-h,
  h>=0, with 3^t<2^a<4^t. Let x->X and y->Y be exact ordinary
  odd-integer 3x+1 paths with these words, allowing negative values.
  Suppose S=x+2^h*y=2^h*X+Y is a positive integer and x<0 or y<0.
  Put A=3^t, B=rho(e), C=2^h*rho(f), G=B-C and U=x-2^h*y,
  where rho(v)=sum_i 3^(len(v)-1-i)*2^(sum_(j<i)v_j).
  If G is nonzero, then xi=-A*U/G satisfies xi<0 or xi>2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T17:56:04Z
---

# theory/g0_cycles/L2842_virtual_unit_phase_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2842_virtual_unit_phase_separation/_proof|_proof]]: A sign-preserving virtual unit pair with positive complementary sum has phase below zero or above two.

***

This excludes the positive virtual phase interval up to two. It does not exclude the actual positive source phase $3^t/(2^a+3^t)$.

**Standing.** Complete author-recorded proof, tier 0.
The [argument](_proof.md) gives its exact scope. No independent review or
formal verification is claimed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-residue sketch]] identifies its role and the remaining
ordinary-source gap; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/_index|exact evidence]] checks the
witnesses and declared finite domains, not that open implication.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py
```

## Roadmap

No mathematical obligation remains for this virtual-pair statement. The
positive ordinary source phase remains outside its conclusion; excluding
that phase or supplying a legal ordinary half target is still open in the
linked canonical-residue sketch.
