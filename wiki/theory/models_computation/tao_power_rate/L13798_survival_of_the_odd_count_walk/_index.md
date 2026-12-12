---
name: theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk
desc: |
  The odd count stays at least half the elapsed time
  forever on an explicit fraction of starts of order
  one over the square root of the bit length. Their
  component distribution is unchanged in the limit.
tags: []
sources: []
id: L13798
statement: |
  Let T(2x)=x and T(2x+1)=3x+2. For uniform X from 1 to
  2^b let D_i be twice the odd count in i steps minus i.
  Take nonnegative integers h=o(sqrt b), l=o(b) and require
  D_i>=-h for every i, or just through 20b. Put
  C=sqrt((2-log_2(3))/pi). The probability of this survival
  is asymptotic to C(h+1)/sqrt b. Given survival, the joint
  law of the first l parity bits, the component under meeting
  at arbitrary time offsets, and the indicator of D_(20b)>b,
  differs by o(1) in total variation from the following law.
  Give each surviving l-bit word mass
  2^(-l)(h+1+D_l)/(h+1) and the other words mass zero.
  Independently choose a component by natural density and
  set the indicator to one iff the component misses one.
  In particular the lower limit of sqrt b times the probability
  of survival to 20b with h=0 and D_(20b)>b is zero iff
  every positive integer reaches one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13790, L13794]
created: 2026-12-12T14:01:16Z
updated: 2026-12-12T14:19:12Z
---

# theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_proof|_proof]]: A high point of a nonnegative parity walk permits a
  change of the starting distribution. The cost of a
  missed crossing is summable over all first high points.

***

**The chance that odd departures never fall behind even
departures is asymptotic to $\sqrt{(2-\log_2 3)/(\pi b)}$
among the first $2^b$ starts.** Conditioning on this event
preserves the limiting distribution of orbit components.

## Statement

Take $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Let $J_i(x)$ count odd states at times $0,\ldots,i-1$ and
put $D_i(x)=2J_i(x)-i$. For positive integers $b\to\infty$
draw $X$ uniformly in $1,\ldots,2^b$. Allow nonnegative
integers $h=o(\sqrt b)$ and $\ell=o(b)$. For survival $A$
require
$$
             D_i(X)\ge-h
$$
either at all times or just through $20b$. In both cases
$$
 \Pr(A)\sim C\frac{h+1}{\sqrt b},\qquad
 C=\sqrt{\frac{2-\log_2 3}{\pi}}.
$$

Given survival consider jointly the first $\ell$ departure
parities, the component of $X$ under meeting at arbitrary
time offsets and the indicator of $D_{20b}(X)>b$. Their
law differs by $o(1)$ in total variation from the following.

- Draw a word of length $\ell$, with $D_i$ calculated
  from its bits, one for odd. Give it mass
  $$
   2^{-\ell}\frac{h+1+D_\ell}{h+1}
              {\bf1}_{\min_{0\le i\le\ell}D_i\ge-h}.
  $$
- Independently draw a component by natural density.
  Set the indicator to one exactly if that component
  misses one.

Write $\rho$ for the natural density of starts reaching one.
In particular
$$
 \lim_{b\to\infty}\frac{\sqrt b}{2^b}
 \#\{1\le x\le2^b:\ D_i(x)\ge0\ (0\le i\le20b),\
                   D_{20b}(x)>b\}=C(1-\rho).
$$
Even a lower limit of zero here is equivalent to convergence
of all positive starts to the cycle through one.

## Comparison

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
gives a limiting distribution near the time the count starts
to reflect the eventual component. A path limit on the scale
$\sqrt b$ does not determine the probability of survival from
height zero. Here the error in the probability is small even
relative to that probability. The comparison is based on
searches of the ledger, theory and research for survival,
ballot paths and the odd count.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** Section 2 of L13790 supplies the path
comparison and Section 3 gives the component densities and
their sum. The upper time range of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
allows a fresh uniform start after a selected prefix and
uses the finite-place rational Subspace Theorem.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives positive density for the component of any exception.
The argument also uses the functional central limit theorem
for independent fair signs and Brownian reflection.

**Scope.** Proving that the limiting proportion of
survivors missing one is zero remains open.

## How to verify

Check the harmonic weight on surviving paths. In particular
the cost of ignoring a temporary crossing must have a bound
independent of the number of checkpoints. Check the total
error after summing the conditional comparisons over hits
and the normalization of the initial word law.

## Roadmap

- [x] Compare survival at a zero barrier with a fair walk.
- [x] Keep the growing initial word and eventual component.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove a zero lower limit for the finite test.
