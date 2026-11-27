---
name: theory/g1_tower/L10460_literal_cap_obstruction_and_repairs/_proof
title: Exact finite cap failure and its retained repairs
desc: Full modular rank proves the obstruction, literal witness replay proves the repairs, and a residue-class decomposition proves all dilations.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T01:55:00Z
---

# Exact finite cap failure and its retained repairs

For [[theory/g1_tower/L10460_literal_cap_obstruction_and_repairs/_index|L10460]],
expand the equation using columns $(j,a,b)$ with $1\leq j\leq4$,
$0\leq a\leq46$, $0\leq b\leq L$. Each row is one coefficient
$(l,e)$ of $\sum q_{j,a,b}z^au^bF^j$, with $48\leq l<N$.
Zero rows are omitted and every nonzero row is retained.
The evidence reconstructs $F^j$ by exact polynomial convolution.
At $L=2,N=112$, there are $758$ rows and $564$ columns. Exact
finite-field elimination gives column rank $564$ modulo three.
The integer matrix consequently has full column rank over $\mathbb Q$,
so its integer kernel is zero.

The two retained sparse coefficient arrays specify the positive repairs
completely. The checker recomputes every formal equation, the head at
$u=2$, and both norms by integer arithmetic. All monomial coefficients
and binary specialization weights are retained; there is no silent
saturation or unpriced formal preimage.

For the dilation, all coefficients of $F(z^D,u)^j$ have $z$-degree
divisible by $D$. The head at $48D-1$ depends only on the columns with
$a\equiv D-1\pmod D$. Write $a=Dr+D-1$. The degree bound gives
$0\leq r\leq46$. The cancellation rows in this residue class are
$l=Ds+D-1$ for $48\leq s\leq111$, exactly the undilated system.
Thus every column coefficient in this class vanishes and so does the
head. No rank assertion about the other residue classes is required.

Finally the finite original exit is preceded by the positive odd integer
$388339264048182751025151620190499579817$, congruent to one modulo four.
Its shortcut image is the stated $x_0$. The checker follows this same
$x_0$ through the full long prefix and its shorter normal prefix,
checking every parity and every even-letter coefficient. With $C=x_0+1$,
the corresponding evaluated forms have respectively dyadic valuation
$124,104$ and bit length $596,591$; neither vanishes. The large fixed
source factor prevents a contradiction from these finite prices.
No infinite ordinary realizer is asserted.
