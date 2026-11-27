---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice
desc: |
  Fixed three-phase tape exclusion through aligned coefficient elimination:
  positive volume saving and a first-jet bound, with a short-vector
  multiplicity estimate still missing.
tags: []
sources: []
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice

***

## Target and complete conditional argument

The target is to exclude one positive integer bank realizing every g=1
reset on `d_j=1+ceil(j/3)`. It remains open. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|three-phase Hankel framework]]
places this fixed tape inside the larger L527 problem, whose all-H1
selection link is separate.

The following sketch uses one fixed bank M throughout:

1. Full tape realization implies M=rho in Q_2, with original seed x=2M-1.
   [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 proves this implication and exact nonvanishing of its Hankel determinants]].
2. At order n=7b, align shifted primitive polynomials to a common value
   valuation V*. Their integer coefficient lattice is Lambda_n.
   [[theory/g1_tower/L3000_aligned_hankel_lattice/_index|L3000 proves ensemble nonvanishing and a positive cubic saving in mean volume]].
3. **Gap:** obtain a small spanning family, or produce one sufficiently
   short squarefree polynomial. Volume gives only an arbitrary first vector
   when full rank holds; full rank at all orders is also open.
4. [[theory/g1_tower/L3001_three_phase_first_jet/_index|L3001 bounds first-derivative loss by ell_n=89b^2+45b-4 for shifts 0,...,n]].
   A squarefree Q either has a nonzero integer value at M or has a nonzero
   first derivative there. The coefficient norm and fixed M bound that
   value in the reals, contradicting the dyadic divisibility if the margin
   per n is unbounded.
5. The missing squarefree supply is precisely
   [[theory/g1_tower/L3002_three_phase_squarefree_supplier/_index|L3002's open sufficient construction]].
   No equivalence or certified strict weakening of tape exclusion, L1467,
   or L527 is claimed.

All closed links here are author-recorded, tier 0. This is a conditional
argument with a live norm/multiplicity gap, not a tape-exclusion proof.

## What the original norm first test decides

Use the common normalization
`A_n=2^E 3^(n(n-1))D_(n,0)`, `E=sum_(i<n)phi(2i)`. Exact coefficients
give the following logarithms, displayed rounded:

| n | log2 of absolute leading coefficient | log2 coefficient 1-norm | triangle reference with K=1 |
| --- | --- | --- | --- |
| 7 | 196.9625 | 204.3191 | 210.4195 |
| 14 | 1298.8540 | 1314.4911 | 1339.1824 |
| 21 | 4030.7856 | 4055.4007 | 4103.9542 |

The last column is a normalization reference. The actual triangle bound
uses K=3+F_R(z), adding n log2(K); K<=12 is an elementary valid bound.
Dividing by full content subtracts the same logarithm from every column.
Since E=(2/9)n^3+(1/6)n^2+O(n), the candidate cubic leading scale is
`(2/9)log2(3)n^3`. These finite comparisons do not prove that scale.

Two exact missing inputs remain if one seeks to turn a negative estimate
into a refutation of the original supplier:

- A lower bound `log2|det(q^phi(i+j))|>=E log2(q)-o(n^3)` on relevant
  nonzero orders. Gaussian normalization gives the block Toeplitz matrix
  `K_ij=q^(-(i-j)^2/6+c_(i+j)-(c_(2i)+c_(2j))/2)`. A numerical
  indefinite symbol scan does not prove the required finite-section bound
  or partial indices.
- An all-order upper bound on full odd content, including specialization
  surplus. A q-adic Smith computation at finitely many orders, or a sampled
  value gcd, does not provide it.

The simplest residual-positivity shortcut is false. After removal of q
and all cyclotomic factors, the homogeneous determinant at n=14 has
residual degree 86 with coefficients -3,-9,-20,-9 at the first four
positions. At n=21 its residual has 100 negative and 224 positive
coefficients. At orders 2 and 3 the homogeneous determinants are
identically zero, outside the relevant n=7b range.

A resonance-only restriction on specialization surplus is also false:

    v_29(content A_49)=8>e_7(49)=7,
    Phi_7(3,2)=29*71,        2^21=17 mod29.

The [retained evidence](../../../../theory/g1_tower/L3000_aligned_hankel_lattice/evidence/_index.md)
computes all coefficients modulo 29^9 from 50 determinant values modulo
29^10, accounting for v_29(49!)=1. The constant coefficient of D_49,
divided by 29^8, is 16 modulo 29; the A-to-D normalization is a 29-adic
unit. This establishes exact content, not merely a value gcd.

[[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466's negative expression remains a lower estimate]],
not an upper bound on the actual primitive margin. Neither these finite
tests nor any optimized shifted triangle estimate disproves
[[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467's original supplier]].

## Aligned elimination and its precise obstruction

Alignment is essential: reducing unaligned coefficient rows can reduce
their heights while bringing evaluations down to the smallest input
valuation. For shifts `-n/7,...,6n/7`, exact aligned reductions at
n=7,14,21,28 have common margins 62,295,750,1473. Their largest row
heights exceed log2(covolume)/(n+1) by only about 2.15,2.75,3.29,3.54
bits. This favorable finite shape is not an all-order theorem.

For shifts 0,...,n, L3000 proves a mean-volume saving with coefficient
delta approximately 0.006488512 using only a lower q-power content bound.
There is no need to conjecture an arithmetic-surplus upper estimate for
this result. However a generic congruence lattice can have arbitrarily
short polynomials all vanishing at a fixed positive integer. Its volume
alone cannot supply a small nonvanishing vector.

L3001 repairs part of this problem with an exact derivative valuation.
Every one of the 119 finite reduced output polynomials is squarefree,
certified modulo 101 or 103 with degree preserved. If this property can
be supplied at the cubic volume scale on a cofinal sequence, the
quadratic derivative loss leaves a contradiction at the same integer M.
No such cofinal supply is proved.

The attempted derivative-closure shortcut is false even finitely. Let R
be an integer lattice basis, R' its rowwise polynomial derivative, and
C=R'R^(-1). The minimal exponent making C integral over Z_2 is:

| n | pointwise derivative loss | derivative lattice-closure exponent | extra Taylor-box index exponent |
| --- | --- | --- | --- |
| 7 | 120 | 174 | 396 |
| 14 | 407 | 1205 | 6174 |
| 21 | 856 | 3826 | 29617 |
| 28 | 1467 | 8606 | 90800 |

For the last column, let W_k be the minimum kth Hasse-derivative valuation
at rho over a basis. Translation by rho is unimodular over Z_2; the
coefficient lattice lies in the Taylor box with divisibilities 2^W_k,
but has additional index exponent `v2(det R)-sum_k W_k`. Replacing it by
that box discards constraints needed for the closure problem. These
figures prove finite failures of closure at the pointwise loss, not a
general asymptotic lower rate.

The [squarefree-generator countermodel](../../../../theory/g1_tower/L3001_three_phase_first_jet/_proof.md)
also has full rank, a tiny mean volume, exact nonzero values at a positive
integer, and a quadratic first-jet loss. Yet all short vectors have a
double zero there. Thus a successful continuation must use the particular
three-phase lattice to avoid repeated roots, or bound its largest
successive minimum. The suggested next test is a structural account of
these extra Taylor constraints; its first exact index and derivative-action
tests are the table above.

## Other tested mechanisms and their scope

The bilateral completion `Theta(z)=sum_(j in Z)z^j q^(-phi(j))` converges
both in R and Q_2. The exact identities

    phi(j+3)=phi(j)+j+3,       phi(-j-3)=phi(j),
    Theta(qz)=z^3 Theta(z),    F(qz)=z^3 F(z)+1+z+z^2

hold separately at both places. Completing the series alone therefore
does not select the dyadic value or identify it with the real one.

The three-point decomposition into Tschakaloff functions and the printed
windows of [[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev Theorem 1.1]]
and [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Vaananen--Wallisser's SATZ]]
provide comparisons, not premises of L3000 or L3001. The root-of-unity
merging mechanism described in Rochev section 3.3, Remark 3.1 motivates
a specific rank-cost model over s=q^(1/3). Its points are alpha, zeta
alpha, zeta^2 alpha with alpha=z/s; the particular phase count drops
from three to one when the cyclotomic order is divisible by three.

In that model set

```
C_r=pi^(-2)sum_(k>=1)[k+r ceil(k/2)]^(-2),
C_merge=C_1/4+3C_3/4,
window=(2/3+7/54)/(2/3-3/32-C_merge).
```

Numerically the window is about 1.45396. A rigorous loose comparison
suffices: `C_r<=1/(6(1+r/2)^2)` gives `C_merge<=26/675` and
`window<=17200/11543<3/2<log2(3)`. This model fails to cover the
required parameter. It is not a new source theorem, a proved optimal
bound on all phase-sensitive determinants, or a prohibition of another
elimination. The original direct signed-kernel and phase-grouping failures
retain only the scopes stated on the three-phase Hankel page.

## Controls and remaining distance

For q=A/2, z=4/A, A=3,5, and offset eta, the chart is
`x=(2M-eta)/(A-2)` and the reset is
`2^(d_(j+1)+1)M_(j+1)=A^d_j M_j+eta`. At A=5 retain the congruence
`2M=eta mod3`; sign reversal sends M to -M in the polynomial sequence.
The A=5 order-14 aligned test has margin -248, compared with +295 for
A=3; its analytic volume delta is negative. Negative offset at order 7
preserves the tested norms and valuations. These statements leave positive
control cycles and L1451's seed-7 zero intact.

The fixed-norm approach still lacks real determinant and full-content
asymptotics. Coefficient elimination has instead proved a volume saving
and first-jet control, but stops at the special-lattice multiplicity
estimate or largest-minimum bound. The finite squarefree tests make that
next question concrete; the generic countermodels explain what additional
structure its proof must use. Even a solution of this fixed tape would
leave the all-H1 selection required for L527 open.
