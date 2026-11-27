---
name: theory/g2_divergence/L4527_guarded_d23_affine_companions/_proof
title: "Literal affine transport from a complete finite table"
desc: "An exact parity-sensitive recurrence and bounded all-one paths prove the two conditional companion constructions."
tags: []
sources: []
created: 2026-10-27T09:55:00Z
updated: 2026-10-27T09:55:00Z
---

# Literal affine transport from a complete finite table

***

For an affine state $y=Ax+B$ with $A$ an odd 2-adic unit
and $B$ an odd-denominator rational, the input parity $e$
forces output parity $f\equiv e+B\pmod2$. Direct substitution
in the positive shortcut branches gives

\[
A'=3^{f-e}A,\qquad
B'=\frac{3^fB+f-A'e}{2}.
\tag{1}
\]

The D23 language has states $q=0,1,2,3$ and transitions

\[
0\xrightarrow1 1,\quad 1\xrightarrow1 2,\quad
2\xrightarrow0 0,\quad2\xrightarrow1 3,\quad
3\xrightarrow0 0.
\]

The claimed initial input phase is $q=3$. The evidence stores
finite sets of triples $(c,b,q)$ representing
$A=u3^c$, $B=b/2187$, for $u=29,91$. They have respectively
24 and 12 states. Every allowed edge satisfies (1) and lands
in the same finite set. The initial states are

\[
(u,c,b,q)=(29,-4,-189,3),\qquad
(91,-5,171,3),
\]

which give exactly the two displayed source formulas. Their
original congruences make $y$ an integer. It is positive at every
positive integer in the stated class. Because the input phase
also fixes its parity, (1) propagates the relation along the
actual integer orbit at every subsequent step. No independent
choice of output parity is permitted.

Each complete D23 return has multiplier at least $9/8$ and
positive affine carry. Thus the input tends to infinity. The
finite state set has a positive lower bound for $A$ and a finite
bound for $|B|$, so the literal output tends to infinity too.

The subgraphs consisting of edges with output parity $1$ are
acyclic. Their longest paths have lengths five and six,
respectively, as checked from the complete tables. Hence every
output odd run has the asserted bound. In particular its full
depth envelope is uniformly bounded, and
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
gives H2.

The same evidence retains the related $u=13,17$ tables, of
55 and 12 states and output-run bounds four and five, so the
finite operations can be compared without reconstructing a search.
No maximality of these tables among all possible affine machines
is asserted. A finite coefficient-box census would not prove
such a statement.

The supplementary graph checks give the precise limit of a
second application within these four tables. Each has exactly
one cyclic component, which is closed, of sizes $5,6,5,6$
for units $13,17,29,91$. Partial reset words are $01$ for
units $13,29$ and $011$ for units $17,91$, removing starts
from which the word is undefined. This does not require a word
readable at all incompatible input phases.

Products with output languages D23, D24 and D34 have only
simple cyclic components: lengths three and four for D23,
three for D24, and four for D34. Their input words are rotations
of $110$ or $1110$. An infinite path in such a product is
eventually periodic. The corresponding period has affine slope
greater than one and positive carry, so its unique periodic
2-adic realizer is negative. Consequently an ordinary positive
input of one of these machines cannot have an output eventually
in any of those three languages. This does not classify other
machines or other output languages.

For an original-source control, $n=15775$ follows the D23
language from clock nine through fourteen and leaves it at clock
fifteen. At its compatible phases these four tables furnish sixty
positive integral targets. The evidence computes the complete
finite forward closure of every source $1\le m<15775$ and
checks that it misses all sixty targets. This finite control
does not have the entire-future hypothesis and supplies no
counterexample to a global minimum-conditioned construction.

For the signed control, the even input $x=98$ gives $y=35$
in the first guarded phase. Its first signed output step is
$52$, whereas (1) predicts $53$. For the quinary control the
same output step is $88$. Thus these exact positive ternary
tables are not commuting constructions for either control.
The uses of ordinary integrality are the initial congruence and
the literal parity recurrence, not a formal real contraction.
