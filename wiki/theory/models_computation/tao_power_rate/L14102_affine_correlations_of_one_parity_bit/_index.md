---
name: theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit
desc: |
  On a complete binary period, classify the odd slopes
  admitting an affine comparison with nonvanishing correlation
  at one prescribed parity bit. Give the limiting profile
  and separate the two types of adjacent pairs.
tags: []
sources: []
id: L14102
statement: |
  For T(2x)=x, T(2x+1)=3x+2 let B_t(x)=T^t(x) mod 2,
  f_t=(-1)^B_t, J_t=sum of B_i for 0<=i<t. Sample x
  uniformly modulo Q=2^(t+1). For odd C let g be the
  least |r| with C=3^r modulo Q or infinity if absent.
  Uniformly in C the maximum over D of the absolute
  correlation E[f_t(x)f_t(Cx+D)] is erfc(g/sqrt(t))+o(1).
  For g tending to infinity, one minus this maximum is
  asymptotic to erf(g/sqrt(t)). For fixed 0<a<1 the
  number of slopes modulo Q with maximum above a is
  asymptotic to 2 erfc^(-1)(a) sqrt(t).
  For fixed integers h>=0 and D the mismatch probability
  at C=3^h times sqrt(pi t) tends to the finite limit
  V(h,D) of E|h+J_t(3^h x+D)-J_t(x)|, positive except
  at (0,0). Also V(1,-1)>=V(0,1)+1/32.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744]
created: 2026-12-18T22:48:01Z
updated: 2026-12-18T22:48:01Z
---

# theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_proof|_proof]]: Bound terminal atoms of a count difference using a
Fourier estimate on short rows. Separate near powers
from exact powers, then restart the fair pair at
a small fraction of the full duration.

***

**A correlation bounded away from zero at a single bit requires
a power of three modulo the entire period, with exponent of
order at most the square root of the bit position.**

## Statement

For the shortcut $T(2x)=x$, $T(2x+1)=3x+2$, put
$$
 B_t(x)=T^t(x)\bmod 2,\quad f_t(x)=(-1)^{B_t(x)},\qquad
 J_t(x)=\sum_{0\le i<t} B_i(x).
$$
Equivalently, start with the alternating row $f_0$ and form
$f_{t+1}(2x)=f_t(x)$, $f_{t+1}(2x+1)=f_t(3x+2)$.
Take $x$ uniform modulo $Q=2^{t+1}$. For odd $C$ write
$$
 M_t(C)=\max_{D\bmod Q}|\mathbb E f_t(x)f_t(Cx+D)|,\qquad
 g=g_t(C)=\min\{|r|: C\equiv 3^r\bmod Q,\ r\in\mathbb Z\}.
$$
Use modular inverses and give an empty minimum the value
$\infty$. With $\operatorname{erf}(z)=
2\pi^{-1/2}\int_0^z\exp(-u^2)\,du$ and
$\operatorname{erfc}=1-\operatorname{erf}$, uniformly in $C$,
$$
 M_t(C)=\operatorname{erfc}(g/\sqrt t)+o(1).                 \tag{1}
$$
Along every sequence with $g\to\infty$,
$$
 1-M_t(C)\sim\operatorname{erf}(g/\sqrt t).                  \tag{2}
$$
Half the left side is the least fraction of unequal entries
allowing translation and complementation. For fixed $0<a<1$,
$$
 \#\{C\bmod Q:C\text{ odd},\ M_t(C)>a\}
 \sim 2\operatorname{erfc}^{-1}(a)\sqrt t.                   \tag{3}
$$

For fixed integers $h\ge0,D$, both limits below exist and agree,
$$
 \lim_t\sqrt{\pi t}\Pr(B_t(x)\ne B_t(3^h x+D))
 =\lim_t\mathbb E |h+J_t(3^h x+D)-J_t(x)|=:V(h,D).            \tag{4}
$$
They are finite and positive except at $(0,0)$, where they
vanish. In particular, for consecutive integers the coefficient
is $V(0,1)$. For $u,3u-1$ it is strictly larger,
$$
 V(1,-1)\ge V(0,1)+1/32.                                    \tag{5}
$$
Thus among adjacent pairs at date $t+1$ the pairs $2u-1,2u$
have a higher asymptotic mismatch rate than the average over
both starting parities. Indeed $T(2u-1)=3u-1$ and $T(2u)=u$.

## What it says

Changing the top bit of a fixed power of three in the slope
reduces the maximum correlation to $O(t^{-1/2})$. Every fixed
rational with odd numerator and denominator other than a power
of three gives vanishing maximum correlation. Otherwise
clearing denominators at an exponent $O(\sqrt t)$ gives
a nonzero multiple of $Q$ of size at most $2^{O(\sqrt t)}$.

## What it does not give

The optimization allows a different intercept at each date.
The comparison for prescribed intercepts averages over the whole
period. It gives no cancellation estimate on a short initial
interval or on rows conditioned by a large odd count.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
controls failure of simultaneous merger with equal counts.
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
defines $b(p)=V(0,p)$ for positive spacings and compares
ordered pair laws up to an unknown remaining mass.
Here the observable is one bit at a specified date. The
estimate covers all odd slopes and arbitrary translations
simultaneously, even a slope that agrees with a small power
through all but the last bit. It also separates the two
constants in (5).

## Standing

Proved, tier 0, recorded by the author. The proof uses the
fair pair estimates in L13744(b1) for smoothing, merger and
the absolute count difference. No density hypothesis is needed.

## How to verify

Check the conditional variance before using the terminal atom
bound. In the comparison near a power, count words before
conditioning on the two counts. In (4) retain only unmerged
prefixes when summing the additive error after a restart.

## Roadmap

- [x] Classify the slopes and compare the two adjacent cases.
- [ ] Independent adversarial verification for tier 1.
