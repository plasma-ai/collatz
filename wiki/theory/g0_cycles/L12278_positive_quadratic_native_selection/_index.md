---
name: theory/g0_cycles/L12278_positive_quadratic_native_selection
desc: "Positive gap quadratics give charged native certificates; a two-form cone has an exact unbounded-precision criterion."
tags: []
sources: []
id: L12278
statement: >-
  Let p be an odd prime, C=r+QZ with r integral and Q a positive integer, I a compact real interval, and rational affine forms g_j map C into Z. For positive integer weights put F=sum w_j g_j^2. If M=2^u p^v with u,v nonnegative integers divides F(C) and the maximum of F over the endpoints of I is less than M, then every z in C intersect I has all g_j(z)=0; in particular, no such root with at least one nonzero g_j(z) exists. For two forms with endpoint squares H_1e,H_2e>0 and rational values +/-a/D,+/-b/D with a,b,D positive and prime to p, put g=gcd(a,b), A=(a/g)^2, B=(b/g)^2. Provided the complete row classes realize these residues and integral forms with slopes divisible by p^t at every integer precision t>=1, positive weights with p^t dividing F on the class and endpoint height below p^t exist for some t if and only if min over 0<=s<=1 of max_e(H_1e*s/A+H_2e*(1-s)/B)<1. The proof gives an explicit sufficient precision and a complete fixed-precision coefficient decision; no uniform source selection is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:50:23Z
---

# theory/g0_cycles/L12278_positive_quadratic_native_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12278_positive_quadratic_native_selection/_proof|_proof]]: Positive gap quadratics give charged native certificates; a two-form cone has an exact unbounded-precision criterion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated interface. It does not prove a uniform ordinary-source supplier
or the positive-cycle conjecture. No independent verification is claimed.

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/_index|The evidence specifies the finite test domains,
exact inputs, and their limitations]]. The proof supplies the universal
argument; the finite tests do not replace it.

## Roadmap

The stated interface has no open obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/_index|The ordinary closed-source selection sketch]]
states the missing uniform implication and the scope of the controls.
