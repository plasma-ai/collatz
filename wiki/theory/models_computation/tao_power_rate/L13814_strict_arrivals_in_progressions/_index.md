---
name: theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions
desc: |
  The number of strict arrivals at one odd target has a
  uniform asymptotic even with binary and ternary digits
  of the start prescribed. This gives relative estimates
  for rare invariant sets.
tags: []
sources: []
id: L13814
statement: |
  Use T(2x)=x, T(2x+1)=3x+2. For positive odd z let A_z
  be the odd positive x reaching z with T^i x>2^((r-i)/128)z
  for 0<=i<r where T^r x=z. Include x=z. There are absolute
  eta,delta>0 and b_z comparable to one for z prime to three,
  zero otherwise, such that as X/z tends to infinity, uniformly
  in z, odd a and integers 0<=d,e<=eta log_2(X/z),
  2^d 3^e z/X times the count of x in A_z through X in class
  a mod 2^(d+1) 3^e equals b_z+o(1). Also z times the sum
  of 1/x over A_z through X is b_z ln(X/z)+O(1) for X>=z.
  If x in E iff T(x) in E and r is its density, its proportion
  in any odd class mod 2^(d+1) 3^e through X is r+o(r+X^(-delta))
  uniformly for 0<=d,e<=delta log_2 X and over such E.
  With P and pi as in L13778, 2b_z=z pi(z) for P(z)=z.
  For 0<t<=1, 2t sum_(odd x in E) x^(-1-t) equals
  (1+O(t)) sum_(z in E) pi(z)^(1+t), uniformly in E.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13756, L13778]
created: 2026-12-13T00:16:02Z
updated: 2026-12-13T00:23:59Z
---

# theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|_proof]]: The number of strict arrivals at one odd target has a
uniform asymptotic even with binary and ternary digits
of the start prescribed. This gives relative estimates
for rare invariant sets.

***

**The error in counting visits to a moving target is small
on the scale of that target's own frequency. This holds
in every one of a growing number of residue classes.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Put $\sigma=1/128$. For a positive odd $z$ let $\mathcal A_z$
consist of the positive odd $x$ with
$$
      T^r x=z,\qquad T^i x>2^{\sigma(r-i)}z\quad(0\le i<r)
$$
for some $r\ge0$. Call these strict arrivals. They include $z$.

There are absolute $\eta,\delta>0$ and constants $b_z$
comparable to one for $3\nmid z$, zero otherwise, such that
$$
 \frac{2^d3^e z}{X}
 \#\{x\le X:x\in\mathcal A_z,\ x\equiv a\bmod 2^{d+1}3^e\}
                         =b_z+o(1) .                           \tag{1}
$$
The error tends uniformly to zero as $X/z\to\infty$, over
$z$, odd $a$ and integers $0\le d,e\le\eta\log_2(X/z)$.
Also, uniformly for $X\ge z$,
$$
          z\sum_{x\le X,\ x\in\mathcal A_z}1/x
                  =b_z\ln(X/z)+O(1).                           \tag{2}
$$

Write $P(x)$ for the state at the first minimum of
$2^{\sigma j}T^j x$ over $j\ge0$, and $\pi$ for its limiting
law in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
When $P(z)=z$ we have $2b_z=z\pi(z)$.

Let $E$ satisfy $x\in E$ exactly when $Tx\in E$, and write
$\rho$ for its natural density. For $0\le d,e\le\delta\log_2 X$
and odd $a$ the proportion of the positive integers through $X$
in that class which belong to $E$ is
$$
                         \rho+o(\rho+X^{-\delta}) .             \tag{3}
$$
The error is uniform over all such sets and classes. Thus
there is a relative estimate even for a varying set of
density as small as $X^{-\delta}$.

## Two different weights

For $0<t\le1$ we also have, uniformly in $E$,
$$
   2t\sum_{x\in E,\ x\ {\rm odd}}x^{-1-t}
    =(1+O(t))\sum_{z\in E}\pi(z) z^{-t}
    =(1+O(t))\sum_{z\in E}\pi(z)^{1+t}.                         \tag{4}
$$
All three expressions are comparable up to absolute positive
constants throughout this range. At $t=1$ this compares the
reciprocal square mass with the probability that two independent
draws from $\pi$ give the same point in $E$.

## Standing

Proved, tier 0, recorded by Plasma AI. The comparison covers
the ledger, theory, research and library on strict arrivals,
tilted minima and progressions.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
supplies the estimate on a ternary digit with the total retained.
L13778 gives the tilted law and a lower construction.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
compares distributions after a prescribed time for a wider
range of moduli. Here the starting range is compared with
the target and the estimate retains the target's own weight.
The results allow a positive density missing one.

## How to verify

Check the normalization for the prescribed gaps and the extra
ternary digits. Estimate the mass of the discarded prefixes
after comparing extensions. In the renewal argument check
the norm of the error against translated smooth functions.
For (4) check the sum over multiples of three before using
the relative error.

## Roadmap

- [x] Count strict arrivals and compare the two weights.
- [ ] Independent adversarial verification for tier 1.
