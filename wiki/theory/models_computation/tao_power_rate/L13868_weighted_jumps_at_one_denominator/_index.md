---
name: theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator
desc: |
  Weight the dyadic jumps of the real offset density
  at one denominator by a power of the odd numerator.
  Two divisibility tests recover the mass reaching
  one and the mass missing it. The limiting law of
  the jump locations separates escape from cycles.
tags: []
sources: []
id: L13868
statement: |
  Use positive odd x,y,N,M. Put h(x)=v_2(3x+1),
  Sx=(3x+1)2^(-h(x)), G_q(x)=sum_(0<=i<q) h(S^i x)
  and alpha=log_2(4/3). For a length d word of bits
  w_i put U_0=0, U_(i+1)=(3^(w_i)U_i+w_i)/2.
  At d>=1 the normalized logarithmic right jumps
  of L13867 are
  J_x(N/2^d)=sum_w 3^(-sum_i w_i)[U_d=x+N/2^d],
  J=sum_x J_x. For independent bits with Pr(w_i=1)=1/4
  the law of U_d has weak limit nu. Put phi(t)=t^(-alpha)
  for t>0 and zero otherwise. Then D_d(x)=sum_N
  N^(-alpha)J_x(N/2^d) equals E[phi(U_d-x) given w_0=1]/4
  and tends to D(x)=integral phi(t-x) dnu(t)/4>0.
  Set D_d=0 for d<=0. Then sum_x sup_d D_d(x)<infinity.
  For integers d>=1, q>=0 and any set E of positive odd
  integers, 3^q sum_N N^(-alpha) sum_(y in E) J_y(3^q N/2^d)
  equals sum_(S^q x in E) D_(d-G_q(x))(x). At d=g+2q,
  g>=1, this differs from sum_(S^q x in E) D(x) by
  O(exp(-c sqrt(g))) for some c>0 uniformly in q,E.
  Write L=sum_x D(x), L_1=sum_(x reaching one) D(x).
  As g,q tend independently to infinity,
  3^q sum_(N<=2^(g+sqrt(q))) N^(-alpha) J_1(3^q N/2^(g+2q))
  divided by sum_N N^(-alpha) J(N/2^g) tends to L_1/L.
  For integers n>=1 put a(M)=M^(-alpha)J(M/2^(3n)),
  a_1(M)=M^(-alpha)J_1(M/2^(3n)). For integers j>=0
  let A_j(b)=sum_(3^j divides M) b(M) and let A_j^*(b)
  be the same sum with M<=3^n 2^(n+sqrt(n)).
  For r=floor(9n/5), 3^((1+alpha)n) A_n(a)=
  L+O(exp(-c sqrt(n))), 3^((1+alpha)n) A_n(a_1) tends
  to L_1 and 3^((1+alpha)r) A_r(a) tends to L-L_1.
  Each of A_n(a_1), A_n^*(a_1), A_n^*(a) divided by
  A_n(a) tends to L_1/L. Also A_n^*(a_1)/A_n^*(a)
  tends to one. The denominators are eventually positive.
  For each ratio with limit L_1/L, including the first
  with g=q, upper limit at least one is equivalent to
  all positive integers reaching one. So is lower
  limit zero for the scaled sum at r. Under weights
  a(M)/A_n(a) on 3^n dividing M, max(0,-log_2(M/2^(3n)))/n
  converges in law to the mixture with weights D(x)/L
  of point masses at zero for escape and at the mean
  of log_2(1+1/(3y)) over the eventual S-cycle otherwise.
  This mean is alpha at one and belongs to (0,log_2(22/21)]
  on every other cycle.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13867]
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof|_proof]]: The power of the numerator gives independent
bits of bias one quarter. Count possible suffixes
near each integer to control the singular weight.
Remove the prescribed returns and use their
duration to locate the remaining mass.

***

**At denominator $2^{3n}$, weight the jumps on odd
multiples of $3^n$. The fraction of weight through
$3^n2^{n+\sqrt n}$ tests whether every positive
integer reaches one.
The limiting locations distinguish escape from cycles.**

## Statement

Write $\mathcal O$ for the positive odd integers.
Use $x,y,N,M\in\mathcal O$ throughout. On positive
integers take the shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
Write $h$ for the gap to the next odd integer,
$S$ for the odd return and $G_q$ for the duration
of $q$ returns.
$$
 h(x)=v_2(3x+1),\quad Sx=(3x+1)2^{-h(x)},\quad
 G_q(x)=\sum_{i=0}^{q-1} h(S^i x).
$$
Use integer indices, with $S^0x=x$ and $G_0(x)=0$.

Take the normalized right jumps $J_x(z)$ at $x+z$
of the real offset density as in
[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_index|L13867]].
They use a logarithmic average and a common positive
normalizing constant. The following finite formula
also defines all the values used here. For a word
$w$ of $d\ge1$ bits with $k(w)$ ones put
$$
 U_0=0,\qquad U_{i+1}=(3^{w_i}U_i+w_i)/2,\qquad
 0\le i<d .
$$
Then, with brackets for indicators,
$$
 J_x(N/2^d)=\sum_{|w|=d}3^{-k(w)}[U_d=x+N/2^d],
 \qquad J(z)=\sum_x J_x(z).
$$

### The weights

Put $\alpha=\log_2(4/3)$ and $\phi(t)=t^{-\alpha}$
for $t>0$, zero otherwise. Now take independent bits
with $\Pr(w_i=1)=1/4$. The law of $U_d$ has a weak
limit $\nu$. For $d\ge1$,
$$
 \begin{aligned}
 D_d(x)&:=\sum_N N^{-\alpha}J_x(N/2^d)\\
       &=\tfrac14\mathbb E[\phi(U_d-x)\mid w_0=1].
 \end{aligned}                                                 \tag{1}
$$
Set $D_d(x)=0$ for $d\le0$. Then
$$
 D_d(x)\longrightarrow D(x):=\tfrac14\int\phi(t-x)\,d\nu(t)>0,
 \qquad \sum_x\sup_d D_d(x)<\infty .                          \tag{2}
$$
Let $V$ consist of the $x$ reaching one, including one.
Write $L=\sum_x D(x)$ and $L_1=\sum_{x\in V}D(x)$.

For $d\ge1$, $q\ge0$ and any $E\subseteq\mathcal O$,
$$
 \begin{aligned}
 B_{d,q}(E)&:=3^q\sum_N N^{-\alpha}
                        \sum_{y\in E}J_y(3^qN/2^d)\\
           &=\sum_{x:S^qx\in E}D_{d-G_q(x)}(x).
 \end{aligned}                                                 \tag{3}
$$
All jump sums at fixed denominator are finite.
For $g\ge1$ and some absolute $c>0$, uniformly in $q,E$,
$$
 B_{g+2q,q}(E)=\sum_{x:S^qx\in E}D(x)+O(e^{-c\sqrt g}).        \tag{4}
$$
As $g,q\to\infty$ independently,
$$
 \frac{3^q\displaystyle\sum_{N\le2^{g+\sqrt q}}
        N^{-\alpha}J_1(3^qN/2^{g+2q})}
      {\displaystyle\sum_N N^{-\alpha}J(N/2^g)}
                  \longrightarrow L_1/L .                    \tag{5}
$$
Every displacement from one in the numerator is at
most $2^{\sqrt q}(3/4)^q$.

### Two divisibility tests

For $n\ge1$ use the same denominator in both weights
$$
 a(M)=M^{-\alpha}J(M/2^{3n}),\qquad
 a_1(M)=M^{-\alpha}J_1(M/2^{3n}).
$$
For either weight $b$ and $j\ge0$ put
$$
 A_j(b)=\sum_{3^j\mid M} b(M),\qquad
 A_j^*(b)=\sum_{\substack{3^j\mid M\\M\le3^n2^{n+\sqrt n}}}b(M).
$$
With $r=\lfloor9n/5\rfloor$, as $n\to\infty$,
$$
 \begin{aligned}
 3^{(1+\alpha)n} A_n(a)&=L+O(e^{-c\sqrt n}),\\
 3^{(1+\alpha)n} A_n(a_1)&\longrightarrow L_1,\\
 3^{(1+\alpha)r} A_r(a)&\longrightarrow L-L_1 .
 \end{aligned}                                                 \tag{6}
$$
Each ratio below tends to $L_1/L$.
$$
 \frac{A_n(a_1)}{A_n(a)},\qquad
 \frac{A_n^*(a_1)}{A_n(a)},\qquad
 \frac{A_n^*(a)}{A_n(a)}.                                     \tag{7}
$$
All denominators in (5) and (7) are eventually
positive. Restricting both sums gives
$A_n^*(a_1)/A_n^*(a)\to1$ unconditionally.

### Locations

For each $x$ define
$$
 \chi(x)=
 \begin{cases}
  0 & S^i x\to\infty,\\
  \displaystyle\frac1{|\mathcal C|}
       \sum_{y\in\mathcal C}\log_2(1+1/(3y))
    & x\text{ enters the cycle }\mathcal C .
 \end{cases}
$$
Sample $M$ on $3^n\mid M$ with probability $a(M)/A_n(a)$.
Write $t_+=\max(0,t)$ and $\delta_t$ for unit mass at $t$.
Then as $n\to\infty$ we have convergence in law
$$
 \frac{(-\log_2(M/2^{3n}))_+}{n}
       \ \Longrightarrow\ \frac1L\sum_xD(x)\delta_{\chi(x)}.
                                                               \tag{8}
$$
In the limiting law, the mass at zero comes exactly
from escape. The mass at $\alpha$ is $L_1/L$.
Every other cycle contributes at a point in
$(0,\log_2(22/21)]$.

## What it says

Every positive integer reaches one if and only if
the upper limit in (5) is at least one. One may
take $g=q$. The same equivalence holds for each
ratio in (7), or for a zero lower limit in the last
line of (6). The last ratio in (7) uses just $J$.

## What it does not give

The proof does not show $L_1=L$. It makes no
identification of the weights $D(x)/L$ with
natural densities or of the atom at zero with
a rate of escape.

## Comparison

[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_index|L13867]]
sums over all durations for each fixed odd numerator.
Here the sum runs over numerators at a fixed duration.
The power $N^{-\alpha}$ turns the contribution from
each remaining word into a probability times a
function of its real offset.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on weighted jumps gave the comparison at one,
the two divisibility tests and the location law.
The proof here derives (1)–(8), including the
summable bound and the uniform error in (4).
A separate reader (Sol) checked the draft proof,
including the uniform error, both cutoff tests
and the law of the locations.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_index|L13867]]
gives the normalized jumps as finite word sums
and the exact removal of $q$ completed returns
with the endpoint and duration retained.

## How to verify

Check the initial bit in (1) and the suffix count
in the estimate near a positive integer. Verify
summability before letting the duration depend on
$x$. Track the same $N$ through (3). Check which
sums use the cutoff in (7) and why (8) takes the
positive part.

## Roadmap

- [x] Derive the weighted sums and the location law.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove that the last ratio in (7) has upper limit one.
