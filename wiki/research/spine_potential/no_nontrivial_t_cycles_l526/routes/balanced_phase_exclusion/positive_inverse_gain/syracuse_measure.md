---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure
desc: |
  At every 3-adic root the inverse weight T_u^m 1 is a fixed multiple
  of the mass one self-similar Syracuse measure gives the ball of radius
  3^(-m). The strict rate at the positive integers becomes a mass bound
  on zero-digit cylinders. Uniform and modulus-only Fourier bounds
  cannot give it, and at a cycle's least value n a rate above u/(3n)
  already suffices.
tags: []
sources: []
created: 2026-10-21T19:31:20Z
updated: 2026-10-21T19:31:20Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure

***

The target is L526: every positive periodic point of the shortcut
Collatz map is one or two. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|inverse
sketch]] reduces it, through the repetition consumer of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]],
to a strict decay rate of $T_u^m1$ at fixed positive roots. Its open
step asks for an arithmetic estimate of the whole weighted occupation
law: all words, all depths, every later return and the integer address
of the root together. This page constructs one object that carries all
of these at once, a single probability measure on the three-adic
integers, and states the rate as a bound on that measure. The
construction packages the root constants into one constant for each
finite window. It does not prove the bound.
All results here are Plasma AI author work at tier 0; L526 and the
strict rates remain open.

Notation follows the sketch: $U(z)=(3z+1)/2^{v_2(3z+1)}$,
$R_a(x)=(2^ax-1)/3$ and
$F=\{1,3,\ldots,199999\}$. As in
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937's
three-adic extension]], put, for $x$ in the three-adic integers
$\mathbb Z_3$,

\[
 T_uf(x)=\sum_{a\ge1,\ 2^ax\equiv1\ (3)}(3/2^a)^uf(R_a(x)).
\]

At a positive odd integer the admissible branches are exactly its
positive odd predecessors under $U$, so this is the operator of the
sketch there. Write $\lambda_u=3^u/(2^u-1)$ and
$\gamma_u=\lambda_u/3=3^{u-1}/(2^u-1)$.

## The Syracuse measure of the inverse operator

Let $u>0$ and let $a_0,a_1,\ldots$ be independent exponents with
$P(a_i=k)=(2^u-1)2^{-uk}$ for $k\ge1$. Put $A_j=a_0+\cdots+a_{j-1}$
and

\[
 S=\sum_{i\ge0}3^i2^{-A_{i+1}},\qquad
 S_m=\sum_{i<m}3^i2^{-A_{i+1}}.                                \tag{1}
\]

The series converges in $\mathbb Z_3$, $S\equiv S_m$ modulo $3^m$, and
$S$ is a unit, since its first term is. Let $\mu_u$ be the law of $S$.
It is the stationary measure of the forward maps
$x\mapsto(3x+1)/2^k$ chosen with these probabilities.

**Theorem 1.** For every $x\in\mathbb Z_3$ and $m\ge0$,

\[
 T_u^m1(x)=\lambda_u^m\,\mu_u(x+3^m\mathbb Z_3).                \tag{2}
\]

In particular $T_u^m1$ is constant on each residue class modulo
$3^m$, and its Haar mean is $\gamma_u^m$.

*Proof.* Follow a word $a_0,\ldots,a_{m-1}$ inversely from $x$:
$y_0=x$ and $y_{j+1}=(2^{a_j}y_j-1)/3$. Formally
$y_j=2^{A_j}(x-S_j)/3^j$. The word is admissible, every $y_j$ lying
in $\mathbb Z_3$, exactly when $x\equiv S_j$ modulo $3^j$ for every
$j\le m$, and since $S_m\equiv S_j$ modulo $3^j$ this is the single
condition $x\equiv S_m$ modulo $3^m$. The word's weight is
$\prod_j(3/2^{a_j})^u=3^{um}2^{-uA_m}=\lambda_u^m
P(a_0,\ldots,a_{m-1})$. Summing these nonnegative terms over all
words gives $\lambda_u^mP(S_m\equiv x\bmod 3^m)$, which is (2). The
$3^m$ balls have total mass one, so the Haar mean of (2) is
$\lambda_u^m3^{-m}=\gamma_u^m$. $\square$

For $1\le L\le m$ let $Z_{L,m}$ be the set of $x\in\mathbb Z_3$ whose
ternary digits in positions $L,\ldots,m-1$ are all zero, and
$Z'_{L,m}$ the same set with every such digit equal to two. Modulo
$3^m$ the first set is the residues of $0,\ldots,3^L-1$, and the
second the residues of $-1,\ldots,-3^L$. Theorem 1 therefore gives

\[
 \sum_{0\le x<3^L}T_u^m1(x)=\lambda_u^m\mu_u(Z_{L,m}),\qquad
 \sum_{1\le x\le3^L}T_u^m1(-x)=\lambda_u^m\mu_u(Z'_{L,m}).       \tag{3}
\]

**Corollary 2.** Let $u>0$ and let $d$ be real. The following are
equivalent:

1. there are finite $C(n)$ with $T_u^m1(n)\le C(n)e^{-dm}$ for every
   positive odd $n$ and every $m\ge0$;
2. for every $L\ge1$ there is a finite $C_L$ with
   $\mu_u(Z_{L,m})\le C_L(\lambda_ue^d)^{-m}$ for every $m\ge L$.

The same holds with the roots restricted to $n\notin F$ in (1) and,
in (2), the balls $x+3^m\mathbb Z_3$ removed from $Z_{L,m}$ for each
$x<3^L$ whose odd part lies in $F$.

*Proof.* If (2) holds and $n<3^L$, then $T_u^m1(n)$ is one of the
nonnegative terms on the left of (3), so it is at most
$C_Le^{-dm}$ for $m\ge L$; finitely many smaller $m$ change only the
constant. Conversely, a multiple of three has no admissible branch,
and an even root $x=2^en$ with $n$ odd satisfies
$R_a(x)=R_{a+e}(n)$, so its first row is at most $2^{eu}$ times that
of $n$ and $T_u^m1(x)\le2^{eu}T_u^m1(n)$. The left side of (3) is
then a finite sum of terms bounded by (1). The restricted form is the
same argument with the excluded balls removed. $\square$

So the strict rate at the positive integers, the hard link of the
sketch, is one estimate for one measure on one explicit family of
cylinder sets: the measure of the set of three-adic integers whose
digits vanish from position $L$ to position $m-1$, as $m$ grows with
$L$ fixed. The arbitrary constants $C_L$ remain. Every word, every
return and every exponent are inside
$\mu_u$, and the integer addresses of the roots are exactly the zero
digits. The negative integers correspond to the cylinders of twos.

## Thresholds, typical points and controls

By (2), a bound $T_u^m1(x)\le C(x)e^{-dm}$ says that
$\mu_u(x+3^m\mathbb Z_3)\le C(x)3^{-m(\tau_u+d/\ln3)}$, where

\[
 \tau_u=\log_3\lambda_u=u-\log_3(2^u-1).
\]

So the free-power rate at $x$ with some $d>u/600000$ holds exactly
when the lower local dimension of $\mu_u$ at $x$ exceeds
$\tau_u+u/(600000\ln3)$.

**Proposition 3.** Let $u>0$.

(a) If $1<u<2$, then $\gamma_u<1$, and for Haar-almost every
$x\in\mathbb Z_3$ one has $T_u^m1(x)\le m^2\gamma_u^m$ for all large
$m$.

(b) Let $u_*$ be the solution of $2^u/(2^u-1)=\log_23$, so
$u_*=1.43803\ldots$. If $u\ge u_*$, then for $\mu_u$-almost every $x$,

\[
 \liminf_{m\to\infty}\frac1m\ln T_u^m1(x)
   \ge u\ln2\left(\log_23-\frac{2^u}{2^u-1}\right)\ge0.
\]

No strict exponential rate holds at $\mu_u$-almost every point. At
$u_*$ the Shannon entropy of the exponent law equals
$\ln\lambda_{u_*}$, so the threshold $\tau_{u_*}=0.94995\ldots$ is
the dimension bound that the entropy gives at $\mu_{u_*}$-typical
points.

(c) At $-1$, whose digits are all two, $T_u^m1(-1)\ge(3/2)^{um}$.
Since $2\cdot3^t-1\equiv-1$ modulo $3^t$, the positive odd root
$n=2\cdot3^t-1$ has $T_u^t1(n)\ge(3/2)^{ut}$. At the rational periodic
point $x^*$ of a word with $K$ letters and exponent sum $A$, the lower
local dimension of $\mu_u$ is at most
$\tau_u+u(A\ln2-K\ln3)/(K\ln3)$. For the balanced word with $K=971$
and $A=1539$ this is below $\tau_u+u/(600000\ln3)$. At the address
$s^*=S(w)$ of the balanced word
$w_j=\lceil(j+1)\log_23\rceil-\lceil j\log_23\rceil$,
$T_u^m1(s^*)>2^{-u}$ for every $m$.

*Proof.* (a) The function $(u-1)\ln3-\ln(2^u-1)$ vanishes at $u=1$
and $u=2$ and has second derivative $(\ln2)^22^u/(2^u-1)^2>0$, so it
is negative between them. By Markov's inequality the set where
$T_u^m1>m^2\gamma_u^m$ has Haar measure at most $m^{-2}$, which is
summable, and the Borel-Cantelli lemma applies.

(b) All words with the first $m$ letters of $a$ have $S$ in the ball
$S(a)+3^m\mathbb Z_3$, so that ball has mass at least
$\prod_{i<m}P(a_i)$. By the strong law of large numbers
$-\frac1m\sum_{i<m}\ln P(a_i)$ tends almost surely to
$H_u=u\ln2\,E[a]-\ln(2^u-1)$, with $E[a]=2^u/(2^u-1)$. By (2),
$\frac1m\ln T_u^m1(S(a))\ge\ln\lambda_u-H_u+o(1)
=u\ln2(\log_23-E[a])+o(1)$. The mean $E[a]$ decreases in $u$ and
equals $\log_23$ at $u_*$. Since $S(a)$ has law $\mu_u$, this is the
claim.

(c) The all-ones word is admissible from $-1$ at every depth, because
$(2\cdot(-1)-1)/3=-1$. For the periodic point, the $j$-fold repeated
word is admissible from $x^*$, so the ball of radius $3^{-jK}$ has
mass at least the probability of that word, which gives the bound.
For the 971-step word the research evidence checks
$A\ln2-K\ln3<K/(3\cdot238670)$, as its values all exceed $238670$.
For $s^*$, the word $w$ is admissible from $S(w)$ at every depth by
the proof of Theorem 1, with $A_m=\lceil m\log_23\rceil$, so its
weight is $2^{-u(A_m-m\log_23)}>2^{-u}$. $\square$

Thus for $1<u<2$ a strict rate holds at Haar-almost every point, and
for $u\ge u_*$ every strict rate fails at $\mu_u$-almost every point.
At the critical tilt
$u_*$, whose exponent law has the balanced mean $\log_23$, the
threshold is exactly the dimension that the entropy allows at
$\mu_{u_*}$-typical points. The positive integers are a Haar-null and
$\mu_u$-null countable set. For the latter assertion, at each step the
conditional probability that a fresh exponent is admissible is at
most $2^u/(2^u+1)<1$. Hence every depth-$m$ ball has mass at most
$(2^u/(2^u+1))^m$, and $\mu_u$ has no atoms. The required estimate at
these particular integers does not follow from either almost-everywhere
statement. It needs only the stated strict margin, not the full Haar
rate $-\ln\gamma_u$.
Part (c) records that root constants must grow at least like
$n^{u\log_3(3/2)}$ along $2\cdot3^t-1$, and that negative, rational
periodic and balanced addresses are bad points.

## Two method classes this excludes

**Proposition 4.** Let $u>0$ and $m\ge L\ge1$.

(a) The ball about $-1$ has $\mu_u$-mass at least $(1-2^{-u})^m$, and
$\lambda_u(1-2^{-u})=(3/2)^u$. It contains the positive odd integer
$2\cdot3^m-1$. So no bound
$\mu_u(x+3^m\mathbb Z_3)\le C\rho^m$ with $\rho<1-2^{-u}$ can hold
uniformly over the positive odd integers. Any $L^q$-dimension or
Frostman bound valid at every point of $\mathbb Z_3$, or uniformly
over a set whose closure contains $-1$, gives at best
$T_u^m1\le C(3/2)^{um}$.

(b) Let $\nu$ be the law of $S_m$ modulo $3^m$, let $I$ be the
residues of $0,\ldots,3^L-1$ and $I'=-1-I$ the residues of
$-1,\ldots,-3^L$. With $\hat f(\xi)=\sum_xf(x)e^{-2\pi ix\xi/3^m}$,
one has $|\hat1_{I'}(\xi)|=|\hat1_I(\xi)|$ for every $\xi$. Every
upper bound for $\nu(I)$ computed only from the moduli $|\hat1_I|$ and
$|\hat\nu|$, for example
$3^{-m}\sum_\xi|\hat1_I(\xi)||\hat\nu(\xi)|$, is therefore also an
upper bound for $\nu(I')\ge(1-2^{-u})^m$. After multiplication by
$\lambda_u^m$ it is at least $(3/2)^{um}$.

*Proof.* (a) The all-ones word is admissible from $-1$ and has
probability $(1-2^{-u})^m$. (b) Substituting $x=-1-y$ gives
$\hat1_{I'}(\xi)=e^{2\pi i\xi/3^m}\overline{\hat1_I(\xi)}$. The
residue of $-1$ lies in $I'$ and has $\nu$-mass at least the
probability of the all-ones word. $\square$

Both statements are forms of the sign fence. The cylinders of zeros
and of twos are mirror images, the measure is heavy on the second, and
neither a bound uniform over points nor a bound blind to the phases of
$\hat\nu$ can tell them apart. The same holds for the twin map: the
inverse operator of $3x-1$ satisfies Theorem 1 with the image of
$\mu_u$ under $x\mapsto-x$, so a bound on zero-digit cylinders that
also held for that reflected measure would exclude the $3x-1$ cycles
through $1$, $5$ and $17$. A proof of Corollary 2(2) must use the
phases of $\hat\mu_u$ or another structure separating the positive
integers from the negative ones. The earlier finite-residue power
potentials of
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
fail for a related reason: residues modulo a fixed power of three do
not see the zero digits at all.

## The digit law and the positivity barrier

**Lemma 5.** (a) If $y\in\mathbb Z_3$ is a unit and $a$ is admissible
at $y$, then $R_{a+2}(y)=4R_a(y)+1$. The admissible children of $y$
are therefore the orbit of the least one under $x\mapsto4x+1$, and
their residues modulo three run through $r,r+1,r+2,r,\ldots$.

(b) An exponent drawn from the law of (1) is admissible at $y$ with
probability $0$, $1/(2^u+1)$ or $2^u/(2^u+1)$ according as $y$ is
$0$, $1$ or $2$ modulo three. The corresponding rows of $T_u1$ are
$0$, $\rho_1=3^u/(4^u-1)$ and $\rho_2=6^u/(4^u-1)$, with
$(\rho_1+\rho_2)/3=\gamma_u$. If $M(y)$ denotes the least admissible
child, $Y_0=n$, $Y_{j+1}=4^{K_j}M(Y_j)+(4^{K_j}-1)/3$, and $K_j$ are
independent with $P(K_j=k)=(1-4^{-u})4^{-uk}$, then

\[
 T_u^m1(n)=E\Big[\prod_{j<m}\rho(Y_j)\Big],                      \tag{4}
\]

where $\rho(y)$ is $0$, $\rho_1$ or $\rho_2$ by the residue of $y$,
and the product is zero once some $Y_j$ is divisible by three.

(c) Let $n$ be a positive integer, let a word of length $m$ be
admissible from $n$ with endpoint $y_m$, and put
$E_j=A_j-j\log_23$. Then, as real numbers,

\[
 \sum_{j=1}^m2^{-E_j}=3\left(n-2^{-E_m}y_m\right)<3n.              \tag{5}
\]

*Proof.* (a) $3R_{a+2}(y)+1=2^{a+2}y=4(3R_a(y)+1)$, and
$4x+1\equiv x+1$ modulo three. (b) Admissibility fixes the parity of
the exponent; the even exponents have total probability
$1/(2^u+1)$ and the odd ones $2^u/(2^u+1)$. The rows are the
corresponding geometric sums. Given admissibility the exponent is the
least one plus $2K$, with $K$ as stated, and by (a) the child is
$4^KM(y)+(4^K-1)/3$. The weight of that branch is $\rho(y)P(K)$, so
summing over all choices gives (4). (c) The identity
$y_m=2^{A_m}(n-S_m)/3^m$ of Theorem 1 holds for the real value of
$S_m$, because the inverse steps are exact integer steps. Its terms
give $3S_m=\sum_{j=1}^m2^{-E_j}$, and $y_m\ge1$. $\square$

The barrier (5) is where the sign of the root enters. Along every
admissible path from a positive root the weight $2^{-uE_m}$ is below
$(3n)^u$, and along an infinite path $E_j\to\infty$, so the path
weight tends to zero. The all-ones word, $E_j=-j(\log_23-1)$, can be
followed from $n$ for fewer than $\log_{3/2}(3n)$ steps, and the
balanced word $w$ of Proposition 3(c), with $0\le E_j<1$, for fewer
than $6n$ steps. For a negative root, $y_m<0$ and (5) gives nothing.
A positive rational periodic point satisfies (5) along its own path,
since its excess grows linearly. So the barrier excludes the negative
and the critical balanced addresses from positive roots, but not the
positive rational cycles.

## A cycle's least value needs only rate u/(3n)

**Proposition 6.** Let $u>0$. Suppose every positive odd $n\notin F$
has finite $C(n)$ and $d(n)>u\ln(1+1/(3n))$ with
$T_u^m1(n)\le C(n)e^{-d(n)m}$ for every $m$. Then L526 holds. The
same conclusion follows from $f_{p_*,m}(n)\le C(n)3^{\epsilon(n)m}$
at every positive odd $n\notin F$, with
$\epsilon(n)<\beta_*-\sigma_*\log_3(1+1/(3n))$ and
$\beta_*=\log_3\Lambda_*$ in the notation of the sketch.

*Proof.* Let a nontrivial cycle of $U$ have least value $n$, length
$K$ and exponent sum $A$. By L933(f), $n\notin F$. Its $j$-fold
repetition is an inverse path from $n$ to itself, so

\[
 T_u^{jK}1(n)\ge(3^K/2^A)^{uj}
   =\exp\Big(-uj\sum_{x\in C}\ln(1+1/(3x))\Big)
   \ge e^{-ujK\ln(1+1/(3n))},
\]

since every cycle value is at least $n$. This contradicts the
hypothesis as $j\to\infty$. For the second form,
$f_{p_*,m}=\Lambda_*^mT_{\sigma_*}^m1$ turns the hypothesis into the
first form at $u=\sigma_*$. $\square$

Each uniform form of the sketch's link implies these hypotheses, because
$n>199999$ gives $u\ln(1+1/(3n))<u/600000$. The required margin is
not common: the exponent gap $\beta_*-\epsilon(n)$ may shrink like
$\sigma_*/(3n\ln3)$, rather than staying at
$\beta_*-\alpha_*=\sigma_*/(600000\ln3)$. In the language of
Proposition 3, it suffices that the lower local dimension of $\mu_u$
at each $n\notin F$ exceed $\tau_u+u\log_3(1+1/(3n))$, a margin that
tends to zero with $n$. No converse from L526 to this weaker form is
known either. Whether the fixed-geometric transfer of
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908]]
and its compact consumer accept a root-dependent exponent at the
cycle's least value has not been checked here.

The telescope (1) of the sketch shows what the weaker hypothesis asks
of the inverse tree. Let $\theta$ be the largest real $y$ with
$u\ln(1+1/(3y))\ge d$. In that telescope each value $y=U^i(z)$,
$i<m$, contributes the factor $e^d(1+1/(3y))^{-u}$ to
$e^{dm}(3^m/2^A)^u$; the factor is at most one when $y\le\theta$ and at
most $e^d$ otherwise. So a depth-$m$ path from a source $z$ has
$e^{dm}(3^m/2^A)^u\le(n/z)^ue^{dN}$, where $N$ is the number of the
values $U^i(z)$, $i<m$, that exceed $\theta$. Suppose
$N\le\kappa\ln z+B$ for every such path, with $d\kappa<u-1$. At a
periodic root this fails along the repetitions of its cycle, since
each revolution passes through $n>\theta$. So the root is nonperiodic,
each source has one depth, and $\sum_me^{dm}T_u^m1(n)<\infty$. For
$d=(1+\delta)u\ln(1+1/(3n))$, $\theta$ is about $n/(1+\delta)$. The
hypothesis of Proposition 6 at $n$ therefore follows from a
logarithmic bound on the time that orbits entering $n$ spend above
about $n$, with a coefficient allowed to grow linearly in $n$.

## Attempt: contract the zero-digit cylinders at the Haar rate

**The attempted link.** Prove Corollary 2(2) for some $d>u/600000$
by showing that, for each $L$ and all large $m$,

\[
 \frac{\mu_u(Z_{L,m+1})}{\mu_u(Z_{L,m})}
   =E_{\nu_m}[\pi(Y)]\le\frac{e^{-d}}{\lambda_u}.                  \tag{6}
\]

Here $\nu_m$ is the law of the depth-$m$ vertex of a random word of
(1) conditioned to be admissible from some root below $3^L$, and
$\pi(y)$ is the admissibility probability of Lemma 5(b). The identity
in (6) is Theorem 1 applied one step further. If $\nu_m$ gave the
three residues equal weight, the ratio would be $1/3$, and $1/3$ is
below $1/\lambda_u$ whenever $\gamma_u<1$. The plan was to obtain
approximately equal residue weights from three inputs: the zero digits
of the root, the residue cycling of Lemma 5(a), and the barrier (5).

**Where it breaks.**

1. The residue cycling does not mix. In (4) the residue of $Y_{j+1}$
   is that of $M(Y_j)$ plus $K_j$ modulo three, and $K_j$ modulo
   three has law proportional to $(1,4^{-u},16^{-u})$. At $u_*$ this
   is $(0.865\ldots,0.117\ldots,0.016\ldots)$. The residue of
   $M(y)$ modulo $3^k$ needs $y$ modulo $3^{k+1}$, so a fixed residue
   modulus alone does not close this recursion. The residue law at
   depth $m$ is a function of all the
   digits of the depth-$m$ integers, which is the original question.
2. The barrier removes the wrong points. By (5) the negative and
   balanced addresses of Proposition 3(c) cannot be followed for long
   from a positive root. The positive rational periodic points of
   near-balanced words satisfy (5) on their own paths, and their
   integer shadows satisfy it as integers. The
   [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests|integer
   address tests]] show that such shadows survive past the root's
   last nonzero digit and renew their match at cheaper edges. So
   cycling plus the barrier plus the root's zero digits does not keep
   $\nu_m$ away from neighborhoods of positive rational cycle points.
   At such a rational periodic point the repeated word gives
   $\mu_u(x^*+3^{jK}\mathbb Z_3)\ge
   [\lambda_u^{-K}(3^K/2^A)^u]^j$. For a cycle above $200000$,
   the $jK$-th root of this lower bound exceeds
   $e^{-d}/\lambda_u$ for every $d>u/600000$. This is an
   asymptotic lower bound at that rational point, not a bound on
   successive ratios at a fixed integer window.
3. The conditioning is below every available scale. The cylinder
   behind $\nu_m$ has Haar measure $3^{L-m}$. For $u=1$ the law of
   $S_m$ modulo $3^m$ is that of Tao's Syracuse variable at depth $m$,
   up to the order of the independent exponents, and
   [[../library/tao_2019_almost_all_orbits/proposition_1_17|Tao's
   Proposition 1.17 bounds its characteristic function at frequencies
   prime to three by every negative power of the depth]], at the
   extraction's claims-checked, proof-unverified standing. That decay
   alone supplies no relative estimate for masses of size $3^{-m}$.
   No exponential analog is held here for any $u$. Proposition
   4(b) shows that a bound using only the moduli of the Fourier
   coefficients would also bound the heavy mirror cylinder.
   Proposition 4(a) rules out uniform local bounds.

The unsupported step is that the root's zero digits, the digit law and
the barrier force nearly equal residue weights under $\nu_m$. The
integer shadows show that those inputs permit long resonant prefixes
and renewed matches. Their roots vary, so they do not refute eventual
contraction at any one fixed window. Condition (6) is sufficient for
the rate, but is stronger than an exponential bound with a prefactor;
no converse is proved. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/phase_rigidity|complete
finite cylinder test]] gives a counterexample to contraction at every
zero digit: at $u=3/2$ the full sum over $0\le n<9$ grows by more than
$11/10$ from depth four to depth five. That finite result does not
refute the eventual form of (6).

**Post-mortem.** The measure form shows exactly where the
integrality enters and combines the root constants into $C_L$. It
does not itself make the quantitative estimate easier. The desired
input is a sign-sensitive local bound at scale $3^{-m}$ with exponent
above $\tau_u+u/(600000\ln3)$; the full Haar rate would be stronger.
A finer residue alphabet alone still needs control of its conditional
law, and replacing the exponent law changes the operator. A retry
needs an additional input: either a phase-sensitive estimate
for $\hat\mu_u(\xi/3^m)$ that distinguishes the zero cylinders from
their mirror images, or a structural description of where $\mu_u$
concentrates. A natural form of the second is a Diophantine statement:
points where the local dimension falls below threshold are three-adic
limits of rational periodic points, with an approximation estimate
that actually excludes the specified integers. The phase-rigidity
argument tests this proposed repulsion and shows why generic rational
height bounds pay the entire precision of a changing literal word.
An exact return must also be retained as a separate case. Neither the
needed local bound nor this integer exclusion is available.

## Second attempt: split the cylinder by final excess

**The attempted link.** Separate the archimedean and the three-adic
content of Corollary 2(2). Fix $e>0$ and a positive root $n$. At a
fixed depth distinct admissible words have distinct sources $z$, and
each word's weight is $2^{-uE_m}=((n-S_m)/z)^u\le(n/z)^u$. The words
with $E_m\ge e$ therefore have total weight at most

\[
 \sum_{z\ \text{odd}}\min\left(2^{-ue},(n/z)^u\right)
   \le\left(\frac12+\frac{2^{u-2}}{u-1}\right)n2^{(1-u)e}+2^{-ue}
 \qquad(u>1,\ n2^e\ge2),                                         \tag{7}
\]

by the integral comparison of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping page's (4)]]. With $e=\eta m$ this part decays
exponentially, for every root and every depth. The remaining words
have $E_m<\eta m$, so their sources lie below $2^{\eta m}n$, and by
(5) each has weight below $(3n)^u$.

**Where it breaks.** The remainder is at most $(3n)^u$ times the
number of depth-$m$ sources of $n$ below $2^{\eta m}n$. It vanishes
whenever that count is zero. Making the count zero for every large
$m$ requires the corresponding least-ancestor lower bound, a form of
the ancestor law of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]].
Vanishing of the small-excess remainder alone need not make the count
zero. For the sum over roots below $3^L$ and outside $F$, it is enough
that no orbit started below $2^{\eta m}3^L$ be at an odd value
outside $F$ and below $3^L$ at time $m$: a bound on the last visit of
an orbit to a fixed window, logarithmic in its starting point. The split proves
nothing about that remainder.

**Post-mortem.** The bound (7) is the archimedean half of L933(c),
written for the cylinder: integer spacing of sources pays every
large-excess word. All of the difficulty sits in the small sources at
large depth, where neither the zero digits nor the barrier says
anything about how many there are. Retrying with another excess
threshold or a finer split of the small-source part would meet the
same last-visit question.

## Third attempt: a recursion over intervals of roots

**The attempted link.** Use intervals of integer roots, the natural
integer objects, in place of three-adic cylinders. For an integer
$Y\ge1$, put
$\Phi_m(Y)=\sum_{0\le y<Y}T_u^m1(y)$, so $\Phi_0(Y)=Y$. The children
under the exponent $k$ of the roots below $Y$, even roots included,
are exactly the integers $0\le y<(2^kY-1)/3$ with $2^k\mid3y+1$. Hence,
exactly,

\[
 \Phi_m(Y)=\sum_{k\ge1}(3/2^k)^u
   \sum_{\substack{0\le y<(2^kY-1)/3\\ 2^k\mid3y+1}}T_u^{m-1}1(y). \tag{8}
\]

Suppose that for constants $c_k$, at every depth $m'$ and every
$Y'$, the roots with $2^k\mid3y+1$ carry at most the share $c_k$ of
$\Phi_{m'}(Y')$. Put $\psi_m=\sup_Y\Phi_m(Y)/Y$. The children under
the exponent $k$ fill an initial interval of at most $(2^kY+1)/3$
integers, so (8) gives

\[
 \Phi_m(Y)\le\psi_{m-1}(\Gamma Y+W),\qquad
 \Gamma=\sum_k3^{u-1}2^{(1-u)k}c_k,\quad
 W=\frac13\sum_k(3/2^k)^uc_k\le\frac{\lambda_u}3.
\]

For long intervals the averages $\Phi_m(Y)/Y$ would therefore contract
by about $\Gamma$ per step, and with $c_k=2^{-k}$, the density of the
class, $\Gamma=\gamma_u$. So a near-equidistribution of the weight over
two-adic classes of roots, with loss below $1/\gamma_u$, would make
long interval averages decay at nearly the Haar rate. Short intervals,
where $W$ matters, would need separate control.

**Where it breaks.** The proposed contracting class bounds fail.
The class $2\mid3y+1$ is the odd roots, and they carry far more than
half the weight. The complete rational interval check in the linked
phase-rigidity argument proves
$\sum_k\sqrt{3/2^k}\,s_k>11/10$ at $u=3/2$, depth six and $Y=162$.
Every admissible collection $c_k\ge s_k$ therefore has $\Gamma>1$
at that tilt. With the periodic profile evaluated at $u_*$, the odd
roots below $162$ carry between
$0.73$ and $0.79$ of $\Phi_m(162)$ for $6\le m\le11$, and
$\sum_k3^{u-1}2^{(1-u)k}s_k>1.35$ at $(Y,m)=(162,6)$, where $s_k$ is
the share of the class $2^k\mid3y+1$. Since every admissible $c_k$ is
at least $s_k$, no choice of constants works. The same quantity
exceeds $1.15$ on some interval of $81$ to $729$ roots, at a depth from
$6$ to $11$, for each tilt $u=1.1$, $1.2$, $u_*$, $1.7$, $1.9$, $2.5$
and $4$. These further values are finite floating-point tests in the
zero-digit regime $Y<3^m$, with the exponent-tail bound stated below;
the rational interval certificate above supplies an exact rejection
at $u=3/2$. The cause
is exact: for $y\equiv1$ modulo three $T_u^m1(2y)=2^uT_u^m1(y)$, while
for $y\equiv2$ modulo three
$T_u^m1(2y)=2^u(T_u^m1(y)-(3/2)^uT_u^{m-1}1(R_1(y)))$. An even root
loses its odd part's exponent-one branch, which carries the share
$1-4^{-u}$ of a residue-two row.

The attempted one-step contraction fails as well, whatever the
admissible class constants. At $u_*$, $\psi_9=0.624\ldots$, attained at $Y=3159$, and
$\Phi_{10}(396)/396=\psi_{10}=0.680\ldots$; the supremum over all $Y$ is
attained within one period, since $\Phi_m$ adds the same total over
each period of $3^m$ roots. At $Y=396$ the rounding term $W/Y$ is below
$\lambda_{u_*}/1188<0.0024$, so the bound above would force
$\Gamma\ge\psi_{10}/\psi_9-0.0024>1.08$. The
growth comes from short intervals of small roots, whose own decay has
not begun at these depths. So interval averages admit no one-step
contraction at these depths, whatever the constants $c_k$; an interval
form of the estimate needs a prefactor or root-dependent constants,
as Proposition 3(c) already requires for single roots.

**Post-mortem.** The interval recursion is exact and keeps the
integers, but its centers form one two-adic class, and the minimal
exponent-one branches concentrate the weight on that class. A retry
would need a weight on roots adapted to this bias, a potential dual to
the ones on sources. Weighting each root by $y^{-h}$ and normalizing
by $\sum_{y<Y}y^{-h}$ does not change the ideal factor: the parent
weight $((3y+1)/2^k)^{-h}$ and the normalization change by
$(2^k/3)^h$ and $(2^k/3)^{1-h}$, so the factor is still
$\sum_k3^{u-1}2^{(1-u)k}s_k=\gamma_u$ at equal shares. A power weight
can only help through the shares themselves. Finite residue data are what
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
excludes on the source side; whether the dual weights escape that
obstruction is not tested here.

## Complete finite-depth profile

By Theorem 1, $T_u^m1$ is determined by its values on the $3^m$
residues, and the recursion
$T_u^m1(x)=\sum_a(3/2^a)^uT_u^{m-1}1(R_a(x)\bmod3^{m-1})$ computes it
up to the exponent truncation. The table uses $u=u_*$, exponents up
to $64$, and double precision. At depth $m$, the omitted admissible
word mass at any root is bounded above by
$m\lambda_u^m2^{-64u}$, using the sum over all unrestricted words.
This is an absolute bound, not an asserted relative error in each row.
The Haar prediction for the sum over
$0\le x<3^L$ is $3^L\gamma_{u_*}^m$.

| $m$ | $\gamma_{u_*}^m$ | sum, $L=1$ | Haar, $L=1$ | sum, $L=3$ | Haar, $L=3$ | sum, $L=5$ | Haar, $L=5$ | $T_{u_*}^m1(-1)$ | $(3/2)^{u_*m}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 0.7597 | 1.173 | 2.279 | 14.87 | 20.51 | 184.6 | 184.6 | 21.63 | 18.46 |
| 10 | 0.5771 | 0.2813 | 1.731 | 2.953 | 15.58 | 153.5 | 140.2 | 399.2 | 340.6 |
| 15 | 0.4384 | 0.07774 | 1.315 | 1.187 | 11.84 | 61.40 | 106.5 | 7368 | 6286 |

Displayed values are rounded. At $m=5$, $L=5$ the sum covers every
residue and equals the Haar mean exactly. The zero-digit sums fall
below the Haar prediction while the mirror value at $-1$ grows like
$(3/2)^{um}$. The depths are far too small for an asymptotic
statement: L933 relates a decay rate to the least ancestors, with the
quantitative bounds stated there, and these depths do not control their
asymptotic growth. The heaviest odd roots
below $1000$ at depth eleven are $593$, $233$, $911$, $395$, $155$ and
$263$, all values on the long ascent of the orbit of $27$. For
instance $593$ is the sixteenth odd iterate of $27$, with exponent sum
$21$, so the inverse tree of $593$ contains $47$ at depth $13$ and $27$
at depth $16$. The single path from $47$ already gives
$T_{u_*}^{13}1(593)\ge(3^{13}/2^{17})^{u_*}>36$. Such small sources at
large depth are exactly the remainder of the second attempt. The table illustrates
Theorem 1 and Proposition 4; it certifies no rate. The research
evidence reproduces the identity, the controls and the profile
through depth eleven.

## Standing and remaining gap

Theorem 1, Corollary 2, Propositions 3, 4 and 6 and Lemma 5 are
proved here at author tier 0. They restate and qualify the hard link;
they do not prove it. Corollary 2 is an equivalence, so it is not
progress by itself. What the measure form makes available is a finite
periodic recursion for $T_u^m1$ at every root, with an explicit bound
on exponent truncation, and the two method exclusions of Proposition 4.
The hypothesis of
Proposition 6 follows from each uniform form of the sketch's link and
implies L526; whether it is strictly weaker is not shown. The
free-power rate at the positive integers is now the zero-digit
cylinder bound of Corollary 2. A rate at each
cycle's least value $n$ above $u\ln(1+1/(3n))$, root by root, would
already suffice. Uniform local bounds and modulus-only Fourier bounds
cannot supply either form. The proof attempted for (6) fails because
no adequate bound on the conditional residue law is obtained; its
eventual fixed-window statement remains open. The excess split (7)
pays every large-excess word and leaves the last-visit question. The
interval recursion (8) is exact, but its proposed contracting class
bounds are refuted by the weight bias toward odd roots. The linked
phase-rigidity argument tests analytic norms, resonant cycle moments
and closing-word height without obtaining the missing integer
estimate. No common or root-dependent strict rate, and no part of
L526, has been obtained.
