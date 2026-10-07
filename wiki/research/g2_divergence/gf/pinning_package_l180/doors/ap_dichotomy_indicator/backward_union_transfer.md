---
name: research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/backward_union_transfer
desc: |
  A nonrepeating positive T1 forward orbit meets each finite complete
  backward union in a finite prefix, excluding agreement up to a
  polynomial. An infinite backward completion gives one conditional
  transfer with an unresolved rational correction.
tags: []
sources: []
created: 2026-09-15T00:45:17Z
updated: 2026-10-07T21:30:09Z
---

# research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/backward_union_transfer

***

The direct finite-backward-union transfer fails: the indicator of a
hypothetical infinite nonrepeating positive $T_1$ forward orbit cannot agree,
even up to finitely many coefficients, with the positive-support indicator of
any finite union of complete backward orbits. The obstruction is an exact
finite-prefix intersection, proved below.

**Standing and source use.** This is an author-recorded argument. The
[[../library/bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|Bell–Lagarias interface supplies the map, backward-set definitions, Theorems 1.1 and 1.2, and the recalled Pólya–Carlson statement]].
That account is claims checked and author-recorded; its source proofs have
not been verified. The set obstruction uses only the definitions and the
stated orbit hypotheses. The analytic consequences below consume the source
statements at that standing. The comparison with the
[[research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|forward-indicator paragraph motivates the support-identification test]];
its proof and arithmetic-progression parenthesis are not used.

## Objects and the proposed relation

Write $\mathbb N^+=\{1,2,\ldots\}$. Use the source's integer map and
time-zero backward-orbit convention:

$$
T_1:\mathbb Z\longrightarrow\mathbb Z,\qquad
T_1(n)=
\begin{cases}
n/2,&n\text{ even},\\
(3n+1)/2,&n\text{ odd},
\end{cases}
$$

$$
\mathcal O_1^-(e)=\{n\in\mathbb Z:
T_1^{\circ r}(n)=e\text{ for some }r\ge0\}.
$$

Let $x_j=T_1^{\circ j}(x_0)$, where all $x_j$ are positive and pairwise
distinct, and put $O=\{x_j:j\ge0\}$. For an arbitrary finite set
$E\subset\mathbb Z$, including the empty set, define

$$
S_E=\bigcup_{e\in E}\mathcal O_1^-(e),\qquad
A_E=S_E\cap\mathbb N^+,
$$

$$
g_E(z)=\sum_{n\in A_E}z^n,\qquad
\chi_O(z)=\sum_{n\in O}z^n.
$$

These are set indicators, so overlapping backward orbits have no
multiplicity. Both constant coefficients are zero. Coefficient comparison
gives the precise proposed bridge:

$$
\chi_O-g_E\in\mathbb Z[z]
\quad\Longleftrightarrow\quad
O\mathbin{\triangle}A_E\text{ is finite}.
$$

Here the symmetric difference consists of the positive integer values in
exactly one of the two sets. Polynomial agreement is agreement beyond a
bound on values, not beyond a bound on iteration times.

## The finite-prefix obstruction

Define the target indices $J_E=\{t\ge0:x_t\in E\}$. Pairwise distinctness
and finiteness of $E$ make $J_E$ finite. The exact intersection is

$$
O\cap A_E=
\begin{cases}
\varnothing,&J_E=\varnothing,\\
\{x_0,x_1,\ldots,x_M\},&J_E\ne\varnothing,
\quad M=\max J_E.
\end{cases}
$$

Indeed, for every $j,r\ge0$ the iteration law gives
$T_1^{\circ r}(x_j)=x_{j+r}$. Thus

$$
x_j\in S_E
\quad\Longleftrightarrow\quad
\text{there exists }t\in J_E\text{ with }t\ge j.
$$

If $J_E$ is empty there is no such $t$. Otherwise this condition is
equivalent to $j\le M$: in that case $x_j$ reaches the target $x_M$ after
$M-j$ steps. Since $O$ is positive, intersecting $S_E$ with $O$ is the same
as intersecting $A_E$ with $O$. This proves the formula. Targets outside
$O$ cannot be reached by a point of $O$, and cause no additional case.

It follows that $O\setminus A_E$ is infinite for every finite $E$. At all
these values the coefficient of $\chi_O-g_E$ is $+1$. An infinite subset
of $\mathbb N^+$ is unbounded, so these coefficients cannot be confined to
a polynomial. Therefore

$$
\boxed{\ \chi_O-g_E\notin\mathbb Z[z]
\quad\text{for every finite }E\subset\mathbb Z.\ }
$$

No monotone growth of the sequence $x_j$ is required. The intersection
argument itself holds for any nonrepeating forward orbit of a self-map;
positivity makes its infinitely many distinct values valid power-series
exponents.

## Integer targets and nonempty positive support

The map $T_1$ preserves $\mathbb N^+$. Consequently a nonpositive target
has no positive preimage at any depth. If $E\cap\mathbb N^+=\varnothing$,
then $A_E=\varnothing$ and $g_E=0$, including $E=\varnothing$. The
difference is still the nonpolynomial series $\chi_O$.

If $e\in E\cap\mathbb N^+$, the even branch gives
$T_1^{\circ a}(2^a e)=e$ for every $a\ge0$. Thus $A_E$ contains the
infinitely many distinct positive values $2^a e$. Because $A_E\cap O$
is finite, $A_E\setminus O$ is also infinite. In this case the difference
has infinitely many coefficients equal to $-1$ as well as infinitely many
equal to $+1$.

Hence $g_E$ has either empty support or infinite support; there is no finite
nonempty positive-support case. Its radius is respectively $+\infty$ or
exactly $1$. The radius of $\chi_O$ is exactly $1$, since its coefficients
are $0$ or $1$ with infinitely many ones.

There is a source consequence for $g_E$ itself. When $A_E$ is nonempty,
it is infinite and has infinite complement, the latter containing
$O\setminus A_E$. At $k=1$, Theorem 1.1's residue classes modulo $|k|=1$
give only the two eventually constant indicators. Neither fits $g_E$.
The source theorem therefore makes $g_E$ nonrational; its recalled
Pólya–Carlson theorem makes the unit circle a natural boundary. This
conditional conclusion concerns the backward-union series. The failed
support relation supplies no such conclusion for $\chi_O$.

## Backward completion and the limit gap

There is an exact infinite completion. Set

$$
B_j=\mathcal O_1^-(x_j)\cap\mathbb N^+,\qquad
B=B(O)=\bigcup_{j\ge0}B_j
=\{n\in\mathbb N^+:T_1^{\circ r}(n)\in O
\text{ for some }r\ge0\}.
$$

This is the smallest subset of $\mathbb N^+$ containing $O$ and all its
positive predecessors. Since $x_j$ maps to $x_{j+1}$, $B_j\subset B_{j+1}$.
The inclusion is strict: $x_{j+1}\in B_{j+1}$, whereas the intersection
formula gives $O\cap B_j=\{x_0,\ldots,x_j\}$. More generally, $B$ cannot
agree even eventually with any $A_E$ for finite $E$: $B\setminus A_E$
contains the infinite set $O\setminus A_E$. Thus there is no alternative
finite-target representation that would put this completion within
Theorem 1.1.

Define its series and the series of the added values by

$$
b(z)=\sum_{n\in B}z^n,\qquad
H=B\setminus O,\qquad
h(z)=\sum_{n\in H}z^n.
$$

The disjoint union $B=O\sqcup H$ gives the exact identity
$\chi_O=b-h$. The correction $h$ is not a polynomial. For every $a\ge1$,
$2^a x_0$ belongs to $B$. If it equaled some $x_j$, then
$x_{j+a}=x_0$, contradicting nonrepetition. These infinitely many values
therefore belong to $H$. Both $b$ and $h$ have radius exactly $1$; analytic
extension of $h$ to a larger disk centered at zero cannot be assumed.

Let $G_j(z)=\sum_{n\in B_j}z^n$. The nesting gives coefficientwise and
locally uniform convergence $G_j\to b$ on $|z|<1$. To see the latter,
fix $0<\rho<1$ and a value cutoff $N$. For sufficiently large $j$, every
coefficient through $N$ has stabilized, so

$$
\sup_{|z|\le\rho}|b(z)-G_j(z)|
\le \sum_{n>N}\rho^n
=\frac{\rho^{N+1}}{1-\rho}.
$$

Each $G_j$ has a natural boundary by the preceding finite-target argument.
The interior convergence supplies no boundary-continuation conclusion for
$b$. Even increasing indicator supports do not preserve natural boundaries
under this convergence: take the source's natural-boundary series
$F=g_{\{3\}}=f_{1,3}=\sum_{n\ge1}a_nz^n$ (Theorem 1.2) and put

$$
F_N(z)=F(z)+\sum_{1\le n\le N}(1-a_n)z^n.
$$

Each $F_N$ differs from $F$ by a polynomial and has the same natural
boundary. Their indicator supports increase, and the same geometric-tail
estimate shows local uniform convergence to the rational function
$z/(1-z)$. This example tests the general limit inference; it does not
identify $F_N$ with the orbit completions $B_j$.

## One conditional transfer through the completion

A precise sufficient coefficient control for the correction is the following
unproved premise: there are integers $q,N\ge1$ and
$C\subset\mathbb Z/q\mathbb Z$ such that, for every $n\ge N$,

$$
n\in H\quad\Longleftrightarrow\quad n\bmod q\in C.
$$

Since $H$ and its complement are both infinite, $C$ would have to be
nonempty and proper; in particular $q\ge2$.

This is a proposed property of the added values $H$, not an application of
Theorem 1.1 or the consumer's arithmetic-progression parenthesis. It would
give an explicitly rational correction

$$
h(z)=P(z)+
\sum_{\substack{1\le a\le q\\a\bmod q\in C}}
\frac{z^a}{1-z^q},\qquad P\in\mathbb Z[z].
$$

Together with a separate proof that $b$ is nonrational, this would exclude
rational $\chi_O$: otherwise $b=\chi_O+h$ would be rational. Applying the
recalled Pólya–Carlson statement to the integer-coefficient series $\chi_O$
of radius exactly $1$ would then give its natural boundary. This is a
conditional implication only. Neither eventual residue-class membership of
$H$ nor nonrationality of $b$ is established here. The finite-target
theorems and the interior limit above discharge neither obligation.

**Route decision.** Discard identification with a finite complete backward
union up to a polynomial: the finite-prefix formula rules it out for every
finite integer target set. The infinite completion leaves one conditional
route with a rational correction and a separate nonrationality obligation.
The next discriminating question is whether the stated orbit hypotheses
force eventual residue-class membership of $B(O)\setminus O$. Establishing
that property would supply the correction control; ruling it out would
close this particular continuation. Even a positive answer would leave the
nonrationality of $b$ to prove.

The forward rational branch, the consumer's AP equivalence, L180, L172, and
the Collatz conjecture are not established or refuted by this route test.
