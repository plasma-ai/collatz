---
name: theory/g1_tower/L11707_clean_index_source_barrier/_proof
desc: |
  Author proof of L11707 with its full arithmetic scope and controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11707_clean_index_source_barrier/_proof

***

In coordinates(a,B), for every a the two congruences specify exactly
one B modulo2^e 3^s, by CRT. Thus this lattice has index2^e 3^s
in Z^2. The embedding(a,B) to(3^v a,B) multiplies the index by3^v,
proving the determinant formula.

If3 does not divide a, then B is a ternary unit because beta is.
Consequently g has no ternary factor, A/g is divisible by3 and B/g
is not. The primitive value cannot vanish at any ordinary integer.
For any nonzero value, with e'=e-v2(g), the binary congruence and
integer positivity imply

    2^e'<=|(Au+B)/g|<=max(|A/g|,|B/g|)(u+1).

If e' is negative the first inequality follows from absolute value
at least one; otherwise it follows from divisibility. Taking logarithms
proves the bound. Fixing u=7 makes it at most3 for all parameters.

The unguarded source-zero direction has not disappeared: choose
a=3^s and B=-3^(v+s)u. This satisfies both congruences and primitively
reduces to(1,-u), up to sign. Its apparent precision cannot be used
as a nonzero-integer lower bound. The source-zero fixture is therefore
preserved, rather than excluded by formal lattice rank.

No carry identity is needed for this theorem. Its use as an obstruction
is limited to claims based on the displayed structural hypotheses.
A native arithmetic condition on the actual binary phase could escape
it. All complete endpoint residuals and primitive costs would still
be required in such an application.
