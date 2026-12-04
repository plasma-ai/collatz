---
name: theory/g0_cycles/L8584_mixed_wrap_content/_proof
desc: "Simultaneous full-affine wrap content control on the mixed law."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8584_mixed_wrap_content/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

**Proved, author.** There is an absolute C such that, with probability
tending to one as K grows, every three-active original canonical wrap arc
of length L<=K/2 satisfies, after removing its formal coefficient content,

    min(v3(R(2^k)),v3(C(2^k))) <= C(L+1)+C log(K+2).       (B-ST)

Powers of Q and common dyadic scalings do not affect this statement. The
remaining actual primitive division can only lower the joint ternary
content. Zero individual polynomials use valuation infinity; both cannot
vanish identically. Pair reductions have the direct O(L) bound. Equal-weight
fallback vectors are treated separately and are not smuggled into the raw
cross-product formula.

Proof. The L8576 elimination is algebraic in positive exponents 1 or 3 and
does not use the random law. It therefore gives coefficient height O(L) and

    joint_content <= C0(L+1)

unless there is a nonzero common root psi=a/b; in that case it gives

    joint_content <= C0(L+1)+v3(b*2^k-a).                 (1)

The nonzero common root is simple and rational. All complete affine
constants, and coefficient content before actual primitive division, are
retained. Choose nK=ceil(log3(K))+3 and L0=200 ln(K+2).

**Short arcs L<=L0.** Fix the local block data covering the arc, and take the
union over its at most 25 weight recipes from [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/root_geometry|the exact phase window]]. For each recipe the
root, if any, is fixed independently of the remaining block bits. There are
B=M-O(L0) independent exterior bits, and k=k_fixed+2T. [[theory/g0_cycles/L8583_polynomial_closing_entropy/_index|the degree-one closing-entropy bound]] bounds the
event that (1) exceeds C0(L+1)+nK by C/sqrt(K). There are O(L0^3) triples
whose circular support crosses the specified drop and has length at most
L0. Their total probability is O((log K)^3/sqrt(K)). No enumeration of their
exponent words is added: we conditioned on those words and averaged.

**Long arcs L>L0.** It suffices to bound the occurrence of any nonzero common
root, regardless of its evaluation. Condition on all block types and the
partial blocks containing the labels. The slopes of the same-side and
crossing arcs are fixed, independently of the remaining permutation choices.
For each weight recipe PIN supplies at most two possible root values.
The coefficient-content cases reduce to pairs and have no surviving root.

Split into the same-side arc and the two parts on either side of the drop
in the crossing arc. One of the three has at least L/12-6 complete blocks
left after endpoint conditioning. Select such a sub-arc by its positions,
not by its random permutations. With J of its blocks of type tau=0, [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/root_geometry|the fixed-point identity and separate injectivity]] give conditional probability at most 50*4^-J.
Injectivity holds even with fixed tau=1 blocks interspersed: reduce the
composed affine numerator modulo 81, decode the final beta when it is free,
remove that known last block, and continue backward. Factors which are
powers of two are invertible modulo 81. FP1 is a nondegenerate Moebius
function of the same-side fixed point, and is separately injective in each
crossing sub-arc's affine constant. Zero denominators produce no extra
nonzero root; positivity rules out simultaneous numerator/denominator zero.

Averaging over the independent types in the selected sub-arc yields

    50 E(4^-J) <= C(5/8)^(L/12-6),

because E(4^-1_{tau=0})=5/8. There are at most O(K^3) triples and a bounded
number of unrollings. Thus the long-arc failure probability is at most

    C K^3 (5/8)^(L0/12-6) = O(K^-4).

Together the bounds prove the mixed wrap-content bound, with failure probability
O((log K)^3/sqrt(K)+K^-4). This proof requires neither the absence nor a
classification of non-dyadic roots. It does not multiply the short-arc and
long-arc probabilities. They are alternative cases.
