---
name: theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_localization
title: "Fixed-state localization of the complete residual"
desc: "A nonempty unbounded integer component forces a persistent positive residual at a fixed finite state; the boundary at 1 is essential."
created: 2026-10-27T16:57:36Z
updated: 2026-10-27T16:57:36Z
---

# Fixed-state localization of the complete residual

***

These supporting arguments are author-recorded, tier 0. They sharpen the
consumer in the [main proof](_proof.md), without supplying its arithmetic
upper estimate. They apply to \(T_c(n)=n/2\) for even \(n\) and
\((3n+c)/2\) for odd \(n\), with \(c\in\{1,-1\}\).

## A charge in a finite prefix

Put \(a(x)=\lfloor x/2\rfloor\), \(b(x)=\lfloor(3x+1)/2\rfloor\)
for both signs, and \(g(x)=x(x+1)\). Let \(S\) be a nonempty set with
\(\mathbf1_S(T_cn)=\mathbf1_S(n)\), and write

\[
F_S(x)=\sum_{n\le x}\mathbf1_S(n),\qquad
\Delta_S(x)=F_S(x)-F_S(a(x))-\tfrac13 F_S(b(x)).
\]

Suppose first that \(1\notin S\), and fix \(n\in S\). There is some
\(2\le y<n(n+1)\) with \(\Delta_S(y)>0\). Indeed, the
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|exact count normalization]]
gives \(h=Ph+\Delta_S/g\), where \(h=F_S/g\) and

\[
P(x,a(x))=\frac{g(a(x))}{g(x)},\qquad
P(x,b(x))=\frac{g(b(x))}{3g(x)},\qquad
3g(a(x))+g(b(x))=3g(x).
\]

Stop this chain at 1 or at least \(L=n(n+1)\). It stops almost surely:
in the finite interior there is, from every state, a positive-probability
sequence of halving moves to 1; the minimum of these finitely many
probabilities gives a geometric bound by fixed blocks. If every interior
charge were nonpositive, optional stopping of the bounded stopped
submartingale \(h(X_{t\wedge\tau})\) would give

\[
\frac1L\le h(n)\le\mathbb E_n h(X_\tau)
\le\frac1{L+1},
\]

a contradiction. The lower terminal value is zero, and at an upper
terminal state \(v\ge L\), \(h(v)\le1/(v+1)\le1/(L+1)\).
This is a finite stopped-chain argument; it needs no assertion that the
chain extended by absorption at 1 leaves finite sets. That latter assertion
would be false: from 2, probability \(1/3\) reaches 1 immediately, so
\(\mathbb E_2[1/(X_t+1)]\ge1/6\) for every \(t\ge1\).

If \(1\in S\), a positive charge still exists, but for a different
reason. For the plus map, every integer through 5 lies in \(S\), giving
\(\Delta_S(3)=1/3\). For the minus map every integer through 4 lies
in \(S\), and \(F_S(5)\in\{4,5\}\), giving
\(\Delta_S(3)=2-F_S(5)/3>0\). Positive charge alone is therefore
not an escape signature. The zero boundary is what makes the first case
useful for the unbounded mask.

## Localization in the weighted norm

Let \(D=\{n:M(n)=\infty\}\), where \(M(n)=\sup_{t\ge0}T_c^t(n)\).
If nonempty, \(D\) is invariant and \(1\notin D\). For a fixed
positive-charge state \(y\), all bounded sources through \(b(y)\) have
finite maxima. At every sufficiently large height \(H\), their exit flags
are zero and the unbounded sources' flags are one. Thus the sum of all
signed exit coefficients is \(\Delta_D(y)\), and

\[
C(y,H)\ge\Delta_D(y)\ge\tfrac13.
\]

For \(2\le x<R\) and \(H\ge2R\), choose the power of two \(Y\)
with \(Y\le x<2Y\). Its term is present in the definition of \(W\),
and its weight is \(Y/R\). Consequently

\[
W(R,H)\ge\frac{Y C(x,H)}{x(x+1)}
\ge\frac{C(x,H)}{2(x+1)}.
\]

Taking the witness \(y<n(n+1)\) above shows that, if \(n\in D\),
then for all sufficiently large \(H\) and \(R>n(n+1)\), with \(H\ge2R\),

\[
W(R,H)\ge\frac1{6n(n+1)}.
\]

This directly proves the cofinal \(W\to0\) consumer without a
predecessor exponent or a Green accessibility estimate. It does not prove
the required upper bound. The [main proof](_proof.md) shows the converse
when the height function is free; a prescribed \(H=R^3\) still needs a
separate estimate on the unresolved tail.

## Exact limiting meaning of a local certificate

Two ordinary sources belong to the same forward component when their
forward paths meet. For an unbounded component \(\Gamma\), define

\[
Q_\Gamma(x)=\sum_{\substack{n\le b(x)\\n\in\Gamma}}
\left(\mathbf1_{a(x)<n\le x}-\tfrac13\right).
\]

There are only finitely many source components at a fixed \(x\).
Bounded components eventually contribute zero exit coefficients. For any
two sources in one unbounded component, take \(H\) above their finite
paths to a meeting point; their first exits then agree. Distinct forward
components never share an exit. Taking a maximum of finitely many such
thresholds proves eventual stabilization and the exact formula

\[
\lim_{H\to\infty}C(x,H)=\sum_{\Gamma\text{ unbounded}}(Q_\Gamma(x))_+.
\]

Every nonempty unbounded component is an invariant set avoiding 1, so it
has a positive charge at some state. Hence zero limiting \(C\) at every
state is equivalent to boundedness. Zero \(C\) at one specified state
does not imply that every source there is bounded: a surviving component
can have nonpositive net coefficient. No individual hypothetical
unbounded component is asserted to exist.

## Controls and limits of the algebra

For the all-ones flag, the total signed coefficient is \(1/3\) at odd
\(x\) and zero at even \(x\). Conservative transport alone cannot turn
that positive total into a nonpositive vector. Actual certificates also
use absorption of proved bounded components: for example, the plus cycle
has zero height flag once \(H>2\). The all-ones flag fails this boundary
condition, so it is not a countermodel to that fuller construction.

Nor does the count identity hold for an arbitrary mask. For
\(f=\mathbf1_{\{2\}}\), \(F(4)=1\), while the putative sum of the
even-source and odd-image counts is 2. The invariant-set hypothesis cannot
be discarded.

The localization argument uses the exact ternary stochastic normalization
and actual integer component membership. Its minus version permits bounded
cycles. Generic signed merger bookkeeping also works for \(5x+1\), but
the ternary quadratic normalization does not transfer. None of these
observations proves impossibility of an arithmetic upper supplier.
