---
name: theory/g0_cycles/L2782_terminal_four_maximum_descent/_proof
desc: "Return identities, all-phase peak comparisons, and the original maximum rank."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2782_terminal_four_maximum_descent/_proof

Use F_e(x)=(3x+1)/2^e and H(x)=(7x+2)/9. The dictionary is

\[
 E\mapsto E,\qquad
 G_0\mapsto(1,2,3),\qquad
 G_r\mapsto(1,1,(2,1)^{r-1},2,2,3)\quad(r\ge1),
\]

and

\[
 W_r\mapsto(1,1,(2,1)^{r-1},3)\quad(r\ge1).
\]

For G_r the common counts are (2r+3,3r+6), and direct summation gives

\[
 c_G=135\,9^r-116\,8^r,\quad
 D_G=64\,8^r-27\,9^r,\quad
 c_V=99\,9^r-76\,8^r,\quad
 9c_V=7c_G+2D_G.
\]

The last identity is exactly F_V H=H F_G. For W_r, the same calculation
uses c_W=15\,9^r-14\,8^r, D_W=4\,8^r-3\,9^r, and
c_target=11\,9^r-10\,8^r. Thus all word identities hold for arbitrary r,
not just the finite test range. Concatenation closes the target and
L2781 proves its full ordinary integrality. H is positive on positive x.

For a source G_r at boundary x>0 put

\[
 t=F_{P^r}(x)=(9/8)^r(x+5)-5,\qquad Z=(9t+5)/4.
\]

Every P boundary increases, its intermediate odd-one phase is below Z,
and the two terminal odd-one phases rise to Z. Thus Z is the maximum
among the source phases of this block, excluding its final boundary.
For r>=1 the corresponding target peak is

\[
 Y=(14t+7)/9=(56Z-7)/81<7Z/9.
\]

Indeed, the first two odd-one steps reach the first possible peak; each
subsequent (2,1) return increases it, and the final (2,2) steps decrease it.
The initial boundary is smaller too. For r=0 the three target phases are
(7x+2)/9, (7x+5)/6, (7x+7)/8; each is below 7(9x+5)/36.
An E block contributes just its boundary H(x). Taking maxima over a
cyclic concatenation of E and G_r gives

\[
 M'\le(7M+2)/9<M
\]

when M>1.

For the contextual pair W_r G_s, retain t=F_(P^r)(x). The W_r target
peak is Y=(14t+7)/9 and its source exit boundary is b=(3t+1)/4.
The following G_s source peak is at least

\[
 (9b+5)/4=(27t+29)/16,
\]

which exceeds Y by (19t+149)/144. All target phases of W_r are therefore
strictly below a source phase in the next block. The G_s comparison
already proved handles the rest of the pair. Together with E blocks,
this proves a strict global maximum decrease on the larger grammar.

The full target counts remain (K,A). A nontrivial ordinary source has
A<2K, so the target cannot be the fixed point 1. The target primitive
period is at most the original K. Strict maximum decrease therefore
decreases the stated lexicographic rank without treating a repetition as
a shorter source.

For a concrete forcing control, G_7 has counts (17,27). Scaling by its
reduced denominator d=5077565 gives a literal integer 3x+d source with
maximum 2144607121 and target maximum 1482252541; both primitive periods
are 17. This example checks a construction, not ordinary-source coverage.
