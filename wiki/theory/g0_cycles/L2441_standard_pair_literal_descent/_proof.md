---
name: theory/g0_cycles/L2441_standard_pair_literal_descent/_proof
desc: "Determinant induction, exact affine composition, conductor integrality and the primitive exit comparison."
tags: []
sources: []
created: 2026-10-27T13:56:00Z
updated: 2026-10-27T13:56:00Z
---

# theory/g0_cycles/L2441_standard_pair_literal_descent/_proof

***

For concatenation in chronological order,

    N(WV)=3^|V| N(W)+2^sum(W) N(V).

Writing delta(W,V)=N(W)D(V)-N(V)D(W), expansion gives

    delta((1),(2))=2,
    delta(W,WV)=2^sum(W) delta(W,V),
    delta(WV,V)=3^|V| delta(W,V).

Thus the determinant of every standard pair is a positive unit in
Z[1/6]. Cramer's rule gives the two displayed coefficients and

    u N(W)+v D(W)=N(T),
    u N(V)+v D(V)=N(T').

Since source and target have the same multiplier separately on each
block, these are exactly both coefficients of the two intertwining
identities. Composition preserves the identity on any concatenation,
without a restriction on its order, length or spread.

Let w be the specified ordinary source turn and t the concatenated
literal target. At a block boundary x, y=H(x) satisfies f_t(y)=y.
The source product implies Delta=2^A-3^K>0. Consequently

    y=N(t)/Delta>0.

The number y is in Z[1/6], since x is an integer, and its denominator
also divides Delta, which is coprime to six. Hence y is an integer.
At every intermediate target phase the forward formula puts the value
in Z[1/2], while the cyclic numerator formula puts its denominator
among the divisors of Delta. Every phase is therefore an integer.
Each rotated numerator is odd, so every phase is odd and the written
positive exponents are the exact valuations, not just algebraic divisions.
This proves literal positive ordinary target closure.

For a block of length k and sum a, the proposed target has zero exits
if a=k and one otherwise. This never exceeds the source block's exit
count and is strictly smaller when that block has at least two exits.
Thus the whole presented target has fewer exits than the primitive
source. Passing to its primitive root can only reduce the target count.
The primitive target need not have period K; only its presentation does.

A nontrivial ordinary source contains no one, so every state x exceeds
one. Each factor 3+1/x is strictly below four. The product gives A<2K.
The target cannot therefore be a presentation of the trivial odd cycle,
whose every exponent is two and whose sum would be 2K.

The construction transfers denominator divisibility as well as
integrality. It does not make a nonintegral source ordinary. For
3x-1 the same algebra uses H_-(x)=ux-v; for multiplier five the same
induction has factors two and five. The known minus cycles through
5 and 17, and multiplier-five cycles through 13 and 17, do not have
a covered primitive coding with a two-exit source block. The positive
ordinary specialization and its nontriviality argument are the exact
hypotheses of the descent conclusion. Rational-word coverage alone
would not settle the cycle target.
