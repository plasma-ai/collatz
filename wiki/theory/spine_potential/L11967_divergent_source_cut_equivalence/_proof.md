---
name: theory/spine_potential/L11967_divergent_source_cut_equivalence/_proof
desc: "Complete author argument for L11967 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11967_divergent_source_cut_equivalence/_proof

***

For a nonperiodic positive original m, lambda_t(m) is unbounded.
Otherwise the exact carry product and distinct-integer count in
L11956 give x_t<=C_m(t+1)^(1/6), whereas the first G distinct
positive values have maximum at least G. Thus tau_m exists. At
that root u_(tau_m)(K_m)>M, because it includes the same original
atom with its original price 2^(-K_m).

Each node has finitely many children and its remaining time strictly
decreases along an edge. Thus the full dependency tree is finite.
Every terminal value is at most M: low bands use Base(8) in L11960,
and t<=K uses the free horizon in L11959. There is a node with value
above M, so the specified minimum defines C(m), and it is nonterminal.
Every child of C(m) has value at most M, by minimality of its time.
Therefore at that node

```text
u_t(K)>M,    delta sum_J p_K(J)u_(t-K)(J)<=delta M<M.     (CUT)
```

FF_div is incompatible with (CUT). If it holds, no hypothetical
nonperiodic m exists, which is L529. Conversely, L529 makes the
quantification over such m empty, so it implies FF_div by vacuity.
Requiring the renewal at every nonterminal cut of every such tree
is another equivalent statement, since it includes C(m).

Every destination band in p_K is retained. Unrolling the tree gives
edge prices delta p_K(J), whose products pay all leaves; neither a
cycle tail nor a comparator future is deleted. The only original
source used to force the root violation is the unchanged m. A
restriction to the bands physically visited by m would not control
all the other comparison children and has not closed this argument.

The restriction is equivalent to the entire nondivergence target,
not a weaker keystone. If L529 holds, FF_div is vacuous and imposes
no quantitative condition on the existing periodic orbits. Hence this
proof supplies no implication back to the global uniform FF estimate
or to a polynomial bound. Its inequality at a hypothetical C(m)
remains open; calling the canonical cut a construction does not
establish that inequality.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
