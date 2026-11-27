---
name: theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits/_proof
desc: "Source-divisor return carries are integral but may fail word decoding; two consecutive ordinary windows admit only the identity common affine repair."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits/_proof

***

Write T_u(t)=(3^l*t+C_u)/2^A. Since both x and x' are divisible by d,
the source endpoint equation proves d|C_u. For H(t)=t/d, comparison of
constants in T_v H=H T_u gives C_v=C_u/d. If such a word exists, its
integer endpoints force each intermediate into Z[1/2] and Z[1/3], hence
Z. Backward parity from the odd last endpoint makes each state odd;
positive forward numerators give positivity and literal valuations.
This proves the conditional transfer, not existence of v or support.

For d=3+2^a and d|x, the first successor is congruent to2^(-a) modulo d,
which is invertible. After a second exponent b, the numerator is
9x+3+2^a, divisible by d; the carry is d, so division leaves1. Every
two-letter word has carry3+2^c>=5. Infinitely many ordinary starts
realize the premise: the congruence3*d*k+1=2^a modulo2^(a+1) has an odd
solution k, and all sufficiently large representatives are positive.

For the common affine repair H(t)=r*t+s, both source blocks have slope
9/64 and carries35 and5. A nonconstant functional partner has the same
clock(2,6), whose complete carry set is S={5,7,11,19,35}. For partner
carries c,e,

    c=35*r+55*s,    e=5*r+55*s,
    H(5)=(9*c-8*e)/55.

The only(c,e) in S^2 with55 dividing9c-8e is(35,5), giving H=id.
All25 pairs are exposed by the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact modular check]].

The literal ordinary windows are245->23->35 and35->53->5. Dividing
the first by5 gives the valid partner49->37->7 with word(2,4), but the
next quotient carry is1. Merging them gives quotient127 at clock(4,12);
decoding yields letters2,4 and leaves a two-letter carry1, so that repair
also fails. Changing the second target clock gives
7->11->17->13->5->1, with exact pointwise defect-9*(t-35)/2048.
The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/divisor_returns|complete continuation account]] records its
support failure, a paid alternative using divisor7, and native closed
controls showing that joint coarsening can succeed when finer cuts fail.
Those examples do not refute or establish the ordinary cyclic supplier.

**Verification.** Author-recorded. All literal rows, complete two-letter
carry pairs and the stated decoding failures are reconstructed by the
local evidence, including under Python optimization.
