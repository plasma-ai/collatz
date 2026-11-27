---
name: theory/models_computation/L7736_periodic_predecessor_closure/_proof
title: "Periodic predecessor closure with an exact source clock: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Periodic predecessor closure with an exact source clock: proof

***

This proves [[theory/models_computation/L7736_periodic_predecessor_closure/_index|the stated claim]] at author standing.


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

## Maximal prefix of one rotation

For each cyclic rotation of $W$, use its own offset $c$ and set
$D=a-d>0$, $L=\log_2d$, and $Z(A)=DA+c>0$. The longest complete
repetition count and resulting endpoint are

\[
j=\lfloor v_2(Z(A))/L\rfloor,\qquad
A_j=\frac{a^j(Z(A)/d^j)-c}{D}.
\]

There is no reserved bit here: boundaries are arbitrary macro boundaries,
not maximal-phase boundaries. The transformed numerator is divisible by
$D$ because $a\equiv d\pmod D$ and $d$ is invertible modulo the odd
integer $D$. Final integrality supplies every intermediate guard by the
opening observation. After these copies, simulate the rotation until its
first failed guard, requiring fewer than $|W|$ further letters. Otherwise
one more complete copy would contradict maximality of $j$.
This computes the maximal valid prefix, its endpoint $Y$ and its length $t$.

## Basin construction

Keep every member of $B$. For a remaining top $A=2^qC$ with $C$ odd,
test each rotation at $C$ and admit $A$ whenever its last prefix endpoint
$Y$ lies in $B$. Assign the clock $q+t+\tau_B(Y)$. All successful tests
give the same clock because the subsystem path and its first raw exit
are unique.

A successor within a matching prefix follows the next cyclic rotation
to the same mismatch. If stripping leading halvings passes that mismatch,
the mismatch was already in $B$, so the extra steps remain in $B$.
Successors already in $B$ remain there. This proves forward closure;
the initial stripping gives closure under every halving ancestor.
All admitted clocks therefore drop by exactly one on an actual edge.

Use the original rank outside $E_W(B)$ and $(0,\tau)$ inside it.
The patch argument of
[[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|L7735]]
preserves all original paid edges. A formerly patched edge inside $B$
retains its actual clock; a formerly paid edge outside $B$ either retains
both old ranks or enters the larger basin from a positive first coordinate.
Thus it too remains paid. Lexicographic $\mathbb N^2$ is the certificate.

For example, $W=HJ$ and $B=B_2$ include every $(HJ)^j$ followed by a
$B_2$ tail. A mismatch can occur only after that tail begins, and then
lies in $B_2$. Closing additionally under $HJJ$ repairs the retained
$HJJ$ repetitions missed by the first closure.

This operation is a finite arithmetic program for each word; it need
not be a synchronous automaton. A finite-control lift through the native
steps of an included block follows the exact source inverse as in the
original checkpoint construction. Edges outside the subsystem still need
a covering and gluing argument.

## Limit of fixed catalogues

A fixed finite catalogue used for finitely many closure layers does not
cover every periodic $H/J$ source. Choose $Q=HJ^m$ not commensurate,
up to rotation, with any selected period. Its infinite word and each
selected rotation have bounded common prefix, since agreement past the
product of their periods forces eternal agreement. Thus each closure
layer removes only a uniformly bounded prefix of $Q^j$. A fixed $B_k$
also covers only a bounded number of its alternating phase chunks.
For large $j$, the positive CRT source ending at a raw exit remains
outside the constructed basin. This argument is restricted to fixed
catalogues and finitely many layers; source-adaptive words survive it.
