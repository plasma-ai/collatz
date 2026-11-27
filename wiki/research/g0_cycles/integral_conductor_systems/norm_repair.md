---
name: research/g0_cycles/integral_conductor_systems/norm_repair
desc: "Exact norm divisibility and complete signed one- and two-monomial correction tests on the L1056 word, with the unresolved uniform additive selector."
tags: []
sources: []
created: 2026-10-26T10:32:49Z
updated: 2026-10-26T10:32:49Z
---

# research/g0_cycles/integral_conductor_systems/norm_repair

***

## Full-conductor norm obligation

For coprime $K,A$, use the
[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053
interface]] with $\alpha^K=2$, $R=\mathbb Z[1/2][\alpha]$,
$\beta=\alpha^A-3$, and

$$
F=\sum_{i=0}^{K-1}\alpha^{K E_i-Ai}.
$$

Here negative powers are allowed because $\alpha$ is a unit in $R$.
Modulo $\beta$, $\alpha^K=2$ and $\alpha^A=3$.
Bezout for $K,A$ expresses $\alpha$ in terms of the invertible elements
two and three, and gives $R/(\beta)\simeq\mathbb Z/\Delta\mathbb Z$.
Explicitly, if $uK+vA=1$, the inverse evaluation sends $\alpha$ to
$\gamma=2^u3^v$ modulo $\Delta$; the relation $2^A=3^K$ verifies
$\gamma^K=2$ and $\gamma^A=3$. Thus the quotient is exactly the
stated group, not merely a quotient of it.
In that quotient $F=\rho/3^{K-1}$. Thus full closure is
$F\in\beta R$. The absolute odd part of $N(\beta)$ is $\Delta$,
as multiplication by $A$ permutes the $K$th roots of unity in the
product over conjugates of $\alpha^A-3$;
so closure implies that $\Delta$ divides the absolute odd part of
$N(F)$. These statements rederive the interface used here; no converse
from raw norm divisibility is assumed.

A small strict norm would prove nonclosure, but the universal raw bound
is false by
[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056]].
Its explicit primitive $(61,97)$ word has

$$
\begin{aligned}
\Delta&=31282850202880064644204601069,\\
\rho&=2652452537590595843768498026207,\\
\Omega&=\operatorname{odd}(|N(F)|)
=8410066209171275866270308341683.
\end{aligned}
$$

Exact recomputation gives
$\Omega\bmod\Delta=26262354799418541623475255191$,
$\gcd(\Omega,\Delta)=1$, and
$\rho\bmod\Delta=24693120548670413655311536411$.
Norm divisibility therefore excludes this individual word, even though
the strict raw norm inequality fails. No primality assertion about this
large conductor is used.

Complete first tests in the small prime-conductor cells $(3,5)$,
$(4,7)$, $(5,8)$, $(5,9)$ and $(6,11)$ check respectively
6, 20, 35, 70 and 252 positive words. None passes norm divisibility.
This finite sample supplies neither uniform nondivisibility nor a
prime-power selector. Selecting complex embeddings by itself gives no
integer divisibility principle.

## Exact local norm correction test

Normalize $F$ by a power of $\alpha$ to have integral coefficients and
odd norm, obtaining $F^*$. Normalize $(\alpha-1)F^*$ the same way,
obtaining $P$. The L1056 word gives a 21-term ternary polynomial $P$ of
degree below 61, with $|N(P)|=\Omega$. Since
$\alpha^{97}=2\alpha^{36}$, here $\beta=2\alpha^{36}-3$.

Test every representative in the two finite sets

$$
P+t\beta\alpha^j,
\quad t\in\{-1,1\},\quad 0\le j<61,
$$

and

$$
P+t\beta\alpha^j+s\beta\alpha^\ell,
\quad t,s\in\{-1,1\},\quad 0\le j<\ell<61.
$$

There are exactly 122 and 7320 candidates. For each, reduce modulo
$\alpha^{61}-2$, normalize by a power of $\alpha$, and compute the
integer multiplication determinant. Every candidate has nonzero norm;
none has odd norm below $\Omega$, hence none is below $\Delta$.
The [executable evidence](evidence/_index.md) retains the word and
recomputes every determinant. It does not use cached success output.

This is a finite obstruction to starting direct norm descent by these
one- or two-position signed monomial changes. It permits energy to rise,
so it is a different test from the support-energy obstruction of L1056.
It says nothing about coefficients of larger magnitude, dyadic
coefficients, larger support, temporary norm increases, or global
selection. The fixed input and coefficient domain are essential to the
statement.

## Why the global additive repair is still open

The original order in
[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122]]
keeps the full conductor. With

$$
B=\mathbb Z[1/2][z]/(z^K-2^A),\quad
\beta_0=z-3,\quad P_0=\sum_i2^{E_i}z^{K-1-i},\quad
G=\gcd(\Delta,\rho),
$$

evaluation at three gives
$I=(\beta_0,P_0)=(\beta_0,G)$ and $B/I\simeq\mathbb Z/G\mathbb Z$.
For regular $y\in I$, the multiplication index gives

$$
\operatorname{odd}(|N(y)|)=[B:yB]=G[I:yB].
$$

These are finite indices over the dyadic order; localization removes
powers of two. If $G=\Delta$, then $I=\beta_0B$, and the minimum
nonzero odd norm in $I$ is exactly $\Delta$. A strict certificate would
therefore contradict full closure. Computing a Bezout inverse only after
proving $G=1$ cannot establish uniform $G<\Delta$: it has already used
the desired nonintegrality.

The live mathematical obligation is a construction, available from the
word and ordinary integer-source hypothesis, whose proved bound forces a
regular representative below $\Delta$. The local correction test does
not produce one. The existing
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|additive
representative approach]] retains its other successful finite certificates
and its own selector limits. No assertion that all additive or
prime-selective methods are impossible follows from this test.

## Failure point and possible reopening condition

The missing uniform supplier is unknown, not refuted by the rational
L1056 word. The precise direct radius-two descent rule fails on that word.
Repeating it at larger search radii without a construction theorem would
leave the same link open. Reopening this route requires an explicit new
representative selection rule with a provable norm margin under ordinary
integer closure, or a nontrivial integral word surgery with a proved rank
decrease. Neither is supplied here; naming these obligations alone is not
a new mechanism.
