---
name: theory/g1_tower/L12056_primitive_terminal_component_clock/_proof
desc: "The exact dyadic clock and outside price retained by a terminal vanishing component of a primitive chain."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12056_primitive_terminal_component_clock/_proof

***

This is a complete author argument. All logarithms are to base two.
For a nonzero integer z, out(z) means its absolute value with every factor
two and three removed. The algebra applies to positive integer A_b; no
infinite orbit is assumed.

The definitions in the statement give sum y_i=0 by telescoping. The
source and terminal remain nonzero. Write r for the number of live links.
Every live term has outside part c_i before division by h, except that the
terminal has outside part out(A_B). Thus each c_i/h is a positive integer.
Moreover v2(g)<=v2(A_0), because the source is 3^S A_0. The terminal gives

    H/out(y_terminal/g)
      >= 2^(N+v2(A_B)-v2(g))
      >= 2^(N-v2(A_0)).

Multiplying the outside parts of the nonterminal terms, or taking their
logarithms, proves Gamma>=N-log2 V.

For a terminal-containing vanishing component I, g divides g_I and h
divides h_I. Every c_i/h_I in its definition is again a positive integer.
Deleting factors c_i/h>=1, replacing h by the larger h_I, and possibly
deleting 2^v2(A_0)>=1 proves V_I<=V. Since g_I>=g and the maximum is
taken over fewer terms, H_I<=H.

If I contains the source, v2(g_I)<=v2(A_0). The same terminal calculation
therefore proves Gamma_I>=N-log2 V_I. Without the source, the exact bound
from that calculation is

    Gamma_I>=N+v2(A_B)-v2(g_I)-log2 V_I.

Its dyadic exponent is nonnegative because g_I divides the terminal.
It cannot in general be replaced by N or by N minus the first cut clock
of a retained link. For the displayed family,

    Q=(2^N,-9),
    y=(18,3*2^N,-18,-3*2^N),
    g=6, h=1, V=2,
    y/g=(3,2^(N-1),-3,-2^(N-1)).

The first-link/terminal component has g_I=3*2^N and A_B=3, so its
remaining dyadic exponent is zero. This is an algebraic counterexample
to free component deletion, not an actual H1 trajectory.

In the rational-center representation of
[[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803]],
A_0=L(M+q_0), and the proved numerator estimate is
A_0<=(M+1)prod H(q_b). Since 2^v2(A_0)out(A_0)<=A_0, the same residual
factors and the same h^(r+1) show V<=W_star. All endpoint and denominator
prices therefore stay charged when this sharper algebraic bound is used.

For context, the fixed-dimensional Evertse consumer bounds N when
log2 H<=kappa N and V<=2^((1-delta)N), with fixed positive delta and
fixed support. It does not bound the ternary skeleton without another
hypothesis: n=(0,1), s=(0,S), A=(1,3^S) gives Q=3^S, V=1 and primitive
relation (1,1,-2) for every S>=1. On a fixed positive path the separate
envelope S<=N+O(1) supplies that missing finiteness condition. This example
does not defeat the fixed-source consumer.

The evidence enumerates 41,472 integer tuples and 41,483 vanishing
terminal subcollections, and checks both counterfamilies. The proof above
covers the unrestricted algebraic statement; the finite census is only
an arithmetic check.
