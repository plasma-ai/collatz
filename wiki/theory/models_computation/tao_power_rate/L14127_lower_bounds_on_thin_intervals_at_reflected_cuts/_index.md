---
name: theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts
desc: |
  At an early reflected cut the low ternary digits can select
  a real interval of inverse polynomial width. The lower estimate
  for the mass of misses holds separately at each date.
tags: []
sources: []
id: L14127
statement: |
  Assume the finite-place rational Subspace Theorem. Use the
  reflected chain from (d,A) in L14124 with 1<=A<=3^d 2^o(d).
  Let p be the ordinary density hitting one, lambda_m the law
  of the fair offset modulo 3^m and psi the real offset density
  after a final one. Fix 0<u<v<1/2 and B>0. For ud<t<=vd,
  m=o(d) and d^(-B)<=w<=1 choose an interval I_z of length
  at most w for each residue z modulo 3^m. The joint probability
  of a cut at d at date t, its intercept y missing one and
  y/3^d in I_(y mod 3^m) is at least
  (1-p)/(2 sqrt(pi t)) times the lambda_m average of the
  psi masses of the intervals, minus o(w/sqrt(d)).
  The deficit bound also holds for the minimum of the joint
  masses in each residue over any fixed number of such starts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13744, L13778, L13786, L13794, L13861, L13897, L14123, L14124, L14126]
created: 2026-12-19T19:22:58Z
updated: 2026-12-19T21:43:09Z
---

# theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_proof|_proof]]: Test a predicted cut at a specified date. Bound the
probability of prediction errors on the selected intervals
before comparing with actual cuts.

***

**The real interval can depend on every retained ternary
digit. The error is small compared with the width times the
reference mass of the date.**

## Statement

Let $T(2n)=n$, $T(2n+1)=3n+2$. A positive integer misses if
no iterate, including the initial site, equals one. Write $p$
for the natural density of integers that reach one. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

Start at $(D_0,A_0)=(d,A)$ with $d\to\infty$ and
$1\le A\le 3^d 2^{a_d}$, where $a_d\ge0$ is any prescribed
$o(d)$. At each step from $(l,x)$ draw a fresh fair bit $b$.
Put
$$
 e=(x-b)\bmod2,\quad l'=l+e-b,\qquad
 x'=(3^e x+e+3^{l'}b)/2.
$$
Move to $(l',x')$ and kill at level zero. The cut event at
date $t$ is $C_t=\{D_t=d,\ b_t=1\}$ before killing. Number
the bits from one.

Let $H_i$ be partial sums of independent positive gaps of
law $2^{-g}$, $g\ge1$. Write $\lambda_m$ for the law of
$\sum_{i=1}^m3^{i-1}2^{-H_i}$ modulo $3^m$, inverting two.
At $m=0$ take the one-point law. Let $f$ be the density of
the corresponding infinite real sum in [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
extended by zero to nonpositive arguments. Set
$$
          \psi(y)=\tfrac23 f((2y-1)/3),\qquad Q=3^d.
$$

Fix $0<u<v<1/2$ and $B>0$. Take $ud<t\le vd$,
$0\le m=o(d)$ and $d^{-B}\le w\le1$. For each $z\bmod 3^m$
and interval $I$ let
$$
 M_{A,t,z}(I)=\Pr(C_t,\ A_t\text{ misses},\
                 A_t\equiv z\bmod 3^m,\ A_t/Q\in I).
$$
With $[x]_+=\max(x,0)$, uniformly in the stated ranges,
$$
 \sum_{z\bmod 3^m}\ \sup_{|I|\le w}
 \left[
 \frac{(1-p)\lambda_m(z)}{2\sqrt{\pi t}}\int_I\psi(y)\,dy
             -M_{A,t,z}(I)
 \right]_+=o(w/\sqrt d).                                      \tag{1}
$$
Endpoints may be included or excluded. This is a lower bound
on joint mass. It neither divides by the actual cut probability
nor gives a relative estimate at a prescribed rare residue.

## Uses of the lower bound

For any fixed list of allowed starts one can replace $M_{A,t,z}$
in (1) by the minimum over the list, since the positive deficit
of the minimum is at most the sum of the deficits. Thus one can
select, for example, $[j,j+w)$ with $j$ any integer chosen from
the digits and date. On a partition of a fixed compact interval
into $O(1/w)$ cells of length at most $w$, the sum of
the deficits over all cells is $o(1/\sqrt d)$ per date. One
can also use one interval per residue and date, then sum the
losses over the dates and divide by $\sqrt d$, at cost $o(w)$.

The starting cut and interval rules may be chosen from the past
at a stopping time, provided the bits used from there are fresh
and the bounds hold. Apply (1) given that history. This estimates
later observations. It gives no distribution for the starting
cut itself or common event for paths using identical future bits.
The value of $p$ remains undetermined.

One may even condition on reaching level $k>d$ before killing,
with the same immediate selection rule. By L14124, proof §8, the
chance from level $d$ is $d/k$. At date $t$ on $C_t$ it is one
if the level was already reached, and otherwise $d/k$. Every
event defining $M_{A,t,z}(I)$ is known by then. Conditioning
can only increase its mass. This does not allow choosing the
starting cut in retrospect.

Each residue may also have its own width $w_z\in[d^{-B},1]$.
Dividing each deficit by $w_z$ gives total $o(1/\sqrt d)$.
Indeed partition each interval into at most $2w_z d^B$ disjoint
pieces of length at most $d^{-B}$ and apply (1) at that width.

## Related work

[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]] compares visitor fractions on available prefixes.
[[theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_index|L14126]] keeps the last steps to one in an expected measure
over a band of dates. Their absolute errors need not be small
on an interval of vanishing width. Here a single predicted
date can be tested before paying for the replacement errors.
Only the lower direction is used. The ordinary short interval
input in the proof's §§2 to 4 concerns invariant labels and
allows every fixed inverse power of the logarithm as relative
width.

## Standing

Paper proof at author standing on the stated inputs.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] supplies the ordinary component densities.
The short interval proof uses the rotation bound from [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
the residue comparison of [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] and the projection in [[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|L13861]].
The reflected comparison uses [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]],
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]], [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]], [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]] and [[theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_index|L14126]].
The real smoothing estimate uses [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].

## How to verify

Check the overshoot and the two frequency ranges in §§2 to 4.
In §§5 to 8 check which tests require a leading bin and which
use the full first count. In §§9 and 10 keep the real interval
fixed when summing over counts after fixing the ternary suffix.
No numerical enumeration is needed.

## Roadmap

- [x] [[theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams/_index|L14128 bounds the absolute error]]
  on the same interval scale, including actual cuts omitted by the
  prediction. It allows a separate supremum over starts for each
  residue. Since $ud<t\le vd$, the errors $o(w/\sqrt t)$ and
  $o(w/\sqrt d)$ are equivalent.
