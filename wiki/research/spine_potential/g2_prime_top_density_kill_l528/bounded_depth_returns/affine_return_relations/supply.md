---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply
title: "The realized-relation supply gap"
desc: "Fixed-row nonforcing, free-target integral completion, and the exact limitation of unrestricted odd-saturated images."
tags: []
sources: []
created: 2026-10-26T07:15:24Z
updated: 2026-10-26T10:30:38Z
---

# The realized-relation supply gap

***

The [whole sketch](_index.md) requires nonzero forms of unbounded surplus
on one fixed positive integer orbit. The statements below distinguish this
supplier from algebraic existence of relations among a menu of returns.

## Fixed row count does not follow from formal H2

[[theory/g2_divergence/L4152_fixed_row_affine_nonforcing/_index|L4152]]
proves the following obstruction, including overlapping windows. For an iid
finite deposit alphabet with largest atom p<1, fix row count K, start range
`0<=s_i<=Cm`, and coefficient bound `|gamma_i|<=2^(epsilon m)`.
If `2^(epsilon K)p<1`, almost surely only finitely many m admit constant
weighted columns, after combining identical starts and excluding the zero
coefficient vector. There are only polynomially many start choices and
exponentially few enough weight choices, while each new column costs a
conditional probability at most p.

Arbitrary tapes in the alphabet 23/32 are formally expanding H2 tapes.
Consequently the formal H2 hypotheses alone do not force this fixed-K
configuration. This is not a result about the countable set of positive
integer tapes. Growing row count, unrestricted weights with large content,
and carry-mediated cancellation remain outside the obstruction.

## Free-target completion and a sufficient bound

Let v_i be the length-m binary window starting at macro i, for i=0,...,n.
Choose a later start T>n and seek integers gamma_i, c>0, t with

```text
sum_(i=0)^n gamma_i v_i+c v_T=t 1.
```

Set lambda=P/Q=243/128, C=172/115,
`theta=sum_i |gamma_i|lambda^(i-T)` and
`kappa=172(sum_i gamma_i+c)-36t`.
Then L4150 gives

```text
N=(P-Q)(sum_i gamma_i z_i+c z_T)+kappa,
Q^m | N.
```

The positive-deposit growth estimate
`lambda^i z_0<=z_i<=lambda^i(z_0+C)-C` implies, for z_0>=4 and theta<c,

```text
N >= (P-Q)lambda^T [4c-(4+C)theta]-|kappa|.
```

In particular positivity of the right side guarantees nonzero evaluation.
After clearing the complete T-letter prefix, the raw height obeys

```text
H <= ((P-Q)+172) P^T(c+theta)+|kappa|Q^T,
M_raw=7(T+m).
```

Complete primitive division can only improve the corresponding untruncated
surplus by the logarithm of the odd content. If T=2m+O(log m), the
coefficient size and |kappa| are subexponential in m, and the displayed
dominance bound is positive, the surplus has leading rate
`7-2 log_2(243/128)>0`. This is a conditional sufficient criterion,
not a proved uniform lift bound.

An additional prefix `(o_0,t_0,E_0)` sends `(a,b)` to
`(3^o_0 a,E_0 a+2^t_0 b)`. Its height multiplier is at most
`max(3^o_0+E_0,2^t_0)`, while precision gains t_0 before complete
normalization. A growing preceding-time cost must therefore be bounded;
one may not restart the analysis at a new seed.

## Exact failures and repairs

| Proposed input | Standing | What would repair it |
| --- | --- | --- |
| Distinct types with a signed deposit relation give a nonzero form | False: yyxyy gives an identically zero pullback | Check the complete image polynomial and its value |
| Negative raw three-window rate rules out gain | False: L4151 removes the odd factor `(P^m-Q^m)/(P-Q)` | Use complete primitive height |
| Full rational window rank supplies c=1 | False: L4154 has index two and an odd-weight target | Permit the least nonunit c and charge it |
| Earlier windows and the constant row always span the target rationally | False: the explicit rank-31 tail defect below | Use another target, repeated-window branch, or a stronger structural dichotomy |
| Rank two with a small relative index forces a useful nonzero image direction | False without the binary deposit constraint: fixed seed 4 in the full-digit control | Exploit legal base-three returns to avoid the integer zero line |
| A short relation on distinct legal binary windows has nonzero evaluation once its source coefficient is nonzero | False: L4292 gives thirteen distinct length-six windows and primitive pair `(1,-v_0)` | Select another direction, for example through the sufficient weighted-dominance condition |
| Every rank range gives affordable repetition or a small free-target lift | Open | Prove a weighted integral-lift bound in the intermediate and high rank cases |

For the rational-span counterexample use m=48,n=96,T=108. The first
144 bits repeat the period
`1000010010110011111000110111010`; extend it by twelve bits so that the length-48 window at T is
`111100011011101010000100101100111110011001110000`.
Every earlier row and the constant row have equal coordinates 6 and 37,
but the target has different coordinates there. No nonzero c repairs this.
Those earlier rows have rank 31. An early repeated-window certificate does
repair the overall finite instance, with surplus above 770.

A separate period-40 example has least target multiplier 25348295264;
it still has positive primitive gain, and its periodic certificate is better.
In the checked binary cyclic families of periods 7,15,31, the identity
`v_i dot v_j=q(1+delta_ij)`, q=(m+1)/4, gives the explicit lift

```text
-sum_i (v_i dot u) v_i+q u=-q(sum_j u_j) 1.
```

For a unit target the least multipliers are respectively 2,4,8.
These tests distinguish failure of monicity from failure of useful
free-target completion. They suggest a structural dichotomy but do not prove
one for arbitrary binary windows.

## Complete image repair and its exact limit

Map the full integral column-relation kernel into pairs `(A,B)` at the
original seed, not merely a selected small basis. Let I be a rank-two image
in Z^2 of index `2^nu d` with d odd. The elementary consequence of
[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015's saturation theorem]]
is

```text
I_odd=I+2^nu Z^2,     [Z^2:I_odd]=2^nu,     d I_odd subset I.
```

Indeed in the finite group Z^2/I, multiplication by 2^nu kills the
2-primary subgroup and is invertible on the odd subgroup; d kills that
odd subgroup. Thus every saturated pair has an actual integral lift after
multiplication by d, and primitive removal of this odd factor loses no
dyadic precision. This can improve a bounded search enormously. It gives
no uniform nonzero-height conclusion.

For consecutive binary windows, [[theory/g2_divergence/L4291_short_column_source_deflation/_index|L4291 gives a source-factor repair]]:
if a polynomial relation has constant columns on m shifts and
`2||gamma||_1<Q^m`, division by `QX-P` preserves integrality, extends
the constant-column window, and shrinks coefficient norm by at least
P-Q. Repeated division removes every symbolic source factor while
preserving degree plus window length. This repairs the zero polynomial
image but does not select a nonzero value at the original seed.
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292 refutes that extra inference on one literal positive integer history]];
its relation fails the strict weighted-dominance condition above.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired normalization]]
uses the complementary binary convention, so its constants are converted
when applying this page's formulas.

At an original-root precision M, let r be the prefix's unique seed residue.
All return-image pairs lie in

```text
Lambda_M={(a,b):a r+b=0 mod 2^M}
        = Z(1,-r)+Z(0,2^M).
```

The prefix pairs `(P_total,E_total),(0,2^M)` already have odd saturation
equal to Lambda_M, because P_total is odd. Unrestricted integral
recombination and odd content removal can therefore do ordinary prefix
rational reconstruction without any special return relation. To gain more,
one must prove that return structure supplies a useful direction away from
the fixed seed's integer zero line. The earlier
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images|joint-image work]]
records the same distinction between saturation and useful height.

The exact control is the single positive seed z_0=4 under
`z_(i+1)=ceil(243 z_i/128)`, using all residues
`e_i=(-243 z_i) mod 128`. It has full window rank in the tested cases,
rank-two image and small relative index. Its short primitive form `(1,-4)`
vanishes at the seed. Every nonzero certificate satisfies surplus at most
`log_2 4=2`, however large the zero form's precision becomes. This is a
control for rank/index reasoning, not a legal binary Collatz counterexample.

## Exact remaining link

Prove that every hypothetical fixed positive H2 orbit supplies either an
affordable repetition or an integral signed lift whose complete primitive
image is nonzero at the original seed and has unbounded surplus. The
two-letter intermediate-rank case is already open; arbitrary H2 alignment
adds a further gap. This integer-only supplier is not claimed strictly
weaker than L528: with the certificate consumer it excludes precisely the
hypothetical orbits, and L528 would make it vacuous.

The tested next idea restricts the complete-image search by the weighted
dominance criterion above and couples it to the small-rank repetition
branch. The missing input is a uniform bound for legal deposit windows,
including their actual prefix clocks. The finite tests establish neither
that bound nor its impossibility.
