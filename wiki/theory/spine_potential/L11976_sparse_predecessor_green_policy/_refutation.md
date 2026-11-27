---
name: theory/spine_potential/L11976_sparse_predecessor_green_policy/_refutation
desc: "Complete author argument for L11976 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11976_sparse_predecessor_green_policy/_refutation

***

[[theory/spine_potential/L11976_sparse_predecessor_green_policy/_index|Claim L11976]]. All standing is author tier 0.


Follow the stated original E to H=275. Exact iteration gives
Y=8885169058 with 178 odd steps. Enumerate every guarded positive
predecessor of every prefix T^a(E) to depth min(12,a-1), using
even predecessor 2y and odd predecessor (2y-1)/3 only for y=2 mod3.
The enumeration gives 17,264 distinct candidate integers. A candidate
z merging at depth r has reference clock c=H-a+r<H and relative
capacity against the original atom

```text
2^(K-J) [2^(a-r)3^(o_r(z)-o_a(E))]^(1/4),       z in B_J.
```

The stated maximum-weight selection is exact: fourth powers are
rational and share the same original factor. After selecting one
clock for each candidate, put all unlisted reference integers at
clock zero, as required by the claim. The candidate Y at a=H,r=0
is included, so there is no omitted useful clock-zero atom.

For each resulting column define M_J=R(J,tau)(Y) and C_J=C(J,tau).
The checker reconstructs each candidate's entire prefix, verifies
its guarded endpoint, and proves C_J<1. It encloses the target
mass A=2^(-K)f_H(E) below and each M_J above, and encloses each C_J
above. All prices 400-C_J are positive. If a positive mixture
covers A, its price is at least A min_J(400-C_J)/M_J. Including
the original prefix W=2^(-K)H_H(E), the exact rational check gives

```text
W+A min_J (400-C_J)/M_J >824.
```

The smallest lower bound is approximately 824.093915. Thus no
positive mixture of this finite family pays 400, or the smaller
residual allocation 128. The bound is verified by
`evidence/util/shortcut_price_obstruction.py` under the research
owner, using scale-2^100 integer-root enclosures and no cached
candidate list.

The failure is of the specified family at the specified horizon.
It does not optimize all clocks, all positive predecessors, other
cuts, or the full stopped-reference cone. In particular, it is not
a lower bound for all such comparisons. The guarded binary deletion
in L11974 provides a different structural family, but it leaves
this original in R. Paying the actual R capacity at other cuts or
with broader references is exactly the open L11975 supplier.
