---
name: theory/models_computation/L5209_minimal_cycle_seam_rank/_proof
title: "Proof of L5209"
desc: "A hypothetical least-maximum countercycle induces a coboundary and a strict seam rank; a boundary identity isolates the missing cyclic estimate."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T11:10:00Z
---

# Proof of L5209

***

All source labels are at least 3, because entering 1 or 2 fixes the
terminal orbit. Restrict the unit map to vertices 1,...,M-1, retaining
edges whose endpoints also lie in this interval. Every component of
this finite functional graph either escapes or contains a cycle.
Minimality says its only cycle is {1,2}; the weights +1,-1 sum to zero.

On the terminal cycle set F(1)=0,F(2)=-1. On an escaping component
set F=0 at the vertex immediately before escape. In either case extend
backwards by F(x)=2*(x mod 2)-1+F(T(x)). This consistently defines
an integer F on the whole domain and proves the coboundary relation.

Extend H to integer indices by H_(i+p)=H_i+E. The expression
pF(x)+pH_i-Ei is periodic in i, so wraparound causes no missing term.
A match has F(x)-F(Tx)=2e_i-1=H_(i+1)-H_i and therefore rank drop E.
An insertion is an actual balanced path, so telescoping F gives zero
drop. A source deletion of length L has H_(i+L)=H_i on the lifted
indices, so the drop is EL. Adding a constant makes the finite rank
nonnegative if desired. A closed walk with positive source advance
would have a positive total rank drop, contrary to closure. This is
consistent with the consumer and the minimality assumption.

For the boundary identity, x=n_i-2 is positive and has parity e_i.
Its successor is n_(i+1)-a_i, where a_i=1+2e_i. Both labels lie in
[1,M-1]. Hence

    F(n_i-2)-F(n_(i+1)-a_i)=2e_i-1.

Sum over i and shift the second index. An odd predecessor contributes
F(n_i-2)-F(n_i-3)=Delta F(n_i-2); an even predecessor contributes
F(n_i-2)-F(n_i-1)=-Delta F(n_i-1). Odd predecessors have n_i>=5,
so every argument, including n_i-3, is positive. The asserted identity
follows. No sign for its right side follows from the coboundary relation.
