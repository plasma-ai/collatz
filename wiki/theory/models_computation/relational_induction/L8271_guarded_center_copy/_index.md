---
name: theory/models_computation/relational_induction/L8271_guarded_center_copy
desc: "Positive dyadic deletions around the fixed center of V copy arbitrarily many full native blocks at the unchanged original price."
id: L8271
statement: "Let n be a positive original in the full native family n=0 modulo 9, W=OOE V^r B^(7t) P of L8261, with r>=37,t>=1. Put x0=T_OOE(n), xr=T_(V^r)(x0). Then v2(x0+17)=11r. For every 1<=j<=11r, put ell=ceil(j/11) and m_j=(9n+141)/2^(j+3)-17. This m_j is integral; whenever m_j>0, it satisfies m_j<n and follows the native word V^(r-ell) to 2^(11ell-j)*(xr+17)/3^(7ell)-17. No merger with the original is asserted."
status: proved
tier: 0
depends_on: [L8261]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8271_guarded_center_copy

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8271_guarded_center_copy/_proof|_proof]]: The exact center valuation and affine commutation give each integral native copy; positivity remains a guard.

[[theory/models_computation/relational_induction/L8271_guarded_center_copy/evidence/_index|evidence/]]: Exact retained checks for L8271, with infinite scope supplied by its proof.

***

The [proof](_proof.md) gives a native copy with a positive-head guard.
It keeps the original price n through an unbounded number of blocks.
Its conclusion is a relation between endpoints, not their co-orbiting.
The actual top-bit head h=n-2^floor(log2 n) remains a different integer.

**Dependency role.**
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]]
supplies the full native word and the following even letter, which fixes
the exact center valuation. The local affine argument is elementary.

The [evidence specification](evidence/_index.md) gives literal native
fixtures and a 3x-1 control in which a paid copied head converges while
the source enters a disjoint cycle. Thus the copy alone cannot close an
induction call. The
[[research/models_computation/relational_induction/original_price_clauses/center_copies|center construction]]
uses this result and keeps its missing merger explicit.

## Roadmap

The stated copy lemma is proved at author scope, tier 0. Independent
review remains unperformed. The linked construction's terminal mergers,
complete guard coverage and global trace remain open.
