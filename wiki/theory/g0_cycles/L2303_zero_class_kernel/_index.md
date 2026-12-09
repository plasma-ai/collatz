---
name: theory/g0_cycles/L2303_zero_class_kernel
desc: "The exact-zero image in the localized rule quotient has gQ/M0 classes, and non-formal exact zeros persist at unbounded denominators."
tags: []
sources: []
id: "L2303"
statement: "Let x_i=n_i/d be a nonconstant positive literal rational cycle of 2^{a_i}x_{i+1}=3x_i+epsilon, epsilon in {-1,1}, with exponent one present and h=gcd_i(a_i-1)>0. Over R=Z[1/6] let M have rows 2^{a_i}e_{i+1}-3e_i, A=ker(sum), F=A intersect R^K M, D=2^{sum a_i}-3^K, Q=strip23(gcd_i(n_i-n_0)), and M0=strip23(2^h-1). Then A/F is cyclic of order |D|, and the image in A/F of {c in A:c.x=0} has exactly (|D|/d)Q/M0 classes."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T07:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2303_zero_class_kernel

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2303_zero_class_kernel/_proof|_proof]]: The exact-zero image in the localized rule quotient has gQ/M0 classes, and non-formal exact zeros persist at unbounded denominators.

[[theory/g0_cycles/L2303_zero_class_kernel/evidence/_index|evidence/]]: Exact executable evidence for the stated selector claim.

***

Exact zeros occupy a computable subgroup of the localized rule quotient.
They need not be rule-formal, even with small coefficients or unbounded
reduced denominator.

The complete argument is in [[theory/g0_cycles/L2303_zero_class_kernel/_proof|proof]]. Its standing
is author-recorded, tier 0. No independent examination or integer-cycle
proof is claimed. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|selector analysis]] explains its place in the
whole-target sketch and the remaining gap.

## Verification

Run the exact replay from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2303_zero_class_kernel/evidence/main.py
```

The replay reconstructs literal sources and coefficient vectors. Exact zero
is retained as zero, never counted as a strict norm certificate.

## Roadmap

The stated zero-class subgroup characterization is closed at author standing (tier 0; no independent review or Lean formalization). Finding a nonvanishing strict certificate selector that avoids the exact-zero kernel in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|the selector analysis]] remains open.
