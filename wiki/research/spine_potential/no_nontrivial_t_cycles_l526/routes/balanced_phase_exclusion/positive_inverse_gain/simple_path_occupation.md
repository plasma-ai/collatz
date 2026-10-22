---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/simple_path_occupation
desc: |
  Distinct positive shortcut paths have a uniform reciprocal-sum bound.
  Consequently every nonperiodic inverse root has uniformly summable
  chains, and a real/three-adic coincidence at an integer is exactly a
  repeated integer cycle. The strict weight and exact price are uniformly
  comparable off cycles; exponential time moments and cycle exclusion
  remain open.
tags: []
sources: []
created: 2026-10-21T23:00:51Z
updated: 2026-10-21T23:00:51Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/simple_path_occupation

***

The target is L526: every positive periodic point of shortcut Collatz is
one or two. This page attempts the reciprocal-occupation supplier of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/real_ternary_limit|chain-limit argument]],
then tests whether the resulting estimate pays the elapsed time and
repeated returns in the full inverse consumer. The first step succeeds:
nonperiodic inverse roots have a uniform reciprocal-sum bound. The
remaining supplier is exactly the exclusion of nontrivial integer cycles.
Neither that exclusion nor the commissioned strict rate is proved here.

All arguments are Plasma AI author work at tier 0. The method is related
to the collision-free counting mechanism described on
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's FLOOR card]],
whose statement concerns divergent forward orbits. That statement does
not cover a backward chain ending at a transient root. The finite-path
argument below is derived directly, including its endpoint correction;
it uses neither a source theorem nor a claimed extension of L683's
standing.

Write $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$.
A simple path is a finite list of distinct positive integers
$x_0,\ldots,x_L$ with $T(x_i)=x_{i+1}$. A simple cycle is its set of
distinct values over one least period. In a sum over a simple path or
cycle each value is counted once.

## A finite-path counting bound

**Lemma 1.** If $S$ is the value set of a simple positive $T$-path or
cycle, then, for every real $X\ge1$,

\[
 \#(S\cap[1,X])\le6X^{39/40}.                                  \tag{1}
\]

The constant is independent of the length, height and starting point.
The same inequality holds for an infinite simple forward or backward
path, by restriction to finite paths. For cycles the coefficient $6$
can be replaced by $5$.

*Proof.* Put $k=\lfloor\log_2X\rfloor$ and $r=\lfloor3k/5\rfloor$.
For an integer $z$, let $s_k(z)$ count odd inputs in its first $k$
shortcut steps. Parity words of length $k$ correspond bijectively to
residues modulo $2^k$. To see the induction, a prescribed first $k$
bits give

\[
 T^k(z)=(3^{s_k(z)}z+b)/2^k
\]

on one residue class. Replacing $z$ by $z+2^k$ changes $T^k(z)$ by
the odd integer $3^{s_k(z)}$, so the two lifts modulo $2^{k+1}$ have
opposite next parities. There are therefore exactly $\binom{k}{j}$
classes with $s_k(z)=j$.

Every class has at most $\lceil X/2^k\rceil\le2$ positive
representatives at most $X$. Thus the exceptional inputs, those with
$s_k(z)>3k/5$, number at most

\[
 2\sum_{j>3k/5}\binom{k}{j}\le2B^k,
 \qquad B=\frac5{3^{3/5}2^{2/5}}<2^{39/40}.                    \tag{2}
\]

For the middle inequality, weight the binomial expansion of
$(1+3/2)^k$ by $(3/2)^j$ and use $j>3k/5$. The strict bound for
$B$ is the integer inequality $5^{40}<3^{24}2^{55}$.

The affine error in $T^k(z)$ is nonnegative and at most
$(3/2)^k-1$: at each step the slope is at most $3/2$ and the added
term at most $1/2$. Hence a nonexceptional $z\le X$ has

\[
 T^k(z)\le X3^{3k/5}2^{-k}+(3/2)^k-1
       <2\,3^{3k/5}+(3/2)^k\le3X^{39/40}.                     \tag{3}
\]

Here $3^{3/5}<2^{39/40}$ follows from $3^{24}<2^{39}$, and
$3/2<2^{39/40}$ follows, for example, from $3^{40}<2^{79}$.

Remove the last $k$ vertices of the finite path, or all its vertices
if it has fewer than $k$. On the remaining vertices $T^k$ stays inside
the displayed path and is injective, since it shifts the index by
$k$. The nonexceptional remaining vertices at most $X$ therefore
number at most $3X^{39/40}$ by (3), the exceptional ones at most
$2X^{39/40}$ by (2), and the removed ones at most
$k\le X^{39/40}$. The last inequality follows from
$k\le2^{k/2}$ for $k\ge4$, with $k=0,1,2,3$ checked separately.
This proves (1). For a cycle $T^k$ is a permutation, so no endpoint
vertices are removed. $\square$

The endpoint correction is necessary. A finite simple path ending at
one need not remain injective after its endpoint: sufficiently late
iterates of many of its vertices coincide on the cycle $\{1,2\}$.
No divergence or nonperiodicity of the *future* of a finite path was
assumed in Lemma 1.

For exact finite checks an unrounded version of the same bound is
useful. For integer $X\ge1$, every $k\ge0$, and $0\le r\le k$,

\[
 \#(S\cap[1,X])\le k+
 \left\lfloor\frac{3^rX+3^k-2^k}{2^k}\right\rfloor+
 \left\lceil\frac X{2^k}\right\rceil
       \sum_{j=r+1}^k\binom{k}{j}.                             \tag{4}
\]

The $k$ is omitted for cycles. An upper bound exceeding $X$ can be
replaced by $X$. Formula (4) is a bound, not an exact census.

**Corollary 2.** For every such value set $S$ and every $R\ge1$,

\[
 \sum_{z\in S,\ z\ge R}\frac1z\le240R^{-1/40}.                 \tag{5}
\]

*Proof.* Tonelli's theorem gives
$\sum_{z\in S,z\ge R}1/z
=\int_R^\infty\#(S\cap[R,t])t^{-2}\,dt$.
Use (1) and integrate $6t^{-41/40}$. This also proves the assertion
for infinite simple paths, without an exchange involving signed
terms. $\square$

The constants are deliberately coarse. Their significance is uniformity
over every finite simple path, not their numerical size.

## Nonperiodic inverse roots and the exact weight

Use $U$, $R_a$, $T_u$ and $P_m$ from the chain-limit page. If a
positive odd root $n$ is not $U$-periodic, every finite inverse chain
ending at $n$ is simple. Expanding each odd step into shortcut steps
also gives a simple path: a repeated even value would force a repeated
subsequent odd value. Thus (5) applies to all its odd vertices.

**Theorem 3.** At every nonperiodic positive odd root $n$, every finite
admissible chain has

\[
 \sum_{i=1}^m\frac1{y_i}\le240,\qquad P_m\ge e^{-80}.           \tag{6}
\]

If all the chain values used in the product are at least $R\ge1$,
the corresponding bounds are $240R^{-1/40}$ and
$\exp(-80R^{-1/40})$. In particular every nonperiodic positive odd
root has uniformly summable chains, in the chain-limit page's exact
sense, and for every $u>0$,

\[
 e^{-80u}\!\sum_{z\in\operatorname{Pred}_m(n)}(n/z)^u
 \le T_u^m1(n)\le
 \sum_{z\in\operatorname{Pred}_m(n)}(n/z)^u.                    \tag{7}
\]

Both sums are finite, including when $0<u\le1$.

*Proof.* Apply (5) to the expanded simple path and use
$\ln(1+t)\le t$. The literal telescope of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
gives each path the weight $(n/z)^uP_m^u$. At fixed depth different
words have different terminal sources. Summing the pointwise bounds
proves (7). The geometric row sums of $T_u$ are bounded by
$3^u/(2^u-1)$ for every $u>0$, so $T_u^m1$ is finite. Its lower
bound in (7) then also proves finiteness of the exact-price sum.
$\square$

This strengthens the polynomial-in-depth product comparison of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933(a)]]
at nonperiodic roots. It does not assume that those roots reach one.
It supplies no lower bound on their least depth-$m$ ancestors and no
exponential moment of their hitting times.

**Corollary 4.** For a positive odd integer $n$, the following are
equivalent: $n$ is nonperiodic; $n$ has summable chains; $n$ has
uniformly summable chains. Consequently the all-roots supplier off
$F=\{1,3,\ldots,199999\}$ on the chain-limit page is equivalent to
L526, using the same finite-entry input as L933(f).

Moreover, for any infinite inverse chain from a positive odd integer,
its real and three-adic Syracuse sums coincide if and only if it
follows an integer cycle forever from its initial root.

*Proof.* Theorem 3 proves both summability assertions for nonperiodic
roots. A periodic root has the infinite repeated cycle chain, on
which the reciprocal sum diverges. For the last assertion, a repeated
value in a chain implies that its initial root lies on that same
cycle. At a cycle vertex the unique predecessor on the cycle is fixed.
A backward path either stays on that cycle forever, or leaves it
after finitely many steps and never returns. After leaving, its values
form a simple path, so their reciprocal sum is finite by (5). The
finite initial part adds a finite amount. Theorem 1 of the chain-limit
page identifies coincidence with divergence of that reciprocal sum.
$\square$

Thus the first half of a proposed coincidence rigidity argument is
available by integer path counting: coincidence forces periodicity.
Excluding the nontrivial *integer* periodic points is still L526. The
rational coincidence at $19/5$ is outside Theorem 3's integer domain,
and the cycle at one is outside its nonperiodicity hypothesis.

## Attempt to extract exponential time credit

The attempted next step is to use the absolute product bound (6),
rather than a depth-dependent loss, to prove the strict rate of the
inverse sketch. At a nonperiodic root define the unique hitting depth
$\tau_n(z)$ of an ancestor $z$; uniqueness follows because two visits
would make $n$ periodic. For $u>1$ and $d>0$, (7) gives

\[
 e^{-80u}n^u
   \sum_{z:\,\tau_n(z)<\infty}z^{-u}e^{d\tau_n(z)}
 \le\sum_{m\ge0}e^{dm}T_u^m1(n)
 \le n^u
   \sum_{z:\,\tau_n(z)<\infty}z^{-u}e^{d\tau_n(z)}.             \tag{8}
\]

The identities and inequalities use nonnegative series, so they hold
also with value infinity. Finite right-hand side at a common
$d>u/600000$ gives the full free-power rate at these roots. A rate
with exponent $d_0$ makes (8) finite for every $d<d_0$.

At $d=0$ the right-hand side is bounded by $n^u\sum_{z\text{ odd}}z^{-u}$.
The broken step is its extension to any $d>0$. The uniform reciprocal
sum pays total additive distortion along a simple path; it does not
bound how long the path takes. Formula (1) bounds the number of its
values below a given height, and implies a lower bound on the maximum
height reached by a long path. It gives no upper bound on that
height in terms of the two endpoints, and hence no bound on
$\tau_n(z)$ in terms of $z$.

For clarity, the measure-theoretic inference from an uncharged mass to
an exponential moment is false even with distinct integer labels:
assign label $2j+1$ to time $j$ and mass $(2j+1)^{-u}$. The uncharged
mass is finite for $u>1$, and every positively charged mass is infinite.
This is only a counterexample to that inference, **not** an inverse
Collatz path or a refutation of (8)'s required bound for the actual
map. The literal endpoint/time correlation remains the missing input.

**Post-mortem.** Uniform control of spatial occupation removes the
Green product's accumulated distortion, but not the time charge.
The remaining estimate is (8) on the particular integer hitting law.
Another bound on uncharged reciprocal occupation cannot supply it.
The next attempt keeps all repeated visits at periodic roots, rather
than extending an estimate whose hypothesis excludes them.

## Attempt to remove the repeated-cycle remainder

Let $n$ be periodic with least odd period $K$, and let $A$ be the sum
of its exponents. Put

\[
 \delta=A\ln2-K\ln3
       =\sum_{x\in C}\ln\left(1+\frac1{3x}\right)>0,
 \qquad Q=e^{-u\delta}.                                      \tag{9}
\]

Let $b_h(n)$ sum the exact $T_u$ weights of sources whose *first*
forward visit to $n$ is at odd time $h$; include $b_0(n)=1$.
The segment before a first visit has distinct vertices, so Theorem 3's
product proof, without its root-level nonperiodicity conclusion,
gives

\[
 e^{-80u}(n/z)^u\le \text{first-visit weight of }z\le(n/z)^u.
                                                                    \tag{10}
\]

Every later visit occurs exactly $jK$ steps after the first one and
has the extra weight $Q^j$. Consequently the full law is

\[
 T_u^m1(n)=\sum_{0\le jK\le m}Q^j b_{m-jK}(n),\qquad
 \sum_{m\ge0}e^{dm}T_u^m1(n)
 =\left(\sum_{h\ge0}e^{dh}b_h(n)\right)
   \left(\sum_{j\ge0}(Qe^{dK})^j\right).                     \tag{11}
\]

The second formula is an identity of nonnegative extended sums. In
particular finiteness requires $Qe^{dK}<1$, even if every first-visit
term is already controlled. The one source $z=n$ supplies this
obstruction; no source tail can remove it.

The sparse-path estimate also applies to one traversal of the cycle.
If its least odd value is $N$, then

\[
 0<\delta\le\frac13\sum_{x\in C}\frac1x
             \le80N^{-1/40}.                                 \tag{12}
\]

This is an upper bound on the defect of one traversal, independent of
its length. It gives no upper bound on $K$, no positive common lower
bound on $\delta/K$, and no contradiction with the cycle equation.
For every nontrivial cycle the existing finite-entry consumer instead
gives $\delta/K<1/600000$. Thus the required
$d>u/600000$ would violate $Qe^{dK}<1$, exactly as it should. Formula
(12) does not prove that such a cycle is absent.

The tempting replacement of one-traversal occupation by time-counted
occupation is false. On the actual cycle $1,2$, every $T^k$ is a
permutation of its two distinct values, while the reciprocal sum over
$j$ traversals is $3j/2$. Likewise the inverse word of $j$ twos at the odd
root one has product $(3/4)^j$. This diagnoses the multiplicity error;
the known cycle is not a counterexample to a statement restricted off
$F$. The positive rational 971-step cycle gives the same renewal
denominator above the finite bound on its rational lattice, and remains
a separate control, not an integer counterexample.

**Post-mortem.** The counting transfer settles the nonperiodic
coincidence issue but cannot discard repeated visits. Its exact
remaining factor in (11) is the original cycle-rate obligation.
Repeating the counting argument on the same set of cycle values does
not generate additional decay. A repair needs either an integer-only
exclusion of the repeated word or the strict full-law estimate itself;
neither is supplied by uniform reciprocal occupation.

## Standing and effect on the sketch

The new proved link is uniform simple-path occupation, with its
finite-path boundary and infinite reciprocal tail paid. It gives (7)
and classifies real/three-adic coincidences at positive integers as
purely periodic inverse chains. Accordingly the qualitative supplier
has no extra slow-nonperiodic case: it is equivalent to L526. This is
not a proof of L526 or a weaker hard link.

The strict rate still asks for quantitative growth of least ancestors,
or the particular exponential time moment (8), together with exclusion
of the renewal obstruction (11). No converse from L526 to that strict
rate is asserted. The fixed-geometric transfer L908 remains a separate
consumer and receives no new strict premise from this page.
