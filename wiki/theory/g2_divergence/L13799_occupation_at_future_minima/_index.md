---
name: theory/g2_divergence/L13799_occupation_at_future_minima
desc: |
  The number of distinct images after a sufficiently long
  multiple of the input length has exponent below 0.9083.
  The same bound controls all cycles together and visits
  on a segment of distinct states.
tags: []
sources: []
id: L13799
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on the positive integers. Put
  f=(1/2)log_2(2307770049/625000000), a=log_3(41/25)
  and gamma=24(f-a)/13 < 0.9083. For every s>gamma
  there are positive integers C,M such that for every
  integer m>=M, at most 2^(s m) distinct images occur
  after Cm steps on the integers from 1 through 2^m.
  For every V>=1 the number of terms at most V on any
  finite segment of pairwise distinct states is O_s(V^s).
  The latter bound also holds for the number of integers
  at most V on all positive cycles together, even with
  one forward ray from each escaping component adjoined.
  On either set the sum of x^(-10/11) is bounded by an
  absolute constant. The constants are ineffective.
  Use the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13630]
created: 2026-12-12T14:08:14Z
updated: 2026-12-12T14:30:46Z
---

# theory/g2_divergence/L13799_occupation_at_future_minima

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13799_occupation_at_future_minima/_proof|_proof]]: Observe short parity blocks near future minima. A
  second datum determined by each block controls the
  effect of excursions between observations.

[[theory/g2_divergence/L13799_occupation_at_future_minima/evidence/_index|evidence/]]: Check the order twelve spectral bound and the two
  inequalities for its use on growing profiles.

***

**On all positive cycles together the sum of $x^{-10/11}$
is bounded by an absolute constant.** The proof counts
distinct images of a whole interval, including starts
that may never cycle.

## Statement

Take $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Use binary logarithms unless indicated. Put
$$
 f=\tfrac12\log(2307770049/625000000),\qquad
 a=\log_3(41/25),\qquad
 \gamma=\tfrac{24}{13}(f-a)<0.9083.
$$

For every $s>\gamma$ there are positive integers $C,M$
such that for every integer $m\ge M$,
$$
              \#\{T^{Cm}x:1\le x\le 2^m\}\le 2^{sm}.
$$
Consequently for every $V\ge1$ there are $O_s(V^s)$
terms at most $V$ in each of the following sets.

- Any finite segment of pairwise distinct states.
- All positive cycle points together with any choice
  of one forward ray from each escaping component.

Here two starts belong to one component if their orbits
meet at arbitrary time offsets. An escaping orbit tends
to infinity. The sum of $x^{-10/11}$ over either set is
bounded by an absolute constant. The bounds are ineffective.

## Comparison

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
gives exponent $0.9219$ for a segment of distinct states.
Here the intervals used in the count can have arbitrarily
long intervening gaps on the scale of the input length.
The proof retains a rounded increase in the normalized
state in addition to its residue, at no cost in the number
of symbols. This comparison concerns the occupation and
spectral estimates in the ledger and theory.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** Parts (b) and (c) of
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
turn one integer vector inequality into a bound on a moment
of the binary correlations. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is applied at infinity, two and three to differences of
normalized states.

**Scope.** The estimate allows additional cycles and
escaping orbits. It counts image points without giving
a bound on the number of starts per image.

## How to verify

Run the spectral check. In the separation argument check the
cost of deleting a coordinate, including when some observed
coordinates have already been removed. Then check the weight
omitted by each projection and the sign of the coefficient
of the increase in height.

## Roadmap

- [x] Bound the image exponent using future minima.
- [x] Sum over all cycles at once.
- [ ] Independent adversarial verification for tier 1.
