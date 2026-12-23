---
name: theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts
desc: |
  Shifted finite differences of likelihood moments of forward
  gap words recover every positive integer moment of the cost
  on starts reaching one. The sum keeps the original weights
  and may be infinite. The formula requires no hit mass as input.
tags: []
sources: []
id: L14209
statement: |
  Give every positive odd integer b mass Q{b}=c/b^2, c=8/pi^2.
  Set x_0=b, r_i=v_2(3x_(i-1)+1), x_i=(3x_(i-1)+1)/2^r_i
  for i>=1, continuing at one. Let tau be the least i>=0 with
  x_i=1, infinity on a miss. For tau finite define
  a_b=-ln c+2 sum_(0<=i<tau) ln(4x_i/(3x_i+1)).
  For integer q>=1 let Q_q be the law of (r_1,...,r_q) under Q
  and P_q the product law with gap mass 3/4^r at integers r>=1.
  Put Z_q=Q_q/P_q and M_q(v)=(3/16)^(qv) E_(P_q) Z_q^(1+v)
  for real v>0. For each fixed integer k>=1 and each sequence
  u=u_q>0 tending to zero with 2qu ln(6/5)-k ln(1/u) tending
  to positive infinity, as q tends to infinity the sum
  u^(-k) sum_(j=0)^k (-1)^j binom(k,j) M_q((j+1)u) tends to
  sum_(b with tau(b)<infinity) Q{b} a_b^k in [0,infinity].
  This sum is finite iff the same sum with tau(b)^k in place
  of a_b^k is finite. [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:05:36Z
updated: 2026-12-22T23:10:10Z
---

# theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_proof|_proof]]: Replace the mass of a gap word inside the power by the
mass of the sampled integer. The resulting base is constant
after arrival at one. Bound the error before taking the
shifted difference and apply monotone convergence on hits.

[[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/_index|evidence/]]: Exact checks of gap words, their binary classes and costs,
and shifted differences for finite laws of odd starts.

***

**Likelihood powers strictly above one recover the exact weighted
cost moments on the starts that reach one, even if some starts
never arrive.**

## Statement

Sample all positive odd integers $b$, including multiples of three,
with $Q\{b\}=c/b^2$ and $c=8/\pi^2$. Starting at $x_0=b$, take
$$
 r_i=v_2(3x_{i-1}+1),\qquad
 x_i=Sx_{i-1}=\frac{3x_{i-1}+1}{2^{r_i}}\qquad(i\ge1).
$$
Write $\tau(b)$ for the first $i\ge0$ with $x_i=1$, or $\infty$
on a miss. Keep recording gaps of two after arrival. For a
successful start, define its cost using natural logarithms by
$$
 a_b=-\ln c+2\sum_{0\le i<\tau(b)}\ln\frac{4x_i}{3x_i+1}.
$$
In particular $\tau(1)=0$ and $a_1=-\ln c$.

For integer $q\ge1$ let $Q_q$ be the induced law of the forward
word $w=(r_1,\ldots,r_q)$ of total $s_q=\sum_{i=1}^q r_i$.
Under $P_q$ the gaps are independent with probability $3/4^r$
at each integer $r\ge1$. Put
$$
 Z_q(w)=\frac{Q_q(w)}{P_q(w)},\qquad
 M_q(v)=\left(\frac3{16}\right)^{qv}
              \mathbb E_{P_q} Z_q^{1+v}\qquad(v>0).
$$

Fix an integer $k\ge1$. For any $u=u_q>0$ tending to zero with
$$
 \delta qu-k\ln(1/u)\longrightarrow+\infty,
 \qquad \delta=2\ln(6/5),
$$
we have in $[0,\infty]$
$$
 \lim_{q\to\infty}\frac1{u^k}
   \sum_{j=0}^k(-1)^j\binom{k}{j}M_q((j+1)u)
   =\sum_{\tau(b)<\infty} Q\{b\}a_b^k .                       \tag{1}
$$
The sum is finite exactly when
$\sum_{\tau(b)<\infty} Q\{b\}\tau(b)^k$ is finite.

## What it says

The choice $u=q^{-1/2}$ works for every fixed $k$. For $k=1$ the
expression is $\sqrt q\,[M_q(1/\sqrt q)-M_q(2/\sqrt q)]$.
Starting the difference at $u$ suppresses the contribution of
misses without having to know their mass. Each successful start
retains its weight $c/b^2$. A conditional moment would divide
the answer by $Q(\tau<\infty)$.

## What it does not give

The cost depends on the sites visited before arrival. The comparison
with the hitting time concerns finiteness only. The formula gives
no bound forcing every start to reach one or any of the moments
to be finite.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|L13813]]
uses leading bits to recover a weighted mass of misses and its
escaping part in (1). Its estimate (2) compares counts with
a function of the delay. The interval width in
[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_proof|its proof (6)]]
already encodes the cost. Take $s=q$, $L=2q$ and $y=b$ there.
For $q\ge\tau(b)$ the width divided by $b$ is
$2^{s_q-2q}/b=e^{-a_b/2}/\sqrt c$.

[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084 (12)]]
uses a difference of nearby powers of merged endpoint masses
on growing harmonic samples.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
weights first arrivals at a prescribed odd depth by $1/b$.
L13711(c) relates a pressure bound to the largest odd fraction
for starts of subexponential size in the shortcut duration.
Here the powers apply to forward word likelihoods under one fixed
law of starts. Their differences give the value of each cost
moment on hits.

**The search behind "new".** The comparison on 2026-12-22 covered
the ledger, theory and research pages and library cards for
“likelihood ratio”, “gap likelihood”, “successful starts”,
“moving powers”, “shifted difference”, “moments of the cost”,
$8/\pi^2$ and $2^{t_s(y)-L}$. There was no literature search
or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. A working argument
gave the gap laws and the cost. A separate reader (Astra)
checked the shifted difference and the scale condition. The
author derived the class estimate, the comparison with individual
starts and the limit (1). No independent verification record
or formal proof is filed.

**Dependency roles.** The proof uses elementary parity lifting,
the sum of the reciprocal odd squares and monotone convergence.
The claims above are comparisons only.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_proof|proof]]
check the final odd bit, the factor $c$ in the individual
base and the error after multiplication by $u^{-k}$.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/_index|finite checks]]
cover the class arithmetic, the cost product and the shifted
difference identity. The limiting argument is on paper.

## Roadmap

The moment formula is proved. It leaves the mass of permanent
misses undetermined.
