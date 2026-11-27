---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/joint_interpolation
title: "Joint source interpolation and its degree restriction"
desc: "Weighted Newton interpolation has exactly the full source-congruence image at sufficient degree; uniform price fails by spacing, and the paid low-degree supplier remains open."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T20:37:26Z
---

# Joint source interpolation and its degree restriction

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

The target is [[theory/g2_divergence/L4792_ordinary_binary_macro_exclusion/_index|GE_bin]]
as a necessary test for L528. A bank consists of K+1 actual cuts of one
positive ordinary normalized orbit b y'=a y+M e, with e in {0,1}.
Write F_i for the binary tail, A_i=a y_i, and x=b/a. All original powers,
past parameters, ordinary cores and terminal guards remain attached to
the same source. No collection of changing-parameter finite realizers
is substituted for that bank.

## The conditional joint consumer

Suppose a nonzero P(X,Y)=sum P_j(X)Y^j has Y-degree at most K,
X-degree at most d, formal orders m_i at the selected tails, and

    C a^d(A_i+M)^K < b^m_i for every i,
    C=max_j ||P_j||_1.

Remove the largest common power of aX-b from P. Gauss's lemma keeps the
quotient integral; the formal orders are preserved since aX-b has
nonzero constant term. Division does not raise the coefficient norm:
||(aX-b)Q_j||_1 >= (a-b)||Q_j||_1. It lowers d too. The specialized
quotient at X=x is a nonzero polynomial of Y-degree at most K, and the
K+1 numbers -A_i/M are distinct. One specialized value is nonzero.
After clearing denominators it is an integer divisible by b^m_i and
strictly smaller than that modulus, a contradiction.

This is a conditional consumer, not the required supplier.
[[theory/g2_divergence/L4794_uniform_joint_price_obstruction/_index|L4794]]
shows that for common order m the uniform rectangular price has zero
formal kernel before a coefficient estimate is considered. Its stronger
absolute monomial price also exceeds b^m. Source spacing, not a failed
reduced-basis search, is the obstruction. Different orders or cancellation
after specialization are outside that particular statement.

## Unequal orders and exact images

For two cuts with m_0<=m_1 and ell=ord_X(F_0-F_1), put
s=max(0,m_0-ell). A polynomial linear in Y has the two orders exactly when

    P=X^s Q, Q(X,F_1)=0 mod X^(m_1-s).

Subtracting the two conditions forces X^s|P_1; the stronger condition
then forces X^s|P_0. Conversely the stated one-tail condition and the
shared prefix imply both orders. This is an equality of integer formal
modules and of their bounded polynomial-degree slices. At degree m_1
the evaluated coefficient lattice has index b^(m_1+s) and consists of
exactly the two source congruences M p_0-A_i p_1=0 mod b^m_i.

[[theory/g2_divergence/L4793_weighted_newton_image/_index|L4793]] gives the
arbitrary-arity version. Select each next tail to maximize its target
order minus its contact sum with previously selected tails. If mu_k is
the positive part, X^mu_k product_(j previously selected)(Y-F_j) is a
basis of the full formal module. For d>=max m_i its evaluation image is
exactly the existing source-congruence lattice, of index b^sum(mu_k).
It supplies no bound on an integer lift. At lower degree, a rank or
index advantage requires its own proof and its coefficient cost.

## Finite first tests

Every test below is replayed by the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/joint/_index|joint evidence]].
The common-order search used m=32,64, d=floor(3m/5), K=1,2,3,
consecutive cuts and contact-rich suffix clusters. Its nonzero banks at
m=32 were:

| word | K | cuts | formal kernel dimension | returned C | evaluated rank |
| --- | ---: | --- | ---: | ---: | ---: |
| Thue-Morse | 1 | 0,48 | 8 | 7 | 2 |
| Thue-Morse | 2 | 0,48,96 | 28 | 7 | 3 |
| Thue-Morse | 3 | 0,48,80,96 | 32 | 10 | 4 |
| lcg_1 | 3 | 23,27,46,94 | 2 | 42 | 2 |

All consecutive banks and all tested m=64 banks had zero kernel. The
three Thue-Morse banks already have exactly the full source-congruence
image: extra index 1. The LCG bank has rank 2 rather than 4, so no full
index assertion is made. These are finite statements only.

For unequal orders the search chose, at C=1, the smallest m_i that could
pay a^d(A_i+M)^K. It tested K=1,2,3 and d=0,1,2,3,4,6,8,12 on
contact-rich pairs among the first 96 cuts and nearby suffix clusters.
Ten complete-digit sources and five sparse finite sources gave 12,935
available banks. The sufficient contact criterion
min_i(m_i-sum_(j!=i) ell_ij)>d excluded 12,310; exact rank excluded the
other 625. Another 5,289 choices lacked sufficient actual prefix and are
outside the result. The 18-step literal GE_bin source supplies no bank
in this window. No universal unequal-order emptiness theorem follows.

All 66 two-cut and 16 higher-arity image checks agree with the exact
image statements. Selected higher-arity examples are:

| word | cuts | orders | mu in selection order |
| --- | --- | --- | --- |
| Thue-Morse | 0,24,48 | 24,24,24 | 24,8,0 |
| Thue-Morse | 0,24,48 | 8,12,16 | 16,0,0 |
| lcg_1 | 0,24,48 | 24,24,24 | 24,24,23 |
| lcg_1 | 0,24,48 | 8,12,16 | 16,12,7 |
| lcg_1 | 0,8,16,24,32 | 8,12,16,20,24 | 24,18,16,7,5 |

The exact polynomial coefficients, permutations and source residues are
reconstructed by the checker. An unresolved finite contact is capped only
at the maximum target order; it is not asserted to be the true contact.

At each original 23/32 power root,
y_0=(805*3^N+2187)/792>3^N. Later states grow. In the four nonzero
low-degree fixtures, N>=7m. Thus any nonconstant specialized integer
coefficient already contributes more than 128^m to the absolute price
sum_j |p_j| A_i^j M^(K-j), where p_j=a^dP_j(b/a). A nonzero constant
specialization has that price at least 128^m by its congruence. Zero
specialization supplies no nonvanishing. This check retains N and does
not replace the real height by its modular residue.

## Guards, controls and the remaining link

For the three alphabets, normalization y=(Qz+E_v)/Delta is used after
one actual macro, and the last available macro is kept as a next-cut
guard. The 3-part of Delta is forced by the preceding macro; its 2-part
at a cut is forced by the following integral macro. The original 233/323
root need not be normalized, and the final 223/232 cut need not be
normalized without that following guard. There are 27,357 uncensored
spacing checks on the six unchanged original power fixtures.

All four mandatory original powers, both full nonpower cores and seven
periodic first-boundary guards are retained by the existing source
checker. The complete-digit controls satisfy the algebra without any
false exclusion. The native signed cycle has no distinct positive
expanding bank. The literal quinary prefix keeps its affine coordinate
and actual guards; no artificial bank of binary tails is fabricated.

The best surviving repair is a lower-degree joint module with unequal
orders and coefficient prices after actual cancellations. Its missing
input is a theorem linking degree restriction, evaluation rank/index and
the paid norm for an actual infinite sparse word. The tested full-degree
calculation supplies exactly the original congruences. Repeating it
cannot supply that missing estimate. The sampled lower-degree failures
do not refute every growing-degree or growing-arity construction.

Even a special-power success still owes arbitrary ordinary-source
GE_bin, arbitrary fixed-parameter macro switching, growing primitive
pasts and different slopes, persistent-boundary lifetime, ordinary
nonpower cores and unrestricted H2 coverage. None is discharged here.

The [degree-filtered construction](degree_filtration.md) derives the exact
shifted one-tail identity for linear banks and pays the retained nonlinear
common factor. Its remaining requirement is the original-source height of
a nonzero evaluated value, with the strongest tested linear and nonlinear
repairs stated there. The full congruence image alone does not supply it.
