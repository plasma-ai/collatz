---
name: theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank/_proof
desc: "Complete argument and precise scope for L7845."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank/_proof

***

In a finite functional graph with some outgoing edges removed, each
weak component has either one directed cycle or one missing-edge root.
In the second case every source follows its unique path to that root
and then exits. For shortcut T the outgoing roots are exactly the odd
p in W_N. This proves the identity with first-exit source counts.

When n is inserted its old neighbors are n/2 if n is even and
(2n-1)/3 if this is a positive integer below n. There are at most
two. If they lie in distinct open components and the resulting
component remains open, its size is 1+a+b. Its new ordered pairs,
including the diagonal, number (1+a+b)^2-a^2-b^2, which is Q_n.
If insertion creates a cycle or attaches to a closed component,
precisely the old open components disappear from S, giving A_n.
When both edges hit the same old component, count that component only
once: the new edge closes a cycle. This proves the update identity.

Connectivity only increases. A closed component stays closed, and a
pair of original labels already connected cannot disconnect and
reappear as a newly open pair. Thus each pair activates at most once.
Every pair counted in S(N) has a unique activation boundary H<=N.
For 2^j<=H<2^(j+1),

    N^(-s)<=H^(-s)<=2^(-floor(s*j)).

Charge its contribution to S(N)/N^s to its activation. Summing over
currently open pairs is bounded by the bank of all activations,
including those already absorbed, proving the conditional bound.

No summability assertion is proved. For a separate conditional
application, suppose every hypothetical divergent anchor a=2 mod 3
has confined predecessors pi*_a(N)>=c_a N^gamma with gamma>4/5.
They all share a first-exit predecessor p_N after a, so
F_p_N(N)>=pi*_a(N). If K_(8/5) were finite, the squared lower bound
would contradict S(N)<=K_(8/5)N^(8/5). This consumer needs BOTH
the bank bound and confined thickness. The latter retains the
qualifications in
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83(c)'s confined-tree interface]];
Theorem 6.1's unconfined bound is not a substitute. This explanatory
conditional application is not an assertion of either premise.

Ordinary cycles are retained as closed components. The same accounting
for U(x)=2x+1 gives Q_n=1+2*nu_2(n+1)-2*1_(n+1 is a power of two).
Its block sums are 3*2^j-2, so its bank converges for every s>1
although all its orbits diverge. The ray lacks polynomial predecessor
thickness at a fixed anchor. Generic connectivity alone is also too
weak: V(x)=x+1 has Q_n=2n-1 and a divergent bank for s<=2.

The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|direct finite pair audits and complete growing-boundary census]]
test the accounting without assuming an orbit eventually reaches 1.
