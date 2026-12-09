---
name: theory/models_computation/L12347_proper_completion_guarded_donor/_proof
title: "Proof of L12347"
desc: "Complete author derivation with original source, all denominator and content costs, and exact control boundaries."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L12347

Author-recorded proof of [the precise statement](_index.md).

## Completion is finite and proper on the full divergent set

Let DIV be all positive ordinary integers whose literal shortcut 3x+1
orbits tend to infinity. For N in DIV use the whole original clock
A_j=3^o_j/2^j and define t_j=x_j/A_j. Then

    t_(j+1)/t_j=1+e_j/(3x_j),   t_0=N.

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite distinct-path reciprocal estimate]]
sum_(j<=m)1/x_j<=K for every m, K=8/(1-2^(-1/40)). Its counting mechanism is: length-k parity words biject with residues modulo 2^k;
those with more than 3k/5 odd letters number less than 2^(39k/40);
the other starting values <=2^k have endpoints <2*3^(3k/5).
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
On one distinct ordinary path those nonterminal endpoints are distinct,
and the last k states contribute at most k to the count. Dyadic shell
summation proves the displayed reciprocal estimate. The exact numerical
certificates are 5^40<2^55*3^24, 3^24<2^39, 3^40<2^79.

A divergent deterministic positive integer path has no repeated state.
Thus log(t_j/N)<=K/3 for all j, and monotonicity gives

    L(N)=lim t_j,   N<=L(N)<=N exp(K/3)<infinity.      (BB1)

This is [the bounded completion used by the native inverse argument](../../../research/models_computation/native_source_modules/boundary_compactness.md),
with its full positive-source and distinctness hypotheses.

If DIV is nonempty, choose any N0 in it and put R=L(N0). Every N with
L(N)<=R lies in the finite set {1,...,floor R}, by (BB1). That set
contains at least N0. Choose the least pair (L(N),N) in its intersection
with DIV. Any source outside the finite set has L(N)>=N>R, so this is
also the global least pair over the full DIV. There is no need to
compute R, decide DIV, or compare infinitely many real numbers to prove
existence. The completion is proper as a function on ordinary sources.

Consequently existence and finite positive completion of the global
minimum follow from DIV nonemptiness and the already held native bound.
This supplies the completion-minimum hypotheses of the donor argument. A minimum restricted only to the block
language is not substituted for the minimum over all DIV.

The clock cocycle is also exact: for any literal prefix of length m,

    L(T^m(N))=A_m L(N).                              (BB2)

In particular an even N cannot minimize completion, since N/2 remains
in DIV and has completion L(N)/2. The direct literal check of 1<=N<=19
shows that none belongs to DIV, so any such global minimizer is >19.

## The full native head and the common future

Let A=110 and B=101. Suppose the one original n has an infinite word
in this block language, begins with

    AAABBABBABABAA,

and is 1 modulo 3. Put b=(5n+19)/6 and F(x)=5(x+3)/2. The source
is odd, so b is integral; n>19 gives 0<b<n.
The coefficient pair (5,19) is primitive and the whole denominator 6
is paid by those parity and modulo-3 guards. The full donor head is

    H=111111111010111011101110101010100111110010.

Write W for the 42-bit expansion of the displayed input prefix. For
T_U(x)=(3^O(U)x+C(U))/2^|U|, direct composition gives

    |W|=|H|=42, O(W)=28, O(H)=29,
    19*3^28+2C(H)=5C(W)+15*2^42,
    T_H(b)=F(T_W(n)).                                (BB3)

Both the slope and constant are retained in the last identity. The
input endpoint T_W(n) is odd because the infinite block word continues
at an odd boundary. Thus F(T_W(n)) is an ordinary integer.

Why this forces the entire head: starting at an integer, the first
wrong prescribed branch produces an odd numerator over 2. Every later
branch has odd multiplier and increases the denominator exponent by
one; its integer injection cannot remove the odd numerator. Hence a
terminal integer rules out every earlier wrong parity. Positivity is
preserved by both prescribed branch formulas. Thus H is the literal
positive integer head of b, not merely a formal affine identity.

The three elementary block maps are

    T_110(x)=(9x+5)/8,
    T_101(x)=(9x+7)/8,
    T_011(x)=(9x+10)/8.

They give the exact identities T_110 F=F T_110 and T_011 F=F T_101.
Each next input boundary is odd, so each next output boundary under F
is integral. Applying the same no-denominator-recovery argument block
by block proves the entire actual companion future, with output blocks
110 and 011. Both block clocks are 9/8. Input boundary values increase
at least geometrically, and F is positive with slope 5/2, so both
native futures diverge, including between boundaries.

The additive 15/2 in F vanishes after division by (9/8)^k. Hence
L(F(x))=(5/2)L(x) at these boundaries. Use (BB2) on both original
histories in (BB3):

    B_H L(b)=(5/2)A_42 L(n),
    A_42=3^28/2^42, B_H=3^29/2^42,
    L(b)=(5/6)L(n).                                  (BB4)

The full 42-step donor has one additional odd step; replacing either
original clock by an equal-clock convention would give the wrong price.

If a global minimizing divergent n has this infinite language, prefix
and residue, (BB4) produces an ordinary divergent b with strictly smaller
completion, contradicting global minimality. The n>19 guard and the
positive finite completion needed here were supplied above. Alternatively,
b<n also excludes this guarded family from a least-n divergent source.
Neither statement places an arbitrary minimum in this family.


For 3x-1 the constants become F(x)=5(x-3)/2 and b=(5n-19)/6, with
native integrality guard n=2 mod3. Positive signed cycles have completion
zero, so they do not meet the positive-completion premise of (BB4).
The monotone lower bound L(N)>=N used in (BB1) is a plus-sign statement.
For 5x+1, the same proposed companion pattern forces F(x)=7x/2+35/34;
its numerator 119x+35 is 1 modulo 17 and can never be an ordinary
integer. Also the ternary reciprocal-counting threshold does not transfer
to multiplier five. These are the precise failures of false control
conclusions, not generic claims about all signed or quinary methods.

The [evidence entry point](../../../research/models_computation/native_source_modules/evidence/main.py), through `util/completion.py`, checks the complete affine coefficients and clocks,
both block conjugacies, 96 literal continuations (all five-block binary
tails, three ordinary realizers each), their full positive integer heads
and common boundary endpoints, the native signed/quinary constants,
the three reciprocal certificates and the small original sources 1..19.
All checks are active and pass under python -O. The generated JSON is
reconstructible output. No independent tier is claimed by this replay.

The actual remaining gap is acquisition at the unchanged minimizing
source, or an originally priced donor for every other admissible class.
The exact 14-block prefix, residue, infinite continuation language and
complete native source clocks are still required. Later anchors must
pay their incoming original clock. A fixed source controls its own
completion, but this gives no mixed-source stabilization, arbitrary H1
reset supplier, complete dictionary acquisition, or all-source occurrence.
The [bounded-offset controls](../../../research/models_computation/native_source_modules/exact_offset.md) satisfy a different rule
and do not enter this literal +1 argument.
