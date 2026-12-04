---
name: theory/models_computation/L9641_shared_prefix_division_residual/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9641_shared_prefix_division_residual/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

For a native exponent word P let

    f_P(x) = (q x + b)/t,  t=2^{a_P}, q=3^{k_P}.

Choose integers u,v with u q + v t = 1, taking |u| <= t/2. At an occurrence
of P starting at x_s and ending at y_s define

    c_s = u y_s + v x_s = (x_s + u b)/t.

For any two occurrences of the same P,

    c_{s+1} - c_s = (x_{s+1} - x_s)/t.                 (P2.1)

This is a literal vector on the full original rotation list, not a residue
modulo the conductor. Its coefficient sum is zero, support at most four,
mass at most 2(|u|+|v|) <= t+q+1, and height at most max(|u|,|v|).
For its original numerator N and full conductor D_full,

    t N = rho_{s+1} - rho_s.

Suppose a complete word is a cyclic concatenation of blocks W_s=P V_s,
all of common full type (K,A), with T=2^A, Q=3^K and D_0=T-Q>0. The tails
have a common type. Their block numerators satisfy

    B_{W_s} = Q_V b + t B_{V_s}.

The unweighted cut maps have fixed points p_s=B_{W_s}/D_0 and common
alpha=(T+Q)/D_0. If the numerator span of the permitted tails obeys

    max B_V - min B_V < 2(T+Q),                        (P2.2)

then the span of p_s is less than 2 t alpha. Choose the energy center
midway between the extreme p_s. Each energy summand

    alpha d_s^2 - 2(p_s-center)d_s,
    d_s=x_{s+1}-x_s,

is positive whenever |d_s| >= 2t, and zero when d_s=0. If the cyclic
block list contains two distinct words, not all d_s can vanish. Indeed,
equal cut values would make all blocks have the same fixed point and
the same numerator. Exact 2-adic coding of that odd rational fixed point
then makes the equal-length native words identical. The energy terms sum to zero: the block recurrence gives
x_s=p_s-d_s/(1-Q/T), hence x_s+x_(s+1)=2p_s-alpha d_s;
multiply by d_s and telescope squares. This identity
therefore supplies a nonzero d_s with |d_s|<2t, and (P2.1) gives the
literal 0<|N|<2D_full with the stated finite cost.

For every positive composition of tail type (l,b), the exact full-alphabet
span is

    Delta(l,b) = (2^{b-l+1}-2)(3^{l-1}-2^{l-1}).       (P2.3)

To see the extrema, move each excess exponent to the left to maximize
the numerator sum, and to the right to minimize it. The extrema are
(b-l+1,1,...,1) and (1,...,1,b-l+1); summing their geometric terms gives
(P2.3). The finite test enumerated all compositions in 48 types
l=1..8, b=l..l+5 and verified these extrema and the formula.

There were 38 complete literal constructions with full block types
(4,7), (10,16), (17,27), (32,51), (53,85), (110,175), (148,235), block
counts 2,3,5,13,29, and three long repeated-run examples. The complete
tail-alphabet bound, not merely the sampled interleavings, establishes
the theorem. Representative masses for the 29-block sources were
4, 48, 230, 32132, 1742354, 1038636915821180 and
40869771887190894874. Six pure-repetition controls retain an all-zero
difference vector; the mixed-block condition is necessary for this proof.

On the four native control cycles and repetitions, all 2,601 tested
common-prefix vectors satisfied the literal identity; 2,016 were zero
and none was a nonzero image below two. This tests both the retained
zero fibre and the parity consumer.

**Coverage limit:** a parsing into m equal-type blocks forces m to divide
both the complete K and A. In particular, no multiblock equal-type parsing
exists for a complete (41,65) source. The theorem is a genuine unbounded
family supplier, not universal coverage. The construction of L9644 removes this equal-type restriction from zero separation.
