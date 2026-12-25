---
name: theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass
desc: |
  For adjacent windows of square-root length the cutoff in
  the starting exponent has a normal transition. The error in
  first norm vanishes exactly above the transition and admits
  a sharp estimate at moderate deviations.
tags: []
sources: []
id: L15021
statement: |
  Use the positive odd return S and all visits of L15020.
  Write theta=log_2 3, w=floor(sqrt n), j_a=n+aw for a=0,1,2,
  Y=(3/2)^(n+3w). Let V_a be the window of L15020 starting at
  j_a with length w and cutoff Y (a=0,1). Include site one.
  Define V_a(t) by keeping only odd starts x<=2^(n+t sqrt n)
  in both sums. Write P for summation by component, d_C for
  component densities and Phi for the standard normal CDF.
  Put c_a=3(theta-1)+(2-theta)a. Uniformly in real t as n grows,
  ||P V_a(t)-(ln 2)/2 (d_C)_C integral_(c_a)^(c_(a+1))
  Phi((t-u)/sqrt 2) du||_1=o(1).
  For any real t=t(n), E=||V_a(t)-V_a||_1 tends to zero iff
  t tends to positive infinity. If t tends to positive infinity
  with t=O(sqrt(ln n)) and r=t-c_(a+1), then
  E~(ln 2)/sqrt(pi) exp(-r^2/4)/r^2. For arbitrary t=t(n),
  E=O_A(n^-A) for every A>0 iff t/sqrt(ln n) tends to positive
  infinity. [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14129, L14130, L15020]
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_proof|_proof]]: On each binary block the coupling locates the time of
the odd return. Sum against the reciprocal weight, keeping
component labels, and estimate the missing normal tails.

***

**The starting exponent needed for two adjacent measurements is
$n$ plus a correction of order $\sqrt n$ for fixed accuracy.**

## Statement

On odd positive integers let $Sx$ be the odd part of $3x+1$.
Set $w=\lfloor\sqrt n\rfloor$, $Y=(3/2)^{n+3w}$ and
$j_a=n+aw$ for $a=0,1,2$. For each positive odd $y\le Y$ put
$$
 M_j(t,y)=\sum_{\substack{x\le 2^{n+t\sqrt n}\\S^jx=y}}1/x,\qquad
 V_a(t,y)=\frac{M_{j_{a+1}}(t,y)-M_{j_a}(t,y)}w
$$
for $a=0,1$, allowing $t=\infty$. Include $y=1$. Let $\mathcal P$
sum by component, $d_C$ count the natural density among all starts,
$\theta=\log_2 3$, $c_a=3(\theta-1)+(2-\theta)a$, and $\Phi$ be
the standard normal distribution function. Uniformly in $t$,
$$
 \left\|\mathcal P V_a(t)-G_a(t)(d_C)_C\right\|_1=o(1),\qquad
 G_a(t)=\frac{\ln2}2\int_{c_a}^{c_{a+1}}\Phi((t-u)/\sqrt2)\,du .
$$
The error $E=\|V_a(t)-V_a(\infty)\|_1$ tends to zero exactly
when $t\to+\infty$. For such $t=O(\sqrt{\ln n})$ put
$r=t-c_{a+1}$. Then
$$
              E\sim\frac{\ln2}{\sqrt\pi}\frac{e^{-r^2/4}}{r^2}.
$$
For any sequence $t$, $E=O_A(n^{-A})$ for every fixed $A>0$
exactly when $t/\sqrt{\ln n}\to+\infty$.

## Standing

Proved, tier 0. In `paper/parts/p04_backward_tree/inverse_mass.tex`
see `mass_cutoff` and `mass_cutoff_rate`. The
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|coupling]]
gives the odd count before the restart and a common tail.
The [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|law of the landing site]]
gives all component probabilities at the restart.
The [[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|window law]] gives the total uncut
limit. The cutoff concerns the initial sites, not the odd targets.

## How to verify

Check the time of the next odd departure after $j$ of them.
Subtract the even starts before passing from a prefix to a
binary block. Absolute errors in the central limit theorem alone
cannot give the relative error in the last formula.

## Roadmap

Using $t=n^{1/6}$ makes both windows finite. Sufficiency still
holds after deleting site one. Necessity uses the total signed
mass before that deletion.
