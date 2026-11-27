---
name: theory/g2_divergence/L4929_same_original_reanchoring_factor
title: "Exact cost of re-anchoring one unchanged original pair"
desc: "Resetting the reference to the paid integer 1 can bound the current relative carry, but every reset contributes a necessary factor to the original completion."
tags: []
sources: []
id: L4929
statement: |
  Retain one pair of positive ordinary input and source trajectories,
  their original affine slope a0>0, and actual homogeneous gains P,Q.
  At chosen cuts X>=2,Y>=3 and -4<=q<0, replace the affine representation
  by a_new=(Y-2)/(X-q), b_new=2-a_new*q. It represents the same pair
  and sends q to 2. At each reset let theta=a_new/a_old, and let R
  be the accumulated product of all theta. Between resets transport exactly.
  Then a_current=a0(Q/P)R and
  Y/Q=a0(X/P)R(1+rho_current), rho_current=b_current/(a_current X).
  At every reset 1<=1+rho_current<=9.
  If source clocks tend to infinity along the reset cuts and X/P is
  bounded above and away from zero there, bounded R on a cofinal subset
  of those cuts is equivalent to bounded original source completion.
  In particular, under divergent input and cofinal actual source clocks,
  it is equivalent to source divergence. This equivalence uses L4931
  and does not supply a bound on R or any cofinal full-depth bound.
status: proved
tier: 0
depends_on: ["L4923","L4931"]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:46Z
---

# Exact cost of re-anchoring one unchanged original pair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4929_same_original_reanchoring_factor/_proof|_proof]]: Resetting the reference to the paid integer 1 can bound the current relative carry, but every reset contributes a necessary factor to the original completion.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The identity and reset bounds are proved at author standing. Quantitative control of the accumulated factors under the complete original minimum is open and is not claimed as a weaker keystone.
