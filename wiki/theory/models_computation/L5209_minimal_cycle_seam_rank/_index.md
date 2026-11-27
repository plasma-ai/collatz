---
name: theory/models_computation/L5209_minimal_cycle_seam_rank
title: "L5209: minimality supplies an exact seam rank"
desc: "A hypothetical least-maximum countercycle induces a coboundary and a strict seam rank; a boundary identity isolates the missing cyclic estimate."
tags: []
sources: []
id: L5209
statement: "Assume a nonterminal positive integer shortcut 3x+1 cycle (n_i) has least possible maximum M. Set p=length(n), e_i=n_i mod 2, E=sum_i(2e_i-1)>0 and H_i=sum_{j<i}(2e_j-1). There is an integer F on [1,M-1], with F(1)=0, satisfying F(x)-F(T(x))=2*(x mod 2)-1 whenever T(x)<M. The rank R(i,x)=pF(x)+pH_i-Ei on the balanced seam graph of L5208 drops by E on a match, by zero on an insertion, and by EL on a deletion of length L. With Delta F(a)=F(a)-F(a-1), it satisfies E=sum_{i:e_{i-1}=1} Delta F(n_i-2)-sum_{i:e_{i-1}=0} Delta F(n_i-1)."
status: proved
tier: 0
depends_on: [L5208]
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:21:35Z
---

# L5209: minimality supplies an exact seam rank

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5209_minimal_cycle_seam_rank/_proof|_proof]]: A hypothetical least-maximum countercycle induces a coboundary and a strict seam rank; a boundary identity isolates the missing cyclic estimate.

***

**Standing.** Author-recorded tier 0, conditional on the stated hypothetical
cycle. The rank is compatible with minimality; its construction is not a
contradiction. In particular, summing its edge equalities does not establish
a source-advancing SCC.

The [proof](_proof.md) uses the exact move class of
[[theory/models_computation/L5208_balanced_integer_seam_graph/_index|L5208]]
to calculate the rank drops. A nonpositive upper bound on the displayed
boundary sum would contradict E>0, but that bound is open. No monotonicity
or small-gradient bound for F is available: actual terminal-basin values
include F(26)=-4, F(27)=12 and F(28)=-3.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The [[research/models_computation/finite_binary_carry_surgery/integer_seams|boundary fixtures]] test rank identities
on actual bounded unit trajectories and on native control cycles. They
also refute monotonicity and local seam totality. No unit nonterminal
source is asserted or generated.

## Roadmap

A successful boundary argument must use the entire hypothetical cyclic
source to bound the signed sum. Such an estimate is unproved here and
would settle the cycle target; it is not classified as a weaker keystone.
