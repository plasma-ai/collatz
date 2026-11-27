---
name: theory/models_computation/L11236_ternary_boundary_guard
title: "Ternary boundary guards for native affine forms"
desc: "Recurrence jumps modulo three supply an explicit useful boundary class, while its integer height remains unpaid in general."
tags: []
sources: []
id: "L11236"
statement: "Put p=243, q=128, R=115 and lambda=p/q. Let h_0,...,h_(2J+1) be signs whose minimum forward-recurrence order over F_3 has a strict jump to J+1. For 1<=c<=J set N=2J+2-c. There is an integer row W=(w_i)_(i<N) such that sum_i w_i h_(r+i)=0 for 1<=r<=c and delta=sum_i w_i h_i is nonzero modulo three. One may choose W primitive, supported on at most c+1 columns, with each coefficient bounded by c^(c/2)/2^(c-1). If this word is realized by one native positive ordinary source b_j=230t_j-17, q b_(j+1)=p b_j+R h_j, then E=sum_i w_i b_(i+1)/2 is an integer, q^c divides E, and E=delta modulo three, so E is nonzero. For V=XW its full original-source ceiling is abs(E)<=((b_0+1)/2)H_lambda(V)-norm_1(V)/2, and H_lambda(V)<=(c+1)c^(c/2)lambda^N/2^(c-1). An infinite positive ordinary native binary path would supply unbounded such F_3 jump indices. No uniform sub-128 exponential bound for a useful boundary row is asserted."
status: "proved"
tier: 0
depends_on: ["L11231", "L11234", "L11235"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:26:06Z
---

# Ternary boundary guards for native affine forms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11236_ternary_boundary_guard/_proof|_proof]]: A finite-field jump, an integral cofactor and the preceding native equation give a nonzero source value with its full price.

[[theory/models_computation/L11236_ternary_boundary_guard/evidence/_index|evidence/]]: Exact small jump ranks, integral cofactor certificates, eighteen full native row prices and both nonvanishing controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
an exact nonzero congruence at cofinal finite-field recurrence jumps.
The [evidence](evidence/_index.md) checks the finite ranks, the boundary
identity, all native endpoints and the full primitive original price.
No independent examination or Lean proof is held.

The boundary value uses the digit window immediately before the
annihilated windows. Thus it is not itself one of the imposed zero
constraints. Multiplication of the row by X puts the conductor into
the original centered module without changing the original integer.
The additional degree costs the explicit factor lambda in its weighted
height. The complete ordinary/complementary inverse lift remains the
one in [[theory/models_computation/L11231_centered_native_filter_price/_index|L11231]].

The proof also gives a ternary guard for L11235's transported Pade
form. If its top numerator coefficient has 3-adic valuation less than
5K, and its numerator degree is at least its denominator degree, the
form is nonzero at every actual integral endpoint. This guard does not
require the real-root hypothesis. A bounded degree-four example shows
why that hypothesis cannot simply be dropped: its real root is
4541960489/8799273, above 516, but is not an ordinary integer. The
retained positive ordinary zero has top numerator coefficient zero and
fails the ternary guard as required.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/theory/models_computation/L11236_ternary_boundary_guard/evidence/main.py`.

## Roadmap

The explicit cofactor construction costs c log c in the logarithm of
its generic ceiling. That ceiling does not supply the required
H_lambda(V)<=C(b_0)rho^c with rho<128 at cofinal jump horizons.
Constructing an affordable row in the specified boundary congruence
class is open. A short row with zero boundary value does not solve it.
The unrestricted useful-row method and the independent selected
ordinary/complementary tuple estimate remain open.
