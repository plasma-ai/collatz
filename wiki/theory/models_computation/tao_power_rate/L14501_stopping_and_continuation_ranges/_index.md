---
name: theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges
desc: |
  Weak and strict survival have matching logarithmic counts through
  (142/95) log_2 X shortcut steps. On a progression of bounded
  ternary step, every word through length 47m/142 has the fair
  exponential rate given one odd count in the first m steps.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14501
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers take T(2v)=v and T(2v+1)=3v+2. Write w_j(x)
  for the first j departure parities and J_j(x) for their sum.
  Put theta=log_2 3, lambda=1/theta, H(p)=-p log_2 p-(1-p) log_2(1-p).
  (a) For real X tending to infinity, uniformly over integers
  0<=n<=(142/95) log_2 X, the binary logarithm of the count of
  integers 1<=x<=X with T^j x>=x for all 1<=j<=n is
  log_2 X-(1-H(lambda))n+o(log X). The same holds with >.
  (b) For fixed c,C>=0 take integers m,x_0>=1, 0<=K<=cm, x=x_0+3^K u
  for integers 0<=u<2^m, real 1/2<=p<=lambda and integer
  0<=N<=142m/95+C. The binary logarithm of the number of u with
  J_j(x)>=p j for every 1<=j<=N is m-(1-H(p))N+o(m) uniformly as
  m tends to infinity. For x_0>=2^m the same formula holds for
  T^j x>=2^((theta p-1)j)x throughout, or with > throughout.
  (c) With x as in (b), fixed K_0>=0, 0<=K<=K_0, integers
  |k-pm|<=1, 0<=ell<=47m/142 and any binary word w of length ell,
  the binary log count for J_m(x)=k and w_ell(T^m x)=w is
  m H(p)-ell+o(m) uniformly. Conditional on J_m(x)=k for uniform u
  the probability is 2^(-ell+o(m)).
  (d) For a>=1 let Y_a=sum_{i=1}^a 3^(i-1) 2^(-s_i) mod 3^a
  with s_i the partial sums of independent positive geometric gaps
  of parameter lambda. Convolution by its law has norm at most
  3^(15(1/r-1/2)) from L^r to L^2 in uniform probability norms
  at r=71/59. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T07:32:12Z
updated: 2026-12-23T07:33:27Z
---

# theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof|_proof]]: Condition a ternary sum on its first digit. A bound for
the other fifteen digits gives the exponent for replacing a block.
Two successive matches supply the lower bounds.

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/evidence/_index|evidence/]]: Replay the three-point and rate comparisons and the depth-sixteen
centered correlation bound with integer arithmetic.

***

**The same ternary estimate extends the finite survival count
and the range of prescribed continuations at a fixed odd count.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$w_j(x)$ for the parities of $x,Tx,\ldots,T^{j-1}x$ in order,
one for odd, and $J_j(x)$ for their sum. Take $w_0$ empty. Put
$$
 \theta=\log_2 3,\quad \lambda=1/\theta,\quad
 H(p)=-p\log_2p-(1-p)\log_2(1-p),\quad \eta=1-H(\lambda).
$$

**(a) Finite survival.** As real $X\to\infty$, put $v=\log_2 X$.
For either $\square\in\{\ge,>\}$, uniformly over integers
$0\le n\le142v/95$,
$$
 \log_2\#\{1\le x\le X:T^jx\ \square\ x\ (1\le j\le n)\}
 =v-\eta n+o(v).
$$

**(b) Barriers on progressions.** Fix $c,C\ge0$. Take integers
$m,x_0\ge1$, $0\le K\le cm$, $0\le N\le142m/95+C$ and real
$1/2\le p\le\lambda$. Write $x=x_0+3^K u$ for integers
$0\le u<2^m$. Let $A$ count the indices satisfying one of the
following tests, separately.

- $J_j(x)\ge pj$ for all $1\le j\le N$.
- $T^jx\ge2^{(\theta p-1)j}x$ for all $1\le j\le N$, with $x_0\ge2^m$.
- $T^jx>2^{(\theta p-1)j}x$ for all $1\le j\le N$, with $x_0\ge2^m$.

Uniformly as $m\to\infty$,
$$
 \log_2 A=m-(1-H(p))N+o_{c,C}(m).
$$

**(c) Continuations.** Use the same progression and range of $p$
but take $0\le K\le K_0$ for fixed $K_0\ge0$. No barrier is
imposed. Uniformly in $x_0,K,p$, integers $|k-pm|\le1$,
$0\le\ell\le47m/142$ and words $w\in\{0,1\}^\ell$,
$$
 \log_2\#\{u:J_m(x)=k,\ w_\ell(T^m x)=w\}
 =mH(p)-\ell+o_{K_0}(m).
$$
For uniform $u$ this gives conditional probability
$2^{-\ell+o_{K_0}(m)}$ given $J_m(x)=k$. In particular this covers
every $\lfloor m/2\rfloor\le k\le\lceil\lambda m\rceil$ by taking
$p$ closest to $k/m$ in the allowed interval.

**(d) Ternary convolution.** Let $s_i=g_1+\cdots+g_i$ for independent
positive gaps with $\Pr(g_i=j)=\lambda(1-\lambda)^{j-1}$. On the
group modulo $3^a$, $a\ge1$, take $\mathcal Y_a$ to be the law of
$$
 Y_a=\sum_{i=1}^a3^{i-1}2^{-s_i}\pmod{3^a}.
$$
With $r=71/59$ and uniform probability norms,
$$
 \|f*\mathcal Y_a\|_2\le3^{15(1/r-1/2)}\|f\|_r .
$$
Here $(f*\mathcal Y_a)(x)=\mathbb E f(x-Y_a)$. This finite
estimate uses no Subspace Theorem.

## What it says

At the critical slope $p=\lambda$ the size threshold in (b)
is the starting value. Part (c) counts each continuation
separately, even the least frequent one.

## What it does not give

The errors in (a) to (c) are ineffective and in the logarithm.
Finite survival gives only an upper bound for the count that
never falls below its start. This does not count all starts
missing one. Part (c) leaves the order of the first $m$
parities free and uses bounded $K$ for the lower estimate.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_index|L14143]]
reaches $87v/59$ and
[[theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count/_index|L14145]]
reaches $28m/87$.
[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]]
has relative errors on a short range with prefix constraints.
[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_index|L14188]]
has a longer barrier range at the single slope $3/5$, below
$\lambda$. The first line of (6) in
[[theory/g2_divergence/L14186_delayed_first_contact/_proof|the proof of L14186]]
gives an upper estimate over a longer range for nonnegative
count excess, with loss $0.0491$ per free letter at zero
excess. Here the matching exponent uses $\eta$ at the critical
slope and (b) is uniform through $\lambda$.

**The search behind "new".** The ledger comparison covered the
two old deadlines, the two new fractions and the progression
barriers in the paper. This is a corpus comparison only.

## Standing

Proved at tier 0 on the stated input. The argument builds on the
paper's stopping and continuation proofs and a working note on
conditioning the depth-sixteen law modulo three.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension separates both orders of the primes in
Section 3 of the [proof](_proof.md). The library checks the
statement on page 741 and imports the proof. The earlier cards
above serve for comparison. The proof includes the block and
matching arguments with the new parameters.

## How to verify

Check the scalar inequality and the normalization of the centered
norm in Sections 1 and 2. Use the [integer replay](evidence/_index.md)
at full depth for the correlation bound. In Sections 4 to 7 check
the gain assigned to each group, the two matching margins and the
fixed digits for both ternary additions.

## Roadmap

The upper bound on a cell sets both ranges. The matching
inequalities still have positive margins at the endpoints.
