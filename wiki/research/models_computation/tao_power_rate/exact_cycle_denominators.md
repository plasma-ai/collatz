---
name: research/models_computation/tao_power_rate/exact_cycle_denominators
title: How often is the common divisor in L14497 the full gcd?
desc: |
  In the two-period family of L14497, exponentially many
  classes attain the largest allowed reduced denominator.
  After the forced factors are removed, one free block gives
  the distribution of the remaining cancellation.
tags: []
sources:
  - "A uniform rational diagonal for every row of A331562, Section 1, 12 August 2026, rbajaj5/a183068-supercongruence, 743fd95a (weighted-word determinant method)"
  - "C. M. Hong, Collatz cycles cancel at random, Hexagon 2612.04976v1, Lemmas 5 and 6 and Section 3 (fixed-weight estimates and gcd law)"
  - "u/cassian_mahler, rStation collatz_260, version 1, Lemma 3.1 and Proposition 3.2 (pair estimate)"
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), Section 3, Theorem 3.3 and p. 47, (4.2a) and (4.2b)"
created: 2026-12-26T05:12:00Z
updated: 2026-12-26T05:12:00Z
---

# How often is the common divisor in L14497 the full gcd?

***

In the [[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof|construction of L14497]],
a divisor $M$ of the return denominator divides every word
numerator. Section 5 shows that some words cancel further.
How many classes have **exactly** the prescribed gcd $M$?

## The count

Fix coprime $b>a\ge3$. Let $m$ tend to infinity with
$\ell/m$ in a fixed compact subinterval of $(0,1)$ and set
$$
 X=3^\ell>Y=2^m,\quad F_j=X^j-Y^j,\quad
 n=abm,\quad k=ab\ell,\quad D=2^n-3^k=-F_{ab}.
$$
Write
$$
 P=F_a/F_1,\quad Q=F_b/F_1,\quad
 M=\frac{F_{ab}F_1}{F_a F_b},\quad R=|D|/M=P F_b.
$$
Let $T$ be the largest divisor of $R$ coprime to $P$.
In forming $T$ from $F_b$ remove **all** powers of every
prime dividing $P$, even if its exponent in $P$ is smaller.

Take $U_0=10$ and $U_i=01$ for $1\le i<a$. Choose distinct
words $V_0,\ldots,V_{b-1}$ of length $m-2$ and weight $\ell-1$.
Concatenate $U_{j\bmod a}V_{j\bmod b}$ in order for $0\le j<ab$.
With $L=\binom{m-2}{\ell-1}$ the number of rotation classes is
$$
 C=\frac1b\prod_{i=0}^{b-1}(L-i).
$$
For a uniform class write $N(w)=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}}$
with positions starting at zero. Put $G=\gcd(N(w),|D|)/M$.
The reduced denominator of the cycle is $q=R/G$.

**Proposed refinement.** We have $G\mid T$. For every set
$\mathcal S$ of divisors of $T$, uniformly in that set,
$$
 \Pr(G\in\mathcal S)=
 \frac1T\sum_{g\in\mathcal S}\varphi(T/g)
 +O(\exp(-c\sqrt m))
$$
for some $c>0$ depending only on $a,b$ and the compact interval.
In particular the number of classes with $q=R$ is
$$
 C\left(\frac{\varphi(T)}{T}+O(\exp(-c\sqrt m))\right).
$$
This counts one specified denominator. The error in the
distribution is absolute and need not resolve each rare value.

## What one free block controls

By Sections 1–3 of the L14497 proof, the words are primitive,
each class contains exactly $b$ constructed tuples, and the gcd
is rotation invariant. It suffices to sample ordered tuples.
The identity $\gcd(F_a,F_b)=F_1$ gives $\gcd(P,Q)=1$.
Dividing equation (3) there by $M$ gives
$$
 Z=\frac{N(w)}M
 =3^{\ell-1}Q(2P-X^{a-1})
  +4P\sum_{i=0}^{b-1}Y^iX^{b-1-i}N(V_i).
$$
Indeed the $U_i$ contribute two at each position except for
one at position zero. Since $R$ is prime to six, reduction
modulo $P$ gives $\gcd(Z,P)=1$. Thus
$$
 G=\gcd(Z,R)=\gcd(Z,T).
$$
Fix distinct $V_1,\ldots,V_{b-1}$. Then $Z=uN(V_0)+v$ with
$u=4P X^{b-1}$ a unit modulo $T$. This is why the primes
shared by $P$ and $F_b$ must be removed before sieving.

[Hong's Theorem 1](https://hexagonmath.org/pdf/2612.04976v1)
gives a gcd law for unrestricted words at fixed weight.
The two-period family forces a large common divisor and can
have exponentially small probability in that sample.
Instead we apply the estimates behind that law to the affine
function of the single free block. We give the truncation
argument below using a second moment.

## The affine estimate

Let $s=m-2$, $j=\ell-1$, and first choose $V_0$ uniformly
among all $L$ words of weight $j$. Write $H=\gcd(U,T)$
for $U$ uniform modulo $T$. We compare $G$ and $H$ uniformly
in $v$. We use $\log T=O(s)$ and $j/s$ bounded away from
zero and one. Constants $c>0$ may decrease from line to line.

For $d\mid T$, $d>1$, finite Fourier inversion gives
$$
 \left|\Pr(d\mid Z)-1/d\right|
 \ll (s+1)\exp(-c s/\log(2d)).
$$
Indeed the shift contributes only phases, and multiplication
by $u$ permutes the nonzero frequencies modulo $d$.
Apply the first estimate of
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|L14507, Lemma 2]]
to each of them. This unconditional pair estimate uses
Hong's Lemma 5. See also [cassian_mahler, Lemma 3.1 and
Proposition 3.2](https://rstation.ai/problems/collatz/papers/260).
No zero hypothesis is used here.

Set $y=\exp(\delta\sqrt s)$ for a sufficiently small fixed
$\delta>0$. For all $d\mid T$ up to $y^2$, the probability
error is at most $\varepsilon$ with
$y^2\varepsilon\ll\exp(-c\sqrt s)$, by the preceding bound.
In particular $\Pr(d\mid G)\le 2/d$ in this range for large
$s$, while $\Pr(d\mid H)=1/d$ for every $d\mid T$.

**Large divisors.** For a prime $r\mid T$ with $r>y$, expose
everything after a prefix of length $h=\lfloor\log_3 y\rfloor$.
Given this suffix $z$ and the total weight, at most one prefix
$x$ can give $r\mid Z$. Indeed
$$
 N(xz)=3^{|z|_1}N(x)+2^h N(z).
$$
The coefficient of $N(x)$ in $Z$ is a unit modulo $r$, and
$0\le N(x)\le 3^h-2^h<r$ by comparison with the all-ones word.
At the prescribed prefix weight the numerator determines $x$
by successively reading its parity, as in Section 1 of L14497.
This is the short-block argument of Hong's Lemma 6.

For independent bits of mean $j/s$, given any suffix the
joint event of weight $j$ and $r\mid Z$ has probability at
most $\max(j/s,1-j/s)^h$ by the prefix bound. Conditioning on
total weight $j$ costs a factor at most $s+1$ since $j$ is a
binomial mode. Summing over the $O(s)$ prime divisors gives
probability $O(\exp(-c\sqrt s))$ of any such large prime
dividing $G$. For $H$ the corresponding bound is $O(s/y)$.

If a divisor of $T$ exceeds $y$ but all its prime factors are
at most $y$, multiplying them with repetitions until first
crossing $y$ gives a divisor in $(y,y^2]$. The probability
of such a divisor for either variable is at most
$$
 2\sum_{d\mid T,\ d>y}\frac1d
 \le 2y^{-1/3}\prod_{r\mid T,\ r\ {\rm prime}}(1-r^{-2/3})^{-1}
 \le y^{-1/3}\exp(O(s^{1/3})).
$$
The last bound follows by ordering the distinct primes and
using $r_i\ge i+1$. Consequently both tails above $y$ are
$O(\exp(-c\sqrt s))$.

**Truncated inversion.** For $f$ the indicator of $\mathcal S$,
let $a_d=\sum_{e\mid d}\mu(d/e)f(e)$ and set
$$
 B_y(t)=\sum_{d\mid t,\ d\le y}a_d .
$$
Then $B_y(t)=f(t)$ for $t\mid T$ with $t\le y$ and
$|a_d|\le 2^{\omega(d)}\le d$, where $\omega$ counts distinct
prime factors. Hence
$$
 |\mathbb E B_y(G)-\mathbb E B_y(H)|\le y^2\varepsilon.
$$
For either $W=G$ or $W=H$, expanding the square first uses
only moduli $\operatorname{lcm}(d,e)\le y^2$. After bounding
their probabilities we can extend the nonnegative sum to get
$$
 \mathbb E|B_y(W)|^2
 \le 2\sum_{d,e\mid T}\frac{2^{\omega(d)+\omega(e)}}{\operatorname{lcm}(d,e)}
 \le 2\prod_{r\mid T,\ r\ {\rm prime}}
 \left(1+4\sum_{i\ge1}(2i+1)r^{-i}\right)
 \le s^{O(1)}.
$$
There are $2i+1$ pairs of local exponents with maximum $i$,
and $\sum_{r\mid T,\ r\ {\rm prime}}1/r=O(\log s)$.
By Cauchy–Schwarz, replacing $B_y(W)$ by $f(W)$ in expectation
costs $O(\exp(-c\sqrt s))$. The law of $H$ gives the asserted
totient weights. Excluding the $b-1$ previously chosen words
changes each probability by at most $(b-1)/L$, exponentially
small in $s$. Averaging over the fixed entries proves the count.

## Exact counts at a finite modulus

There is also a finite way to count the classes with $d\mid G$
for any $d\mid T$. It is useful for small $d$ even when the
asymptotic error is too large. Adapt the weighted-word
[determinant ratio for A331562, Section 1](https://github.com/rbajaj5/a183068-supercongruence/blob/743fd95a72a5d254883cf7a1ad9436e93f102876/related-results/A331562UniformRationalDiagonal.md#L46-L98)
to a residue graph. Only the transfer matrix and the rank-one
determinant identity are used here.

For a prefix $z$ use the state $2^{-|z|}N(z)\bmod d$.
Start at zero. The matrix $W$ has transitions out of $t$
to $t/2$ with weight $x$ and to $(3t+1)/2$ with weight $y$,
adding weights for coincident edges. These are precisely the
updates on adjoining a bit. For a residue $h$ write $e_h$ for
its coordinate column. The number $c_h$ of available blocks
$V$ with $N(V)\equiv h\bmod d$ is
$
 c_h=[x^{s-j}y^j]\left(
 \frac{\det(I-W+e_{2^{-s}h}e_0^{\mathsf T})}{\det(I-W)}-1\right).
$
Indeed the expression in parentheses is
$e_0^{\mathsf T}(I-W)^{-1}e_{2^{-s}h}$. Expanding by path
length counts each word once.

In the displayed formula for $Z$, substitute residues $h_i$
for $N(V_i)$. For each ordered residue tuple giving zero
modulo $d$, let $m_h$ count its entries equal to $h$.
Sum $\prod_h(c_h)_{m_h}$ over these tuples and divide by $b$,
where $(c)_i=c(c-1)\cdots(c-i+1)$ and $(c)_0=1$.
The falling factorial enforces distinct words, and the
rotation count applies since $d\mid G$ is invariant.
Möbius inversion over $d\mid T$ then recovers the exact
counts for individual values of $G$. The matrix size grows
with $d$, so this is not an efficient sieve for large $T$.

For $(a,b,m,\ell)=(3,5,11,9)$ in L14497, Section 5, take
$d=5$. Here $X\equiv Y\not\equiv0$, $Q\equiv0$ and
$P\not\equiv0$ modulo five. The coefficients at $xy^8$ give
$(c_0,\ldots,c_4)=(5,0,0,4,0)$, also seen directly since
a single zero at index $i$ gives $N(V)\equiv(-1)^i-1$.
The test for $5\mid G$ is $\sum_i h_i\equiv0\bmod5$.
It requires either zero or five entries equal to three.
Only four distinct words give three. Hence exactly
$5!/5=24$ of the $(9)_5/5=3024$ classes cancel an extra
factor of five. Other primes can still cancel.

## Consequence and scope

If $T$ has $t$ distinct prime factors, then
$\varphi(T)/T\ge\prod_{i=1}^t i/(i+1)=1/(t+1)$ and $t=O(m)$.
Thus requiring $q=R$ costs at most a polynomial factor.
For the choices in Section 4 of L14497, with $\ell=pm+O(1)$,
the count still exceeds $2^{\eta n}$ for every fixed
$\max(0,1-\alpha)<\eta<H_2(p)/a$. This includes the two
choices of $M$ at $\alpha=1$ with the stated strict bounds
on $\eta$, choosing $b$ sufficiently large for each bound.

The counterexamples to the
[[../library/lagarias_1990_rational_cycles/_index|Lagarias Equidistribution Conjecture]]
(4.2a) and (4.2b) therefore persist even when the zero class
is restricted to words with full gcd exactly $M$.
The argument leaves the exponent range and its lower endpoint
unchanged.

Clearing denominators gives primitive negative cycles of
one map $T_R$ in the notation of Section 3 of Lagarias,
all of least period $n$. For the fixed parameters above,
$\log_2 R=(a+b-1)\theta p m+O(1)$ with $\theta=\log_2 3$.
The number obtained here is $R^{\beta+o(1)}$, where
$
 \beta=\frac{bH_2(p)}{(a+b-1)\theta p}<1
$
since $\theta p>1$. This does not improve the near-linear
lower bound along a sequence in Lagarias's Theorem 3.3.

## Standing

AI-assisted research argument for review. The estimate uses
the unconditional part of L14507, Lemma 2, and the construction
and entropy calculation of L14497. No verification record is
filed and this page has no tier.
