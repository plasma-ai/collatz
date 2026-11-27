---
name: theory/g0_cycles/L2799_quotient_window_threshold/_proof
desc: "Binary normalization, a complete small-period census, exact minimax errors and the common-content repair."
tags: []
sources: []
created: 2026-10-27T18:23:55Z
updated: 2026-10-27T18:23:55Z
---

# theory/g0_cycles/L2799_quotient_window_threshold/_proof

## All-scale reduction

On an integer source write alpha=p/q and H=R+1/2. A positive target phase
Y_j with binary lift 2^t_j, t_j>=0, is admitted at source index i_j exactly
when

    alpha Q_(i_j) in [2^t_j Y_j-H, 2^t_j Y_j+H).

If all t_j>=1, halve alpha and all binary lifts. Every error halves, so the
same radius remains valid. Repeat until min t_j=0. Consequently every
successful target has a representation with

    0<alpha<(max Y+H)/min Q.

Only finitely many binary centers occur in this bounded interval. For each
cyclic embedding, intersect their exact rational half-open intervals.
A nonempty intersection contains a positive dyadic rational with odd
numerator. Thus testing all real scales is equivalent to testing all dyadic
parameters, and also includes every admissible integer modulus.

For centers v_j=2^t_j Y_j and their selected positive Q_j, the infimum
maximum error is

    delta=max_(i,j) |v_i Q_j-v_j Q_i|/(Q_i+Q_j).

This is the pairwise condition for the closed intervals
[(v_j-H)/Q_j,(v_j+H)/Q_j] to meet. At a positive optimum the half-open
intervals require H>delta. A known successful radius bounds alpha and
all centers of every better tuple, so finite interval-pruned enumeration
finds the global minimum. The least integer radius is floor(delta+1/2).

## Complete target census

For any positive integer cycle of odd length k and multiplier m>2,
forcing d>0, let a_k be the least integer with 2^a_k>m^k. If n is its
least odd phase, multiplying its literal rows gives

    2^a_k <= product_j(m+d/Y_j) <= (m+d/n)^k.

Thus n<=N_k, where N_k is the largest integer satisfying
2^a_k N_k^k <= (m N_k+d)^k. This is a finite exact integer bisection.
Starting every odd seed up to max_(k<=K) N_k, and taking at most K actual
odd steps, finds all cycles of period at most K. It does not bound their
maxima or exponent totals by an arbitrary search cutoff. Returning first
to the seed measures primitive period; a smaller intermediate phase permits
rejection because the cycle's least seed is checked separately.

For m=3,d=295,K=6 the N_k are

    (295,295,1687,811,9385,1687).

The complete census has 24 cycles. The source and its canonical coordinates
are

    X=(977,1613,2567,1999,1573,2507),
    P=(2,1,1,1,1,1),
    Q=(1954,1613,2567,1999,1573,2507).

Exactly five cycles have rank below (6,2567): the fixed points 59 and 295,
and the following nonconstant cycles. Applying the all-scale reduction to
all cyclic embeddings gives their global errors and radii.

| Word | Values | Minimum error | Least radius |
| --- | --- | --- | ---: |
| (1,1,3) | (1121,1829,2891) | 13275/1204 | 11 |
| (1,2,2) | (1357,2183,1711) | 47495/4506 | 11 |
| (1,2,1,2,2,2) | (1213,1967,1549,2471,1927,1519) | 174050/4521 | 38 |

The second optimum has source indices (5,3,4), centers (2714,2183,1711)
and scale 4897/4506. These minima are recomputed by the evidence, including
all normalized scales and all lower-rank cycles. They prove impossibility
at radius ten and existence at eleven.

For an explicit dyadic radius-eleven certificate use the first target and

    p=577, q=512, indices=(3,1,2),
    V=(2242,1829,2891), r=(5519,-5747,967).

The centered lifts are (11,-11,2), and the literal target rows have
exponents (1,1,3). Its primitive period drops from six to three while
its maximum rises from 2567 to 2891, which the original rank allows.

## Forcing scale and its repair

Every integer cycle for 3x+295*3^n has all phases divisible by three:
reduce 2^e_i X_(i+1)=3X_i+295*3^n modulo three and use closure.
Dividing by three repeatedly proves that all such cycles are exactly
3^n times cycles of 3x+295. Periods and rank comparisons are preserved.
All selected Q and centers scale by 3^n, so every minimax error does too.
The complete target census therefore gives

    R_n=floor(3^n*47495/4506+1/2).

For n=0,1,2,3,4 these are 11,32,95,285,854. The unboundedness concerns
varying forcing, not the positive ordinary map.

For an integer source set g=gcd(|d|,|X_0|,...,|X_(K-1)|). It is odd.
Apply the constructor to X/g with forcing d/g. If it accepts Ybar, output
Y=gYbar. Scaling preserves the original forcing d in every literal row,
positivity, integrality, period and rank. If r is a reduced selected
residue and P' its binary lift, the original inverse is

    X_i=(q P' Y+g r)/(p P_i).

This conditional normalization repairs the scaled family: the same reduced
parameters work at every n. It is the identity when d=+/-1. The evidence
checks the family and the unchanged native and prime-conductor controls.
