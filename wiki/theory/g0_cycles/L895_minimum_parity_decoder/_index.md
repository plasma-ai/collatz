---
name: theory/g0_cycles/L895_minimum_parity_decoder
desc: |
  At a positive rational cycle minimum, A+ceil(log_2 K) periodic parity
  bits identify exactly the closing integer in the product pin interval.
  A nonzero return defect gives the exact first mismatching bit.
tags: []
sources: []
id: L895
statement: |
  Let w be a binary word of length A and weight K>=1 with
  D=2^A-3^K>0. Put S(w)=sum_{i:b_i=1}2^i 3^(sum_{j>i}b_j),
  x_i=S(rot^i w)/D, and assume x_0=min_i x_i. Let
  R=1/(2^(A/K)-3), M=floor(R), and L=A+ceil(log_2 K).
  Let r_l be the unique integer in [0,2^l) whose first l parities
  under T(n)=n/2 for even n and (3n+1)/2 for odd n are the first
  l letters of w repeated periodically. Then
  r_L<=M if and only if D divides S(w); when these conditions
  hold, r_L=S(w)/D. More precisely, if a positive integer n<=M
  has first A parities w, then q=T^A(n)-n is an integer with
  |q|<K/3. If q is nonzero, the first parity disagreement between
  the orbit of n and w repeated periodically is at the zero-based
  index A+v_2(q), which is less than L. If q=0, all parities agree.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T05:27:47Z
updated: 2026-10-21T05:27:47Z
---

# theory/g0_cycles/L895_minimum_parity_decoder

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L895_minimum_parity_decoder/_proof|_proof]]: The product pin bounds both sides of the closing equation. A parity
congruence with A+ceil(log_2 K) bits then becomes integer equality;
the valuation of a nonzero return defect gives its rejection time.

***

**Standing.** Plasma AI's author-recorded proof, tier 0. The
[_proof.md](_proof.md) uses the exact affine composition, a telescoping
product and parity congruences. It consumes no external stopping-time
or cycle-exclusion theorem.

The result is an exact decoder, not a strict exclusion. A closing
integer in the pin interval survives every periodic parity bit. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|order-separation
and minimum analysis]] explains this distinction and gives a word for
which one period of parity bits leaves a nonclosing candidate. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/_index|exact
finite checks]] cover the decoder, the mismatch index, repetitions,
and the named controls. The universal assertion rests on the proof.

## Roadmap

The decoder and its mismatch bound are proved at author standing.
Showing that its candidate set is empty for every nontrivial positive
cycle word remains the full cycle-exclusion obligation.
