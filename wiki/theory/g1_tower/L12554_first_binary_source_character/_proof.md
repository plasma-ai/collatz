---
name: theory/g1_tower/L12554_first_binary_source_character/_proof
title: The first nonzero binary layer of the full normal source image
desc: |
  Literal valuation, full-image filtration, finite determination and the complete escaped jet yield a stronger integer consumer while selection remains open.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# The first nonzero binary layer of the full normal source image

***

Use rho=2/3, N=2m-2, d=m-1 and
Lambda_m={A=P0+P1 X+P2 X^2 in Z[z,X]: deg P0<=m-1,
deg P1,P2<=m-2, A(z,F)=O(z^N)}. The full weighted l1 norm is
sum_(j,a)|P_(j,a)|rho^a. Its Euclidean analogue uses the sum of squares.
F has integer coefficients; the assertions labelled literal additionally
use the complete block representation stated below.

## Forced coefficient precision is stronger than bare contact

Let E_<(k) be the number of complete even letters at odd indices below k.
For a literal word,

    1+sum_(i<k)c_i=2^(E_<(k)),
    v2(c_k)=E_<(k) whenever c_k != 0.

For j=1,2 and k>=m, every term of [z^k]F^j contains a factor whose index is
at least ceil(m/2). Thus it is divisible by 2^e, where
e=E_<(ceil(m/2)). Every coefficient a_l=[z^l]A(z,F), l>=N, is divisible
by 2^e: its nonconstant indices l-a are at least m, and P0 has ended.
Consequently, on the original source,

    2^(N+e) divides I_A.                               (17)

This is a literal statement and is not asserted for the bounded digit control.
It holds for every integral normal form, with every coefficient included.

A sharper coefficientwise bound is

    D_m = min_(j=1,2; 0<=a<=m-2; a+k>=N)
                  (a+k+v2(f_j(k))).                  (18)

It is a lower bound for every source valuation. To certify a proposed finite
minimum D, it suffices to compute f_j(k) through k=D: all k>D have a+k>D
already. This avoids an unjustified infinite-tail truncation.

**False repair, with exact counterexamples:** the first coefficientwise
binary layer is always nonzero on the integral contact lattice. At half-clock
m=33, (18) is 78, while the image of the ENTIRE lattice has minimum valuation
83. At m=43 the respective values are 102 and 109. Hence every normal form
has a zero character at that first possible layer. These are full-lattice
statements, not failures of a chosen rational basis.

The excess of image precision over (18) can include cancellation between
different escaped coefficients. It is not a claim that every individual
a_l has that additional coefficientwise divisibility.

## Repair: use the first nonzero layer of the entire source image

For v=F(rho) in Z_2 define the linear map

    J_m(A)=3^(m-1) A(rho,v),
    k_m=min_(A in Lambda_m; J_m(A)!=0) v2(J_m(A)).

At an order where the image is nonzero, k_m is finite and

    chi_2,m(A)=2^(-k_m) J_m(A) mod 2                   (19)

is a nontrivial character of the entire integral lattice. On an actual source
v=-C, J_m=I_A is the original ordinary integer. The source C has not changed.
By (17)--(18), k_m>=D_m>=N+e.

The adjacent-pair argument in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain|the complete source chain]] proves that these nonzero-image orders
are cofinal whenever F is nonrational. It works for the fixed v=F(rho) as well
as for a rational source: two captured consecutive linear approximants have
their monomial cross determinant vanish at rho, so eventual capture would
force a single rational formal series. Thus H1 proves cofinal PRESENCE of
(19). This gives no price estimate.

The character is determined by finite full literal data. A prefix c_0,...,
c_(L-1) has omitted tail valuation at least L+E_<(L). Compute its value modulo
2^K for any K<=L+E_<(L). If the minimum valuation on a unimodular integral
basis is k<K, it is the exact infinite-source k_m, and all character values
are certified. For the nonliteral bounded digits only K<=L is used. For the
actual retained sources the same k is separately verified from the fixed C.

There is also a source-free coefficient formula for the same character. Put
k=k_m. Full contact and the source identity give, modulo two,

    chi_2,m(A) = 2^(-k) sum_(l=N..k) a_l 2^l 3^(k-l). (20)

The numerator is divisible by 2^k on the entire lattice. Its odd ternary
multiplier relative to J_m disappears modulo two. Formula (20) includes every
escaped coefficient that can contribute; retaining only a_N is insufficient.

## All twelve selected classes were constructed and priced

The test uses the same complete retained unit and primitive sources, the full
literal half-clock and unit-reset words, actual x0=27, and the captured
nonliteral source-three control. Every character is checked on a fresh whole
integral kernel. Every constructed representative has full coefficient
content one, all degree caps, and all N contact equations. No head coefficient,
denominator, or correction is omitted.

| source | m | D_m | k_m | selected binary weighted price, log2 | selected ternary price for the ternary character, log2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| half-clock | 33 | 78 | 83 | 4.912 | 4.912 |
| half-clock | 43 | 102 | 109 | 4.838 | 4.436 |
| unit resets | 33 | 71 | 73 | -1.637 | -1.945 |
| unit resets | 43 | 92 | 95 | -3.478 | -3.478 |
| retained unit | 33 | 69 | 70 | -3.677 | -3.177 |
| retained unit | 43 | 90 | 92 | -5.782 | -5.812 |
| retained primitive | 33 | 68 | 68 | -4.189 | -2.095 |
| retained primitive | 43 | 88 | 88 | -15.889 | -7.540 |
| actual x0=27 | 33 | 74 | 81 | 22.092 | 22.092 |
| actual x0=27 | 43 | 100 | 107 | 32.130 | 32.130 |
| nonliteral source three | 33 | 64 | 64 | 11.541 | 11.541 |
| nonliteral source three | 43 | 84 | 84 | 15.756 | 15.756 |

The primitive-source comparison is between the actual repaired ternary
character I/3 mod 3 and (19); its ordinary top head remains absent. The
improvement shows why an expensive particular ternary class cannot exclude a
source-specific repair. The binary class is not uniformly cheaper in these
tests, and none of the constructed prices is asserted optimal.

Exact binary dual witnesses were also constructed. If mu_2 is the selected
Euclidean minimum and delta_2 is the distance of its specified half-character
coset, the general character argument reproduced in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/selection_and_repairs|the selected-distance proof]] gives

    1/2 <= mu_2 delta_2 <= (r ln 2+2 ln 3)/pi.         (21)

The proof is the same two Gaussian estimates with the nontrivial real
character -1, so 1-2t<=R<=t and t>=1/3. Each retained primal of squared norm
p and dual of squared norm q certifies 1/(4p)<=delta_2^2<=q, by exact rational
pairing on the entire lattice. No optimal dual search is presumed.

## The improved ordinary integer consumer, and the remaining supplier

For any escaping A, the complete image valuation gives the stronger bound

    2^(k_m) <= |I_A| <= 3^(m-1) C^2 ||A||_w.         (22)

For a member of (19), the first inequality has its exact binary valuation.
This remains an ordinary integer argument for one unchanged positive C.
In the x0=27 controls, (22) requires logarithmic price at least 20.666 and
30.817 at m=33,43, close to the constructed 22.092 and 32.130. The very large
retained source integers give correspondingly weak finite lower bounds and
yield no contradiction.

Let sigma_2,m be the weighted l1 minimum in (19), and define

    R_m=2^(k_m)/(3^(m-1) sigma_2,m).                   (23)

An actual source has R_m<=C^2. A sufficient replacement supplier is:
**on an assumed actual H1 orbit, R_m is unbounded along nonzero-image orders.**
It would close L527 by (22). It is still target-equivalent by the consumer
and vacuity, not a weaker K. It is a potentially more permissive numerical
budget than insisting on bare 2^N precision, but it restricts to a particular
binary class. An expensive first binary class would not exclude a cheaper
escaping form at a higher valuation.

The constructed formal half-clock vectors give lower bounds for R_m with
logarithms 27.369 and 37.593. The bounded nonliteral control gives only 1.741
and 1.676, and its fixed source C=3 gives the rigorous all-order ceiling 9.
The latter is a scope control, not a literal H1 counterexample. Finite
half-clock realizers may grow with m and cannot supply the fixed C in (22).
Neither an unbounded sequence in (23) nor the original Q2-ESC is proved.

The statement is author-recorded; [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]] checks the finite witnesses.
