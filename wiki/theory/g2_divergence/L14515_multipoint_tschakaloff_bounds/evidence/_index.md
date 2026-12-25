---
name: theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence
desc: |
  Enclose the four multipoint thresholds and check the supporting
  line for exponent 38. Test derivative costs, column cancellations
  and the two series for alternating runs with fixed prefixes.
tags: []
sources: []
created: 2026-12-24T02:14:26Z
updated: 2026-12-24T02:14:26Z
---

# theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence

[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|..]]

[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence/main.py
~~~

Allow a few seconds. Both modes use exact integers and fractions,
the standard library and the repository checker. The program
contains all inputs. The optional `--quick` flag reduces the grid
parameter $B$ from four to two and keeps all scalar checks.

## Strict margins

Sum the first $N=80$ terms of $\sum_{j\ge0}(aj+b)^{-2}$ and put
$x=aN+b$. The remaining sum lies between
$$
 \frac1{ax}+\frac1{2x^2}
 \quad\text{and}\quad
 \frac2{a(2x-a)}.
$$
By convexity, the trapezoid sum dominates the integral from
$N$ to infinity. The midpoint sum is bounded by the integral
from $N-1/2$ to infinity. Apply the same bounds with $(a,b)=(1,1)$
and multiply by six to enclose $6J=6\sum_{j\ge1}j^{-2}$. Use
opposite endpoints in the quotient defining $Z(a,b)$.

For each $1\le m\le s$ take the larger of the two row
contributions in the [proof](../_proof.md) at each endpoint
and add the column contribution $Z(m+2,s+2)$. This encloses
$C$ and hence $R=D-\beta-C$. Check the parameter restrictions,
$0<R_-<R_+$ for the resulting bounds, and the following
strict inequalities.

| $s$ | $\tau$ | $c$ | $W=D+A$ |
| --- | --- | --- | --- |
| 2 | 0.193 | 0 | $W>1.73180 R_+$ |
| 2 | 0.162 | 0.014 | $W>1.73233 R_+$ |
| 3 | 0.135 | 0 | $W>1.43504 R_+$ |
| 3 | 0.116 | 0.006 | $W>1.43514 R_+$ |

In the first row with $m=2$ use the tangent at $u=39/40$.
Its slope $S$ and value $E$ at one are
$16348621/8000000$ and $20341/31250$. Check $2\tau<u<1$,
$E-S(1-2\tau)<0$, $3^{306}<2^{485}$ and
$$
 0<S<38\bigl(E-(485/306)R_+\bigr).
$$

## Finite filter checks

For each row put $\rho=\tau+sc$. Subdivide both $[0,\rho]$ and
$[\rho,1]$ into $5B$ equal intervals apiece. On the resulting
square grid compare the four values
$$
 -\frac{(x+y-a-b)^2}{2}+\frac{b^2}{2s}
 -\frac{sc^2}{2}\mathbf{1}_{a=\rho},
 \qquad a\in\{\tau,\rho\},\quad b\in\{0,y\}.
$$
The minimum occurs at $(\tau,0)$ if $x+y/s\ge\rho$ and at
$(\tau,0)$ or $(\rho,y)$ otherwise. The grid includes points on
the dividing line. This covers 6724 pairs across the four rows,
or 1764 in quick mode.

Take $q=3/2$ and multiplicities $(2),(1,1),(3),(2,1),(1,1,1)$,
using the required initial segment of the points $2,-1,5$.
For each point $\alpha$, derivative order $\sigma$ below its
multiplicity and $1\le r\le B+1$, form the sequence
$$
 q^{-kr-r(r+1)/2}\frac{d^\sigma}{d\alpha^\sigma}\alpha^{k+r}.
$$
Apply the two row levels $0,1$ and then the column levels
$-1,\ldots,-l$ for each $1\le l\le B$. Check that the seven
outputs at $-3\le k\le3$ vanish together exactly when $r\le l$.
This tests 260 sequences with their chosen column lengths, or
78 in quick mode. The surviving terms test that the filter
does not simply return zero for every input.

## Alternating runs

Take $1\le a,b,G,H\le B$ and $1\le D\le5$. Use the first five
terms of each series for the word formed by the five blocks
$$
 1^{a+Dj}0^G1^{b+Dj}0^H,\qquad 0\le j<5.
$$
This includes cases where the first series argument has an
even denominator. With $A$ the first argument and $q$ the
base in the run formula, the first omitted term has
$$
 v_2(A^5 q^{-15})=5(a+b+G+H)+25D.
$$
This exceeds the length of the five blocks by $5D$. Later
terms have larger valuation. The second series gains another
$5D$ bits at that term.

Prepend every binary word through length four, including the
empty word. Apply its inverse branches in reverse order to the
truncated start. Reduce modulo two to the power of the entire
word length and read the shortcut parities directly. Compare
all 39680 words, or 2480 in quick mode. Also check the negative
sign of the determinant of the rows
$(2^G-1,2^{G+H}-2^G)$ for each pair of splittings of a fixed
total gap in this range, ordered by increasing $G$. There are
14 pairs, or one in quick mode.

These finite tests check steps in the argument. They do not
establish the general determinant bounds, linear independence
or the asymptotic approximation estimates.
