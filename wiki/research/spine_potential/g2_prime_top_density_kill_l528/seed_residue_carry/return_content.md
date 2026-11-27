---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_content
title: Return valuations and paid selected content
desc: The two-block return map gives an explicit constant-price primitive family; a finite source-bit deficit and content-only descent fail, leaving the infinite source-phase estimate open.
tags: []
sources: []
created: 2026-10-28T00:10:00Z
updated: 2026-10-28T00:10:00Z
---

# Return valuations and paid selected content

***

All deductions here are author-recorded. The target remains the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions|original-source direction supplier for L528]].
Call the shortcut parity blocks 110 and 1110 respectively 2 and 3,
and call their concatenations F. This is the existing P5 instance of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|the steady-drift return analysis]],
not a new reduction of the general target.

An infinite positive F orbit grows geometrically: its block multipliers
are 9/8 and 27/16. Its odd runs have depth at most three. If block 3
occurs infinitely often, all those depth-three starts are pd. If it
occurs only finitely often, the tail has constant block 2 and pd
depth-two starts. Thus such an orbit would satisfy divergent H2, and
L528 excludes it. Strict logical weakness has not been established.
Excluding F alone would not establish L528.

## Exact block carry and its plateau

For odd a,b, write 2^L x_L=p n+B with p=a^o. If r is the least source
residue and c=(p r+B)/2^L, prescribing the next parity v gives

$$\epsilon=(v-c)\bmod2,\quad r'=r+2^L\epsilon,\quad
c'=\{a^v(c+p\epsilon)+bv\}/2.$$

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/carry_laws|single-bit carry law]]
therefore extends across a block of d odd steps followed by one even
step. Put A=a^d, C=b(a^d-2^d)/(a-2) and ell=d+1. Then

$$j=-(Ac+C)(Ap)^{-1}\pmod{2^\ell},\quad 0\le j<2^\ell,$$

$$r'=r+2^L j,\qquad c'=\{A(c+pj)+C\}/2^\ell.$$

A plateau is exactly j=0, the block congruence on the actual carry.
It does not impose another independent information cost. Stabilization
means that the same ordinary n equals r at all sufficiently large
precisions; changing finite positive lifts cannot establish it.

## A source-bit deficit is not a budget

The proposed statistic D=2L-o log_2(3) increases on both blocks, but
it need not be at most log_2(n) while the fixed source persists. Source
1644539 has the complete F prefix 222322332, with L=30,o=21 and
endpoint 16021066. Exact arithmetic gives

$$2^{60}>1644539\,3^{21}.$$

Source 188629308582567 has prefix 32222322333222222233, with
L=67,o=47 and 2^134>n*3^47. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|retained positive-history checker]]
replays these witnesses. These disprove that particular all-prefix
inequality, not an unspecified eventual or constant-factor estimate.

The quinary statistic 2L-o log_2(5) also increases on both blocks:
2^6>5^2 and 2^8>5^3. The signed ternary source 5 has the constant
block-2 tape and stabilized residue 5. Its lack of divergence matters;
it refutes deficit growth alone, not a divergence-dependent theorem.

## The fixed-word repair and its missing extension

For a nonempty word w over F, write f_w(x)=(A x+C)/Q with Q=2^ell,
A>Q and C>0. The source realizes k repetitions exactly when

$$Q^k\mid K_w(n),\qquad K_w(n)=(A-Q)n+C.$$

Indeed

$$Q^k(A-Q)f_w^k(n)=A^k K_w(n)-C Q^k,$$

and A and A-Q are odd. This also gives integrality at every shorter
repetition, hence every intended parity block. For positive n,
K_w(n)>0, so k<=v2(K_w(n))/ell. For w=2 this is 8^k dividing n+5;
under 3x-1 it is n-5 and the signed cycle survives with zero defect.
An eventually periodic positive F tape is excluded. No theorem here
forces a general actual surviving tape to repeat a fixed word long
enough for this bound to apply.

## Return map and selected content

The coordinate z=x+5 turns block 2 into z to 9z/8. A positive infinite
F source must therefore have infinitely many block-3 events: an eventual
block-2 tail would require 8^k to divide a fixed positive z for every k.
At a block-3 start put z=4u. Successive such starts, separated by q
blocks 2, satisfy

$$e=v_2(3u-1)=3q+4,\qquad
u_{\rm next}=3^{2q+2}(3u-1)/2^{3q+4}.$$

This defines a partial map on positive odd u with e>=4 and e=1 modulo
3. An infinite orbit of this partial map corresponds to a positive F
survivor after its finite initial block-2 stretch. Its original source
at that start is x=4u-5; the permitted congruence excludes u=1.
This equivalence is a reformulation, not an exclusion.

After the preceding q-run the exact ternary valuation is 2q+2. Writing
u_i=3^(2r+2)m_i for the preceding run r gives

$$3^{2r+3}m_i-2^{3q+4}m_{i+1}=1.$$

The ternary content is manufactured by the preceding run. It is not an
independent constraint on the next run. Removing it does not preserve
the binary phase: u=1250235 is allowed, but its ternary unit part 1715
has v2(3*1715-1)=3 and is not allowed. Thus that smaller-state descent
fails exactly at the return-domain condition.

Taking logarithms of the adjacent identity yields bulk terms
log(27/16) per return and q log(9/8), plus endpoint run terms and the
exact additive correction. This records the original positive growth;
it gives no source-dependent exhaustion estimate.

## Paid original forms and their remaining unit part

[[theory/g2_divergence/L4713_selected_content_return_lift/_index|L4713 realizes the selected-content direction]]
on the original source. At a block-3 start t following r blocks 2 since
the previous block 3, set g=3^(2r+2) and M=t+2. It gives

$$G=(p_t,\beta_t+5\,2^t)/g=(A,B),\quad
An+B=2^M m,\quad Q(G)\le n/m.$$

Four integer columns have literal price 3736 and full content 260g.
The first coefficient is -84. Normalization at time zero is
934*2^(-t), while normalization at the moving first column is the
constant 467/4. Their transfer is

$$G_{\rm next}=3^{2r+3}G-(0,2^M),\quad
M_{\rm next}=M+3q+4.$$

This supplies a concrete family away from the positive-integer root
line and pays its complete original cost. It does not give unbounded
quality: m is a positive integer and remains an uncontrolled size term.
The signed and quinary formulas in L4713 show why cheapness alone is
insufficient.

The general two-circuit construction also has an exact lattice index.
For eligible t<s, with W_j=(p_j,b_j) and
W_s=3^k W_t+(0,2^(t-1)C), the columns 2^(s-t)W_t,W_s have determinant
2^(s-1)p_t C. Their sublattice has index p_t C in the tape congruence
lattice of determinant 2^(s-1). If L4712's inverse coordinates are
r,q and d=gcd(r,q), the order of a primitive supplied direction in
that quotient is p_t C/d. This explains its scalar lift and does not
provide a small direction. Least scalar within those two circuits is
not a full-kernel price optimum.

## Exact open link

On a hypothetical divergent H2 tape, the desired admissible forms of
unbounded quality cannot occur at any positive integer source, by
the fixed-source cap Q<=n. The supplier is therefore equivalent to the
target on the hypothesized class; no weaker K claim is asserted.

Uncountably many formal F tapes with growth and H2 do not refute such a
supplier. Non-positive-integer phases have the unbounded quality
conclusion of
[[theory/g2_divergence/L4711_integer_congruence_envelope/_index|the integer-sensitive envelope]],
so they are not countermodels to it. Cardinality supplies no universal
ban on a possible arithmetic proof. One must prove the infinite
positive-source implication, rather than infer it from finite residue
growth, real convergence, or density.

The live constructions are combinations of the paid forms above and
the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_carry|source-dependent inverse-carry repair]].
Both retain the original phase and have exact first tests. Neither has
the infinite exhaustion estimate, and the general H2-to-F bridge is
absent. These are explicit gaps rather than a method-wide impossibility
claim.
