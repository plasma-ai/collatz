---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/real_ternary_limit
desc: |
  An infinite inverse chain from a positive integer has real Syracuse
  sum at most its three-adic sum, with equality exactly when the
  chain's reciprocals diverge. Uniform simple-path occupation shows
  that this happens exactly on a repeated integer cycle, so the
  summable-chain supplier is equivalent to L526. Convergence radii and
  a specified finite-precision certificate class do not exclude cycles;
  the word equation locates, but does not settle, the integer condition.
tags: []
sources: []
created: 2026-10-21T22:10:00Z
updated: 2026-10-21T22:10:00Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/real_ternary_limit

***

The target is L526: every positive periodic point of the shortcut
Collatz map is one or two. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|inverse
sketch]] reduces it to a strict decay rate of $T_u^m1$ at fixed
positive roots. By
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]]
that rate is equivalent to exponential growth of the least inverse
ancestors, and the sketch records that this growth law also carries
logarithmic transit bounds which are not known to follow from L526.
This page constructs the real limit of every infinite inverse chain,
compares it with the chain's three-adic limit, and uses the comparison
to state a qualitative cycle supplier. The supplier asks only that the
reciprocals along each inverse chain be summable. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/simple_path_occupation|simple-path occupation argument]]
proves it at every nonperiodic integer root, so the all-root supplier
is equivalent to L526. The convergence-radius and finite-precision
certificate attempts below do not exclude the remaining cycles.

All results here are Plasma AI author work at tier 0. L526, the strict
rates and the new supplier remain open.

Notation follows the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure|Syracuse-measure
page]]: $U(z)=(3z+1)/2^{v_2(3z+1)}$, $R_a(x)=(2^ax-1)/3$,
$F=\{1,3,\ldots,199999\}$. An infinite word $a_0,a_1,\ldots$ of
positive integers is admissible from a positive odd integer $n$ when
$y_0=n$ and $y_{j+1}=R_{a_j}(y_j)$ are all positive odd integers; then
$U(y_{j+1})=y_j$ with exponent exactly $a_j$. Put
$A_j=a_0+\cdots+a_{j-1}$, $E_j=A_j-j\log_23$ and
$S_m=\sum_{i<m}3^i2^{-A_{i+1}}$.

## The two limits of an inverse chain

**Theorem 1.** Let $a$ be admissible from $n$, with chain $(y_j)$, and
put

\[
 P_m=\prod_{i=1}^m\Big(1+\frac1{3y_i}\Big)^{-1},\qquad
 P=\lim_{m\to\infty}P_m.
\]

Then for every $m\ge0$, as real numbers,

\[
 S_m=n(1-P_m),\qquad 3^my_m=n\,2^{A_m}P_m.                     \tag{1}
\]

The series $S=\sum_{i\ge0}3^i2^{-A_{i+1}}$ converges in $\mathbb R$ to
$n(1-P)$ and in $\mathbb Z_3$ to $n$, and

\[
 n(P_m-P)=\sum_{i\ge m}3^i2^{-A_{i+1}}.                         \tag{2}
\]

Moreover $0\le P<1$, and $P>0$ exactly when $\sum_i1/y_i<\infty$. The
real and three-adic sums of $S$ are therefore equal exactly when the
reciprocals of the chain diverge.

*Proof.* From $3y_{i+1}+1=2^{a_i}y_i$,
$3y_{i+1}/(2^{a_i}y_i)=(1+1/(3y_{i+1}))^{-1}$, and the product over
$i<m$ is the second identity in (1). Lemma 5(c) of the measure page
states $S_m=n-3^my_m2^{-A_m}$, which with it gives the first. The
$P_m$ decrease and are positive, $P\le P_1<1$, and $S-S_m$ is the
right side of (2). A product $\prod(1+x_i)$ with $x_i\ge0$ has a
finite limit exactly when $\sum x_i<\infty$; here $x_i=1/(3y_i)$.
Three-adically $S\equiv S_m\equiv n$ modulo $3^m$ by Theorem 1 of the
measure page. $\square$

The identity (1) is the positivity barrier of the measure page made
exact. The factor $P_m=3^my_m/(n2^{A_m})$ is the ratio of the strict
path weight $3^m/2^{A_m}$ to the exact price $n/y_m$ of the same path.
If $P=0$, then (2) gives

\[
 y_m=\sum_{i\ge m}3^{i-m}2^{-(A_{i+1}-A_m)}\qquad(m\ge0),
\]

so every value of the chain is the real Syracuse sum of the shifted
word as well as its three-adic sum.

**Corollary 2.** (a) If $n$ is periodic, the repeated cycle word is
admissible from $n$ and has $P=0$. At $n=1$ the word of twos gives
$P_m=(3/4)^m$ and $S_m=1-(3/4)^m$.

(b) The same coincidence occurs at positive rational periodic points.
For a word $w$ with $K$ letters, exponent sum $A$ and
$D=2^A-3^K>0$, the real and three-adic sums of the repeated word are
both $C(w)/D$, where $C(w)=\sum_{i<K}3^i2^{A-A_{i+1}}$. For
$w=(3,1,1)$, $D=5$ and the common value is $19/5$.

(c) If $y_j\ge ce^{\eta j}$ for all $j\ge1$, with $c,\eta>0$, then
$P\ge\exp(-1/(3c(e^\eta-1)))$.

(d) At a nonperiodic root, $P=0$ forces
$\liminf_jA_j/j=\log_23$.

*Proof.* (a) and (c) follow from Theorem 1 and $\ln(1+x)\le x$. (b)
Shifting by $K$ letters gives $S=Q+3^K2^{-A}S$ in both completions,
with $Q=\sum_{i<K}3^i2^{-A_{i+1}}$; the real series converges since
$0<3^K2^{-A}<1$, and $1-3^K2^{-A}$ is a three-adic unit. So
$S=2^AQ/D=C(w)/D$ in both. (d) By (2) with $P=0$ and $m=0$,
$\sum_{j\ge1}2^{-E_j}=3n$, so $E_j\to\infty$ and
$\liminf A_j/j\ge\log_23$. If instead $E_j\ge\epsilon j$ for all
$j\ge j_0$, with $\epsilon>0$, then (2) gives
$nP_j=\frac13\sum_{l>j}2^{-E_l}\le2^{-\epsilon j}/(3(2^\epsilon-1))$,
so $\ln(1/P_j)\ge\epsilon j\ln2-B$ for a constant $B$. But
$\ln(1/P_j)\le\sum_{i\le j}1/(3y_i)$, and at a nonperiodic root the
$y_i$ are distinct positive odd integers, so this sum is at most
$(1+\ln j)/3$. The two bounds are incompatible for large $j$. $\square$

At a periodic root the cycle word has $A/K>\log_23$, so (d) does not
apply there; its coincidence comes from the bounded values of the
cycle rather than from a critical slope. At a nonperiodic positive
integer root the simple-path occupation theorem rules out $P=0$
altogether. Part (d) is a conditional slope calculation, not a remaining
case at those integer roots.

## A qualitative cycle supplier

Say that $n$ has **summable chains** when every infinite word admissible
from $n$ has $\sum_i1/y_i<\infty$, and **uniformly summable chains**
when

\[
 c(n)=\inf\{P_m:\ m\ge0\text{ and a word of length }m
              \text{ admissible from }n\}>0.
\]

**Proposition 3.** Let $n$ be a positive odd integer, and let
$\operatorname{Pred}_m(n)$ and $\omega_n(m)$ be as in L933.

(a) $n$ has uniformly summable chains exactly when the sums
$\sum_{i\le m}1/y_i$ over its finite admissible chains are bounded,
which says that the orbit segments ending at $n$ have bounded
reciprocal sums. In that case, for every $u>0$ and $m\ge0$,

\[
 c(n)^u\sum_{z\in\operatorname{Pred}_m(n)}(n/z)^u\le T_u^m1(n)
   \le\sum_{z\in\operatorname{Pred}_m(n)}(n/z)^u.                 \tag{3}
\]

(b) If $\omega_n(m)\ge ce^{\eta m}$ for all $m$, with $c,\eta>0$, then
$c(n)\ge\exp(-1/(3c(e^\eta-1)))$. Consequently, at a nonperiodic root,
a strict rate $T_u^m1(n)\le Ce^{-dm}$ for all $m$, with $u,d>0$,
gives uniformly summable chains.

(c) Uniformly summable chains are summable.

(d) If every positive odd $n\notin F$ has summable chains, then L526
holds.

*Proof.* (a) For $0<x\le1/3$, $5x/6\le\ln(1+x)\le x$, so
$\ln(1/P_m)$ and $\sum_{i\le m}1/(3y_i)$ bound each other, and a finite
chain read backwards is the orbit segment from $y_m$ to $n$. At a fixed
depth distinct words have distinct sources $z=y_m$, and by (1) the path
weight is $(3^m/2^{A_m})^u=(n/z)^uP_m^u$; this is L933(a) with the
product named. (b) Along every chain $y_i\ge\omega_n(i)$, so
$\ln(1/P_m)\le\sum_{i\ge1}e^{-\eta i}/(3c)$. L933(b) gives
$\omega_n(m)\ge nC^{-1/u}e^{-1/3}(2m+1)^{-1/6}e^{dm/u}$, which is at
least $c'e^{\eta m}$ for each $\eta<d/u$ and some $c'>0$. (c) is
immediate. (d) By L933(f) every member of $F$ reaches one, so a
nontrivial cycle has all its values outside $F$, and by Corollary 2(a)
its least value does not have summable chains. $\square$

The simple-path occupation theorem supplies the stronger conclusion
$c(n)\ge e^{-80}$ at every nonperiodic positive odd integer. Conversely
a periodic root has $c(n)=0$ and a chain with divergent reciprocal
sum. Thus summable chains, uniformly summable chains and nonperiodicity
are equivalent at positive odd integer roots, and the all-root
condition in (d) is equivalent to L526. No implication from these
conditions to the exponential ancestor law in (b) is established.
A long excursion at large values lowers $P_m$ very little, so the
reciprocal bound does not control elapsed time. No implication to the logarithmic
stopping-time conclusions of
[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934]]
or
[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939]]
is known. By (b) it follows from the ancestor law (AL) of the sketch,
and by (d) it suffices for L526. There is no additional nonperiodic
reciprocal-divergence case.

Under uniformly summable chains, (3) makes the strict weight and the
exact price of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping argument]] comparable at $n$, up to the factor $c(n)^u$ at
every depth. The explicit exponential time charge in the priced
stopping supplier remains. A strict rate at $n$ still requires an
estimate of the source sizes at the specified depth, or an exponential
moment of their actual hitting times.

## What a proof of the supplier must use

**Proposition 4.** Let $q$ be a positive integer prime to six, let
$U_q(x)=(3x+q)/2^{v_2(3x+q)}$ on positive odd integers, and let
$R_a^{(q)}(y)=(2^ay-q)/3$. For this comparison read $U$ and $R_a$
also on positive rationals with odd numerator and denominator prime
to six, using the usual two-adic valuation. Then
$R_a^{(q)}(qx)=qR_a(x)$, so the
admissible chains of $U_q$ from an integer $N$ are $q$ times the
chains of $U$ from $N/q$. Theorem 1, Corollary 2(a), (c) and (d), and
Proposition 3(a)-(c) hold for $U_q$, with $S_m$ replaced by $qS_m$ and
$1/(3y_i)$ by $q/(3y_i)$. So do the integrality and unit spacing of
chain values, the barrier (1), and the digit law
$R_{a+2}^{(q)}(y)=4R_a^{(q)}(y)+q$. Whenever a vertex has an
admissible child, its positive integral children run through every
residue modulo three. Vertices divisible by three have no children.
For every word $w$ with
$D=D(w)>0$, the numerators of its rational cycle form a cycle of
$U_D$, from whose values the chains do not have summable reciprocals.
The map $U_5$ has the cycle $19,31,49$. For the balanced word with
$K=971$ and $A=1539$ every cycle value of $U_D$ exceeds $238670D$.

*Proof.* $(2^aqx-q)/3=q(2^ax-1)/3$, and the chain statements are
the scaled forms. In inverse order put
$C_i=C(a_i,\ldots,a_{K-1},a_0,\ldots,a_{i-1})$, with $C_K=C_0$.
The finite numerator sum gives $2^{a_i}C_i-D=3C_{i+1}$.
All $C_i$ are positive odd integers, so
$U_D(C_{i+1})=C_i$ with exponent exactly $a_i$. The
bound for the 971-step word is the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping page's]] enclosure of its rational values. $\square$

So an argument for summable chains, or for a strict rate, at the
positive integers outside $F$ that uses only these transported facts,
the size of the root and the vanishing of its ternary digits, with no
input about other orbits, would apply equally to $U_D$ at the 971-step
cycle, where its conclusion is false. A proof must use some property
of $q=1$ that $q=D(w)$ lacks, or show why another hypothesis fails for
that comparison. At a candidate cycle with a given word $w$, $U$ has
a cycle with word $w$ precisely when $D(w)$ divides $C(w)$. This
identifies integer closure; it does not require a proof to work prime
by prime, and does not exclude a $q$-dependent integer counting or
occupation argument. The simple-path occupation proof, for example,
uses an affine-error bound whose constant changes with $q$. The
transport test rejects a proposed supplier only when every hypothesis
and bound used by it transports at the required strength. This is the
same scoped denominator-slice comparison as on the exact stopping page.

The comparison is tied to the bound $200000$. An argument whose size
input is a larger verified bound $N$ is defeated in the same way only
by a rational cycle whose values all exceed $N$. For the balanced word
with $K$ letters and sum $A$ the identity
$\sum_i\ln(1+1/(3x_i))=A\ln2-K\ln3$ makes the harmonic mean of the
values about $K/(3(A\ln2-K\ln3))$, which grows without bound along
the convergents of $\log_23$. That their least values also exceed a
given $N$ is expected but is not checked here beyond the 971-step and
15601-step words of the exact stopping page.

## Attempt: rigidity of the two-place coincidence

**The attempted link.** Prove summable chains at every $n\notin F$ by
showing that a coincidence of the real and three-adic sums at a
positive integer is rigid: that it forces the word to be eventually
periodic, and that a periodic word's coincidence point is not an
integer except for the word of twos. The natural tool is a rationality
criterion for the integer power series

\[
 H_a(t)=\sum_{i\ge0}3^it^{A_{i+1}},\qquad H_a(1/2)=S,            \tag{4}
\]

of the kind that deduces rationality from convergence or meromorphy at
several places whose radii have product greater than one. The
corresponding criterion for forward-orbit generating functions is
the subject of
[[theory/g2_divergence/gf/L180_pinning_package/_index|L180's adelic
radius pinning]]; (4) is the inverse-chain analog.

**Proposition 5.** Let $a$ be any word of positive integers, with
$\alpha_-=\liminf A_j/j$ and $\alpha_+=\limsup A_j/j$ in $[1,\infty]$.
The radii of convergence of $H_a$ are

\[
 R_\infty=3^{-1/\alpha_-},\qquad R_3=3^{1/\alpha_+},\qquad R_p=1
 \quad(p\ne3),
\]

so $R_\infty\prod_pR_p=3^{1/\alpha_+-1/\alpha_-}\le1$, with equality
exactly when $A_j/j$ converges. If $a$ is admissible from a
nonperiodic positive integer and $P=0$, then $t=1/2$ lies on the
archimedean circle of convergence. If $a$ is the repeated word $w$,
then $H_a=Q_w(t)/(1-3^Kt^A)$ with
$Q_w(t)=\sum_{i<K}3^it^{A_{i+1}}$, and its value $C(w)/D(w)$ at
$t=1/2$ is integral at a prime $p$ dividing $D(w)$ only if
$p^{v_p(D(w))}$ divides $C(w)$. At such a prime the denominator
$1-3^Kt^A$ is $p$-adically small at $t=1/2$, though not zero.

*Proof.* The nonzero coefficients are $3^i$ at the exponents
$A_{i+1}$. By the Cauchy-Hadamard formula,
$R_\infty^{-1}=\limsup_i3^{i/A_{i+1}}=3^{1/\alpha_-}$,
$R_3^{-1}=\limsup_i3^{-i/A_{i+1}}=3^{-1/\alpha_+}$, and every other
prime sees units on an infinite support. When $P=0$ at a nonperiodic
root, Corollary 2(d) gives $\alpha_-=\log_23$, so
$R_\infty=1/2$. For the repeated word, summing over periods gives the
rational form, and $1-3^K2^{-A}=D/2^A$ while $Q_w(1/2)=C(w)/2^A$.
$\square$

**Where it breaks.** A criterion requiring the product of the supplied
convergence radii to exceed one has no such hypothesis here. The
following three points explain the remaining limitation.

1. The coefficients $3^i$ satisfy $|3^i|_\infty|3^i|_3=1$, which pins
   the product of convergence radii at most one for every word. A
   coincidence chain at a nonperiodic root sits exactly on the
   archimedean boundary. The convergence data are therefore those of
   every other word with the same slopes, and radii alone cannot
   decide rationality there; L180's family C makes the corresponding
   point for integer series whose radius product is below one.
2. A coincidence is one equation between the two sums at $t=1/2$. Its
   shifts are the images of that equation under the common affine map
   $S(a)=2^{-a_0}(1+3S(\sigma a))$ and carry no further information.
   Nothing about meromorphic continuation of $H_a$ beyond its
   archimedean circle follows from it.
3. For periodic words the series is rational, so any rigidity must
   come from its value. That value is $C(w)/D(w)$ at both places, as
   it is for the rational cycle of Corollary 2(b). Integrality is
   integrality of that value at the primes of $D(w)$, the separating
   condition of Proposition 4, which neither place sees.

**Post-mortem.** The two-place coincidence carries exactly the
information of the positivity barrier at the boundary of convergence.
A rationality argument needs either a continuation of $H_a$ past the
archimedean circle, which nothing in the inverse construction
supplies and for which the forward analog in L180's setting has no
known mechanism, or the $p$-adic data at the primes of $D(w)$. The
first would at best prove that coincidences are periodic, leaving
integer cycle exclusion. The simple-path occupation argument proves
that periodicity directly on the positive integers, without a
continuation theorem. The second is the cycle equation. The failed
radius test does not obstruct that different argument. A proposed
cycle-exclusion supplier that also applies to the coincidence at
$19/5$ fails the comparison of Proposition 4.

## Attempt: a max-plus Green potential

**The attempted link.** For a positive odd $n$, let

\[
 \Phi_n=\sup\Big\{\sum_{i=1}^m\ln\Big(1+\frac1{3y_i}\Big)\Big\}
       =-\ln c(n),
\]

the supremum over finite admissible chains from $n$. Then $n$ has
uniformly summable chains exactly when $\Phi_n<\infty$. Since a chain
from $U(x)$ may pass through $x$,
$\Phi_{U(x)}\ge\Phi_x+\ln(1+1/(3x))$. This is the max-plus counterpart
of the Green identity of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]],
with the supremum over branches in place of the weighted sum. The
attempt is to certify $\Phi$ from above. Call a real function $\Psi$
on positive odd integers a certificate if

\[
 \Psi(U(x))-\Psi(x)\ge\ln\Big(1+\frac1{3x}\Big)
 \qquad(x\notin F,\ U(x)\notin F).                                 \tag{5}
\]

Summing (5) around a nontrivial cycle, whose values all lie outside
$F$, gives zero on the left and a positive sum on the right. So any
certificate proves L526 directly, and a certificate bounded below
bounds $\Phi_n$ along every chain that stays outside $F$. Where it is
finite, $\Phi$ itself satisfies (5). The deciding test is whether a
certificate can be built from finitely many arithmetic quantities of
$x$.

**Proposition 6.** Let $K$ and $c$ be real, let $j,k\ge1$, and let
$\varphi$ be any real function on the residues modulo $2^j3^k$. Then

\[
\Psi(x)=K\ln x+c\,v_2(x-1)+\varphi(x\bmod2^j3^k),\qquad x>1,
\]

with any real value assigned at $x=1$, violates (5) at some odd $x$
with $x>200000$ and $U(x)>200000$.

*Proof.* Let $M=\max|\varphi|$. Take $J\ge j+5$ and $t\ge1$ large.

1. Near one. For $x=1+2^J3^kt$, $3x+1=4(1+3^{k+1}2^{J-2}t)$ with an odd
   bracket, so $U(x)=1+3^{k+1}2^{J-2}t$. It has the same residue modulo
   $2^j3^k$, $v_2(U(x)-1)=v_2(x-1)-2$, and $U(x)<x$. The left side of
   (5) is $K\ln(U(x)/x)-2c$, which is at most $0$ when $K\ge0$ and
   $c\ge0$.
2. Near minus one. For $x=-1+2^J3^kt$, $3x+1=2(-1+3^{k+1}2^{J-1}t)$
   with an odd bracket, so $U(x)=-1+3^{k+1}2^{J-1}t$. It has the same
   residue, both $x$ and $U(x)$ are $3$ modulo $4$, so
   $v_2(x-1)=v_2(U(x)-1)=1$, and $U(x)>x$. The left side of (5) is
   $K\ln(U(x)/x)<0$ when $K<0$.
3. Landing near one. Take $x$ large with $3x\equiv1$ modulo $2^{J+1}$.
   Then $x\equiv3$ modulo $4$, so $v_2(x-1)=1$, the exponent is one,
   $U(x)<2x$, and $v_2(U(x)-1)\ge J$. The left side of (5) is at most
   $|K|\ln2+c(J-1)+2M$, which is negative when $c<0$ and $J$ is
   large.

The three cases cover every $(K,c)$, and the right side of (5) is
positive. $\square$

The witnesses are the residue neighborhoods of the two fixed points of
$U$ on $\mathbb Z_2\times\mathbb Z_3$: the positive fixed point $1$,
with exponent two, and the negative fixed point $-1$, with exponent
one. Large positive integers in those neighborhoods follow the fixed
point's loop for as long as their valuations allow, and a single
ascent can land arbitrarily close to $1$ two-adically.

**Post-mortem.** A certificate must leave the displayed class; the
particular addition of a valuation at one fails at ascents landing near
one. This is a max-plus counterpart of the
limitation that
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901
proves for finite-residue power potentials]]. Here it comes from the
trivial cycle as well as from the negative one, so excluding $F$ does
not remove it. A retry would let the increment depend on the full
distances of $x$ to $\pm1$ in both completions and on the size of $x$.
It must pass the three transitions above and use an input or bound
whose adequate form fails for $U_D$. No such certificate is
constructed. The proposition does not require every possible
certificate to read both completions, and it does not rule out other
functions of the integer. An unrestricted certificate would exclude
cycles by summation; no full converse from L526 is proved here.

## Test: a word statistic at exact returns

**The tested link.** The word-complexity operation proposed for this
route asks for a statistic of the literal numerators
$C_m(w)=\sum_{i<m}3^i2^{A_m-A_{i+1}}$ of changing inverse words, beyond
their height and final congruence, that controls exact integer returns
and with them the finite cycle atoms. The deciding requirements are to
distinguish an actual integer from the positive rational point of the
971-step word and to survive the cheap regenerative integer shadow of
the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests|integer
address tests]].

**Proposition 7.** Let $w$ have $K$ letters, exponent sum $A$ and
$D=D(w)>0$, and write $C(w)=C_K(w)$.

(a) The coefficients $C_m(w)$ and exponent sums $A_m$ depend on the
word alone. From an integer root $N$ the incidence equation for
$3x+q$ is $2^{A_m}N-qC_m(w)=3^mY_m$. Thus the formal coefficients
are unchanged when the offset changes, while evaluated incidence and
the closing value $qC(w)/D(w)$ do depend on that offset.

(b) The map $3x+D$ has an exact integer return along $w$: its inverse
chain from the integer $C(w)$ along $w$ returns to $C(w)$ after $K$
steps.

(c) The map $3x+1$ has an exact integer return along $w$ if and only
if $D$ divides $C(w)$, if and only if the real sum
$\sum_{i\ge0}3^i2^{-A_{i+1}}$ of the repeated word is an integer, if
and only if the ternary expansion of its three-adic sum terminates.

*Proof.* (a) follows by iterating $3Y_{i+1}=2^{a_i}Y_i-q$.
(b) is the cycle of Proposition 4
read from $C(w)$. (c) By Corollary 2(b) both sums of the repeated word
equal $C(w)/D$, a positive rational with denominator prime to six. Its
inverse chain along $w$ returns to itself, and its values are integers
exactly when it is one. A three-adic expansion of a positive rational
terminates exactly when the rational is an integer. $\square$

So a criterion "$\sigma(w)$ implies no exact integer return for
$3x+1$" must imply $D(w)\nmid C(w)$. This is a characterization of
the desired consequence, not an obstruction to proving it through
factor complexity, runs, numerator digits or another statistic. A
transport objection still requires all hypotheses of the particular
proposed proof to hold at the $3x+D$ comparison. The research evidence
checks $D\nmid C$ for the 971-step word directly. The 2639-digit
integer shadow shows that long cheap literal prefixes and renewed
matches are possible at varying roots; it does not refute a statistic
using more than that prefix or an asymptotic fixed-root estimate.

**Post-mortem.** No word-complexity theorem controlling the complete
integer law or excluding all nontrivial integer returns is constructed
here. The word equation locates the remaining correlation but supplies
no bound for it and no impossibility theorem for such bounds. A concrete
statistic must now be supplied with its implication, retaining changing
words, exact returns and the integer offset. The real-sum form of (c)
is equivalent to integer closure and does not by itself make that
step easier. For strict-rate purposes the nonperiodic remainder is
the quantitative endpoint/time relation; reciprocal summability there
is already proved by the simple-path occupation argument.

## Standing and remaining gap

Theorem 1, Corollary 2 and Propositions 3 to 7 are proved here at
author tier 0, and the research evidence checks their finite
instances exactly. The simple-path occupation theorem supplies the
nonperiodic converse and shows that summable inverse chains outside
$F$ are equivalent to L526. It also gives an absolute lower bound on
$c(n)$ at nonperiodic roots. No exponential hitting-time or strict-rate
consequence is known, and no nontrivial integer cycle is excluded.

The attempts fail at definite points. Rationality criteria meet
radii pinned at product at most one and a single coincidence
equation, and the integer content of a periodic coincidence is
integrality of $C(w)/D(w)$ at the primes of $D(w)$. Max-plus
certificates in Proposition 6's class fail at the loops of the fixed
points $\pm1$ and at ascents landing near one. Proposition 7(c)
identifies the exact-return condition without estimating it.
Proposition 4 rejects only a proof whose complete hypotheses and
quantitative bounds transport to the comparison map. Neither
statement establishes exhaustion of integer inverse methods or a
necessity to work prime by prime. The remaining hard link is a strict
estimate for the complete law, or another integer-specific cycle
exclusion.
