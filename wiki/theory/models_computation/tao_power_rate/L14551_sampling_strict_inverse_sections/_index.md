---
name: theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections
desc: |
  Averaging normalized Hausdorff measures of strict sections
  in a ternary class recovers the product law in total
  variation exactly above a logarithmic window threshold.
  At the threshold the number of sections containing a sampled
  product has a Poisson law with clusters at certain periodic
  addresses.
tags: []
sources:
  - "A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), (1.1)"
id: L14551
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Use T(2v)=v, T(2v+1)=3v+2 on positive integers.
  Multiply 3v/(3v+1) at odd departures before the first visit
  to the least odd site of the eventual cycle, or forever on
  escape, to get q(x). Let mu_A be the weak limit of the sum
  of atoms at q(x) for x<=X in A divided by X, K_A the closure
  of q(A), for A any union of components under meeting at
  possibly different dates. Write mu,K for the whole set.
  Let H be Hausdorff measure by diameters with gauge
  r sqrt(m log_2 log_2(16m)), m=1+log_2(1/r), near zero.
  For positive u prime to three close q(x) over T^t x=u, t>=0,
  T^i x>2^((t-i)/128)u for 0<=i<t, to get D_u. Let H_u be
  normalized H on D_u. For odd u let b_u be u times the
  density among all starts of odd x satisfying this arrival.
  As u goes to infinity and tends to a ternary unit a in Z_3,
  b_u tends to a positive continuous beta(a).
  For integers l tending to infinity, M=2*3^(l-1), real
  W>=l^2, L>=1, let U contain exactly the positive odd u
  with W<ln u<=W+L, u=a mod 3^l. Put G=(3M/L) sum_U H_u/u.
  (1) Even with varying a,W,L, the total variation norm of
  G-mu tends to zero iff L/M tends to infinity. Then
  sup_A ||G restricted to K_A minus mu_A|| tends to zero
  too. Also (3/ln X) sum_(u<=X,gcd(u,6)=1) H_u/u tends to mu
  in total variation. The same assertions hold weighting H
  by any fixed bounded Borel function bounded away from zero
  and positive on K before normalizing. Use norm 2 for the
  difference of mutually singular probabilities.
  (2) For fixed a and L/M tending to lambda in (0,infinity),
  put tau=2 beta(a) lambda/3. Set theta=1/(2^p-1) if a equals
  a rational with odd numerator and denominator of least
  period p under T on odd-denominator rationals and every
  suffix of length s=1,...,p of its lap ending at a has
  odd count j with 3^j<2^(127s/128). Else theta=0.
  For a point sampled from any fixed probability absolutely
  continuous with respect to mu, the number of D_u containing
  it with u in U tends in law to Z with generating function
  exp(tau(z-1)/(1-theta(z-1))). The norm of G-mu tends to
  E|Z/tau-1|>0. When L/M tends to zero the norm tends to 2
  even for varying a. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L14031, L14174, L14313, L14316]
created: 2026-12-24T06:21:03Z
updated: 2026-12-24T06:21:14Z
---

# theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections/_proof|_proof]]: Separate the complete cuts of an integer history, sum
over ordered log positions and charge each short cluster
by its entrance congruence. Approximate the density on
the shrinking sections by continuous functions.

***

**The logarithmic length needed to recover the product law
grows with the number of ternary classes. At a comparable
length the error has an explicit positive limit.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers. Two starts belong to the same component if their
paths meet, allowing different dates. For each start $x$
form $q(x)$ by multiplying $3v/(3v+1)$ over odd departures
$v$ before first visiting the least odd site of the eventual
cycle, or forever on escape. For any union $A$ of components
put
$$
 K_A=\overline{q(A)},\qquad
 \mu_A=\lim_{X\to\infty}\frac1X\sum_{\substack{x\le X\\x\in A}}
                                  \delta_{q(x)}
$$
with weak convergence. Write $K,\mu$ for all starts.
Use Hausdorff measure $H$ by diameters with gauge
$$
 h(r)=r\sqrt{m\log_2\log_2(16m)},\qquad m=1+\log_2(1/r)
$$
near zero and $h(0)=0$.

For each positive integer $u$ prime to three, even or odd,
let $S_u$ consist of the strict arrivals, those positive $x$
with $T^t x=u$ for some $t\ge0$ and $T^i x>2^{(t-i)/128}u$
for $0\le i<t$. Put
$$
 D_u=\overline{q(S_u)},\qquad H_u(E)=H(E\cap D_u)/H(D_u).
$$
The denominator is positive and finite. For odd $u$ put
$$
 b_u=\lim_{X\to\infty}\frac uX
         \#\{x\in S_u:x\le X,\ x\text{ odd}\}.
$$
As $u\to\infty$ through odd units and $u\to a$ in $\mathbb Z_3$,
$b_u\to\beta(a)$ for a positive continuous function $\beta$
on $\mathbb Z_3^\times$.

Take integers $\ell\to\infty$, a ternary unit $a$ and real
$W\ge\ell^2$, $L\ge1$. Set
$$
 \begin{aligned}
 M&=2\cdot3^{\ell-1},\\
 U&=\{u>0\text{ odd}: W<\ln u\le W+L,\ u\equiv a\bmod 3^\ell\},\\
 \mathcal G&=\frac{3M}{L}\sum_{u\in U}\frac{H_u}{u}.
 \end{aligned}
$$
Use total variation norm with distance 2 for mutually singular
probabilities.

**1. Reconstruction.** Allow $a,W,L$ to vary with $\ell$. Then
$$
 \|\mathcal G-\mu\|_{\rm TV}\to0
                 \quad\Longleftrightarrow\quad L/M\to\infty. \tag{1}
$$
In this regime $\sup_A\|\mathcal G|_{K_A}-\mu_A\|_{\rm TV}\to0$.
Also
$$
 \frac3{\ln X}\sum_{\substack{u\le X\\\gcd(u,6)=1}}
     \frac{H_u}{u}\ \longrightarrow\ \mu
                    \quad\text{in total variation}.           \tag{2}
$$
These conclusions remain valid after multiplying $H$ on $K$
by any fixed bounded positive Borel function bounded away
from zero before normalizing each restriction.

**2. Rare visits.** Fix $a$ and take $L/M\to\lambda\in(0,\infty)$.
Draw $Q$ from any fixed probability absolutely continuous with
respect to $\mu$. Put $N=\#\{u\in U:Q\in D_u\}$ and
$\tau=2\beta(a)\lambda/3$. Set $\theta=0$ except as follows.

Suppose $a$ equals in $\mathbb Q_3$ a rational with odd numerator
and odd denominator, periodic under the same shortcut map using
parity modulo two. Let $p$ be its least period. For the suffix
of length $s$ of its lap ending at $a$, let $j_s$ be the number
of odd departures. If
$$
               3^{j_s}<2^{127s/128}\qquad(1\le s\le p),       \tag{3}
$$
set $\theta=1/(2^p-1)$.

Then $N$ converges in law to $Z$ with generating function
$$
       \mathbb E z^Z=\exp\!\left(\frac{\tau(z-1)}
                                      {1-\theta(z-1)}\right). \tag{4}
$$
At the same scale
$$
       \|\mathcal G-\mu\|_{\rm TV}\longrightarrow
                    \mathbb E|Z/\tau-1|>0.                     \tag{5}
$$
When $L/M\to0$ the norm tends to 2 even for moving classes.

## What it says

For $\theta=0$ the limit is Poisson. Otherwise the number of
clusters is Poisson of mean $\tau/(1+\theta)$ with independent
positive geometric sizes of mean $1+\theta$. At $a=1$ the lap
$1,2,1$ passes (3), giving variance $5\tau/3$. At $a=1/2$
the denominator rules out any such lap.

One can condition the sample in (4) on any fixed component
or take normalized $H$ on $K_A$ for any fixed nonempty union.
The total variation limits allow Borel tests bounded by one
that vary with the window.

## What it does not give

There is no assertion of exact proportionality between $H$
and $\mu$ on $K$. Computing $q(u)$ can require the entire
future. Neither the sampling law nor the cluster correction
excludes another component.

## Comparison

The proposition “The law on a component” in the backward tree
part of the paper takes increasing visitor submeasures along
one escaping ray. L14316 gives a uniform reverse comparison
per component. Here the separation of different components
permits simultaneous restrictions to all unions. The averaging
uses normalized geometric measures over a ternary class.
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|L14099]]
tests avoidance of a height band at prescribed counts.
[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_index|L14407]]
counts partners of a sampled reference start. Here a single
product records many cuts of one inverse history.

## Standing

Author-recorded at tier 0. The results come from working notes
on strict inverse sections and a separate calculation of the
moving-class converse. Independence of the readers from the
writers is unverified. The card author checked the partition,
the short and long gaps, the cluster moments and the change of
density in the [proof](_proof.md). The following tier 0 inputs
are used without rederiving their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]]
gives tightness at tilted minima and component densities.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1),(2)]]
counts odd strict arrivals with extra trits and gives their
reciprocal mass.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof §1]]
supplies the uniform integer row tail.
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313 (1),(2) and proof §§1 and 2]]
gives the gauge comparison, intersection test and strict walk.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 and proof §§1 to 3]]
gives the weak laws, positive product floor and exhaustion by
scaled first visits.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174 (1)]]
separates distinct dilates at one target. This and L14313 (2)
use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem (1.1)]]
at $\infty,2,3$. The library records the statement as checked
and the proof as unverified.

## How to verify

Check the orientation after splitting a strict inverse path
at a fixed duration. In (4) charge the extra trits only once
per cluster. For moving classes distinguish convergence of
ternary addresses from agreement modulo the full modulus.
Check the change of density before restricting to unions.

## Roadmap

The sampling threshold is settled under the stated inputs.
An upper estimate forcing the average mass outside the component
of one to vanish would exclude all misses.
