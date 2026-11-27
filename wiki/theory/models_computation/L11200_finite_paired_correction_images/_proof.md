---
name: theory/models_computation/L11200_finite_paired_correction_images/_proof
title: "Construction and exact replay of the paired image witnesses"
desc: "An entire rational kernel correction is normalized globally, then each independent image direction is lifted and priced individually."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Construction and exact replay of the paired image witnesses

***

Use the [statement's conventions](_index.md). The paired binary
valuation of the even part is the same as that of g. The strict
assignment argument of L11198 therefore proves that A_I and E_I are
both invertible for either designated block. For v in ker(E),

```text
A Pi_I(v)=Av-A_I A_I^(-1)(A-E)v=Ev=0.
```

Pi_I preserves all coordinates outside I. Those coordinates parametrize
each rational kernel, so Pi_I is an isomorphism ker_Q(E) -> ker_Q(A).
This assertion does not say that Pi_I preserves integer coordinates.

Let v_1,...,v_R be an integral basis of ker_Z(E), and put

```text
C_i=(27U'(Pi_I(v_i)),35U'(Pi_I(v_i))+cV'(Pi_I(v_i))).
D_pi=lcm of the denominators of all coordinates of all C_i,
g_pi=gcd of all coordinates of D_pi C_i,
I_pi=sum_i Z (D_pi/g_pi) C_i, a rank-two lattice in Z^2.
```

The evidence fixes the basis inputs by path in
`assets/paired_image_manifest.json`. For each input it recomputes E and
checks every kernel equation. A fresh saturated kernel is obtained by
an exact unimodular HNF transformation. Comparing determinants of their
free-coordinate projections proves that the supplied basis has index one
in that entire kernel. The claimed correction is then obtained by exact
rational inversion of A_I, and every full A-row is checked.

The checker reconstructs D_pi, g_pi and a full HNF basis of I_pi, retaining
the integer transformation from the C_i. For each retained primitive
pair (a,b), solve its two rational coordinates in this HNF basis. The
least common denominator of those coordinates gives the least positive
multiple of (a,b) in I_pi. The two resulting unnormalized rows have a
unimodular coordinate matrix in the HNF basis, so they span I_pi.

Apply the retained HNF transformation to obtain an explicit rational
preimage of each such row in ker_Q(A). Clear its whole denominator and
divide the entire integer coordinate gcd. Recheck all A-rows; calculate
U',V' from the unchanged full heads H_(2(J+j)); clear the whole pair
(27U',35U'+cV'); and divide its entire individual gcd. The computed
pair, denominator and content equal the retained exact integers.
Vector content, global image content and individual pair content are
three distinct operations, each checked separately.

For the actual source, enough complete original terms are evaluated that
the first omitted contribution to a xi+b has strictly larger binary
valuation than the computed nonzero value. All later contributions have
still larger valuation. This proves the reported valuation at the same
infinite source. It is also checked against
nu'+11+v2(D)-v2(g), with equality when the lifted lambda_n is odd.
The same-sign or ternary-unit guards are checked on every actual pair.

For each control case the original is exactly 1895. One primitive output
pair evaluates to zero and is assigned no valuation margin. For the other,
the checker verifies its exact valuation, its coefficient height, and
the inequality |1895a+b|>=2^valuation. The control's remaining margin
is at most 10, less than log2(1896).

Finally, for a guarded pair and any positive ordinary M with xi=M,

```text
0<|aM+b|<(M+1)2^height_bits.
```

If M+1<=2^(valuation-height_bits), this contradicts divisibility of the
same nonzero integer by 2^valuation. No changing finite source, omitted
odd endpoint or unpaid denominator enters this consumer. Its finite
range supplies no uniform statement as n grows.
