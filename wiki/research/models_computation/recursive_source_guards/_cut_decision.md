---
name: research/models_computation/recursive_source_guards/_cut_decision
desc: "A finite positive-anchor computation decides every inverse clock when all equal-length cuts are nonnegative and the required small orbits are resolved."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-10-26T21:00:00Z
---

# research/models_computation/recursive_source_guards/_cut_decision

***

Fix a forward word w of length t, with q odd letters and affine carry B:
T_w(x)=(3^q x+B)/2^t. Fix a nonnegative integral ternary anchor a.
This procedure decides whether some inverse word legal at a has slope
below one, or slope one with negative intercept, under the stated finite
orbit and nonnegative-cut hypotheses. A successful pair gives literal
positive smaller-integer certificates on its CRT class above a finite
real threshold. It is not a decision algorithm for arbitrary orbits.

Enumerate the inverse tree only through length t, testing the exact
3-integrality condition at each odd inverse. A contracting affine map
found before or at this cut is already a certificate. Otherwise every
cut coefficient is delta=3^i for an integer i>=0: if the inverse odd
count had exceeded q before the cut, the coefficient would be below one.
The evaluated cut values are integers. If any is negative, this procedure
returns undecided; a negative integer basin requires a different argument.

Assume all cut values are nonnegative. Their legal inverse descendants
remain nonnegative integers. A zero cut has only even inverses and cannot
contract. At a positive node z with affine coefficient delta, the ratio
z/delta starts at a+B/3^q, is unchanged by inverse E, and decreases by
1/(2delta) at inverse O. Any post-cut contraction must therefore end at
an integer

    1<=m<a+B/3^q.

The possible m form a finite set. Compute their forward trajectories and
affine multipliers to each visited z. If every trajectory reaches {1,2},
all later multipliers are covered by their first visits: each extra cycle
multiplies the forward slope by 3/4. A cut with coefficient delta admits
a contraction precisely when a path from an eligible m to that z has
forward multiplier greater than delta. Reverse that finite path to obtain
the certificate. If an orbit is not resolved within the stated resource
bound, or reaches a different cycle, the implementation returns undecided.
It never uses the conjecture as the orbit-resolution premise.

A unit coefficient cannot first arise after the cut: the equality
3^i*2^r/3^k=1 forces r=0 and i=k=0. Such a cut was checked already.
This completes the conditional all-clock decision argument.

The [evidence implementation](evidence/main.py) uses a common dyadic
denominator before the cut, so every update uses integers. Its successful
pairs are instantiated at three positive CRT lifts and checked by literal
forward trajectories on both sides. The finite panel and the scope of its
answers are described in the [failure analysis](_limits.md). The two
infinite anchor obstructions have separate written proofs in
[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483]].
