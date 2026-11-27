---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/selection
desc: Useful divided relations and valuation-filtered cosets repair finite selection while leaving the cofinal lift price open.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T17:37:48Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/selection

***

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|complete
cross section and selected geometry]] implement the full correction space:
joint coefficient/image metrics and odd image-ray cosets give exact finite
improvements. Their ray bounds identify when a changed direction is necessary;
cofinal source acquisition and a source-conditioned correction price remain open.

Let K_(h,N) contain the integral pairs Q,R with deg Q<=h, deg R<h and
QF-R=0 modulo z^N. Fix the original C throughout. Set
phi(Q,R)=3^h(CQ(2/3)+R(2/3)).

## Full root division and false cheap borders

[[theory/g1_tower/L12373_useful_root_quotient/_index|The exact root-kernel
identity]] recovers K_(h,N) by dividing the specialization kernel of the
full root space at grade h+1 by D=3z-2. For selected inputs U_i the relation
must annihilate e_i=3^(h+1)Q_i(2/3), but must NOT annihilate the derivative
functional t_i=3^h(CQ_i'+R_i')(2/3). Rank alone omits this second condition.

For the source x0=65534, the apparent cheap plateau consists of shifted
copies of (1,1). If W=z^s W0, its cleared original image gains a factor
2^s, lost again in complete image content. Deflate this shift before
calling a higher contact order a new priced direction.

[[theory/g1_tower/L12374_literal_zero_border_price/_index|The order-31 to
order-32 border]] then shows a real obstruction to a free update: at fixed
grade 17 every nonzero coefficient norm changes from an available 2 to
at least 2^37, while the value ideal changes only by a factor four.
The new source coefficient is zero; the convolution sees old coefficients.

## Exact value and filtered parity repairs

For phi(K)=delta Z choose V with phi(V)=delta and L0=ker phi. Exact
HNF constructs both. Nearest-plane reduction of V+L0 preserves value
delta; reduction of V+(L0+2ZV) preserves an odd multiple of delta. These
are nonroot cosets, but fixing that lowest binary valuation can price badly.

The further repair searches

    2^j V+(L0+2^(j+1)ZV), j>=0.

[[theory/g1_tower/L12375_filtered_value_coset_border/_index|The exact coset
partition]] covers every nonroot contact when all j are allowed. A finite
search range has no optimality guarantee. The retained discovery procedure
uses j=0..24, exact nearest-plane rounding, and all -1,0,1 translates in
a reduced correction basis. Its output is checked separately from the
discovery algorithm.

For each candidate compute its complete original coefficients (a,b),
g=gcd(a,b), and the exact integer margin

    v2(aC+b)-v2(g)-bit_length((|a|+|b|)/g).

Odd image content, binary image content and the polynomial coefficient gcd
are separate. Imposed extra precision can disappear into binary image
content and must not be counted twice.

| Original seed | Quotient grade | Complete odd count | Retained primitive margin |
|---|---|---|---|
| 62 | 39 | 75 | 5 |
| 4094 | 14 | 25 | 11 |
| 65534 | 17 | 32 | -2 |
| 65534 | 18 | 34 | 6 |
| 65534 | 19 | 35 | 14 |
| 65534 | 19 | 36 | 2 |
| 65534 | 20 | 37 | 15 |

The complete polynomials and root relations are in
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the exact finite evidence]]. The first row includes
repeated cycle states; the remaining displayed windows have distinct odd
states. Every row is finite, and different seeds are separate controls.
The rows do not assert minimum polynomial norm or a cofinal H1 gain.
[[theory/g1_tower/L12376_literal_filtered_quotient_witness/_index|The final
row reaches the fixed integer's primitive-image ceiling]]. The rows at
C=63 and C=4095 likewise attain ceilings 5 and 11 in this output metric.

## The correction class still to price

At fixed grade the next contact is ell_N(U)=0. For a chosen old precision
coset, the correction must solve one inhomogeneous equation inside
L0+2^(j+1)ZV. Its exact solvability is the divisibility criterion of
L12375; the new value ideal is the full minor gcd divided by the border
image gcd. This keeps the old original value functional, including every
prefix, while the contact matrix changes.

At diagonal grade increases the old space embeds by multiplication by z.
The quotient is the ideal of constant Q coefficients, since q0=0 forces
r0=0 and division by z reverses the embedding. Its new representatives,
and the inhomogeneous correction at fixed grade, still need a useful
height bound. The finite example shows why value compatibility is not
that bound.

The open estimate must hold on the SAME cofinal cuts of one actual H1
source, use its complete run/reset structure, and bound the selected
correction together with final image content strongly enough for unbounded
primitive gain. A global covering-radius bound would suffice in some
implementations but is not necessary for a special family of targets.
No such source-specific estimate is proved here.
