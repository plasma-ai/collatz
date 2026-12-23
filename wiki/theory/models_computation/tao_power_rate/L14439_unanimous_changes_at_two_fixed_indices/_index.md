---
name: theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices
desc: |
  For any nonconstant invariant binary label, the change from
  x to 6x+1 has each sign throughout a long progression at
  infinitely many levels for almost every common multiplier.
  Two fixed adjacent powers of three give the comparison.
  The progression can vary with the level and multiplier.
tags: []
sources: []
id: L14439
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let f be
  a nonconstant {0,1}-valued label with f(Tx)=f(x). From any
  sufficiently large real s iterate h=floor(s/2),
  L=ceil(sqrt(h ln s)), j=floor(h/2)-L, s'=s+h-j log_2 3.
  Use the same t in [1,2) throughout. At each s put
  y=floor(2^s t), R=floor(2^(s^0.49)), Delta=floor(sqrt(s)/(ln s)^2).
  For each multiple q of Delta in [L/3,2L] set b=2q+6.
  Take the first R integers z>=floor(y/3^b) in increasing
  order with Y=512*8^(q+1) z-19 divisible by 9, and put
  x=(Y-1)/4, so x=2 mod 9. For Lebesgue almost every t, for each
  sign e in {-1,1} infinitely many levels admit a q with
  f(6x+1)-f(x)=e at all R positions. This difference equals
  g_3(Y/9)-g_2(Y/9) with g_i(m)=f(3^i m-1). The same conclusions
  hold for the indicator of reaching one after changing T(5)
  alone to 6.
  Separately, for any invariant binary label under T, take v
  affine with integer coefficients and slope odd or twice odd
  on a uniform interval of at least 2^K consecutive integers,
  K a positive integer, with v positive throughout. For any
  m distinct integer shifts in [0,E] including zero, the chance
  that the shifted labels are not all equal is at most an
  absolute constant times sqrt(ln(2+E) ln(2m)/K).
  [map: positive shortcut T and a change at five]
status: proved
tier: 0
depends_on: [L13782, L14130, L14133, L14135]
created: 2026-12-23T03:07:35Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_proof|_proof]]: Contract the square roots of the offsets and sort by odd
count. Two translated negative cycles turn the count gap
between successive levels into a fixed pair of indices.
The probability of any error on the selected progression
is summable over levels.

***

**Both signs of the change from $x$ to $6x+1$ recur on
whole progressions.** The comparison uses the same two
indices at every position and every level.

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
Fix a nonconstant $f$ with values in $\{0,1\}$ satisfying
$f(Tx)=f(x)$. Write $\theta=\log_2 3$. From any sufficiently
large real $s_0$ generate levels by the rule
$$
 h=\lfloor s/2\rfloor,\qquad L=\lceil\sqrt{h\ln s}\rceil,\qquad
 j=\lfloor h/2\rfloor-L,\qquad s'=s+h-\theta j ,
$$
where $s'$ denotes the next level. Use the same $t\in[1,2)$
at all levels. At level $s$ put
$$
 y=\lfloor2^s t\rfloor,\qquad R=\lfloor2^{s^{0.49}}\rfloor,\qquad
 \Delta=\left\lfloor\frac{\sqrt s}{(\ln s)^2}\right\rfloor .
$$
For each multiple $q$ of $\Delta$ in $[L/3,2L]$ set $b=2q+6$.
Take the first $R$ integers $z\ge\lfloor y/3^b\rfloor$ in
increasing order satisfying
$$
 Y=512\cdot8^{q+1}z-19\equiv0\pmod9,\qquad x=(Y-1)/4 .
$$
The $z$ form a progression of step nine and $x\equiv2\bmod9$.
For Lebesgue almost every $t$, for each $e\in\{-1,1\}$ there
are infinitely many levels with some $q$ for which
$$
 f(6x+1)-f(x)=g_3(Y/9)-g_2(Y/9)=e
             \quad\text{at all }R\text{ positions},             \tag{1}
$$
where $g_i(m)=f(3^i m-1)$. This conclusion also holds for the
indicator of reaching one under the map obtained by sending
$5$ to $6$ and leaving all other arrows unchanged.

**Simultaneous comparison.** For any invariant binary label
under $T$, take $v$ affine with integer coefficients and slope
odd or twice odd in a variable uniform on an interval of at
least $2^K$ consecutive integers, $K$ a positive integer.
Assume $v$ is positive throughout. For any set $A$ of $m$
distinct integers in $[0,E]$ including zero, uniformly in these data,
$$
 \Pr\bigl(\exists a\in A,\ f(v+a)\ne f(v)\bigr)
       \ll \sqrt{\frac{\ln(2+E)\ln(2m)}K}.                      \tag{2}
$$
The implied constant is absolute.

## What it says

The grid has $O((\ln s)^{5/2})$ choices. The [proof](_proof.md)
selects one using only the first $h$ parities at the next level.
The change between the two levels then agrees with every
comparison on the selected progression at all sufficiently
late levels, almost surely. The logarithm of the number of
shifts in (2) allows this simultaneous conclusion.

## What it does not give

The integer starts and the selected grid point can vary.
The exceptional null set can depend on the label and the
initial level. No upper bound here forbids either sign for
the indicator of reaching one. Changing the arrow at five
exhibits the same recurrence in the presence of a second cycle.

## What was on file and what is new

The [proof](_proof.md) adapts the contraction and ordering by
odd count in
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804, proof of (4)]].
Counting only the specified shifts gives the two logarithms in (2).
[[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_index|L14141]]
samples a mark at fixed geometric ratios.
[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_index|L14216]]
averages marks of $6x+1$ partners for starts sharing a left site.
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
treats one fixed affine pair, and
[[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_index|L14366]]
counts opposite changes at neighbors by reciprocal weight.
Here a common real parameter gives unanimous changes at fixed
indices on growing progressions.

**The search behind "new".** On 2026-12-23 the comparison covered
the ledger, theory, research and library pages for simultaneous
shifts, count offsets, geometric sampling, directed changes,
$f(6x+1)$, $3^i y-1$ and $512u-19$. No outside literature
search was made.

## Standing

Proved, tier 0. The argument comes from working notes on
comparisons at powers of three. Two Astra readers separate
from the writer and the card's author checked the simultaneous
bound, the arithmetic identities and the transfer between
levels. The card's author derived (1), (2) and the example
from the following tier 0 inputs, read as stated without
rederiving their proofs. No verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failures of agreement in site and adjusted odd count.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive densities for both invariant classes.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the first-hit law for $\{1,5\}$, and
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at zero prescribed ternary digits supplies positive lower
densities for visitors to $5$ and $85$ in the example.

## How to verify

Check the number of free parameter bits after fixing a low
residue for each slope. Verify the translations about $-5$
and $-1$ and the divisibility by nine after rounding.
Charge the rounding error once per level. The proof needs
no finite search.

## Roadmap

For the indicator of reaching one under $T$, it would suffice
to show that on a set of parameters of positive measure only
finitely many levels admit a unanimous change of one prescribed
sign. Indeed any miss would make that invariant label nonconstant.
The argument supplies no such upper bound.
