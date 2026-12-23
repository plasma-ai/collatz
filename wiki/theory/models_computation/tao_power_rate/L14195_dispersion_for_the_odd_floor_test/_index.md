---
name: theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test
desc: |
  For a floor test with width depending on two binary scales,
  the scaled probabilities tend to zero under convergence.
  Any miss gives an absolutely continuous limiting law in time
  and a bound of order epsilon^0.27342225 on the upper frequency
  in a band of fixed radius epsilon. There is no finite deadline.
tags: []
sources:
  - "On the length of the continued fraction for values of quotients of power sums (2005), p. 741, displayed Subspace Theorem"
id: L14195
statement: |
  For independent gaps with Pr(g_i=k)=2^(-k) for positive integers k,
  put H_i=sum_(j=1)^i g_j. Let Y and Z be the real and 3-adic
  values of the same sum_(i>=1) 3^(i-1) 2^(-H_i), y=floor(Y)
  and f the left-continuous density of Y. Set theta=log_2 3,
  g(t)=2^frac(t)+2^(1-frac(t))-2 and, for y>0,
  h_m(y)=g(log_2 y)+g(log_2 y-m theta). For integers m>=1 let
  U_m=(7/2)^m Pr(y positive odd, Z=y mod 3^m, 0<Y-y<(6/7)^m h_m(y)).
  For positive odd x let Sx=(3x+1)/2^(v_2(3x+1)). Let W be the sum
  of f(x) over such x with S^j x!=1 for all integers j>=0.
  Then 0<=W<=1/2 and W=0 iff every positive integer reaches one.
  U_m is bounded and tends to zero if W=0. If W>0 its empirical
  laws on M<=m<M+H converge weakly as H tends to infinity,
  uniformly over positive integer M for each bounded continuous
  test, to an absolutely continuous probability mu. In that case
  each Borel subset of the real line of length 0<=r<1 has mu-mass
  at most C W^(-(1+p)/2) r^((1-p)/2). For each fixed 0<epsilon<1 the
  limsup as H tends to infinity of the supremum over M>=1 and
  real v of the fraction with abs(U_m-v)<=epsilon on those
  intervals is at most C W^(-(1+p)/2) epsilon^((1-p)/2).
  H is a positive integer and C is absolute. If W>0, for some delta>0
  both U_(m+1)-U_m>delta and U_(m+1)-U_m< -delta occur with
  bounded gaps. Use p=0.4531555 assuming the finite-place rational
  Subspace Theorem at infinity, 2 and 3 and the three integer
  vector bounds of L14098 (2). All conclusions hold with p=19/40
  without those inputs. [map: odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13865, L14035, L14098]
created: 2026-12-22T22:26:44Z
updated: 2026-12-22T22:31:10Z
---

# theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_proof|_proof]]: Invert the actual odd floor through the gap list. Group
missed sources by equal return time. Cut at large derivative
jumps to bound preimages, then average finite sums by rotation.

[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/_index|evidence/]]: Exact checks of both exponents and 530 scaled interval masses
with a uniform substitute for the real tail. Two intervals
are clipped at the upper endpoint of the tail.

***

**If any positive integer never reaches one, the scaled probabilities
of the odd floor test below have an absolutely continuous limiting
distribution in time.**

## Statement

Take independent positive integer gaps with $\Pr(g_i=k)=2^{-k}$
for $k\ge1$. Put $H_i=\sum_{j=1}^i g_j$. Let $Y$ and $Z$ be the
values in $\mathbb R$ and $\mathbb Z_3$ of the same series
$$
                 \sum_{i\ge1}3^{i-1}2^{-H_i}.
$$
Use $y=\lfloor Y\rfloor$ and the left-continuous density $f$ of
$Y$. Write $\{t\}$ for the fractional part of $t$ and put
$$
 \theta=\log_2 3,\qquad w_m=(6/7)^m,\qquad
 g(t)=2^{\{t\}}+2^{1-\{t\}}-2.
$$
For $y>0$ let $h_m(y)=g(\log_2 y)+g(\log_2 y-m\theta)$.
For each integer $m\ge1$ set
$$
 U_m=(7/2)^m\Pr\big(y>0\text{ odd},\ Z\equiv y\bmod 3^m,
                              0<Y-y<w_m h_m(y)\big).
$$

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
On positive odds let $Sx=(3x+1)/2^{v_2(3x+1)}$ be its odd return.
Let $\mathcal M$ consist of positive odd $x$ with $S^j x\ne1$
for every integer $j\ge0$ and put $W=\sum_{x\in\mathcal M}f(x)$.
Then $0\le W\le1/2$, and $W=0$ exactly when all positive integers
reach one.

The sequence $U_m$ is bounded. If $W=0$ then $U_m\to0$.
Suppose $W>0$. Take $p=0.4531555$ using the finite-place rational
Subspace Theorem at $\infty,2,3$ and the three integer vector
bounds in L14098 (2). Alternatively take $p=19/40$ without
these inputs.

There is an absolutely continuous probability $\mu$ on $\mathbb R$
such that for each bounded continuous $\varphi$,
$$
 \lim_{H\to\infty}\sup_{M\ge1}
 \left|\frac1H\sum_{m=M}^{M+H-1}\varphi(U_m)
               -\int\varphi\,d\mu\right|=0 .
$$
Here $M,H$ are positive integers. For every Borel set
$B\subset\mathbb R$ of length $0\le r<1$ and every fixed
$0<\epsilon<1$,
$$
 \begin{aligned}
 \mu(B)&\ll W^{-(1+p)/2}r^{(1-p)/2},\\
 \limsup_{H\to\infty}\ \sup_{M\ge1,\ v\in\mathbb R}
 \frac1H\#\{M\le m<M+H:\ |U_m-v|\le\epsilon\}
 &\ll W^{-(1+p)/2}\epsilon^{(1-p)/2}.
 \end{aligned}                                                  \tag{1}
$$
The constants are absolute. The exponent $(1-p)/2$ is
$0.27342225$ or $0.2625$, respectively. For some $\delta>0$,
each of $U_{m+1}-U_m>\delta$ and $U_{m+1}-U_m<-\delta$ occurs
with bounded gaps.

## What it says

The same test covers escape and entry into extra cycles,
including their coexistence. Each group of missed odd starts
meeting after the same number of returns contributes one phase.
Curvature controls how often their sum lies in a narrow band.
The power sum of the group weights controls the total effect
of the corners of $g$.

## What it does not give

The Borel bound concerns $\mu$. The countable set of all observed
values has empirical mass one. The frequency estimate takes the
long interval limit at fixed radius and gives no finite deadline.
The unscaled probabilities decay even if $W>0$. The proof
does not isolate a signal at any prescribed nonzero frequency.

## Comparison

In [[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865 (1) to (3)]],
$q=m$ and $d=1+m\log_2(7/2)$ give width $w_m$ and twice the
normalization here. With $h_m=1$ the resulting $U_m$ tends to
$W$. The joint limit there retains the position in the interval
and the restarted series. Here the upper endpoint depends on
the actual floor. The proof keeps that floor through inversion
before taking any limit.
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]]
compares probabilities of single ternary residues.
[[theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_index|L14176]]
bounds Fourier coefficients of dyadic characters after iteration.
The estimate in (1) measures variation with $m$ of a joint real
and ternary probability.

## Standing

Proved at tier 0 on the stated inputs, recorded by Plasma AI.
The assertion and argument come from working notes on two binary
scales at the odd floor. A separate Astra reading, independent of
the original derivation and this card, checked the inversion,
the use of the class estimate, both uniformities and the finite
arithmetic. The proof here derives the variable interval formula,
the limiting law and (1) from the inputs below. It takes the
density and the class estimates at their recorded standing.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the real density, its bounds and continuity at positive
integers, and the sampling formula at denominator one.
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865]]
supplies the correspondence between gap lists with an odd floor
and odd sources. The all-class estimate of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
gives $p=0.4531555$. Its separation argument uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension at $\infty,2,3$, held at read status
**claims checked**. Section 2 of the proof here specifies the
three strict integer vector bounds used by L14098.
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
supplies the summation by the first tilted minimum and the
elementary alternative for the class sum at $p=19/40$.
All four claims are recorded at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_proof|proof]]
check the reversal of the gaps in (2), the two phase signs
in (4) and the derivative jumps in (5). Take a common period
only after truncating to finitely many classes. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/_index|local checks]]
compare 530 masses for a uniform substitute tail. They do not
verify the density, the time law or the vector bounds.

## Roadmap

Full convergence would follow if a fixed positive fraction of
the $U_m$ lay in one band on each of a sequence of growing
time intervals with band radii tending to zero. The centers
may vary. On a miss one could first fix $\epsilon$ making the
bound in (1) smaller than that fraction. Alternatively
$\limsup_m(U_{m+1}-U_m)\le0$ would suffice. Neither estimate
is obtained here.
