---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling
desc: |
  A bounded whole binary basis reduces the coupled price to selecting a
  planar ternary phase, with short-pair and numerator-cutoff obstructions.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:19:55Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling

***

Use the nonlinear grammar and original-source normalization of
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]].
The target L527 and even the exclusion of this calibration grammar remain
open. The following arguments are author-recorded.

## The binary part is paid

[[theory/g1_tower/L11700_binary_triangular_profile/_index|The exact triangular profile]]
gives a representative of the binary head-one coset with

    W<=1+(n/2)max(1,R_r).

Its diagonal exponents are independent of all rational binary units in
the coefficients. This is a theorem about a prescribed valuation profile.
It does not say that arbitrary complete H1 rows have that profile or the
same ternary denominators.

The separate condition ell(a)=3^(G-1) modulo 3^G is still unpriced.
Consequently [[theory/g1_tower/L11699_eventual_coset_price/_index|the eventual coupled bound]]
remains open. Its desired o(r^2) excess over log2 R_r is stronger than
needed merely to exclude the calibration: any excess less than
(1/2-c)r^2, for fixed c>0, would leave a positive quadratic margin.

## Why two direct ternary repairs fail

[[theory/g1_tower/L11701_scalar_ternary_absorption_obstruction/_index|The scalar obstruction]]
proves that no nonzero binary direction is small enough to pay a uniform
multiplier of size 3^G at budget R_r for all large r. This does not bound
the multiplier needed for the actual affine phase.

A raw-coordinate digit staircase also has a definite cost problem. Put

    H_j=j(m+n-j)+c_(m-j)+17m, H=max H_j, e_j=H-H_j,
    gamma_j=max(0,E-18(m+1)-mj-c_(m+1-j)).

The vector 2^gamma_j times coordinate j meets every binary congruence.
Its ell-value has ternary order e_j. These orders can be used as a radix
staircase, but the exact identity, for x=n-j, is

    H_n-H_(n-x)=x(x+1)/2+B_r-B_(r+x).                  (1)

Thus e_j=x^2/2+O(r^(3/2)), whereas G=r^2/2+O(r^(3/2)).
Reaching all G digits requires x=(1+o(1))r. Where gamma_j>0 its cost
relative to R_r is exactly

    gamma_j+log2 w_j-log2 R_r
      =(alpha-1)rx+(alpha-1/2)x^2+(17alpha-37/2)x
        -(B_(r+x+1)-B_(r+1)).                         (2)

At x near r this exceeds the available r^2/2 gain. Stopping earlier
and paying every remaining digit on the final raw direction gives the
worst-case upper-cost envelope

    alpha*r^2/2+(alpha-1)rx+((alpha-1)/2)x^2+o(r^2).

Its minimum is alpha*r^2/2. This estimate therefore cannot give a useful
gain. It is not a lower bound for the true coset and does not exclude
mixed binary directions or a smaller digit for the actual target.

## Two remaining sufficient constructions

One repair uses two binary head-zero directions v_1,v_2, with at least
one ell(v_i) prime to three. After choosing a binary head-one vector a,
the correction asks for small integers x,y in the exact affine lattice

    x ell(v_1)+y ell(v_2)
        =3^(G-1)-ell(a) modulo 3^G.                   (3)

Its price is W(a)+|x|W(v_1)+|y|W(v_2).
[[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|A bounded whole binary basis]]
pays the base and both directions unconditionally: W(a)<=1+nR/2,
W(v_i)<=(n+1)R/2, and at least one basis direction has a ternary-unit
ell-value. The argument uses integer size reduction of the exact full
binary flag. It does not require directions at the smaller homogeneous
mean-height scale.

For U=W(v_1), V=W(v_2), put M=3^G and let lambda be the shortest
Euclidean length in

    diag(U,V){(x,y):x ell(v_1)+y ell(v_2)=0 modulo M}.

Define eta=max(0,log2(sqrt(MUV)/lambda)). The complete original-source
gain is at least

    T-log2 R-alpha G/2-eta-log2(2n+3).

Before the shape loss, L11702 gives the exact lower bound

    T-log2 R-alpha G/2
      >=(2-alpha)r^2/4+(37/2-9alpha)r
        +floor(sqrt(r+1))+18-9alpha.                  (3a)

Thus a cofinal pair selection with eta=o(r^2) would suffice. More generally
any fixed quadratic bound strictly below (2-alpha)r^2/4 suffices.
This would exclude the nonlinear grammar, without proving the stronger
price requested by L11699. The missing input is now the shape of a
suitable selected pair, or a direct price for its specified affine target.
A determinant alone does not supply it.

The [[theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/_index|exact finite certificates]]
select size-reduced triangular-basis pairs at r=1,2,4,8,16,24, each with
actual shape loss at most two bits. Their complete primitive gain lower
bounds are 13,20,41,61,130,213 bits, on the same 17264-bit original source.
They do not pay that source's height or prove a cofinal estimate.

Shortness alone cannot replace selection.
[[theory/g1_tower/L11703_short_pair_shape_obstruction/_index|L11703]]
constructs independent short pairs with identical ternary-unit images.
Their shape loss is at least alpha G/2-2, with positive quadratic leading
coefficient alpha/4. This rules out a uniform good-shape assertion for
every short pair. It does not refute a pair from the canonical triangular
basis or a construction that prices only the actual target.

A second repair avoids the large prescribed ternary refund. Let Lambda
be the full binary coefficient lattice, with no fixed head, and set

    C_r=n(m+18)-alpha*n(3m+n+50)/6.

It would suffice, cofinally, to find a in Lambda such that

    ell(a) is not zero modulo 3^G,
    log2 W(a)<=C_r+o(r^2).                            (4)

The simpler condition ell(a) prime to three also suffices. Indeed
v3(Araw)>=G>v3(Braw), so complete primitive division gives 3|A and
3 not dividing B. The head need not be a unit: removing binary content
subtracts the same number of bits from precision and logarithmic height.
Using the full denominator, the guaranteed margin is at least

    E-alpha(H+16)-log2 W(a)
       >=((27-17alpha)/6)r^2-o(r^2).

The coefficient is positive because 2^27>3^17. Both residuals and all
outside common factors are paid as in
[[theory/g1_tower/L11696_modular_source_image/_index|the original modular construction]].
Its homogeneous short-vector theorem does not imply (4): it supplies
neither the indicated residue nor avoidance of the integer-source zero.
Statement (4) remains an open useful-vector selection estimate.

Four [[theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/_index|retained homogeneous vectors]]
at r=4,8,12,16 pass the weaker guard with head zero and no ternary
content refund. Their full-price integer gain lower bounds are
28,83,154,235 bits at one unchanged 5260-bit source. The binary
content refunds 31,42,55,68 are subtracted from both precision and
height. These finite constructions do not establish (4) cofinally.

## Moving the numerator cutoff repairs the guard but can lose its price

There is another exact way to obtain a ternary nonroot. Keep a nonzero Q
and replace P_m=[QF]_(<=m) by P_M=[QF]_(<=M), for m<=M<=m+n.
Every added evaluated coefficient already has binary order at least E.
The original endpoint and source stay unchanged, so all these cutoffs
preserve the same binary precision before whole primitive division.

For each nonzero coefficient a_j, the last summand of its P_M column
has strictly greatest ternary denominator. Its denominator order is

    h_j+c_(M-j)+17M-v3(a_j).

If the maximum among these orders is unique, that column cannot cancel.
It gives v3(P_M)<v3(3^16 Q), hence the desired primitive guard. As M
increases, strict convexity of c makes every pairwise difference between
a smaller-index column and a larger-index column strictly increase.
The maximizing indices can only move downward. Each tied maximum
consumes at least one such index change, so there are at most n tied
cutoffs among m,...,m+n. At least one cutoff therefore supplies the guard.

The price is still due. Its common exponent is
H_M=max_j[h_j+c_(M-j)+17M], which can grow by a quadratic amount.
The retained short unguarded vectors at r=4,8,16 first acquire the guard
at shifts 4,7,13. Before those shifts the added convolution coefficients
vanish exactly. At the first guarded cutoff, the fully paid certified
primitive margins are about -182.42,-373.66,-943.58 bits, respectively. The
[[theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/_index|replay]]
uses the retained coefficients, one unchanged source, all denominators
and both residuals. Thus existence of a guarded cutoff does not provide
a useful cutoff. A repair would have to bound the first useful cutoff
and its actual denominator together; no such cofinal bound is proved.

Neither construction acquires arbitrary actual-H1 complete carries.
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/_index|homogeneous-contact alternative]]
replaces the specified affine phase by a last-minimum price. Its exact
Padé-cut content is proved, including the full line's integer nonroot
guard, but the useful height remains open. The
[[theory/g1_tower/L11705_fixed_source_profile_twin/_index|fixed-source valuation twin]]
shows why a generic price theorem based only on the two valuation
profiles and real positivity cannot supply either native construction.
The canonical pair problem retains its actual coefficient units and is
not refuted by that twin.
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/_index|native profile tests]]
show why the two valuation profiles must remain separate. Bounded
grouping repairs clock convexity under exactly linear depths and
bounded gaps, while leaving carry valuations and the useful price due.
The negative-toll cycles, quinary native chart, and the zero at u_0=7
remain outside any claimed exclusion. The only binary theorem here uses
the stated strict convexity profile; the positive ternary comparisons
enter in the conditional original-source gains, with ordinary integer
nonvanishing still supplied by the stated guard.
