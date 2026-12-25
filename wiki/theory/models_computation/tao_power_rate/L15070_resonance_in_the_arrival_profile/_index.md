---
name: theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile
desc: |
  Even a modulus of order the fourth root of the
  logarithm can give a nonvanishing error. At one
  fixed target the full error has an integral formula.
tags: []
sources: []
id: L15070
statement: |
  Under either convention of L15067 fix coprime costs
  a,b>=0 and take N=a(t-j)+bj. Its residues modulo m(X)
  approach uniform times the hit mass in first norm iff
  m=o(sqrt v) and (sqrt v/m) ||km alpha|| tends to
  infinity for every fixed k>=1, with alpha as below.
  Near resonance at a fixed target prime to 3 the error
  equals the integrated discrepancy of H below up to
  o(1). The criterion can fail to be necessary for a
  changing subset as in L15069.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L15067, L15068, L15069]
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile/_proof|_proof]]: Write the scaled dual in unimodular coordinates.
In the exact date law group each progression by
the denominator of the nearby resonance.

***

**The period of a clock and the spacing of a residue class
can be nearly commensurate even for small moduli.**

## Statement

Use the fixed finite set or full growing interval of
[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]. Let $a,b$ be fixed relatively prime nonnegative
integers and put $N=a(t-j)+bj$. For integers $r,s$ with
$ar+bs=1$, set
$$
 P=b+a(\theta-1),\quad \omega=r-(\theta-1)s,\quad
 \alpha=\omega/P.
$$
Let $m=m(X)$ be a positive integer. The sum over classes
of absolute deviations from $\sum_y p_y/m$ tends to zero
exactly when
$$
 m=o(\sqrt v),\qquad
 (\sqrt v/m)\|km\alpha\|\to\infty
             \quad\text{for each fixed integer }k\ge1,
$$
with distance to the nearest integer. For selected sites
in a varying subset the converse need not hold.

Fix a singleton target $y$ prime to three and condition on a
visit. Use $B_v=P\sqrt v/(2\gamma^{3/2})$ and the periodic
multiplier $\Psi(s)=\Omega_{y,P}(Ps)$ of [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
Assume $m=o(\sqrt v)$ and for fixed $k\ge1$ choose integers
$p=p(X)$ coprime to $k$ with
$\tau=B_v(\alpha-p/(km))$ bounded. Then with $\varphi$
the standard normal density,
$$
 H_{k,\tau}(s)=\frac1k\sum_{l=0}^{k-1}
        \int_{\mathbb R}\varphi(u)\Psi(s+l/k+\tau u)\,du,
$$
$$
 \sum_{c\bmod m}|\Pr(N\equiv c\bmod m)-1/m|=
        \int_0^1|H_{k,\tau}(s)-1|\,ds+o(1).
$$
The right side uses the current $\tau$.

## Standing

[[../library/freund_2026_delayed_parity/clocks|Freund]]
gives the criterion for the individual clocks and the
fourth root example. We apply [[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]] and the exact
profile to fixed coprime costs. For continuation to a
changing subset see [[theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set/_index|L15069]].

## How to verify

See `clock_scalar` and `clock_resonant_error` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
For the ordinary time to one, take $a=1,b=2$,
$\alpha=1/(1+\theta)$. Along any sequence of convergent
denominators $m$ take $X=2^{m^4}$. Then
$m\|m\alpha\|<1$ and the discrepancy stays bounded away
from zero by the criterion applied to every subsequence.

## Roadmap

The function $H_{k,\tau}$ keeps the harmonics divisible
by $k$ and damps them according to $\tau$.
