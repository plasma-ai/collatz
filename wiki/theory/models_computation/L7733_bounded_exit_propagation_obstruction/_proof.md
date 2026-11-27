---
name: theory/models_computation/L7733_bounded_exit_propagation_obstruction/_proof
title: "Bounded exit propagation fails but repeated blocks compress: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Bounded exit propagation fails but repeated blocks compress: proof

***

This proves [[theory/models_computation/L7733_bounded_exit_propagation_obstruction/_index|the stated claim]] at author standing.


Use the definitions and proved phase/rank properties of
[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]].
Let $H$ mean three $g$ moves followed by $h$, and put

\[
a=531441=81^3,\quad d=524288=2\cdot64^3,\quad
c=1029665,\quad D=a-d=7153.
\]

Direct composition gives $H(A)=(aA+c)/d$. For $j\ge1$, let
$c_j=c(a^j-d^j)/D$, an integer. Choose a positive integer $b$
with

\[
d^j b\equiv c_j\pmod{a^j},\qquad b\equiv1\pmod{64},\qquad
A=(d^jb-c_j)/a^j>0.
\]

The first coefficient is invertible, the two moduli are coprime, and
adding their product makes $A$ positive. This fixes one ordinary
integer before the path begins. The complete native word
$(U^3E)^j$ from $4A$ ends at $4b$; final integrality forces all
intermediate native guards. Every endpoint at a block boundary is a
multiple of four. One can also recover boundary integrality backwards:
at an $H$ boundary $A_i=(dA_{i+1}-c)/a$ has odd denominator;
the integral native value $4A_i$ therefore forces $A_i\in\mathbb Z$.
Positivity and the endpoint $4b>2$ retain the halt guard.

Each boundary $A_i$ is odd: the backward numerator is even minus
odd. Each internal phase terminal $A_{i+1}$ is thus odd, so the
preceding $g^3$ endpoint $2A_{i+1}$ has valuation exactly one
and admits no $g$. Exactly three $g$ moves were enabled. The
final $b\equiv1\pmod{64}$ is a raw exit; every earlier boundary
has an enabled $g$ by the following prescribed word. All phases
expand, since $a>d$ and $c>0$.

For $j=k+1\ge2$, the source is outside $B_k$, its terminal after
the first phase is a non-exit $H(A)>A$, and hence $R_k(A)=(0,0)$.
After its first $g$, the remaining two $g$ moves and halving
contract relative to this larger source, by the two-move inequality
in L7732. There are still $j$ maximal phases to exit, counting the
current unfinished phase, so this new source is also outside $B_k$.
Its rank is $R_k(g(A))=(H(A),3)>(0,0)$. This gives the failure for
every fixed depth without inferring an infinite path.

The same construction has a stronger repeat certificate. Define
$Z(A)=DA+c>0$. Then

\[
Z(H(A))=aZ(A)/d.
\]

Since $b\equiv1\pmod{64}$, $v_2(Db+c)=1$. Multiplying the
identity backwards through $j$ repetitions gives

\[
v_2(Z(H^i(A)))=19(j-i)+1\quad(0\le i\le j).
\]

The negative centre is $-c/D$, so its budget is finite at every
positive source. An infinite admissible run of this one block is
impossible, although arbitrarily long finite runs exist. This compresses
the failed bounded propagation family; changing between different
compressed blocks remains unpaid. No obstruction to all automatic
comparisons or to more expressive guarded rewrites follows.
