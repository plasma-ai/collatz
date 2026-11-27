---
name: theory/g0_cycles/L2318_largest_gap_coefficient_bound/_refutation
desc: "An actual canonical triangle has largest-gap coefficient valuation 578, whole content one, and real logarithm below 1200."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-10-27T16:52:22Z
---

# theory/g0_cycles/L2318_largest_gap_coefficient_bound/_refutation

This is the argument for [[theory/g0_cycles/L2318_largest_gap_coefficient_bound/_index|L2318]]. Standing is author-recorded only.


## Exact proposed bound

Let Z be a nonzero canonical triangle on a parity-separated source, and
collapse a partition of its temporal support into literal clusters. Suppose
the whole-partition content Gamma of L2310 is one. The proposed bound
chooses the cluster followed by the longest unused cyclic row gap, and
claims that its backward right-end coefficient A satisfies
v2(A)<=log2|Z|/4. The whole value and the coefficient need not have the
same valuation. Both assertions fail on actual original triangles.

Use the retained word word_15601_1.json in the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/_index|exact evidence]]:
K=15601,E=24727,Mc=3679,Md=442,closing exponent one. At labels
100,200,7000 the floor heights are 27,35,613. Up to overall sign the
primitive canonical vector in temporal order is

```text
((2^578-1)/3, -(2^586-1)/3, 85*2^578).
```

The successive cyclic gaps are 100,6800,8701. Partition into the window
[100,200] and singleton [7000]. The largest unused gap follows 7000,
whose coefficient has v2=578. The low window has backward right coefficient
c_200+c_100*2^S/3^100, which is odd; its forward left coefficient
c_100+c_200*3^100/2^S is a three-adic unit. Here S is the exact exponent
sum on rows 100 through 199. Hence Gamma=1, including the total constant.
Exact integer comparisons give

```text
v2(Z)=1, v3(Z)=1,          2^1197 < |Z| < 2^1200.
```

Thus 578>log2|Z|/4. The counterexample survives the natural low-window
merge, rather than relying on a singleton forced-content artifact.

The smaller triangle at labels 100,200,300 has heights 27,35,44 and vector
(511,-131071,130560). Its largest-gap coefficient has v2=9, whereas the
whole value has v2=1 and v3=2. Coefficient divisibility does not transfer
to the sum even when all coefficients are the actual primitive ones.

## Tested repair and exact limitation

Select a unit coefficient after whole-partition content removal, and use
the gap next to that selected cluster. In the displayed example the low
cluster has a unit right coefficient and 6800 fresh future rows, and a unit
left coefficient with a long past arc. This repairs this counterexample.
The general partition must also preserve a real margin; the
[[theory/g0_cycles/L2320_ps_strict_member_barrier/_index|strict-member construction]]
supplies an author-level uniform argument for the original coefficient
families. None of these statements supplies a canonical norm-gap bound.

There is a separate factor-four failure: with two climb blocks, three
descent blocks and closing exponent one, vary just the descent blocks.
The eight residues at label eight modulo 2^18 are distinct, with atom 1/8.
The proposed bound 4^(-floor(18/6)+1)=1/16 is false. Mixed gaps must charge
each whole block's actual atom; the safe common factor is one half.
