---
name: theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_proof
title: "Proof of L9584"
desc: "Dyadic spacing and a whole-divisor inequality exclude complete-word descent, while quantifying the required replacement window."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Proof of L9584

***

## Shared factors

Two ordinary integers with the same h native parity letters are congruent
modulo 2^h, by
[[theory/models_computation/L5210_seam_lattice_height_region/_index|L5210]].
Equivalently, along their common prefix the difference is multiplied by
3 for an odd letter and divided by 2 at each step. If the initial
difference has 2-adic valuation h, their first disagreement is exactly
at phase h.

Let n be a source label and y a label on a cycle with maximum below M.
If n=y, deterministic iteration makes their cycles identical, contrary
to the maxima. Thus 0<|n-y|<=M-1. Sharing h letters implies
2^h<=M-1 and h<=H=floor(log2(M-1)).
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]]
gives M<2^p, hence H<p. No output obtained by appending an arbitrary
connector to a rotation of the complete source word can decrease its
maximum. This excludes more than terminal insertions but does not
exclude changing source letters.

A single replaced source window of length L leaves a factor of length
p-L. Thus L>=p-H. For k>=103 put C=540 k^14 and
c=ceil(log2 C). L9583 gives M<C 2^(p-k)<=2^(p-k+c).
Therefore H<=p-k+c-1, and L>=k-c+1. For k=128,1024,10000
this lower bound is respectively 21,875,9805.

## The terminal insertion divisor

Keep the source equation S=DX and its ordinary integer X. For r>=1 set

    f_r=4^r-3^r,
    D_r=4^r Q-3^r A=3^r D+Q f_r,
    g_r=gcd(D,D_r)=gcd(D,f_r),
    N_r=D_r/g_r.

The gcd identity uses gcd(D,Q)=1. Since g_r<=f_r,

    N_r>=D_r/f_r=Q+3^r D/f_r>Q.                 (1)

For an integer source, the exact criterion of
[[theory/models_computation/L5202_terminal_word_insertion/_index|L5202]]
is equivalent to N_r dividing X-1. A nonterminal positive unit cycle
has X>1, while L9583 gives X<=M<Q. Thus 0<X-1<Q<N_r,
which proves failure for every r, with no search cutoff required.
For the terminal cycle X=1 the numerator is zero and all such outputs
remain terminal; this exception is essential.

This gcd reduction is an exact simplification of this particular full
numerator, not a restriction that all edited numerators transmit only
through a gcd. Rational X does not permit the same integer divisibility
argument. The size bound alone did not assume ordinary integrality.

At a positive odd offset s with integer X>s, replace X-1 by X-s.
Now (1) need not exceed X-s, and actual successful insertions occur.
The complete finite range there is D_r<=D(X-s), since

    D_(r+1)=4D_r+3^r A>D_r.

N_r itself need not increase. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|offset-235 certificate]]
has N_3=1319>N_4=1201. Its cutoff uses D_r, not N_r.

The conditional conclusion here neither supplies nor refutes the
universal selector, and does not settle L526.
