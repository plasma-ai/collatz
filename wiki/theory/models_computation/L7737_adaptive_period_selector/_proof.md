---
name: theory/models_computation/L7737_adaptive_period_selector/_proof
title: "A finite source selector for an unbounded period parameter: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A finite source selector for an unbounded period parameter: proof

***

This proves [[theory/models_computation/L7737_adaptive_period_selector/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

Set $H=g^3h$ and $J=g^4h$. Their triples are

\[
H:(531441,524288,1029665),\qquad
J:(43046721,33554432,100442225).
\]

Strip leading halvings and inspect at most six compressed chunks, as in
[[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|the compression construction]].
Select the repetition count of each observed complete $J$ chunk, the
parameter $1$, and

\[
M=2+\sum\{\text{repetition count of each inspected chunk}\}.
\]

One may also select the second chunk's $J$ count plus one when the first
phase is a proper $J$ suffix. This extra candidate is harmless.

Fix a valid prefix of a rotation of $HJ^m$. Apart from its possibly
incomplete first and last phases, it consists of complete $H/J$ phases.
An $H$ marker means the final $h$ of an $H$ block in that chosen rotation,
not an occurrence of $ggg$ inside $J$.

If the prefix contains two $H$ markers, the intervening $J$ run has
exactly $m$ complete phases and is an actual maximal $J$ chunk, since
both its neighbors are $H$. Before it there can be only an initial
incomplete phase, a residual initial $J$ run and the first $H$.
An initially shortened $J$ may look like $H$, coalescing two observed
$H$ phases into one chunk; this decreases the number of chunks.
Thus the complete intervening $J$ chunk is among the first six, and
$m$ is selected.

If the prefix contains at most one $H$ marker, its completed $J$ phases
occupy at most two runs separated by that marker, with at most one
shortened initial phase and one unfinished final phase. Their total is
less than $M-1$. A rotation of $HJ^M$ reproduces the whole prefix:
place its $H$ at the same position if one occurs, and leave enough $J$
phases on either side; otherwise start inside the long $J$ run.
An unfinished final $H$ has at most three $g$ letters, also a prefix
of $J$. Initial suffix ambiguity is covered by choosing the rotation.
An incompatible actual phase already ends the match and adds no case.
All chunks used in this reasoning occur among the first six.

This proves prefix dominance. A forward-closed basin containing an
endpoint contains every later actual endpoint. Hence if any parameter's
last prefix reaches $B$, a dominating selected prefix does too. The
reverse inclusion is immediate. The finite algorithm therefore equals
the semantic union, inherits its exact clocks and forward closure, and
inherits its rank patch from
[[theory/models_computation/L7736_periodic_predecessor_closure/_index|L7736]].

With $B=B_4$, the retained positive sources for $HHHJHJHJ$ and
$JHHJHJHJ$ still have unpaid first edges. The selector proves finite
extraction of the stated union, not complete subsystem coverage or
synchronous recognizability.
