---
name: theory/g2_divergence/L11080_value_zero_normal_abel_price/_proof
title: "Value-zero normal classes and their full Abel price \u2014 argument"
desc: "The complete author argument and its exact limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Value-zero normal classes and their full Abel price — argument

***

Complete author argument, tier 0. This is a changed construction for the retained unrestricted
H2 alternative. It supplies neither its quantitative estimate nor L528.

Use the notation and the exact actual-path transport of L11076 and L11077:
g is odd, epsilon_t is sign times the parity bit, O(t) counts odd steps
before t, and

```text
X_t = 2^t y_t/g^O(t),
v_i = 2^i g^O(h+1-i), 0<=i<=h,
S_0 = sum beta_i y_(h+1-i), q = sum beta_i v_i.
```

Keep every weighted contact D_j, every actual future guard and every
primitive divisor. Impose q=0 as an ADDITIONAL contact. The real value
term then vanishes exactly; the source charge and the remaining cost do not.

## Unbounded nonzero classes with q=0

Take h>=1 and K=h-1. Let A_h^0 be the square matrix with rows

```text
q, s, D_0,...,D_(h-2), where q_i=v_i, s_i=y_(h+1-i).
```

Then, before any row-content division,

```text
det A_h^0 = (-1)^(h(h+1)/2)
  * g^[h(h-1)/2 + sum_(t=1)^(h+1) O(t)] / 2^(h^2-h+1)
  * det(Delta X_(i+j+1))_(0<=i,j<h).
```

Proof: reverse columns and factor v_i from each. The q row becomes
constant one. The source row is 2^(-h-1) times X_(i+1), and D_j is
g^(j+1)2^(-h-1-j) times Delta X_(i+j+1). Successive triangular row
operations change the source/difference rows into X_(i+j+1) for
j=0,...,h-1, with determinant one. Subtract each column from its right
neighbor, proceeding from right to left. Expansion along the constant
row leaves the h by h Hankel matrix of Delta X. Multiplying the stated
row and column factors gives the formula.

On a hypothetical positive divergent ordinary shortcut-three path,
L11077's argument makes the series of X nonrational. Multiplication by
1-z and removal of finitely many coefficients show that Delta X is
nonrational too. The same leading-Hankel defect argument used in L11077
therefore gives unbounded h with the displayed determinant nonzero.

At each such h the h rows (q,D_0,...,D_(h-2)) are independent. Their
signed maximal minors, divided by the gcd of ALL h+1 minors, give a
primitive integer kernel generator beta. Expansion against the source
row gives S_0!=0 with that same complete divisor. L11076 then gives

```text
u = S_0/2^(h-1) in Z, u!=0.
```

This is a genuine nonzero ordinary-source class in the exact evaluation
kernel. It loses one contact relative to L11077's K=h construction and
pays that loss. Singular and lower-rank orders are skipped by the
nonzero-Hankel selection; no ratio of zero determinant ideals is used.
At a finite singular order the intrinsic kernel and source image still
make sense, and the executable tests retain them.

## Abel identity and the remaining price

The following identity works at every h,K, not just K=h-1. Reverse
gamma_i=beta_i v_i so that gamma_t is indexed by increasing original
time t=1,...,h+1. Since q=sum gamma_t=0, put

```text
R_t = sum_(s=t+1)^(h+1) gamma_s, 1<=t<=h.
```

Summation by parts in the EXACT endpoint identity of L11076 gives

```text
u = 2^(-h-K-1) sum_(t=1)^h R_t (X_(K+t+1)-X_(K+t))
  = sum_(t=1)^h R_t epsilon_(K+t) 2^(t-h-1)/g^O(K+t+1).
```

Thus the new paid price is

```text
P_Abel = sum_(t=1)^h |R_t| |epsilon_(K+t)|
                         2^(t-h-1)/g^O(K+t+1) >= |u|.
```

It contains the whole primitive cofactor, its weighted prefix sums,
the actual odd locations, and every cumulative odd count. It is not a
new modulus and does not discard the nonzero charge. If X is monotone,
as on native signed or positive maps, then

```text
|R_t| <= (sum_s |gamma_s|)/2,
P_Abel <= (range of actual endpoint X)/2
                    * sum_s |gamma_s|/2^(h+K+1) = P_var(q=0).
```

The same original integer supplies all endpoint integrality. For positive
three, its divergence supplies nonrationality and the normal indices.
The absence of an explicit y0 in P_Abel is exact cancellation of the
affine homogeneous part, not replacement or optimization of the source.
Native-five paths have the same identity with g=5; signed cycles have
their own sign and rational/periodic nonvanishing limitations.

## Exact gap toward unrestricted H2

At a selected h, K=h-1, a strict bound

```text
sum_(t=1)^h |R_(h,t)| e_(h-1+t)
            2^(t-h-1)/3^O(h+t) < 1
```

would contradict 0!=u in Z. The open assertion is that Div AND H2 force
this bound at at least one of the unbounded nonzero Delta-X normal
orders, with R formed from that order's COMPLETE primitive generator.

No theorem here bounds this weighted prefix price from H2's shallow pd
subsequence. A bound on endpoint width alone, odd density alone, or raw
minor size does not give it. Its universality over actual Div-H2 paths
would be a contradictory supplier and is equivalent to exclusion by
vacuity in the reverse direction; no strictly weaker K standing is
claimed. The construction gives a direct alternative to the separately
open literal-return extraction, not a proof of that extraction.

variable_abel.py is its first test: 112 native normal-order matrices
(h=1,...,14 on eight fixed sources), plus five longer or wider actual
windows. It checks the displayed determinant factors, each full
cofactor gcd, all q=0 contacts, the exact Abel identity, integer charge,
and both price inequalities. Its output is variable_abel.log. Finite
success supplies no infinite price theorem.

**Verification record.** Complete author argument, not independently reviewed. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|finite executable checks]] reconstruct the stated fixtures and full contents. They do not certify the source-selection estimate.
