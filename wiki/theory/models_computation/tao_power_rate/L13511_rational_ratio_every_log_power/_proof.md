---
name: theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_proof
desc: |
  Proof that a chain of positive integers with ratio p/q and a fixed
  number of defects is hardly longer than log_q of its start, and of
  its two consequences for a rational non-integer base: a count of
  phases far from the integers that outgrows every multiple of
  ln ln x, and Fourier decay faster than every power of the logarithm.
  The input, the lemma, its iteration, the count, the transform, where
  the hypotheses are needed, what the proof does not give, and what is
  in print.
tags: []
sources: []
created: 2026-11-30T21:27:00Z
updated: 2026-11-30T21:27:00Z
---

# theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_proof

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|..]]

This page holds the argument for
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]].
It is author-recorded. The one published theorem it uses is stated in
section 1. Section 2 proves the chain lemma, clause (a). Section 3
iterates it, clause (b). Sections 4 and 5 prove clauses (c) and (d).
Section 6 says where each hypothesis is needed, section 7 what the proof
does not give, and section 8 what is in print.

Every constant on this page that comes from Lemma 2.1 is not effective:
it exists, and the proof gives no way to compute it.

## 1. Setting and the arithmetic input

**Notation.** $\lVert u\rVert$ is the distance from a real number $u$ to
the nearest integer. For a finite set $S$ of primes and a non-zero
integer $v$,

$$
[v]=\lvert v\rvert\prod_{\ell\in S}\ell^{-v_\ell(v)}
$$

is the part of $\lvert v\rvert$ prime to $S$. Throughout, $q\ge2$ is an
integer, $\mathcal P$ is a finite non-empty set of integers, each greater
than $q$ and coprime to $q$, and $D\ge1$ is real. Put
$a=\min\mathcal P$, $b=\max\mathcal P$ and $h=D/(a-q)$.

**Chains.** A chain is a sequence of positive integers $x_0,\dots,x_L$,
$L\ge0$, with

$$
qx_{i+1}=m_ix_i+d_i,\qquad m_i\in\mathcal P,\qquad \lvert d_i\rvert\le D
\qquad(0\le i<L).
$$

The integers $d_i$ are its defects, and a step with $d_i=0$ is free. $L$
is the length of the chain. The chain of a ratio $p/q$, with $p>q\ge2$
coprime, is the case $\mathcal P=\{p\}$, $D=p+q$.

**The published theorem.**
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1]]
states: for each integer $m\ge2$, finite set $S$ of primes, real $c>0$
and $0\le\delta<1$, only finitely many tuples $u=(u_1,\dots,u_m)$ of
integers satisfy all four of

$$
\sum_ju_j=0,\qquad
\sum_{j\in J}u_j\ne0\ \ (\varnothing\ne J\subsetneq\{1,\dots,m\}),\qquad
\gcd_ju_j=1,\qquad
\prod_j[u_j]\le c\,\lVert u\rVert_\infty^{\delta}.
$$

The second condition includes the sets of one element, so every
coordinate is non-zero. The coordinates may have prime factors outside
$S$.

**The form used.** For every tuple that satisfies the first three
conditions,

$$
\prod_j[u_j]\ \ge\ \kappa_{m,S,\delta}\,\lVert u\rVert_\infty^{\delta},
\qquad \kappa_{m,S,\delta}>0. \tag{1.1}
$$

Indeed, take $c=1$. Outside a finite set of tuples the product exceeds
$\lVert u\rVert_\infty^{\delta}$. On that finite set the ratio of the two
sides is a positive number, since each $[u_j]\ge1$. So
$\kappa_{m,S,\delta}$ may be taken as the least of 1 and those finitely
many ratios. For a finite range of $m$ the least of the constants serves.
For $m=2$ the only tuples are $(1,-1)$ and $(-1,1)$.

The theorem is a finiteness statement, proved from the $p$-adic Subspace
theorem, and prints no bound for the size or the number of the
exceptional tuples. That is the only source of ineffectivity on this
page.

## 2. The chain lemma

**Lemma 2.1.** *For $q$, $\mathcal P$, $D$ as in section 1 and every real
$R\ge0$ and $\eta>0$ there is a constant $C=C(q,\mathcal P,D,R,\eta)$
such that every chain with at most $R$ non-zero defects has*

$$
L\le(1+\eta)\log_q(x_0+2)+C .
$$

*Proof.* Replace $R$ by its integer part. Write $x=x_0$, $y=x_L$ and
$P_i=\prod_{j<i}m_j$, with $P_0=1$.

*Unfolding.* Multiply the $i$-th relation by $q^i/P_{i+1}$ and sum:

$$
q^Ly=P_Lx+\sum_{i<L}t_i,\qquad t_i=d_i\,q^i\,P_L/P_{i+1}. \tag{2.1}
$$

Here $P_L/P_{i+1}=\prod_{i<j<L}m_j$ is an integer. Since
$P_{i+1}\ge a^{i+1}$,

$$
\sum_{i<L}\lvert t_i\rvert\le P_L\frac Da\sum_{i\ge0}(q/a)^i=P_Lh,
\qquad q^Ly\le P_L(x+h)\le b^L(x+h). \tag{2.2}
$$

*Large starts: the tuple.* Suppose $x>h$. The integers $P_Lx$, $-q^Ly$
and the non-zero $t_i$ sum to zero by (2.1). Call the first two the end
terms and the others the defect terms.

- The first end term plus any set of defect terms is at least
  $P_L(x-h)>0$ by (2.2). So no vanishing subsum holds the first end
  term without the second.
- A vanishing subsum that holds the second end term without the first
  has a vanishing complement that holds the first without the second.
  So there is none.
- Delete a set of defect terms with sum zero that has the largest
  number of elements; the empty set is allowed. The terms that remain
  sum to zero. No non-empty set of remaining defect terms sums to zero,
  since it could be added to the deleted set. A proper vanishing subsum
  of the remaining terms that holds both end terms would leave such a
  set as its complement. One that holds exactly one end term is
  excluded by the first two items.

So the remaining terms have no proper non-empty vanishing subsum. There
are $m$ of them, with $2\le m\le R+2$, and both end terms are among
them.

*Large starts: the common factor.* Let $g$ be the positive greatest
common divisor of the remaining terms, and $u$ the tuple of their
quotients by $g$. Let $S$ be the set of primes dividing
$q\prod_{s\in\mathcal P}s$. Factor $g=g_qg_pg_*$, where $g_q$ is composed
of primes of $q$, $g_p$ of the other primes of $S$, and $g_*=[g]$.

- $g$ divides $P_Lx$, and $P_L$ is prime to $q$. So $g_q$ divides
  $x/[x]$.
- $g$ divides $q^Ly$. So $g_p$ divides $y/[y]$.
- Taking parts prime to $S$, $g_*$ divides $[x]$ and $[y]$.

Hence $[P_Lx/g]=[x]/g_*$ and $[q^Ly/g]=[y]/g_*$, and

$$
g\,[P_Lx/g]\,[q^Ly/g]=\frac{g_qg_p}{g_*}\,[x]\,[y]
\quad\text{divides}\quad xy, \tag{2.3}
$$

because $xy$ divided by the left side is
$g_*\cdot\frac{x/[x]}{g_q}\cdot\frac{y/[y]}{g_p}$, an integer. For a
remaining defect term, $[t_i/g]=[d_i]/g_*$, an integer that divides
$\lvert d_i\rvert$. Multiplying,

$$
g\prod_j[u_j]\quad\text{divides}\quad
xy\prod_{i\ \text{remaining}}\lvert d_i\rvert,
\qquad g\prod_j[u_j]\le xy\,D^R. \tag{2.4}
$$

Powers of the primes of $S$ in $g$ cost nothing in (2.4): a power of a
prime of $q$ in $g$ divides $x$, a power of a prime of a numerator
divides $y$, and both $x$ and $y$ stand on the right. For example, if
the last $s$ steps are free, their numerator $F=P_L/P_{L-s}$ satisfies
$q^sy=Fx_{L-s}$, so $F$ divides $y$; and $F$ divides every term of
(2.1), so $F$ divides $g_p$.

*Large starts: the inequality.* Choose $0<\theta<1$ and let $\kappa$ be
the least of the constants $\kappa_{m,S,1-\theta}$ of (1.1) over
$2\le m\le R+2$. The tuple $u$ satisfies the first three conditions of
section 1, and $\lVert u\rVert_\infty\ge q^Ly/g$. So (1.1) and (2.4)
give

$$
\kappa\,g\,(q^Ly/g)^{1-\theta}\le xy\,D^R,
\qquad
q^L\le\kappa^{-1}D^R\,x\,(q^Ly/g)^{\theta}
\le\kappa^{-1}D^R\,x\,\{b^L(x+h)\}^{\theta}. \tag{2.5}
$$

The second inequality divides by $y>0$; the third uses $g\ge1$ and
(2.2). Since $x>h$, $x+h\le2x$, and taking logarithms,

$$
L(\ln q-\theta\ln b)\le(1+\theta)\ln x+\ln(\kappa^{-1}D^R2^{\theta}).
$$

Take $\theta=\eta\ln q/(\ln q+(1+\eta)\ln b)$. Then
$\ln q-\theta\ln b>0$ and $(1+\theta)/(\ln q-\theta\ln b)=(1+\eta)/\ln q$.
This proves the bound for every chain with $x>h$, with a constant that
depends on $q$, $\mathcal P$, $D$, $R$ and $\eta$.

*Small starts.* Induct on $R$, the assertion at each $R$ being for all
starts. A run of $s$ free steps from $x$ gives $q^sx_s=P_sx$, so $q^s$
divides $x$. For $R=0$, and for any chain with no non-zero defect, this
gives $L\le\log_qx$. Let $R\ge1$ and take a chain with $x\le h$ and a
non-zero defect. The first non-zero defect follows $s\le\log_qh$ free
steps. The state $x_s\le h(b/q)^s$ is bounded in terms of $q$,
$\mathcal P$ and $D$ alone, and so is $x_{s+1}\le(bx_s+D)/q$. The chain
from $x_{s+1}$ has at most $R-1$ non-zero defects, so the assertion at
$R-1$ bounds its length by a constant over these bounded starts. This
bounds $L$ for $x\le h$ and completes the induction. $\square$

**Remark 2.2 (both end terms may cancel together).** In the original
terms of (2.1), both end terms can lie in one proper vanishing subsum.
At $3/2$ the chain 8, 13, 18 has $d_0=2$, $d_1=-3$, $x=8>h=5$, and its
terms are $72-72+6-6$. The complement is then a vanishing set of defect
terms, which is why such a set is deleted before the theorem is applied.
What $x>h$ excludes is a vanishing subsum with exactly one end term.

**Remark 2.3 (the one-ratio form).** For coprime $p>q\ge2$ the lemma
with $\mathcal P=\{p\}$ and $D=p+q$ says: a chain of positive integers
with $qx_{i+1}=px_i+d_i$, $\lvert d_i\rvert\le p+q$ and at most $R$
non-zero $d_i$ has $L\le(1+\eta)\log_q(x_0+2)+C(p,q,R,\eta)$.

## 3. Iteration

**Proposition 3.1.** *Let $q$, $\mathcal P$, $D$ be as in section 1,
$K=\max(2,D/(b-q))$, $\eta>0$ and*

$$
\rho=1+(1+\eta)\frac{\ln(b/q)}{\ln q}>1 .
$$

*For every integer $R\ge1$ and real $H_0\ge1$ there is a constant
$C=C(q,\mathcal P,D,\eta,R,H_0)$ such that every chain with $x_0\le H_0$
and $k$ non-zero defects ends at a state $x_L$ with*

$$
\ln\ln(x_L+K)\le\frac{\ln\rho}{R}\,k+C. \tag{3.2}
$$

*Proof.* Each step has $x_{i+1}\le(bx_i+D)/q$, and $D\le(b-q)K$, so
$x_{i+1}+K\le(b/q)(x_i+K)$. Put $V(x)=\ln(x+K)$. Let a chain go from $x$
to $y$ in $L$ steps with at most $R$ non-zero defects. By Lemma 2.1,
with its constant taken non-negative,

$$
V(y)\le V(x)+L\ln(b/q)\le\rho\,V(x)+B_R,\qquad B_R=C(q,\mathcal P,D,R,\eta)\ln(b/q). \tag{3.1}
$$

This uses $\ln(x+2)\le V(x)$, which holds because $K\ge2$. The
multiplier $\rho$ does not depend on $R$.

Cut a chain with $k$ non-zero defects after every $R$-th non-zero
defect, keeping what follows the last cut, a free tail included. There
are at most $\lfloor k/R\rfloor+1$ pieces, and each is a chain with at
most $R$ non-zero defects. With $W(x)=V(x)+B_R/(\rho-1)$, (3.1) reads
$W(y)\le\rho\,W(x)$ on each piece. So

$$
V(x_L)\le\rho^{\,k/R+1}\,W(H_0),
$$

and (3.2) follows with $C=\ln\rho+\ln W(H_0)$. $\square$

**Remark 3.2 (the order of the choices).** $\eta$ is fixed first and
fixes $\rho$. Then $R$ is chosen, and the lemma is used at that one $R$
with its own constant. No step needs a constant that is uniform in $R$,
and the constant of (3.2) may grow with $R$ in any way. This is why the
conclusions of sections 4 and 5 are "for every $A$" and no more: a rate
beyond that needs a bound for the constant of Lemma 2.1 in terms of
$R$, and the proof gives none.

## 4. Phases far from the integers

Let $p>q\ge2$ be coprime and $\beta=p/q$. For real $x\ge1$ and
$\varepsilon>0$ put

$$
\mathrm{DC}_\varepsilon(x;\beta)=\#\{j\in\mathbb Z_{\ge0}:\ x\beta^{-j}\ge1,\
\lVert x\beta^{-j}\rVert\ge\varepsilon\}.
$$

**Theorem 4.1.** *Let $0<\varepsilon\le1/(2(p+q))$. For every $A>0$
there is a constant $C=C(p,q,\varepsilon,A)$ such that*

$$
\mathrm{DC}_\varepsilon(x;\beta)\ge A\ln\ln x-C\qquad(x\in\mathbb R,\ x\ge3).
$$

*Proof.* Let $J=\lfloor\log_\beta x\rfloor$, the last index with
$x\beta^{-j}\ge1$. For $0\le j\le J$ let $n_j$ be a nearest integer to
$x\beta^{-j}$, with either choice at a tie, and $U_j=x\beta^{-j}-n_j$.
Every $n_j\ge1$, and $n_J<\beta+1$ because $x\beta^{-J}<\beta$. For
$0\le j<J$,

$$
d_j=qn_j-pn_{j+1}=pU_{j+1}-qU_j\in\mathbb Z,\qquad\lvert d_j\rvert\le(p+q)/2. \tag{4.1}
$$

If $\lvert U_j\rvert<\varepsilon$ and $\lvert U_{j+1}\rvert<\varepsilon$
then $\lvert d_j\rvert<(p+q)\varepsilon\le1/2$, so $d_j=0$. Thus every
non-zero $d_j$ has an end $j$ or $j+1$ counted by
$\mathrm{DC}_\varepsilon(x;\beta)$, and an index is an end of at most
two of the $d_j$. So at most $2\,\mathrm{DC}_\varepsilon(x;\beta)$ of
the $d_j$ are non-zero.

Read upward, $n_J,n_{J-1},\dots,n_0$ is a chain of the ratio $p/q$:
$qn_j=pn_{j+1}+d_j$, with positive terms, start $n_J<\beta+1$ and
defects within $p+q$. Apply Proposition 3.1 with $\mathcal P=\{p\}$,
$D=p+q$, $H_0=\beta+1$ and, say, $\eta=1$. Since
$x\le n_0+\tfrac12\le n_0+K$,

$$
\ln\ln x\le\frac{2\ln\rho}{R}\,\mathrm{DC}_\varepsilon(x;\beta)+C_R
\qquad\text{for each integer }R\ge1 .
$$

Given $A$, fix $R\ge2A\ln\rho$ and rearrange. The left side is defined
and positive for $x\ge3$. The real number $x$ enters only through the
chain of integers, so the constant is uniform in $x$. $\square$

## 5. Fourier decay

**Theorem 5.1.** *Let $p>q\ge2$ be coprime, $\beta=p/q$, and let
$X_0,X_1,\dots$ be independent integer random variables with one common
law, finitely supported and not concentrated at one point. Let $\nu$ be
the law of $\sum_{j\ge0}X_j\beta^{-j}$ and
$\widehat\nu(\xi)=\int e^{-2\pi i\xi z}\,d\nu(z)$. For every $A>0$ there
is a constant $C_A$, depending on $\beta$ and the law, such that*

$$
\lvert\widehat\nu(\xi)\rvert\le C_A(\ln\lvert\xi\rvert)^{-A}
\qquad(\xi\in\mathbb R,\ \lvert\xi\rvert\ge3).
$$

*Proof.* Let $\varphi(u)=\mathbb E\,e^{-2\pi iuX_0}$. Let $g\ge1$ be the
greatest common divisor of the differences of the support. Fix a point
$d_*$ of the support and put $Z=(X_0-d_*)/g$, with characteristic
function $\psi$ in the same convention. Then
$\lvert\varphi(u)\rvert=\lvert\psi(gu)\rvert$. Every point of the support
has positive weight, so $\lvert\psi(v)\rvert=1$ exactly when all the
phases of the support agree; the differences of the support of $Z$
generate $\mathbb Z$, so that happens exactly for $v\in\mathbb Z$.

For an independent copy $Z'$ of $Z$,

$$
1-\lvert\psi(v)\rvert^2=\mathbb E\bigl(1-\cos(2\pi v(Z-Z'))\bigr)
=4\pi^2\operatorname{Var}(Z)\,v^2+O(v^4)\qquad(v\to0),
$$

and the variance is positive. The function $\psi$ has period 1. So
$(1-\lvert\psi(v)\rvert^2)/\lVert v\rVert^2$ extends to a continuous,
strictly positive function on $\mathbb R/\mathbb Z$. With its minimum
and $s\le e^{-(1-s)}$ for $0\le s\le1$ there is $c>0$ with

$$
\lvert\varphi(u)\rvert\le e^{-c\lVert gu\rVert^2}. \tag{5.1}
$$

The digits are bounded and $\beta>1$, so the random series converges
absolutely, and by independence and bounded convergence
$\widehat\nu(\xi)=\lim_{m\to\infty}\prod_{j=0}^{m}\varphi(\xi\beta^{-j})$.
Fix $\varepsilon=1/(2(p+q))$. Each index counted by
$\mathrm{DC}_\varepsilon(g\lvert\xi\rvert;\beta)$ gives a factor of
modulus at most $e^{-c\varepsilon^2}$ by (5.1), because
$\lVert g\xi\beta^{-j}\rVert=\lVert g\lvert\xi\rvert\beta^{-j}\rVert$;
every other factor has modulus at most 1. Hence

$$
\lvert\widehat\nu(\xi)\rvert\le
\exp\bigl(-c\varepsilon^2\,\mathrm{DC}_\varepsilon(g\lvert\xi\rvert;\beta)\bigr).
$$

Apply Theorem 4.1 with the coefficient $A/(c\varepsilon^2)$. Since
$g\lvert\xi\rvert\ge\lvert\xi\rvert\ge3$, the right side is at most
$C_A(\ln(g\lvert\xi\rvert))^{-A}\le C_A(\ln\lvert\xi\rvert)^{-A}$.
$\square$

## 6. Where the hypotheses are needed

- **Positive states.** A chain that reaches 0 continues with free
  steps for ever. At $3/2$ the sequence $1,0,0,\dots$ satisfies the
  recurrence with one non-zero defect, $-3$. So Lemma 2.1 fails for
  chains of non-negative integers. The proof uses $y>0$ in (2.5) and
  non-zero coordinates in the tuple; Theorem 4.1 supplies $n_j\ge1$.
- **The term $\log_q(x_0+2)$.** From $x_0=q^L$ the free chain has
  length exactly $L$.
- **$q\ge2$.** For an integer ratio, $q=1$, a free step puts no
  condition on the state, the case $R=0$ of the lemma is void, and
  $\rho$ is not defined. Theorem 4.1 is false there: at $\beta=3$ every
  phase of $x=3^h$ is an integer, so the count is 0 for every $h$. So
  is Theorem 5.1: for digits 0 and 1 with equal weights at $\beta=3$,
  $\lvert\widehat\nu(3^h)\rvert=\prod_{j\ge1}\lvert\cos(\pi3^{-j})\rvert$
  for every $h\ge0$, a positive number that does not depend on $h$.
- **$p>q$.** For $\beta<1$ the series of (2.2) and the random series of
  Theorem 5.1 diverge.
- **A law that is not a point mass.** For a point mass
  $\operatorname{Var}(Z)=0$ and $g$ is not defined.
- **The factor $g$ in (5.1).** For digits 0 and 3 the two phases agree
  at $u=1/3$, which is not an integer, and $g=3$. With
  $\lVert u\rVert$ in place of $\lVert gu\rVert$ the factor bound would
  be false there.
- **A fixed number of terms.**
  [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 writes 2^N as a sum of o(N) terms 2^a 3^b]].
  With $-2^N$ added, that is a primitive tuple with no vanishing
  subsum, height $2^N$ and product 1 in (1.1) for $S=\{2,3\}$. So the
  constant of (1.1) cannot stay bounded below as the number of terms
  grows with the height. Lemma 2.1 uses (1.1) at a bounded number of
  terms, and only $\rho$ has to be independent of $R$.

## 7. What the proof does not give

- **No effective constant.** Each constant comes from the finite
  exceptional set of the theorem of section 1, of unknown size. Nothing
  is uniform in $\beta$, in the digit law, or in $A$.
- **No power decay.** A bound
  $\lvert\widehat\nu(\xi)\rvert\le C\lvert\xi\rvert^{-\gamma}$ needs
  $\mathrm{DC}_\varepsilon(x;\beta)\ge c\ln x$, that is a constant in
  Lemma 2.1 that grows at most linearly in $R$. See Remark 3.2.
- **Nothing for an integer base, a Pisot or a Salem base.** A rational
  Pisot number is an integer, and the proof needs a rational
  non-integer.
- **Nothing for several ratios.** Theorem 5.1 has one contraction
  ratio. Lemma 2.1 allows several numerators over one denominator, but
  sections 4 and 5 use it for one.
- **A larger range of $\varepsilon$ and real digits are not claimed.**
  The statements are for $\varepsilon\le1/(2(p+q))$ and for integer
  digits.

## 8. What is in print

This section reports what the two readings named on the
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|claim page]],
and a separate reading of the literature, found on 2026-11-30. A search
cannot prove absence.

- **One power of the logarithm.** For the fair two-point law and a
  rational non-integer base, a bound
  $O((\ln\lvert\xi\rvert)^{-\gamma})$ with one explicit $\gamma>0$ is
  classical: it is credited to Kershner (1936), and Dai (Advances in
  Mathematics, 2012, Proposition 2.5) gives the exponent
  $-\ln\cos(\pi/(2p))/\ln(\ln p/\ln q)$, about 0.312 at $3/2$. Gao and
  Ma (2017), as later papers report it, extend a bound of this kind to
  self-similar measures with one rational ratio.
- **The count.** Gao and Yip (arXiv:2408.02972, Theorem 1.2) prove at
  least $\lfloor C\ln N\rfloor$ indices $n\le N$ with
  $\lVert\xi\beta^n\rVert$ bounded below, with one constant $C$.
  Theorem 4.1 gives every constant in the corresponding count.
- **The question.** Sahlsten's survey *Fourier transforms and iterated
  function systems* (arXiv:2311.00585) records the one-power bound as
  its Theorem 2.3 and poses as Problem 2.7 the characterisation of the
  non-Salem algebraic numbers whose Bernoulli convolution has Fourier
  decay faster than every power of the logarithm. Theorem 5.1 gives
  that decay for every rational non-integer base and every digit law of
  its statement. It does not solve the problem, which asks for a
  characterisation over algebraic numbers.
- **Other hypotheses.** Bufetov and Solomyak (arXiv:1305.7373,
  Proposition 5.5) and Varjú and Yu (arXiv:2004.09358, Corollary 1.6)
  treat algebraic integers and give one power of the logarithm. Power
  decay is in print for particular digit laws at rational bases (Dai,
  Feng and Wang 2007; Streck, arXiv:2303.07785), under conditions on
  the law that Theorem 5.1 does not impose.
- **The method.** Lemma 2.1 is of a known kind: the Subspace theorem at
  a fixed number of terms. Neither reading found the lemma itself, and
  no novelty of method is claimed.

Neither Theorem 4.1 nor Theorem 5.1 was found in print in any form.
