---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price
desc: |
  The exact telescoping edge price removes the time charge from the
  inverse stopping consumer. Its supplier then holds at every
  nonperiodic root and is equivalent to L526. The priced supplier
  and strict rates require extra quantitative control. A positive
  rational cycle above 200000 rules out proofs whose hypotheses
  transfer to its denominator slice.
tags: []
sources: []
created: 2026-10-21T17:00:00Z
updated: 2026-10-21T17:00:00Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price

***

The target is L526: every positive periodic point of the shortcut
Collatz map is one or two. This page tests the supplier of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping|bounded
stopping construction]] against the time charge $c^j$ that its
growing-height attempt left unpaid. Pricing every inverse edge by
its exact size ratio removes that charge completely. The resulting
supplier is then proved at every nonperiodic root and is equivalent
to L526. All arguments here are Plasma AI author work at tier 0.

Notation follows the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|inverse
sketch]]: $U(z)=(3z+1)/2^{v_2(3z+1)}$ on positive odd integers,
$R_a(n)=(2^an-1)/3$ over the actual positive odd branches, and
$T_sf(n)=\sum_a(3/2^a)^sf(R_a(n))$.

## The exact edge price

If $3\nmid x$ and $y=R_a(x)$, then $2^ax=3y+1$, so

\[
 \frac3{2^a}\left(1+\frac1{3y}\right)=\frac{3y+1}{2^ay}=\frac xy.  \tag{1}
\]

Along an inverse path $n=y_0,y_1,\ldots,y_j=z$, the product of the
edge factors $y_{i-1}/y_i$ is exactly $n/z$. The geometric weights of
$T_s$ are the same edges without the factor $(1+1/(3y))^s$. This is
the telescope (1) of the sketch, read edge by edge.

Let $F$ be a finite set of positive odd integers containing $1$ and meeting
no nontrivial cycle of $U$. Two choices are used below: $F=\{1\}$,
which needs no computation, and $F=\{1,3,\ldots,199999\}$, which
meets no nontrivial cycle by
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933(f)'s
verified finite entry into one]]. For $s>0$, $n\notin F$, and $f$
vanishing on $F$, put

\[
 E_sf(n)=\sum_a\left(\frac n{R_a(n)}\right)^sf(R_a(n)).        \tag{2}
\]

The row is empty when $3\mid n$. Otherwise
$2^an-1\ge2^{a-1}n$ gives $n/R_a(n)\le6/2^a$, so every row of a
bounded function converges.

## Exact stopping and its consumer

Set $I_0=1$ off $F$ and $I_k=0$ on $F$ for every $k$; off $F$ put
$I_{k+1}=\min(1,E_sI_k)$. For an integer $H\ge\max F$ define
$I^H_k$ by the same iteration, keeping the value one at every odd
integer above $H$ at every depth. As in
[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940(b)]],
both sequences decrease in $k$, preserve order, and satisfy
$I_k\le I^H_k$. The value $I_k(n)$ is the least total cost of a
policy that stops every inverse path from $n$ within $k$ steps, a
stopped leaf $z\notin F$ costing $(n/z)^s$ and a leaf in $F$ costing
nothing. By (1) no elapsed-time factor appears.

**Theorem 1.** Let $s>1$ and let $F$ be as above.

(a) If $C$ is a nontrivial cycle of $U$ with largest value $x^*$,
then $I_k(x^*)=1$ for every $k$.

(b) If $n\notin F$ is not periodic and $H\ge n$ satisfies

\[
 n^s(H-1)^{1-s}<2(s-1),                                      \tag{3}
\]

then some finite $k$ has
$I^H_k(n)\le n^s(H-1)^{1-s}/(2(s-1))<1$. Moreover
$I_k(n)\to0$ as $k\to\infty$.

(c) The following are equivalent: every positive odd $n\notin F$ has
some $k$ with $I_k(n)<1$; $I_k(n)\to0$ at every positive odd
$n\notin F$; every positive periodic point of the shortcut map is
one or two.

*Proof of (a).* The cycle is disjoint from $F$. For $x\in C$ let
$y\in C$ be its predecessor on the cycle, so $y=R_a(x)$ for its
exponent $a$. Suppose $I_k(v)\ge(v/x^*)^s$ for every $v\in C$; this
holds at $k=0$. Keeping only the cycle branch of the nonnegative row,

\[
 I_{k+1}(x)\ge\min\left(1,\left(\frac xy\right)^s
   \left(\frac y{x^*}\right)^s\right)=\left(\frac x{x^*}\right)^s.
\]

At $x=x^*$ this lower bound is one. The argument uses every period
and retains every later return. The price product around the cycle
is exactly one; no strict margin is needed.

*Proof of (b).* Let $\mathcal T$ be the set of vertices reached from
$n$ by inverse steps through vertices at most $H$ and outside $F$.
A vertex $x$ reached at two depths $i<i'$ would satisfy
$U^i(x)=U^{i'}(x)=n$, hence $U^{i'-i}(n)=n$. Since $n$ is not
periodic, every vertex has one depth and one path. Thus $\mathcal T$
consists of distinct odd integers at most $H$; it is finite, of some
height $h$. Let $X$ be the set of children above $H$ of vertices of
$\mathcal T$. Each $z\in X$ is reached by one path, so distinct
leaves are distinct integers. Induction from the top of $\mathcal T$,
using $\min(1,t)\le t$, the value zero on $F$, the empty row at
multiples of three, the value one above $H$, and the product
identity of (1), gives

\[
 I^H_{h+1}(n)\le\sum_{z\in X}\left(\frac nz\right)^s
 \le n^s\sum_{\substack{z>H\\ z\text{ odd}}}z^{-s}
 \le\frac{n^s(H-1)^{1-s}}{2(s-1)}.                          \tag{4}
\]

The last step compares $z^{-s}$ with
$\frac12\int_{z-2}^zx^{-s}\,dx$ and uses $z-2\ge H-1$. By (3), the
bound is below one. Since $I_k\le I^H_k$ and the bound in (4) tends
to zero as $H$ grows, $I_k(n)\to0$. $\square$

*Proof of (c).* A nontrivial positive shortcut cycle contains odd
values, and its odd values form a nontrivial cycle of $U$, exactly as
in L940's proof. Its largest value is outside $F$, so (a) defeats
the first statement. Conversely, if no such cycle exists, then no
positive odd $n\notin F$ is periodic, since one is the only odd
point of the trivial cycle. Part (b) then gives the second statement,
which implies the first. $\square$

For $s=3/2$ the height $H=\max(n^3+2,\max F)$ satisfies (3). This is a
single polynomial height for every nonperiodic root, with all of its
infinitely many boundary leaves paid in (4). There are at most
$\lceil H/2\rceil$ odd interior vertices, so the conservative bound
$k\le\lceil H/2\rceil+1$ suffices. Both bounds are conditional on
nonperiodicity; neither proves that condition.

The proof uses only the coboundary form of the price, not the power.
For any positive function $\phi$ on positive odd integers with
$\sum_z1/\phi(z)<\infty$, the edge price $\phi(x)/\phi(y)$ gives the
analogous cycle obstruction, vanishing limit, and equivalence. In (a),
$x^*$ becomes a cycle value of
largest $\phi$; in (b), the bound (4) becomes
$\phi(n)\sum_{z>H}1/\phi(z)$, which tends to zero with $H$.

## The exact Green potential detects periodicity

Write $E_s^m1(n)$ for the sum of $(n/z)^s$ over the depth-$m$
inverse paths from $n$ whose vertices after $n$ lie outside $F$, and
$G_s(n)=\sum_{m\ge0}E_s^m1(n)$. If $n\notin F$ is not periodic,
distinct paths end at distinct sources, so

\[
 G_s(n)\le n^s\sum_{z\text{ odd}}z^{-s}<\infty\qquad(s>1).    \tag{5}
\]

If $n\notin F$ has period $K$, then $n$ is its own source at every
depth $mK$, and the cycle avoids $F$, so $E_s^{mK}1(n)\ge1$ and
$G_s(n)=\infty$. Hence the
exact potential is finite precisely at the nonperiodic roots, and L526
is equivalent to $E_s^m1(n)\to0$ at every $n\notin F$, with no
rate.

This is the difference from the potential
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|$V_s$
of L902]], which is finite on cycles as well, because a cycle's
geometric return weight $(3^K/2^A)^s$ is below one. With
$F=\{1,3,\ldots,199999\}$ every vertex after the root exceeds
$200000$. With $T_s^m1$ killed at $F$ in the same way, the telescope
gives

\[
 T_s^m1\le E_s^m1\le e^{sm/600003}\,T_s^m1.                   \tag{6}
\]

An unkilled rate bound is larger, so it implies the killed one. A
free-power rate $T_s^m1(n)\le C(n)e^{-dm}$ with $d>s/600000$ thus
gives exponential decay of $E_s^m1(n)$, since $d>s/600003$. The
rate margin is what converts decay of the geometric weights into
decay of the exact ones; the exact consumer itself uses decay at any
speed. This is
the rate-free equivalence recorded in the sketch's ancestor form,
$\omega_n(m)\to\infty$, now as a potential.

## What the price c adds

Let $F=\{1,3,\ldots,199999\}$, $s>1$, $c>e^{s/600000}$, and let
$J_k$, $J^H_k$ be L940's priced values. Every child $y\notin F$ has
$y\ge200001$, so $(1+1/(3y))^s<e^{s/600000}<c$. By (1) each exact
edge weight is at most the priced one, and induction gives

\[
 I_k\le J_k,\qquad I^H_k\le J^H_k.                            \tag{7}
\]

Therefore L940(a)'s hypothesis implies the first statement of
Theorem 1(c). It is at least as strong as L526. What it adds is a
condition on elapsed time.

**Proposition 2 (a sufficient transit bound).** Let $n\notin F$.
Suppose there are $\kappa\ge0$ and $B\ge0$ with
$s-\kappa\ln c>1$ such that every pair $(z,j)$ with $U^j(z)=n$ and
$U^i(z)\notin F$ for $0\le i<j$ satisfies $j\le\kappa\ln z+B$.
Then $J_k(n)\to0$.

*Proof.* The pairs $(n,mK)$ violate the hypothesis if $n$ has period
$K$, so $n$ is not periodic. The height-$H$ policy of Theorem 1(b) is
therefore finite. A leaf $z>H$ at depth $j$ has priced weight
$c^j(3^j/2^A)^s\le c^j(n/z)^s\le c^Bn^sz^{-s'}$, where
$s'=s-\kappa\ln c>1$. Summing over distinct odd $z>H$ as in (4)
gives a bound that tends to zero with $H$. $\square$

At $s=3/2$ and $c=200001/200000$ the hypothesis allows every
$\kappa<(s-1)/\ln c$, which exceeds $100000$. It is a logarithmic
transit bound into the fixed root, of the kind the sketch identifies
inside the all-time rates.

**Proposition 3 (slow backward paths block the priced supplier).**
Let $n\notin F$. Suppose $y_0=n,y_1,y_2,\ldots$ are positive odd
integers outside $F$ with $U(y_{i+1})=y_i$ for every $i$, and that
the priced weights $W_j=c^j(3^j/2^{A_j})^s$ of the prefixes satisfy
$W_j\ge1$ for every $j$, where $A_j$ is the exponent sum of the
first $j$ steps. Then $J_k(n)=1$ for every $k$.

*Proof.* Put $g_i=\min(1,\inf_{j\ge i}W_j/W_i)$, so $g_0=1$. The
edge from $y_i$ to $y_{i+1}$ has priced weight $W_{i+1}/W_i$.
If $J_k(y_l)\ge g_l$ for every $l$, which holds at $k=0$, then

\[
 J_{k+1}(y_i)\ge\min\left(1,\frac{W_{i+1}}{W_i}g_{i+1}\right)
  =\min\left(1,\frac{W_{i+1}}{W_i},\inf_{j\ge i+1}\frac{W_j}{W_i}\right)
  \ge g_i.
\]

At $i=0$ this gives $J_k(n)=1$. $\square$

The condition $W_j\ge1$ says
$A_j\ln2-j\ln3\le j\ln c/s$. By the telescope it holds whenever
$y_j\le ne^{j(\ln c/s-1/600000)}$, an infinite backward orbit growing
at most at a fixed tiny exponential rate. L526 is not known to
exclude such an orbit.
At the exact price the corresponding condition $y_j\le n$ for every
$j$ forces a repetition, hence a cycle. The contrast locates the
surplus: the priced supplier must also exclude slowly growing infinite
backward orbits, which the exact one never meets.

The priced values have one further structural property. Their
decreasing limit $J_\infty$ is the largest fixed point of
$J=\min(1,cT_sJ)$ that vanishes on $F$, because every such fixed
point lies below $J_0$. If $0<M=\sup_{n\notin F}J_\infty(n)<1$, then
$J_\infty=cT_sJ_\infty$ off $F$, so $J_\infty/M$ is another fixed
point and maximality gives $J_\infty=0$; if $M=0$, the conclusion
already holds without scaling. A supplier with a uniform
cost bound below one is therefore equivalent to arbitrarily cheap
certificates at every root. The same holds for $I_\infty$.

## A positive rational cycle with all values above 200000

The rational cycle formula of
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6(ii)-(iii)]]
realizes every parity vector by a rational cycle of the shortcut map
on odd-denominator rationals. Take $K=971$ odd steps with exponents

\[
 a_i=\left\lceil\frac{1539(i+1)}{971}\right\rceil
     -\left\lceil\frac{1539\,i}{971}\right\rceil
 \qquad(0\le i<971),                                         \tag{8}
\]

so 403 exponents equal one, 568 equal two, and $A=1539$. With
$D=2^{1539}-3^{971}>0$ and
$\rho=\sum_{j<971}3^{970-j}2^{a_0+\cdots+a_{j-1}}$,
the integer map $r\mapsto(3r+D)/2^{v_2(3r+D)}$ has a cycle through
$\rho$ with exponents (8). Dividing by $D$ gives a cycle of $U$ on
971 positive rationals. The research evidence checks with integers
that the numerator is coprime to $D$, that no value is an integer,
and that every value lies strictly between $238670$ and $477001$.

On the positive rationals $r/D$ with $r$ odd and coprime to $D$, the
formulas for $R_a$, $T_s$, $E_s$, $J_k$ and $I_k$ apply verbatim:
an admissible inverse step keeps the reduced denominator $D$. This
slice contains no integer, so the killed set $F$ does not meet it.
Let $x^*$ be the largest value of the cycle. Then:

- the proof of Theorem 1(a) gives $I_k(x^*)=1$ at every depth;
- since every value exceeds $200000$,
  $2^{1539}/3^{971}=\prod(1+1/(3x_i))<e^{971/600000}$, so
  L940's priced cycle product exceeds one and its lower vector gives
  $J_k=1$ at some value of the cycle at every depth;
- $T_u^{971m}1(x^*)\ge(3^{971}/2^{1539})^{um}>e^{-971um/600000}$,
  so no free-power rate with $d>u/600000$ holds at $x^*$;
- by the sketch's identity $f_{p_*,m}=\Lambda_*^mT_{\sigma_*}^m1$
  and $\beta_*-\alpha_*=\sigma_*/(600000\ln3)$, the fixed-geometric
  premise would give a $T_{\sigma_*}$ rate above $\sigma_*/600000$,
  which fails there for the same reason.

Each of the four suppliers is thus false on this slice. It retains
the branch formulas and weights, admissibility modulo powers of three,
and a cycle above $200000$ avoiding the killed set. Its lattice is
$D^{-1}\mathbb Z$, rather than the integer lattice; statements using
integer source spacing or other arithmetic of the roots need their
hypotheses checked separately. The sketch reaches
the strict rate from two stronger local suppliers, the uniform Green
branch bound through the finite-exception lemma and an occupation
credit through the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts|exact
occupation identity]]. Both reductions are per-path identities and
hold verbatim on the slice, where no path visits $F$. A proof of
either supplier that is valid on the slice would therefore give the
false rate there.

The slice also shadows the integers at every finite depth. If $n$ is
a positive odd integer with $n>x^*$ and $n\equiv x^*$ modulo $3^{971r}$
in the three-adic integers, then the $r$-fold repeated cycle word is
an admissible inverse path from $n$. Each of its vertices is an
integer exceeding the corresponding cycle value, so the path avoids
$F$, and it has the same weight. Indeed the $j$th vertex differs
from the cycle value by $2^{A_j}(n-x^*)/3^j$, which is positive and
divisible by $3^{971r-j}$; this keeps every later step admissible.
Such integers exist for every $r$, so
$T_u^{971r}1(n)>e^{-971ur/600000}$ at roots that vary with the depth,
and no bound uniform in the root holds. The integer lifts used in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts|time-charge
obstruction for first descents]] are one-revolution shadows of this
kind for their own word. A fixed integer root $n$ agrees with $x^*$
in at most $L(n)+c_*$ ternary digits, where $L(n)$ is the number of
ternary digits of $n$ and $c_*$ depends only on $x^*$. Indeed, writing
$x^*=\rho/D$, the nonzero integer $Dn-\rho$ has absolute value below
$(D+\rho)3^{L(n)}$, so its three-adic valuation is bounded by
$L(n)+c_*$ whenever $3^{c_*}\ge D+\rho$. This bound applies to a
fixed template; it is not uniform over templates that grow with the
depth.

Enlarging the verified set does not escape this. **Proposition 4.**
Let $K\ge1$, $A=\lceil K\log_23\rceil$, and let $w$ be the word
$a_i=\lceil(i+1)A/K\rceil-\lceil iA/K\rceil$, as in (8). Its rational
cycle consists of $K$ positive values with $x_{\max}\le2x_{\min}$ and

\[
 x_{\min}\ge\frac1{6(e^{\varepsilon/K}-1)},\qquad
 \varepsilon=A\ln2-K\ln3>0.                                  \tag{9}
\]

*Proof.* By L6(ii) the value after $i$ steps is the rational fixed
point of the rotated word, with numerator
$\rho_i=\sum_{j<K}3^{K-1-j}2^{B_{i,j}}$ over the same denominator, where
$B_{i,j}=\lceil(i+j)A/K\rceil-\lceil iA/K\rceil$. Each $B_{i,j}$ lies
strictly within one of $jA/K$, so two rotations' exponents differ by
at most one at each $j$. Hence $\rho_i\le2\rho_{i'}$ for all $i,i'$.
The cycle identity gives
$\varepsilon=\sum_i\ln(1+1/(3x_i))\ge K\ln(1+1/(6x_{\min}))$, which is
(9). $\square$

When $A/K$ is one of the infinitely many convergents of $\log_23$
lying above it, $A-K\log_23<1/K$, so $\varepsilon<\ln2/K$ and (9)
gives $x_{\min}\ge K^2e^{-\ln2/K^2}/(6\ln2)$. Thus for every bound
there is a positive rational cycle with all values above it. Each is
either nonintegral or a counterexample to L526. The research evidence
checks the convergent $24727/15601$, whose values all exceed
$2\cdot10^8$. A finite verified set, however large, therefore leaves
the fence in place.

This is the candidate-scaling test of `docs/approach_vetting.md`
applied to the inverse suppliers: the slice is the 3x+D system
divided by $D$. A proof all of whose hypotheses transfer to this
slice cannot supply the stated gain. This does not refute the integer
suppliers or classify all possible integrality mechanisms. The zero
tail of a positive integer's ternary expansion is one available
distinction; source spacing and other integer properties must not be
discarded. By L6(iv), an exact rational cycle is integral precisely
when $2^A-3^K$ divides its numerator. Neither that criterion nor the
finite shadows give the missing integer estimate.

## Controls

The fixed-height spine obstruction persists at the exact price. For
$n_t=2\cdot3^t-1$ and $H\le Cn_t$, its side exits have exact weight
$n/z$ at least the unpowered multiplier bounded in the stopping
page's (9), and stopping on the spine costs $(n/x_j)^s>1$. Hence
$I^H_k(n_t)=1$ for every $k$ once $t(3/(32C))^s\ge1$ and the spine
avoids $F$. Theorem 1(b) replaces the fixed factor by the polynomial
height (3), which works at each nonperiodic $n_t$.

At $86093441$, (7) and L940(c) give
$I^{86093441000}_{106}(86093441)<691/1000$; Theorem 1(b) gives
$I_k(86093441)\to0$ because that root reaches one.

The research evidence also builds complete exact-price certificates
at $s=3$, with $F=\{1,3,\ldots,199999\}$ and the height of (3), at the
three off-$F$ roots of the failed logarithmic horizons and at the
spine roots $n_t$, $11\le t\le14$. Each has finitely many states, no
repeated vertex and complete cost below $10^{-5}$. With $F=\{1\}$ it
builds the same certificates at every odd root from $5$ to $999$.
These are finite illustrations of Theorem 1(b), not part of its
proof.

## Assessment of the sketch's hard link

The time charge left unpaid by the growing-height attempt is not
needed by the cycle consumer. With the exact price the stopping
supplier is proved at every nonperiodic root, with one polynomial
height, and the remaining obligation is precisely the absence of a
nontrivial cycle. The same holds for every coboundary price.

The commissioned suppliers imply L526 by their held consumers.
Beyond non-periodicity, L940's supplier requires control of elapsed
time: the transit bound of Proposition 2 suffices, and a slow
backward orbit as in Proposition 3 defeats it. The strict free-power
and fixed-geometric rates add a positive exponential rate for the
exact potential, by (6). No converse from L526 to either surplus is
known. The exact-price supplier is equivalent to L526. No equivalence
between L526 and the priced supplier or either strict rate has been
proved. The rational comparison rules out transferred proofs, while
the integer quantitative premises remain open.

**Post-mortem.** The exact-price construction removes the elapsed-time
factor. Its upper bound still assumes nonperiodicity when it asserts
that each vertex has one depth. It proves certificates at every
nonperiodic root and fails at the largest value of every hypothetical
cycle. A height policy containing an entire cycle has infinite depth;
a smaller height may cut that cycle, so finiteness of one height
policy alone does not characterize nonperiodicity. Changing the
coboundary price leaves the same all-root equivalence. A larger price,
such as L940's, still needs its quantitative estimate. A useful
replacement must therefore add a proved property of integer paths,
rather than infer an estimate from repricing alone. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests|integer
address tests]] examine one such replacement and retain its precise
failures without ruling out the complete occupation route.
