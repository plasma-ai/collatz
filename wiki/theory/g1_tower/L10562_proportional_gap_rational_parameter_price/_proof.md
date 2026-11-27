---
name: theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_proof
desc: "Rational-parameter polynomial descent has a fully paid original-source price and short nonzero inputs; useful scalar escape remains open."
tags: []
sources: []
created: 2026-10-29T04:00:00Z
updated: 2026-10-29T04:00:00Z
---

# theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_proof

[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|Claim and standing]]

***

This author-recorded argument consumes
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693's safe-source identities, exact valuations and complete heights]] and
[[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_index|L10557's scalar rank and original-source consumer]].
It does not require L10558's all-prime scalar-content estimate. The tape
exclusion remains open. Any inference through
[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_index|the conditional phase equivalence]]
retains that result's additional dependencies.

Use the field and safe sources defined in L3693. The projection pi has
weights 1,1,2,2,2,2 on exponents 0,3,8,11,15,16, and is zero on the
remaining basis elements. A_delta is T(H_delta)(1), where H_delta has
the two root grids r^(-K)/z_s, m_s<K<=m+h, and T multiplies coefficient
i by r^(-i(i+1)/2). B_s is the truncation of T(H_delta)(z)Theta(z_s z)
through m_s, evaluated at 1. C_delta=eta/a^10(B0-beta^10 B1+beta^10 A).
The safe integral source is s_delta(A_delta,C_delta). The original norm
on its inputs uses weights 2^(X_delta-Xmin), where X_delta is the binary
coefficient height of this safe pair. The term Xmin=(187/25)log2(a)h^2+O(h)
and precision K_h=(111761/9000)h^2+O(h) retain L10557's conventions.

## 1. Exact normalization — proved

Use the held notation F=Q(t), t^20=2, r=t^26/a,
z0=t^295/a^11, z1=t^275/a^10, and the safe windows
m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1.
Write the safe scaling as

    s_delta=2^ceil(D_delta/20) a^(-beta_delta).

Here

    D_delta=52hm+26h^2+596h+20delta-26delta^2,
    beta_delta=h(2h+1)-(m-2h)(m-2h+21)/2-10
                 -[u(2(m-2h)+23)+5u^2]/2,
    u=max(-delta,delta-1).

The symbol D_delta is the denominator exponent in L3693; D without
a subscript is the window half-width. Put

    S_delta=2hm+h^2+h-delta^2,
    F_delta=z0^(h+delta) z1^(h-delta) r^S_delta,
    e_delta=20 ceil(D_delta/20)-D_delta in {0,...,19}.

The exact exponent identities are

    D_delta=26 S_delta+570h+20delta,
    S_delta+21h+delta-beta_delta=E_delta,
    F_delta/s_delta=t^(-e_delta) a^(-E_delta),                 (1)

where E_delta is the complete height exponent in L3693, not an
unpriced projective normalization. For u=max(-delta,delta-1),

    E_delta=h^2+m(m+21)/2+10+[u(2(m-2h)+21)+3u^2]/2.

Both equalities in (1) follow by substitution. In the second, the
remaining term is delta-delta^2+u+u^2=0 in each of the two cases.
Consequently

    Emax-Emin=(37/120)h^2+O(h).                               (2)

## 2. A rational polynomial parameter — proved

Introduce a formal variable q, initially independent of t. Expand

    Atilde_delta(q)=sum_i (-1)^i e_i(z_s q^K) q^(-i(i+1)/2),

where the elementary symmetric function uses the two window grids.
This is F_delta A_delta with r replaced by formal q. Its q exponents
are nonnegative: the smallest for a selected i is at least
i(m-|delta|+1)-i(i+1)/2. Its degree is

    2hm-h^2-delta^2.

Define Btilde_s by using the same summands and multiplying the ith
summand by sum_(j=0)^(m_s-i) q^(j(j-1)/2) z_s^j. Define Ctilde by
the held linear combination with eta. All their exponents are nonnegative.

Regroup each q^k as r^(k mod 10) x^floor(k/10), obtaining twenty-coordinate
polynomials P_delta(x), R_delta(x) over Q. At the rational specialization

    x0=r^10=2^13/a^10,
    P_delta(x0)=F_delta A_delta,
    R_delta(x0)=F_delta C_delta.                              (3)

This regrouping is a linear operation, not a field homomorphism at
formal x. No multiplication or local source recurrence is silently
transported through it. Its evaluation (3) is exact. In particular,
scalar projection commutes with rational specialization in x. It would
not commute with arbitrary F-valued coefficients in a formal r-variable.

The maximum degree of P_delta is bounded by

    L=floor((2hm-h^2)/10) <= (31/50)h^2.

Choose U_delta(x) in Z[t][x], represented in the basis 1,t,...,t^19.
Impose the five coefficientwise identities

    pi(t^e sum_delta U_delta P_delta)
      -pi(t^e)pi(sum_delta U_delta P_delta)=0,
    e=3,8,11,15,16.                                        (4)

These define a polynomial matrix M_h(x) with five rows and
N=20(2D+2) columns, of degree at most L. Let K_(h,d) be its integral
kernel with polynomial degree at most d. Equation (4) is stronger than
descent at x0; every constructed input nevertheless uses the original
sources exactly.

## 3. Original-source price — proved

For U in K_(h,d), let H>=1 bound the absolute values of all its integer
coefficients. Define the actual source multipliers

    v_delta=2 a^(Emax+10d) (F_delta/s_delta) U_delta(x0)
           =2 a^(Emax-E_delta+10d) t^(-e_delta) U_delta(x0).   (5)

They belong to Z[t]. The factor a^(10d) clears evaluation denominators;
2 clears t^(-e_delta); Emax-E_delta is a nonnegative integer. Thus
(5) is a cofinal, explicit actual-source containment, not an inference
from a rational span or from finite integral indices.

At a=3 and a=5, 0<x0<1. In coefficient norm, the coordinates of
U_delta(x0) are bounded by (d+1)H. Multiplication by 2t^(-e_delta)
has coefficient operator norm at most 2. With the ORIGINAL weights
w_delta=2^(X_delta-Xmin), one obtains

    log2 ||v||_weighted
      <= (Emax-Emin+10d) log2(a)+log2 H+O(h+log((d+1)h)).         (6)

Here X_delta=E_delta log2(a)+O(h) uniformly, by the held safe height
estimate and constant-term domination for A. The proof can alternatively
retain the exact finite w_delta in (6). The exponent Emax-E_delta in
(5) cancels the delta-dependent weight; it must not be charged twice.

Suppose two such tuples have independent evaluated scalar pairs

    (pi(sum U_delta(x0)P_delta(x0)),
     pi(sum U_delta(x0)R_delta(x0)));

the common factor in (5) preserves independence. If cofinally

    log2 H+10d log2(3) <= (gamma-epsilon)h^2,
    gamma=111761/9000-(4673/600)log2(3),                     (7)

for a fixed epsilon>0, L10557's original-source consumer excludes the
fixed positive integer bank. Indeed, (6) and (2) put both inputs below
the useful radius (nu-x-epsilon)h^2. Both scalar values have the held
2-adic precision; at least one independent affine form does not vanish
at a fixed M. Its ordinary evaluation height is smaller than that precision
by epsilon h^2+o(h^2), a contradiction. Primitive content division does
not worsen this lower bound on value minus complete height.

In particular, d=O(h) and log H=o(h^2) would suffice. Exactly,
3^41<2^65 proves

    gamma>13013/184500>0.

For a=5, the corresponding gamma is negative (already log2(5)>2
suffices). Thus this price certificate does not exclude the 5x+1 control.
Eta only changes R_delta and the scalar constant term by its sign.

## 4. Short relations and point-zero escape — proved, limited scope

Multiplying the coefficient matrix of (4) by a^(22h+9) makes it integral.
Each entry is bounded, for example, by

    B_h=2^(ceil(63h/2)+20) a^(22h+9).                       (8)

To see the linear exponent, a summand involving i<=2h selected roots
has z numerator at most 2^(14i), t carry at most 2^((15i+234)/20),
and denominator dividing a^(11i+9). Sum over at most 2^(2h) subsets
and apply the fixed five projection functionals. The constants in (8)
also cover the extra t shifts. No theta truncation coefficients enter
these five equations. The carry bound includes the largest remainder
26(k mod 10), hence the constant 234; the further t shifts and projection
weights are covered by the added constant 20 in (8).

For d=h there are n=N(h+1) unknowns and at most
r=5(L+h+1) equations. Since N>=20(h+1)/3 and L<=31h^2/50,
n>2r for h>=6. With T=3nB_h+1, two vectors in {0,...,T}^n have
the same image: (T+1)^n>(2nB_hT+1)^r. Their nonzero difference
belongs to K_(h,h), with log2 H=O(h). This does NOT prove scalar escape.

There is, however, a precise repair of point-zero evaluation. Take a
shortest nonzero vector of K_(h,h) in the Euclidean coefficient norm.
Its norm is at most sqrt(n)T. If every evaluated input coordinate were
zero, every integer component polynomial would be divisible by the
primitive polynomial

    ell(x)=a^10 x-2^13.

Gauss's lemma gives U=ell V with V integral and degree at most h-1.
Equation (4) implies M_h V=0, while

    ||ell V||_2 >= (a^10-2^13)||V||_2 > ||V||_2

at a=3,5, by the reverse triangle inequality for coefficient shifting.
This contradicts shortestness. Hence a short tuple exists whose
ACTUAL INPUT (5) is nonzero. It may still map to (A,C)=(0,0), or to a
scalar-zero direction, or share one scalar line with all other short tuples.
Those possibilities are the remaining difficulty, not point evaluation.

The unqualified assertion "every nonzero polynomial tuple gives a nonzero
input" is false. Multiplying any nonzero kernel tuple by ell gives an
exact counterexample. The retained h6 degree-two example does this to
the degree-one witness. Shortestness, not mere nonzeroness, supplies the
limited repair above. Even primitive global coefficient content would
not remove this primitive polynomial factor.

## 5. Source escape with an excessive degree allowance — proved

The actual matrix M_h(x0) has rank five. Choose a five-column square
block B(x) whose determinant D(x) is nonzero at x0. For each other
column M_k(x), the polynomial vector

    V_k=D e_k-embed_J(adj(B) M_k)

is in the kernel. Its degree is at most 5L, and its integer coefficient
log-height is O(h+log h), after the single clearing in (8). Evaluation
gives a basis of ker M_h(x0) over Q: outside the chosen five coordinates,
the vectors have the nonzero diagonal entry D(x0). Thus among them there are two
independent scalar outputs, by the held actual scalar rank two.

This connects the correct sources all the way to scalar escape, but its
available degree estimate makes 10d log2(a) as large as
31 log2(a) h^2. The sufficient bound (7) therefore fails decisively for
this generic certificate. This is a failure of the bound; it is not an
asymptotic lower bound on the primitive values or a refutation of an
improved degree reduction.

The missing joint assertion is: reduce degree to O(h) while
retaining two independent scalar outputs and log coefficient height
o(h^2), or give a stronger tradeoff satisfying (7). The small-coefficient,
small-degree statement in section 4 and the scalar-escape statement here
cannot be combined by dropping their different qualifications.

## 6. Exact first tests and repairs

The coefficient matrices are reduced modulo p=1000003, which divides
neither 2 nor a. The following ranks saturate the full row count; hence
they also certify the stated ranks over Q. The final two rows are the
two scalar EVALUATIONS at x0, not polynomial coefficient outputs.

    (a,h,d)     columns   equation rows   rank M   augmented rank
    (3,6,1)       160         115          115        117
    (3,12,3)      480         460          460        462
    (3,18,6)     1120        1025         1025       1027
    (5,6,1)       160         115          115        117

At their preceding tested degrees, respectively 0,2,5,0, the coefficient
maps have full column rank, so these are the first possible degrees.
Each finite polynomial kernel has scalar output rank two. This is not
a cofinal rank theorem and gives no coefficient-height bound by itself.

There is a useful exact degree-one completion implication. If the
coefficient map at degree d is onto all five polynomial coordinates
of degree <=L+d, evaluation of K_(h,d+1) spans the FULL actual descent
kernel ker M_h(x0). For v in that kernel, write
M_h(x)v=(x-x0)W(x), solve M_h U=W with degree(U)<=d, and use
v-(x-x0)U. Its evaluation is v. This is rational span only; denominators
and coefficient size in the solution U are unpaid until supplied.
At h6,d2 the evaluated retained integral rows have rank75, checked
independently modulo p and bounded above by the five exact constraints.

Integral coefficient reduction at h6 gives:

    construction              coefficient bits   weighted input bits   margins
    degree1                    89,88              139,139              -81,-83
    degree2                    44,44              111,111              -50,-53
    degree2, evaluation LLL    not claimed         71,71                -15,-17

The last row reduces the evaluated integral inputs in the original
weighted metric, allowing integer combinations of the retained rows.
It does not establish small polynomial coefficients for the final pair.
All source membership, scalar descent, complete scalar content, pair
independence, bank valuations, and ordinary heights were replayed exactly.
The corresponding uniform-precision minus triangle-height margins are
(-95,-95), (-61,-72), and (-21,-25). No negative finite margin is used
to close a cofinal route.

The generic adjugate section was also built and checked as an exact
polynomial identity at h6, in both controls. Its selected determinant
has degree103 and its two input tuples have degree104. At a3 their
coefficient heights are1122,1120 bits, weighted actual input heights
2650,2602 bits and primitive margins -2593,-2556. At a5 the respective
figures are1630,1622; 3879,3814; and -4177,-4127. These are fully
cleared, primitive-output calculations, not a degree-only rejection.

The first tests therefore preserve the degree-reduction idea. They also
show why algebraic scalar rank alone is not a paid solution. The remaining task is the quantitative low-degree scalar-escape estimate
(7), with all actual inputs and complete content retained.

## Verification status

Author-recorded auxiliary argument using the named parts of L3693 and
L10557. The original-source witnesses, polynomial identities and complete
finite prices are checked by
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the retained evidence]].
The two-output hypothesis of (7) remains open. No independent review or
target resolution is asserted.
