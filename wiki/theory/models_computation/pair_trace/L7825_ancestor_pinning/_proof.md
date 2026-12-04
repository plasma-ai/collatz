---
name: theory/models_computation/pair_trace/L7825_ancestor_pinning/_proof
desc: "Argument and exact scope for L7825."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7825_ancestor_pinning/_proof

***

## The same ancestor throughout

Write \(h_x(y)=3^o/2^m\) for the full first-hit clock and
\(L_x(y)=x/h_x(y)\). If \(x\) is noncyclic, its first-hit segment from
any ancestor \(y\) is distinct. Every value on that segment is itself an
ancestor of \(x\), and is therefore at least \(\psi(x)\).
L6000 and \(\log(1+1/(3u))\le1/(3u)\) give

\[
 1\le \frac{L_x(y)}y
 =\prod_{u\text{ odd on the segment}}\left(1+\frac1{3u}\right)
 \le \exp\left(\frac K3\psi(x)^{-1/40}\right)=\beta(\psi(x)).
\]

Multiplication of the paid endpoint inequalities along this actual
segment gives

\[
 \Phi(x)\le (L_x(y)/y)^2\Phi(y).
\]

Take the attained ancestor \(y=\psi(x)\). For a general positive
\(\Phi\), a minimum of its values over all ancestors need not be
attained; an infimum is permissible, but is unnecessary here. A potential
on histories or affine pairs is covered only after an endpoint function
with the stated Bellman inequality has been obtained.

For a birth-one discounted first-hit kernel, positive carry gives

\[
 f(x)=\sum_{y\in\operatorname{anc}(x)}L_x(y)^{-2}q_x(y)
 \le\sum_{y\in\operatorname{anc}(x)}y^{-2}
 \le\sum_{y\ge\psi(x)}y^{-2}<\frac1{\psi(x)-1}
\]

when \(\psi(x)\ge2\). Payment is not used in this upper bound.
Conversely \(f(\psi(x))\ge\psi(x)^{-2}\), and multiplication of
\(f(Tu)\ge g(u)^8f(u)\) gives the stated lower bound.
A birth weight \(a_y/y^2\) would instead give
\(\beta(\psi)^{-8}a_\psi/\psi^2\); birth one cannot be omitted.

## Record rank and free refunds

Let \(\operatorname{rb}(z)\) be the original sources whose running
record chain visits \(z\), including \(z\) itself, and let
\(R(z)=\min\operatorname{rb}(z)\). If the first-hit path from
\(R(z)\) to \(z\) has an intermediate value \(u\), then starting
at \(u\) still reaches \(z\) as a new record. Thus
\(u\in\operatorname{rb}(z)\), so \(u\ge R(z)\).
The proof of L7822 therefore replaces its uniform completion factor
\(B\) by \(\beta(R(z))\). Its self-source mass at \(R(z)\) is
at least one. Hence, on the stated noncyclic chain in its free-donor class,

\[
 \frac{W_z}{z^2}\ge
 \frac{\beta(R(z))^{-8}}{R(z)^2}-\frac1{z-1}.
\]

The upper estimate \(W_z/z^2\le\sum_{y\in\operatorname{rb}(z)}y^{-2}\)
is general. The displayed free-donor error must not be reused for
nonfree donors: L7827 indexes their outstanding terms by earlier
physical maximum instead of original label.

If \(\phi(z)\le z\) and \(\phi(S(n))\le\phi(n)\), then
\(\phi(z)\le\phi(y)\le y\) for every original \(y\) in the
record basin. Thus \(\phi(z)\le R(z)\). The rank \(R\) itself
satisfies these inequalities, so it is the greatest such function.
It is not the least: the constant function one is already smaller.

## Equivalence and its limits

The set \(\{x:\psi(x)\le Y\}\) is exactly the union of the
forward orbits of the finitely many integers \(1,\ldots,Y\).
It is bounded for every \(Y\) exactly when every integer orbit is
bounded. Similarly, \(\{z:R(z)\le Y\}\) is the union of their
running records. An unbounded integer orbit has arbitrarily high
records; a bounded orbit has finitely many values. This proves both
properness equivalences, allowing ordinary positive cycles.

No bound on
\(\psi(x)^2\sum_{y\in\operatorname{anc}(x)}y^{-2}\) follows from
the argument. In particular it gives no constant-factor asymptotic with
both factors tending to one. Target equivalence does not prohibit a
construction of the corresponding certificate. It identifies what that
construction must prove.

One related conditional calculation is safe: if bounded positive \(f\)
satisfies \(f(Tx)\ge g(x)^8(1+\delta(x))f(x)\), \(\delta\ge0\),
on a hypothetical divergent fixed source, finite completion bounds
\(\prod(1+\delta)\), hence \(\sum\delta<\infty\) on that orbit.
A separate arithmetic proof of divergent gain would give the desired
contradiction. Counting total gain by unweighted basin mass alone omits
the positive own-slack term and is not justified.
