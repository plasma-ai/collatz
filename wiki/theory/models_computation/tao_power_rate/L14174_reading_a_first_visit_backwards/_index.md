---
name: theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards
desc: |
  The first-visit correction measure is mutually singular
  with each of its nonidentity positive dilates. Under the
  limiting law of inverse paths, the logarithm of the correction
  modulo any fixed positive period determines the entire path
  almost surely.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14174
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers take T(2n)=n, T(2n+1)=3n+2. Let U_3 consist of positive
  integers prime to three. For y in U_3 let t_y(x) be the least
  t>=0 with T^t x=y, infinite on a miss, and P(y) the set of
  visitors. For t=t_y(x) finite put D_x^(y)=x 3^j/(2^t y),
  where j counts odd T^i x for 0<=i<t. As real X tends to
  infinity the sum of unit atoms at D_x^(y) over x in P(y)
  through X divided by X converges weakly to a finite measure
  mu_y of mass d(y)=lim #(P(y) intersect [1,X])/X>0.
  For each y in U_3 the following hold.
  (1) For every real r>0 with r!=1, mu_y and its image under
  u -> r u are mutually singular.
  (2) There is a unique probability law on sequences of distinct
  sites x_0=y,x_1,... in U_3 with T(x_(i+1))=x_i for all i>=0,
  such that for all sufficiently large k and all u in U_3 with
  t_y(u)=k, Pr(x_k=u)=d(u)/d(y). Under this law the positive
  limit D=lim_(k->infinity) D_(x_k)^(y) exists almost surely
  and has law mu_y/d(y). For each fixed real P>0 there is a
  Borel function of z-P floor(z/P), z=-log_2 D, equal to the
  entire sequence almost surely. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14158]
created: 2026-12-22T07:24:20Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|_proof]]: Count nearby corrections in a fixed range of starts.
Compare two visits while keeping both dates and odd counts
to exclude a common mass after dilation. Separate the
summands at each depth of the inverse tree.

***

**The limiting correction at a first visit determines every
preceding step almost surely, even after reducing its logarithm
modulo a fixed period.**

## Statement

Assume the finite-place rational Subspace Theorem. On the positive
integers let $T(2n)=n$, $T(2n+1)=3n+2$. Let $U_3$ consist of
the positive integers prime to three. For $y\in U_3$ write
$$
 t_y(x)=\min\{t\ge0:T^tx=y\},\qquad
 P(y)=\{x\ge1:t_y(x)<\infty\},
$$
with $\min\varnothing=\infty$. Let $J_t(x)$ count odd sites
$T^ix$ for $0\le i<t$. For $x\in P(y)$ put
$$
 D_x^{(y)}=\frac{x3^{J_t(x)}}{2^t y},\qquad t=t_y(x).
$$
With $\delta_u$ a unit atom at $u$, as real $X\to\infty$ we have
$$
 \frac1X\sum_{\substack{x\le X\\x\in P(y)}}\delta_{D_x^{(y)}}
   \Longrightarrow\mu_y,\qquad
 \mu_y(\mathbb R)=d(y)
   =\lim_{X\to\infty}\frac{\#(P(y)\cap[1,X])}{X}>0 .
$$
The convergence is weak. Fix any $y\in U_3$.

**(1)** Write $S_r\mu$ for the image of $\mu$ by $u\mapsto ru$.
For every real $r>0$ other than one, $\mu_y$ and $S_r\mu_y$
are concentrated on disjoint Borel sets.

**(2)** An inverse path at $y$ is a sequence of distinct sites
$x_0=y,x_1,\ldots$ in $U_3$ with $Tx_{i+1}=x_i$ for every
$i\ge0$. There is a unique probability law on such paths with
$$
 \Pr(x_k=u)=\frac{d(u)}{d(y)}
       \qquad (u\in U_3,\ t_y(u)=k)
$$
for all sufficiently large $k$. Under this law the limit
$D=\lim_{k\to\infty}D_{x_k}^{(y)}$ exists almost surely,
is positive and has law $\mu_y/d(y)$. For each real $P>0$
there is a Borel function $f_P$ from $\mathbb R$ to sequences
of positive integers with
$$
 f_P([-\log_2 D]_P)=(x_i)_{i\ge0}\quad\text{almost surely},
 \qquad [z]_P=z-P\lfloor z/P\rfloor .
$$

## What it says

Choose a visitor uniformly through $X$ and read backwards from
the first visit. Each fixed number of last steps has a limiting
law, and these limits give the path law in (2). At a cyclic target
the formula for $x_k$ applies once $k$ reaches the cycle length.
The target may be even.

## What it does not give

The closed supports in (1) may intersect. Recovery uses an exact
observation in the limit. There is no finite stopping rule here,
and the exceptional set may depend on $P$. The result places
no condition on the future orbit of the target.

## What was on file and what is new

Among the first-visit product laws, L13863 gives an atomless
measure on a compact null set at one. L14158 gives the correction
law and the probabilities of individual dates at every target
prime to three. Singularity with respect to Lebesgue measure
alone does not separate two dilates. Here we also separate
distinct branches, which lets us recover the inverse path.

## Standing

Proved, tier 0. This is `theorem_inverse_reading` in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the comparison of two visits and gives a direct proof
of mutual singularity and measurable recovery. The argument in
`paper/parts/p02_two_starts/decoding_first_visits.tex` also
proves zero mass on the other closed support and recovery
under vanishing observation error.
`Collatz.Paper.Decoding.InverseReading` states the conclusions.
It imposes uniqueness using the eventual marginals alone.
The definition contains no formal proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the probability of failing to match sites and adjusted
counts before either visit.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the weak limits, positive densities and concentration
of the visit dates. In both parts the low-frequency estimate
uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed independent forms
at each place and exponent $1/8$. The library checked the
statement against the journal pages and imports the theorem
without verifying its proof.

## How to verify

Check the two count laws at the restart, including the choice
of heights for irrational ratios. Track the date difference
when removing the powers of two. Check the first visit on a
cycle and the joint law of the correction and each inverse
site. For a fixed period count the possible lifts of the phase.

## Roadmap

Separation and almost sure recovery are proved.
