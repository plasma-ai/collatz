---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/source_modules
desc: "Complete ternary and cyclic source-module counterexamples isolate the missing ordinary selection of signed integer return corrections."
tags: []
sources: []
created: 2026-10-28T23:49:45Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/source_modules

***

Target: L526 through the whole-source pole-five consumer in
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/pole_five|the pole-five conditional consumer]]. These are author arguments and exact finite tests,
not independent verification or a K claim. The source-to-literal-cone
supplier and independent nonbinary coverage remain open.

## Whole argument and the link under attack

Choose a globally least nontrivial positive ordinary cycle in primitive
rank (A-K, exits). Its full source has D=2^A-3^K>0, A<2K,
W_i=2^B_i, C_i=W_i*x_i, and (Y-3)C=W, with every x_i a positive
odd integer and Y^K=2^A. If its word is binary, the pole-five data

    E=2^(A-K)-1, H=sum_j 2^(-j-1)Y^jW,
    Z=2(5-Y)H, Q=4EC-6H

are positive integers, (Y-3)Q=Z, and (YZ)_j>4Z_j at some phase.
[GAP 16] An admitted literal decomposition of Z would therefore contain
a nonbinary word with strictly smaller original primitive rank. If the least
source is nonbinary, [GAP 15] still needs an ordinary strict operation.
These two gaps would close L526. The unrestricted ordinary strict-rank
supplier is target-equivalent; the binary cone restriction has unknown
strict strength and no independently confirmed K classification.

The present attempt asks whether geometric rounding, followed by a linear
construction from all rotations of the same source, can supply GAP 16.
Both are tested at their entire stated scope. The final repair keeps a
signed return correction in addition to source rotations. It does not
supply the missing ordinary selection.

## Constructive geometric rounding, before arithmetic

For a binary source write r_i=2H_i/(EW_i)-1>0. At an old one and an old
two respectively, the pole-five ratio is

    (YZ)_i/Z_i=2(4+3r_i)/(1+3r_i),
    (YZ)_i/Z_i=4(1+3r_i/2)/(1+3r_i).

Consequently 2Z_i<(YZ)_i<8Z_i at every phase, seam included. More
generally, for M>=1 the rational cone of literal words on {1,...,M}
with fixed K,A is exactly the cone of rational vectors satisfying
z>=0, 2z_i<=(Yz)_i<=2^M z_i.
The zero vector is immediate; a nonzero vector in this cone has every
coordinate positive by the cyclic lower bound.

Here is a constructive proof of the inclusion that matters. Normalize
z_0=1 and put b_i=floor(log_2 z_i), theta_i=z_i/2^b_i-1, with
b_0=0,theta_0=0,b_K=A,theta_K=0. For U uniform on (0,1), set

    B_i(U)=b_i+1_(U<theta_i).

Then E[2^B_i]=z_i. The adjacent b difference lies between1 andM.
When it is1 the lower ratio bound gives theta_next>=theta_i, so no
rounded difference becomes0. When it isM the upper ratio bound gives
theta_next<=theta_i, so none becomesM+1. All other differences are
already in {1,...,M}. The sorted thresholds give at mostK literal
words and rational nonnegative coefficients. If the unnormalized z has
integer coordinates, these coefficients are dyadic rationals: each is a
difference of two numbers z_i/2^b_i. The reverse cone inclusion is linear.

This proves a literal ternary decomposition of every pole-five shadow
without admission. It does not distribute the full divisor to components.
For e=112222, native c=59, D=295,G=5, one has

    Z=(21,132,444,1008,2496,6912).

Its canonical decomposition has words and coefficients

    321121:6, 321112:3/4, 312112:15/4,
    311212:3/2, 221212:6, 221122:3.

Only the last word pays G. Among all admitted ternary words of these
counts there are exactly18, and every one obeys T_2<=16T_0.
The shadow violates this inequality by108. Thus even arbitrary ternary
couplings fail, not just this canonical coupling or a small prefix box.

Four complete native tests fail. All source words and full rational duals
are retained with the executable evidence.

| K,A,G | all admitted ternary words | result |
| --- | ---: | --- |
| 6,10,5 | 18 | separated |
| 12,20,295 | 132 | separated |
| 18,30,91595 | 126 | separated |
| 21,34,200063 | 483 | separated |

Each is repaired by a positive mixture of admitted words on {1,2,3,4}
with at most one4 per component. An additional primitive native source
at (24,40,517135), forcing1580017, also has such a certified mixture.
This is an adversarial larger instance of the repair, not a bound on all
sources or a claim that one exponent-four jump always suffices. No target
maximum conclusion is inferred from these mixtures.

Independent rounding is also arithmetically rigid. If two admitted words
differ in just one internal prefix by a nonzero integer t, their numerator
difference is a signed unit times 2^|t|-1 modulo G. Since G is coprime
to six, G must divide 2^|t|-1. For G>1 a unit prefix flip can never
connect two admitted words. Coupled changes are necessary; individual
closing residues cannot be repaired independently.

## A source-module supplier and its complete failure

Let R=Z[1/6] and let M_R(W) be the R-span of W,YW,...,Y^(K-1)W.
A literal T in this module automatically inherits ordinary admission.
Indeed if T=P(Y)W then its cofactor is P(Y)C in R^K. The same
cofactor is c(Y-3)^(-1)T, whose denominator divides D. Since D is
coprime to six, every coordinate is integral. Dividing a target cofactor coordinate by its
literal power of two gives only a dyadic denominator, while the rotated
closed target has denominator dividing the odd D. Thus the actual target
states are integers too, and odd because their rotated numerators and c
are odd. This uses the actual integral source at forcing c; a paid filtered cofactor alone is insufficient.

It is therefore natural to seek the pole-five mixture using literal vectors
in M_R(W). This entire supplier is false on the following primitive native
source, not merely in a fixed alphabet or prefix box:

    e=(2,1,2,1,2,2,2,2,2,2,2,2,2,2,1,1,2,1,1,1,1),
    K=21,A=34,D=6719515981,G=200063,c=33587.

Put p=217463 and a=95837. Exact modular identities are

    a^K=2^A mod p,
    sum_i a^(K-1-i) W_i=0 mod p.

The resulting functional annihilates every twisted rotation of W, and
hence all of M_R(W), since p is coprime to six. Every literal member
also pays G. A complete join over ALL positive same-count words satisfying
both residues returns exactly21 words: the source's rotations. Thus the
entire literal module cone is binary and cannot contain Z. The join uses
3640210 half-words and covers all binomial(33,20) complete words; no
upper exponent, prefix radius, or rank restriction is imposed.

This is a complete counterexample to a proposed uniform native source-module
supplier. It does not refute the ordinary-only supplier: this source is
native c>1. Nor does it forbid an ordinary-specific use of the source.

## Denominator localization repairs one failure, but not the next

The ring R was unnecessarily narrow for an ordinary source. If every
coefficient of P has denominator coprime to D, then P(Y)C has a
common denominator coprime to D, while its literal fixed-point denominator
divides D. The same intersection argument makes it integral. Thus one may
work over

    R_D={a/b in Q: gcd(b,D)=1}.

At the21-letter source, the one-four mixture above has explicit coefficient
vectors in M_(R_D)(W). The replay checks every identity T=P(Y)W and
the identical source-paid cofactor, every denominator against the full D,
and that some coefficients really use the extra factor217463. Localization
repairs this finite source-module failure without dropping ordinary admission.

It still does not give a uniform supplier. Consider

    e=(2,2,1,2,2,1,2,2,2,2,1,2,2,1,2,2,1,1),
    K=18,A=30,D=686321335,G=91595,c=7493.

Associate a vector v with
P_v(X)=sum_i v_i X^(K-1-i). The monic polynomial

    q(X)=X^6+32X^3+1024

exactly divides P_W and X^18-2^30, so it divides the polynomial of
every rational linear combination of source rotations. If such a vector
is literal, its polynomial has integer coefficients. Monic division then
makes divisibility by q hold over Z, regardless of denominators used in
its rational source representation.

Take p=2147483647 and a=1900291696, an exact root of q modulo p.
Every literal vector in this rational span pays the corresponding spectral
zero. Impose also its full native admission G. A complete join over all
positive same-count words returns54 candidates, using587860 half-words
and covering all binomial(29,17) complete words. Every candidate obeys

    T_7 >= 2048 T_0.

But Z_0=32571, Z_7=51867648, and

    2048Z_0-Z_7=14837760 > 0.

This separates Z from the FULL cone of admitted literal vectors in the
rational cyclic span. In particular neither R nor R_D coefficients can
supply it, even with arbitrary exponents. The54-word outer set and simple
facet suffice for this conclusion; no numerical rank computation is needed
by the retained replay. The polynomial evaluates to q(3)=2617, a genuine
factor of G, so discarding its full closing contribution is not a repair.

The earlier one-four admitted mixture for this same source remains valid.
Its support must leave the rational source span. Thus this failure decides
between pure linear combinations of source rotations and a construction
with additional return corrections; it does not refute the full literal
cone supplier.

## Affine-return repair and its exact remaining gap

For an arbitrary integer vector v, define

    pi(v)=sum_i 3^(K-1-i)v_i mod D.

The kernel of pi is (Y-3)Z^K. If pi(v)=0, take
U_0=pi_integer(v)/D and then U_next=3U_i+v_i; this gives integral
coordinates and the exact twisted seam. Conversely pi((Y-3)U) is a
multiple of D. The map pi is onto because its last coefficient is1.
Consequently, with G=gcd(D,rho(W)),

    T in ZW+(Y-3)Z^K  iff  G divides rho(T).       (A1)

For an admitted target choose a solving a*rho(W)=rho(T) modulo D
and set U=(Y-3)^(-1)(T-aW). Then

    T=aW+(Y-3)U,
    C_target=aC+cU.                              (A2)

The signed vector U is integral, the full seam closes, and positivity of
C_target follows from T>0,c>0,D>0 and the positive inverse. The
18-letter one-four mixture has these exact source-derived normal forms
component by component. This is a first-tested repair of the cyclic-span
restriction. It adds no uncontrolled forcing and does not clear a missing
ordinary denominator.

[AFFINE SELECTION GAP] Formula(A1) characterizes admission; it does not
select a literal T or a positive mixture. The constructive normal forms
above are calculated AFTER the target words have paid G. At an ordinary
source G=D, one may take a=0, and the module becomes just
(Y-3)Z^K. Thus its abstract equality by itself forgets the original
binary source and supplies no new zero-residue path. A source-conditioned
construction of U, with literal positive exponents and the pole-five
mixture identity, remains the exact unproved link of GAP16.

The next credible construction is a coupled integer return correction that
uses all actual source rows while selecting the target prefixes, rather
than projecting targets into the old cyclic span. The displayed18-letter
normal forms are its first test. A finite exhaustive join, even successful,
is not the required uniform source implication. The nonbinary ordinary
supplier in GAP15 remains independent and unproved.

## Controls, consequence and evidence

All new negative tests use actual positive primitive native binary sources
with c>1, complete divisors and no censored cyclic seam. They make no
ordinary countercycle or exclusion claim. The conditional integrality lemmas
use the actual source being integral and the target's entire D. Pole-five
escape still depends on positive multiplier-three binary counts; the native
3x-1 and5x+1 controls, negative3x+1 cycles and positive base are replayed
with their actual signs and multipliers. No mixture component is assigned
its source's maximum rank.

The moved decision is substantial within this route: the whole literal
source-rotation-module supplier is false, and its denominator-localized
repair is also insufficient at a complete primitive source. A viable
construction must use more than old cyclic source span. The full admitted
cone survives both tests through literal mixtures with signed return
corrections; its ordinary source-forced supply is still open.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/_index|portable exact replay]] reconstructs both
unrestricted residue joins, the complete ternary tests, all positive mixtures,
localized coefficient identities, signed return corrections and native controls.
It uses exact integers and fractions and no optimizer, CAS or compiler.
L10816 records the complete admitted rational-span counterexample. These
computational results have author standing only.
