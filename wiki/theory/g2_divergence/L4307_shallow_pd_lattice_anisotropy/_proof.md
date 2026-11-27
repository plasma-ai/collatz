---
name: theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy/_proof
title: Proof of L4307
desc: |
  Complete author argument for L4307, with its scope and controls.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Proof of L4307

***

**Verification.** Author-recorded; no independent review is claimed.


Let $m$ be a positive multiple of four, $a=9^m$, $b=8^m$.
First construct the required exponent. For every $h\ge1$,

\[
v_3(4^h-1)=1+v_3(h).
\]

For $3\nmid h$, the geometric sum is $h\not\equiv0\pmod3$.
Replacing an exponent by three times itself raises the valuation by
one, since for $x\equiv1\pmod3$ the factor $x^2+x+1$ has
valuation one. This proves the identity and shows that $4$ has order
$3^{2m-1}$ modulo $3^{2m}$. Its powers therefore fill the subgroup
$1+3\mathbb Z/3^{2m}\mathbb Z$. Choose $j$ with
$4^j\equiv-5$ there. Adding the odd order makes $j$ odd if needed,
and adding twice the order enlarges it arbitrarily without changing
parity. Then $k=2j$ satisfies all required conditions.

Define

\[
z_0=\frac{b(2^k+5)}a-4. \tag{1}
\]

The quotient is a positive odd integer times $b$, minus four; in
particular $z_0\ge2$. The block map for $110$ is
$z\mapsto(9z+4)/8$, so after $j$ blocks,

\[
z_{3j}+4=\frac{8^{m-j}(2^k+5)}{9^{m-j}}.
\tag{2}
\]

For $j<m$ this is divisible by eight, with an odd remaining factor.
Thus $z_{3j}\equiv4\pmod8$, which makes the next three actual
bits $110$ and their depths $2,1,0$. At $u=3m$ the state is
$2^k+1$. Its next $k$ states are obtained by zero branches, reaching
$2$, then the cycle $2,3$. This proves the entire ordinary orbit,
not merely a finite parity realization.

Depth is everywhere at most two, so the depth-two cut at zero is pd.
At cut one, the next depth-two state is two steps away; for all
$h\ge2$, $3\cdot2-2h\le3$. At cut $u$, depths are zero for
$h<k$, and at most one thereafter; $k\ge2$ suffices for its pd
inequality. The displayed three cuts have depths $2,1,0$.

Modulo five, $a\equiv b\equiv1$ and $2^k\equiv4$, so all three
states are zero. Their aligned rows are

\[
X=(b/2,0),\qquad Y=(a-b,4(a-b)).
\]

Here $5\nmid b/2$ and $5\mid a-b$. A combination $cX+fY$
is coordinatewise divisible by five exactly when $5\mid c$.
Thus [[theory/g2_divergence/L4306_three_return_phase_elimination/_index|L4306's projection]]
has basis $X,Y/5$ and index gain five.

Any lattice vector independent of $X$ has second coordinate at least
$4(a-b)/5$ in absolute value. For $m\ge8$ that exceeds $b/2$,
so the shortest vector is $X$ up to sign. The ratio of the second
successive minimum to the first is at least

\[
\frac{4(a-b)/5}{b/2}
=\frac85\left((9/8)^m-1\right)\longrightarrow\infty. \tag{3}
\]

This works for Euclidean and $\ell^1$ norms. It disproves a bound
depending only on the shallow depth ceiling for these projected lattices.

## Full content and source dependence

The entire word $(110)^m$ has

\[
(A,E)=(a-b,4(a-b)),\qquad g=a-b.
\]

Its primitive form is $z+4$. At (1) its exact two-adic valuation is
$3m$, because $(2^k+5)/a$ is odd. The height is five. This useful
finite form remains after **all** inherited content is removed; the
small-modulus projection is not a substitute for that normalization.
The large sources in (1) vary with $m$ and easily pay the integer
consumer bound. Their convergent orbits refute neither L528 nor a
divergence-conditioned shape estimate on one fixed source.

The evidence retains compact parameters $m=4,12,20,28,44,68$.
For $m=4$, $k=266$, it replays the full positive orbit and checks
the three pd conditions through the final cycle. For larger parameters
it verifies the modular construction and exact lattice quantities
without materializing $2^k$. Equations (1)--(2), not a claimed
astronomical replay, establish those complete orbits.

The $3x-1$ block has the zero form $z-4$ at its positive cycle.
The quinary control changes both the growth multiplier and the
shifted integer lattice; it is not silently assigned (1).
