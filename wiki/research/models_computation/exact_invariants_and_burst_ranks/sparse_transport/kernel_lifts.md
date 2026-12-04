---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts
title: "Native contact kernels: endpoint trapping and saturation prices"
desc: "A stronger conditional consumer, exact failures of index-based prices, and aligned native projections leave uniform coefficient and residual bounds open."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Native contact kernels: endpoint trapping and saturation prices

***

The target is convergence of every positive integer through exact positive
transport. This construction addresses the balanced-pair supplier in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|the complete arithmetic transport sketch]].
It retains one original n, R=n+1, companion m=(3n+11)/4, both literal
valuation guards, and the positive atom 4/R^2. The full positive residual
remains a separate unestimated term. All held propositions below are complete
author arguments at tier 0; no all-height extinction theorem is claimed.

## The argument and its open inputs

Set A=3^40, B=2^63, M=A-B, d=3^19 and rho=A/B. The actual balanced
endpoints satisfy

    B Y_(s+1)=A Y_s+Md epsilon_s,   Y_s positive integers,
    epsilon_s in {0,1},            Y_(t+i)+d<=rho^i(Y_t+d).

For one fixed starting time t let E_w^(D) have entries epsilon_(t+i+j),
0<=j<w, 0<=i<=D, and put Lambda=ker_Z E. For c in Lambda,

    B^w divides Z_t(c)=sum_i c_i Y_(t+i),
    |Z_t(c)|<=||c||_1 rho^D(Y_t+d).                         (1)

The following links give a complete conditional route.

1. Supply, at every sufficiently large w, an integer rational-kernel span
   with maximum l1 norm H_w and some terminal degree D_w>=w satisfying
   H_w rho^D_w(Y_t+d)<B^w. **Open.** A sufficient quantitative interface is
   D_w<=c w and H_w<=C(n)2^(kappa w), with kappa<63-c log2(rho).
   The same n and t must serve all widths.
2. Equation (1) traps the actual endpoint row in the rowspace of E.
   [[theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping/_index|L8090 proves that this all-width trapping is impossible on an infinite positive native path]].
   Thus the supplied bound would establish restricted pair extinction.
3. [[theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_index|L8092 converts pointwise finite simple stopping into sublinear squared stopped occupation without a first-moment assumption]].
   This pays internal occupation conditional on the extinction in step 2.
4. Estimate the full positive occupation after every actual exit, including
   untouched sources, resets and unequal-time mergers. **Open.** This is the
   full residual obligation in the complete transport sketch. Neither a cheap
   restricted kernel nor the first three steps supplies this estimate.

In step 2 the endpoint row is essential. If
Delta_r=det(Y_(t+i+j))_(0<=i,j<r), then

    det([Y_t,...,Y_(t+w); E_w^(w)])
        =(B/(Md))^w Delta_(w+1).

Rowspace membership at any D>=w forces this determinant to vanish.
The first-failure determinant identity in L8090 shows that eventual vanishing
of the leading determinants produces one persistent rational recurrence.
The binary digits are then eventually periodic. Ordinary integrality and
positive Y exclude that periodic tail. This consumer permits D>=w; it does
not require a degree floor of 3w or the deletion of the endpoint row.

## Why a determinant root does not price the last direction

[[theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy/_index|L8088 gives an explicit binary Hankel counterfamily to a polynomial times determinant-root full-span estimate]].
Repeat the length-w block with polynomial b(X)=1+X+X^3, take even w,
k=w/2 and D=3w, and flip digit s=D+w-k. The last k coordinates of
the integer kernel project onto

    Lambda_k={v: deg v<k, v=0 in Z[X]/(b,X^w-1)}.

For alpha the real root of b, the exact index is
D_w=|Norm(alpha^w-1)|. With R^2=1/|alpha|, D_w^(1/k) stays bounded,
but every full rational span contains a vector of norm at least
(1/2)R^(2(w-k+1)/3). An index controls a product of directional costs;
it cannot be allocated evenly without proof. This exponential lower bound
does **not** refute the much larger exponent allowed in step 1, and no
infinite positive integer realization is asserted.

There is a substantive repair for words with a unit first discrepancy.
If q is the first index with epsilon_(q+p)!=epsilon_q and
w-1<=q<=D-p, shifted copies of X^p-1 form a matrix J for which EJ
is anti-triangular with unit anti-diagonal.
[[theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift/_index|L8089 constructs an integral projector whose columns generate the entire saturated kernel with mass at most 1+w*2^w]].
All later digits may vary arbitrarily. The same repeated prefix already
gives the native detector B^q|(Y_(t+p)-Y_t)>0. This repair has an exact
class of application; arbitrary native codes need not supply those prefixes.

## Native detecting projections and their missing saturation

Take a source-zero integer filter f, of degree p, whose first nonzero digit
convolution is delta_f at q>=w-1. Let D=q+p and let J have columns
X^(q-w+1+i)f for 0<=i<w. Writing T=EJ gives

    det T=+/-delta_f^w,
    P=det(T)I-J adj(T)E,
    EP=0,                 Z_t(P_i)=det(T)Y_(t+i)!=0.        (2)

The columns span the rational kernel and explicitly detect the actual source.
Native integrality forces B|delta_f. Dividing each column by its content
preserves detection, but may leave a proper sublattice Gamma of Lambda.
[[theory/models_computation/sparse_transport/L8091_aligned_projection_localization/_index|L8091 proves the source-image obstruction and the aligned two-filter repair]].
If G_Gamma is the positive generator of Z_t(Gamma), every detecting
integer combination in Gamma satisfies

    ||c||_1 >= G_Gamma/max_(0<=i<=D) Y_(t+i).               (3)

This is a lower bound on all such combinations, independent of lattice
reduction. With Lambda_0=Lambda intersect ker Z_t, the lost index splits as

    [Lambda:Gamma]
      =[Lambda_0:Gamma intersect Lambda_0] G_Gamma/G_Lambda.

The complete fixed-source tests at w=8,D=24 give the following values.
An attained norm is an upper bound, not a minimum certified by reduction.

| Original code | Bitlength of floor(G_Gamma/max Y) | Attained detector mass bitlength in Gamma | Attained detector mass bitlength in Lambda |
| --- | --- | --- | --- |
| random | 5340 | 8969 | 3 |
| thue_morse | 14120 | 17934 | 2 |
| runs | 17048 | 20929 | 2 |
| negative_2_3 | 10937 | 14627 | 2 |

On the runs original, every detecting combination in Gamma has mass at
least 2^17047 while the full saturated kernel has a detector of mass below
four. Primitive normalization and integer combinations alone cannot recover
that detector. This failure concerns the presentation of the kernel, not an
eventual bound with an arbitrary fixed-source constant C(n).

## Two aligned filters localize the remaining index

Choose a second source-zero filter g whose first digit discrepancy occurs
at the same q, and use f together with f+g or f-g, choosing a nonzero
second discrepancy. For the sum Gamma of their primitive-column lattices,

    h^w Lambda subset Gamma subset Lambda,
    h=gcd(delta_f,delta_g).                                (4)

Each raw projector acts as its determinant on Lambda, so Bezout on the
two determinants proves (4). If g first fails at q_g>=q, the shift
X^(q_g-q)g aligns it. The paid terminal degree is

    D=q+max(deg f,deg g+q_g-q).                             (5)

When h=2^a, exact dyadic saturation reaches Lambda in at most aw full
steps. At each step, modulo-two row dependencies give integral half-rows;
no odd-prime saturation is needed. The eleven completed tests preserve one
original through all widths and obtain h=2^63 or 2^64. Every final index
in the independently constructed saturated kernel is one.

| Original and width | D | Extra shift of g | Initial full-span mass bitlength | Dyadic index bits removed | Final full-span mass bitlength |
| --- | --- | --- | --- | --- | --- |
| mixed periods, 4 | 12 | 0 | 255 | 822 | 3 |
| mixed periods, 6 | 28 | 10 | 381 | 4536 | 3 |
| random, 8 | 24 | 0 | 443 | 4917 | 3 |
| thue_morse, 8 | 24 | 1 | 506 | 6168 | 4 |
| runs, 8 | 24 | 1 | 506 | 6927 | 4 |

The mixed-period width-six construction exceeds D<=4w. At width eight
the tested seed selection supplies no eligible nonroot filter. These cases
are retained; they are not replaced by new originals. Every finite
source-adjusted affordability margin remains nonpositive.

For a rank-r basis of maximum mass H_i, one full saturation step gives
H_(i+1)<=max(1,(r+1)/2)H_i. Iterating this general envelope costs an
exponent of order a w log w. That is too large for step 1. Nor does the
amount of index removed imply a norm saving: for a saturated lattice with
basis b_1,...,b_r, the primitive vectors
b_1,b_1+2^m b_2,b_3,...,b_r generate an index-2^m sublattice for any m,
while saturation returns the same lattice and the same intrinsic prices.

The live repair therefore has three precise unpaid inputs: eventual native
filter supply with controlled common discrepancy; a bounded aligned degree
D<=c w; and a bound on the individual independent direction prices through
this explicit saturation. Alternatively, one affordable detecting output
would suffice at unbounded widths. Generic index averaging is false, and the
general coefficient envelope is insufficient. The finite successful
saturations provide the concrete object on which to seek a native bound;
they do not provide that bound.

## A fixed coefficient threshold is also insufficient

A further shortcut would assert a nonzero mass-<B contact relation for every
binary prefix with D<=4w. For a fixed H there are at most (8w+3)^H
integer coefficient vectors of mass at most H: encode each by H signed
coordinate units, including zero units. For a nonzero vector, each successive
contact fixes at most one choice of its fresh top-index binary digit. Hence

    P(some such vector has w contacts)<=(8w+3)^H 2^-w.

Take H=B-1 and w=2^70. Since 8w+3<2^74 and 74H+1<w, this probability,
even after adding 2^-w, is below one. The added term excludes words of
rational recurrence order at most 2w: two such length-5w words agreeing
on their first 4w digits agree everywhere, by their product recurrence.
There are at most 2^(4w) such words. Thus high rational complexity and
absence of every mass-<B relation can coexist. This refutes the universal
binary shortcut; it does not produce an infinite native integer orbit.

## Positive assembly, controls and evidence

L8092 shows why a finite first moment of stopping is an optional stronger
input. For a tail T of a summable source on simple stopped paths,

    ||U_N(T)||_infty<=sum_T a_y,
    ||U_N(T)||_1<=N sum_T a_y,
    ||U_N(T)||_2<=sqrt(N) sum_T a_y.

Finite-source approximation proves sublinear squared occupation when each
path stops, even if total stopped occupation is in neither ell1 nor ell2.
The exact inequality w_N(a)<=U_N+w_N(b) then retains all actual exits b.
An infinite internal ray has b=0 but energy at least a_y^2 N, so the exit
estimate alone still fails. The 3x-1 burst cycles through 5 and 17,41 and
the 5x+1 cycles through 13 and 17,27 retain quadratic energy. The generic
lattice lemmas do not exclude these controls; the unavailable supplier must
use the literal positive 3,+1 endpoint recurrence.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact evidence replays all original integers, companions, guards, endpoint determinants, projection lattices, saturation divisions and control energies]].
Every exact input needed for these checks is in the corpus. Finite tests,
including the small final saturated bases, neither prove the native
all-width coefficient rate nor estimate the full positive residual.
