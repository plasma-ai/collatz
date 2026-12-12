---
name: theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time
desc: |
  The leading ternary digit at time 5b on a fixed relative
  interval tests convergence to one. The first three digits
  one step earlier recover the densities of convergence,
  other cycles and escape.
tags: []
sources: []
id: L13802
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers.
  Write rho, d_c, d_e for the natural densities of reaching
  one, entering a different cycle and tending to infinity.
  For each sufficiently large integer b put X=(32/27)^b
  and sample all integers X<x<=129X/128 uniformly. The
  proportion f with leading ternary digit one at time 5b
  has a limit in [1/2+(1-rho)/8, 1/2+(1-rho)/2]. Its
  lower limit equals 1/2 iff every positive start reaches
  one. For y=T^(5b-1)x put M=y/3^floor(log_3 y). The
  proportions u,v,w with M<4/3, M<16/9, M<2 respectively
  converge, with (rho,d_c,d_e) equal to the limit of
  (4u-2v,2w-3u+v,1-u+v-2w) and d_e the limit of f-w.
  On any finite segment of distinct departures >=2^h
  the product of 1+1/(3z) over odd departures z is
  below 64/43 for h=24 and below 18/17 for h=68.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13496, L13628, L13782, L13790]
created: 2026-12-12T16:34:30Z
updated: 2026-12-12T16:37:40Z
---

# theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_proof|_proof]]: Compress equal affine images and count only those above
  a cutoff. The resulting bound forces the leading digit
  on distinct high trajectories. Average phases on cycles.

[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence/_index|evidence/]]: Check the two upper sums for the reciprocal bound by
  exact enumeration of affine maps and rational integration.

***

**One leading trit tests convergence to one. Three leading
trits at the preceding time separate the three possible fates.**

## Statement

Write $T(2x)=x$, $T(2x+1)=3x+2$. Let $\rho,d_c,d_e$ be
the natural densities of positive integers reaching one,
entering a different cycle and escaping to infinity.
For each sufficiently large positive integer $b$ take
the uniform distribution on the integers
$$
            X<x\le129X/128,\qquad X=(32/27)^b .
$$
Let $f_b$ be the proportion with leading ternary digit one
at time $5b$. Then
$$
 \frac12+\frac{1-\rho}{8}\le\lim_{b\to\infty} f_b
    \le\frac12+\frac{1-\rho}{2} .                               \tag{1}
$$
In particular all positive starts reach one if and only if
$\liminf f_b=1/2$.

At time $5b-1$ put $y=T^{5b-1}x$ and
$M(y)=y/3^{\lfloor\log_3 y\rfloor}$. Let $u_b,v_b,w_b$
be the proportions with
$$
          M(y)<4/3,\qquad M(y)<16/9,\qquad M(y)<2,
$$
respectively. These compare the first three trits, padding
on the right with zeros if needed. All three proportions
have limits, with
$$
 \begin{aligned}
  (\rho,d_c,d_e)&=\lim_{b\to\infty}
       (4u_b-2v_b,\ 2w_b-3u_b+v_b,\ 1-u_b+v_b-2w_b),\\
             d_e&=\lim_{b\to\infty}(f_b-w_b).
 \end{aligned}                                                  \tag{2}
$$

### A uniform bound before any repeat

For $h=24,68$ put $B_{24}=64/43$, $B_{68}=18/17$.
On any finite segment of distinct departures $z\ge2^h$,
$$
            \prod_{z\ {\rm odd}}(1+1/(3z))<B_h .                \tag{3}
$$
The last arrival need not be large or distinct.
In the row above, if the first $5b$ departures are distinct
and at least $2^{24}$, the leading trit is two at $5b-1$
and one at $5b$. This includes every escaping start.
The estimates in (3) use only the stated conditions on
the segment.

The proof also bounds the product over any union of disjoint
cycles and one forward ray per escaping component, subject
to the same floor and with the first site of each ray prime
to three. A component consists of starts whose orbits meet.

## Comparison

[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
bound the sum of reciprocals over cycles.
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
gives a smaller growth exponent with ineffective constants.
Here explicit bounds also cover finite segments. They give
a single-time digit test for the shortcut map. In contrast
to [[theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return/_index|L13801]],
all the observed proportions have ordinary limits even
in the presence of escape.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** L13496 gives the affine bound and
the counting estimate for the tail. L13628 supplies
convergence below $2^{24}$.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
couples the state to a restart at bounded height and gives
the local comparison for phases.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
makes the density of exceptions positive if any exist.

**Scope.** The upper estimate $f_b\le1/2+o(1)$ needed
for full convergence remains open.

## How to verify

Run the finite upper sums. Check that the bound for three
lifts persists when low bits are fixed and that the charge
for a finite endpoint is summable. Check the phase of
the two observation times separately and distinguish
the cycle of one in the frequency computation.

## Roadmap

- [x] Bound the correction before a repeat.
- [x] Compute the three densities from leading trits.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the lower limit of the single-trit frequency above by one half.
