---
name: theory/g1_tower/L10561_proportional_gap_phase_irrationality/_proof
desc: "The actual scalar shape criterion is equivalent to bank irrationality, conditional on the retained source and content estimates."
tags: []
sources: []
created: 2026-10-29T04:00:00Z
updated: 2026-10-29T04:00:00Z
---

# theory/g1_tower/L10561_proportional_gap_phase_irrationality/_proof

[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_index|Claim and standing]]

***

This argument consumes
[[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_index|L10557's source precision, original quotient metric and scalar consumer]] and
[[theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_index|L10558's all-prime scalar content estimates]],
including their stated fixed-base gcd premises. This is neither an
independent audit of those estimates nor a proof of irrationality.

The target remains exclusion of a positive integer realizing the one tape
`d_i=10+i, g_i=ceil(3(11+i)/10)`. Let rho be its compatible dyadic bank, and
let R be the ordinary sum of the same rational reset series. They are values
in different completions; no equality between them is assumed.

## Exact normalization

For an odd multiplier a and sign eta, write

    S_i=sum_(j<i)d_j=i(i+19)/2,
    G_i=sum_(j<i)g_j,
    T_i=sum_(j<i)(g_j+d_(j+1))=G_i+S_i+i.

Then the original-bank recurrence and compatible series are

    2^(g_i+d_(i+1)) m_(i+1)=a^d_i m_i+eta(2^g_i-1),
    rho=-eta sum_(i>=0)(2^g_i-1)2^T_i/a^S_(i+1).

The constant original bank M, if it realizes every prefix, equals rho in
Z_2. For a=3 or5 this series also converges ordinarily, to R. Only R's
finiteness enters the rigidity proof.

## Retained scalar data

At a=3 put alpha=log2(3) and

    tau=8597/900, nu=111761/9000,
    x=(187/25)alpha, b=nu-x,
    epsilon=(alpha-13/10)tau,
    kappa=32/25, c=(5/36)alpha.

The actual safe scalar lattice is

    H_h=Z(g_h,b_h)+Z(0,s_h), g_h,s_h>0.

The source statements give, as h tends through all integers,

    log2 g_h=kappa alpha h^2+o(h^2),
    log2 s_h<=(nu+c)h^2+o(h^2),
    K_h=nu h^2+O(h),
    2^K_h divides s_h,
    b_h-g_h rho in 2^K_h Z_2.

They also give the original quotient metric and its dual comparison, and

    (1/2)log2 covol(H_h)>=-(2947/1440)alpha h^2-o(h^2).

The finite calculations use the explicit source precision
`K_h=ceil((min_delta V_delta-16)/20)`, not the leading term nu h^2.

For fixed delta>0 define an integer rectangle violation to mean j != 0 and

    |j| <= 2^[(epsilon+c+delta)h^2],
    |u-j theta_h| <= 2^[(kappa alpha-nu+delta)h^2],
    theta_h=(b_h-R g_h)/s_h.

This is the expanded rectangle with fixed leading constants. It is a
sufficient dual test, not by definition the L10560 shape bound.

## Rigidity proposition

Set A=kappa alpha+epsilon+c+delta and
B=kappa alpha+c+delta. Suppose epsilon>0 and 2A<nu.

1. If a violation exists at every sufficiently large h, then rho is rational.
2. If rho is rational, a violation exists at every sufficiently large h.

Thus absence of violations at infinitely many h is equivalent to
irrationality under these hypotheses. The word "every" in part 1 matters:
two finite separated orders, or an arbitrary sparse sequence of violations,
does not meet it.

For part 1 choose one violating pair (u_h,j_h) at each such h and put

    N_h=j_h b_h-u_h s_h,
    Q_h=j_h g_h != 0.

The exact congruence is N_h-Q_h rho in 2^K_h Z_2. Also

    |Q_h| <= 2^[A h^2+o(h^2)],
    |N_h-Q_h R| <= s_h 2^[(kappa alpha-nu+delta)h^2]
                   <= 2^[B h^2+o(h^2)].

Since B<A and R is fixed, both |N_h| and |Q_h| are at most
2^[A h^2+o(h^2)]. Define

    Delta_h=Q_(h+1)N_h-Q_h N_(h+1).

It is an integer divisible by
`2^min(K_h,K_(h+1))=2^[nu h^2+O(h)]`, whereas
`|Delta_h|<=2^[2A h^2+o(h^2)]`. Hence Delta_h=0 eventually.
All subsequent N_h/Q_h equal one rational r. Dividing the dyadic congruence
requires paying v2(Q_h):

    v2(r-rho)>=K_h-v2(Q_h)>=(nu-A)h^2-o(h^2) -> infinity.

It follows that r=rho. The denominator cost is necessary: for rho=1,
Q=2^(K-1), N=3*2^(K-1), the numerator congruence holds modulo 2^K,
but v2(N/Q-rho)=1. The estimate above pays this cost because nu>A.
Errors inherited from content estimates are o(h^2); no O(h) bound for
them is assumed.

The real cancellation permits replacing 2A<nu by A+B<nu: expand Delta_h
as Q_(h+1)(N_h-Q_h R)-Q_h(N_(h+1)-Q_(h+1)R). Both delta terms remain in
A+B. This stronger variant is not needed below.

For part 2 write rho=P/Q in lowest terms with Q>0 odd. Set

    j=Q s_h/2^K_h,
    u=(Q b_h-P g_h)/2^K_h.

Both are integers, and j is nonzero. The source estimates imply

    log2|j|<=c h^2+o(h^2),
    |u-j theta_h|=g_h |Q R-P|/2^K_h
                  <=2^[(kappa alpha-nu)h^2+o(h^2)].

The positive epsilon and delta absorb the errors, giving the required
rectangle violation. This construction keeps one fixed denominator Q;
changing finite realizers supplies no substitute.

## The precise L10560 implication

Take delta=1/5. Elementary integer comparisons give

    19/12 < alpha < 8/5,
    3^12 > 2^19, 3^5 < 2^8.

With the upper alpha bound, `nu-2A >3143/1800>0`. Therefore irrationality
implies that the expanded rectangle is empty on an unbounded sequence.

Every dual covector is (u/g_h-j b_h/(g_h s_h),j/s_h), and its
original dual norm is, within the retained factors 2^O(h+log h),

    2^Xmin sqrt((u-j theta_h)^2/g_h^2 + 2^(-2 epsilon h^2)j^2/s_h^2).

Use delta'=3/20 in the desired dual norm bound. Its strictly smaller
exponent leaves (delta-delta')h^2=h^2/20 to pay every o(h^2) error in the
source content and metric comparisons. The j=0 duals are too long, since
their norm has exponent x-kappa alpha>0. A nonzero dual with norm at most
`2^[-(b-delta')h^2]` would therefore give a violation of the expanded
rectangle for all sufficiently large h. Planar transference, in precisely
the original quotient norm, now gives on the empty-rectangle sequence

    log2 lambda2(H_h)<=(b-3/20)h^2+O(1).

Combining with the LOWER mean-volume estimate yields

    liminf h^-2(log2 lambda2(H_h)-(1/2)log2 covol(H_h))
      <= nu-3/20-(187/25-2947/1440)alpha
      < 1583233/432000
      < 37/10.

This proves irrationality => the actual assertion L10560, conditional on
the retained source estimates. The opposite direction is its existing
rational-bank consumer: two independent sufficiently small integral
affine outputs cannot both vanish at a fixed P/Q, while their common
dyadic precision forces both to vanish after clearing the fixed Q.
Consequently L10560 <=> rho irrational under the stated premises.

For completeness, the reverse implication uses the UPPER mean-volume
estimate. L10560 gives, for arbitrarily small fixed xi>0 and unbounded h,

    log2 lambda2(H_h) <= [37/10-(359/180)alpha+xi]h^2+o(h^2).

The gap from the useful radius b is strictly positive: 3^41<2^65 gives

    b+(359/180)alpha-37/10 >2617/123000>0.

Choose xi smaller than this gap. If rho=P/Q is fixed, the integral values
c1 P-c0 Q of the two independent outputs have a common dyadic precision
exceeding their ordinary log height by an unbounded amount. Both must
vanish, contradicting independence. This is the same original-source
consumer; no different realizer is chosen at different h.

## Scope

This equivalence does not prove either side. Either equivalent assertion
would imply the positive-integer exclusion, but no converse from that
exclusion is established. The equivalence does not
prove cofinal polynomial-source containment, a covering estimate, or a
lambda55 bound; those constructions imply the scalar consumer only in the
stated direction. No K ruling or independent tier is supplied.

A rational p/q can be rescaled to the signed integer 3x+q recurrence with
initial state 1024p-q. Positivity of that entire rescaled orbit is a
separate condition. Thus the equivalence should not be described without
qualification as the positive-integer win for every 3x+q map. The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|recorded Periodicity-Conjecture implication]]
is contextual; no published conjecture is imported as a theorem.

At eta=-1, rho, R and the C coordinate are negated. The rectangle and norms
are carried isometrically to the eta=1 case. This concerns the increasing
depth tape; the bounded-depth 3x-1 cycles are outside it. At a=5 the numbers
are A=13.25624..., B=3.49456..., nu=12.41788... for delta=1/5: neither
2A<nu nor A+B<nu holds. This rigidity implication supplies no a=5 win.
The correct a=5 bank chart is 2^d M=eta modulo3.

## Verification status

Author-recorded argument, conditional on the explicitly linked source and
content estimates. The exact finite phase tests are specified on
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the evidence page]].
They check the finite constructions, not the cofinal premises. No independent
review, irrationality proof or target resolution is asserted.
