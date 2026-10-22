---
name: theory/g2_divergence/L886_mechanical_power_renewal_height
desc: |
  A long near-critical mechanical power cannot contain a bounded-lift
  replacement square, of any new period, in a sufficiently short
  two-sided halo. Mechanical one-copy replacements are excluded too.
  This prices local event renewal; it supplies no divergent-orbit inventory.
tags: []
sources: []
id: L886
statement: |
  Let T be the positive shortcut Collatz map, and write
  F_v(z)=(3^N*z+c_v)/2^B for a binary word v of length B>=1
  and weight N. Fix an integer C>=1. (a) If z actually follows
  v^2 and its integer lift q=((2^B-3^N)*z-c_v)/2^(2B)
  satisfies |q|<=C, then z<1440*(C+1)*B^14*2^B. If v is a
  cyclic rotation of the canonical mechanical word with ones at
  floor(jB/N), 0<=j<N, N>=1, and z actually follows one copy
  with |((2^B-3^N)*z-c_v)/2^B|<=C, then
  z<2160*(C+1)*B^15. Zero lifts are allowed in both assertions.
  (b) Let A>=36, 1<=K<=A, r>=3 and H>=0 be integers with
  2^(A-2)<=3^K<=2^(A+2). Suppose a positive orbit has, starting
  at time b>=H, the actual prefix w(A,K)^r, where w is the
  canonical mechanical word, and the old lift
  y=((2^A-3^K)*T^b(n)-c_w)/2^(rA) is nonzero. Set
  E=floor(A/2)-9-2H. If E>=0 and
  2^E>=2160*(C+1)*(3*(A+H))^15, then the time interval
  [b-H,b+rA+H] contains neither an actual square v^2 of any
  positive period B with |q|<=C, nor an actual one-copy cyclic
  mechanical word of positive weight with lift of absolute value
  at most C. Contains means that both the start and the endpoint
  of the new event lie in this interval. No bound on the old lift
  is needed. For each fixed C, the exclusion therefore holds for
  all sufficiently large A, uniformly over r>=3 and 0<=H<=A/8.
  This is a local-replacement exclusion, not exclusion of the old
  power, a divergent orbit, or either branch of global CARRY.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-21T02:20:58Z
updated: 2026-10-21T02:20:58Z
---

# theory/g2_divergence/L886_mechanical_power_renewal_height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L886_mechanical_power_renewal_height/_proof|_proof]]: Two-sided conductor separation bounds the height of a small-lift
square. Mechanical prefix balance keeps a long old power high,
and an exponential comparison excludes every contained replacement.

[[theory/g2_divergence/L886_mechanical_power_renewal_height/evidence/_index|evidence/]]: Exact finite controls for the two-sided conductor gap, square and
rotated-mechanical return heights, the halo estimate, and a complete
contained-square census on one explicit positive orbit segment.

***

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/_index|physical-event
renewal route]] asks whether an actual long mechanical power can supply
a different event in a short conductor window without losing its lift
bound. This claim rules out extracting that event from the old block
and a short surrounding segment, even when the replacement period grows.
It does not assume that the replacement has the old period or conductor.

The canonical word is read before each shortcut step. Its bits are
`ceil((i+1)K/A)-ceil(iK/A)`. The old event is canonical; the one-copy
replacement may be any cyclic rotation. The replacement square may use
any binary word, including an all-zero word. Containment includes the
endpoint, so a square of period `B` consumes `2B` steps of the interval.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
two-sided effective irrationality measure]] used to keep every nonzero
conductor within a polynomial factor of its larger exponential term.
Its tier-1 warrant covers the derivation from Rhin's published
Proposition, not the proof of that published input. The affine and
mechanical-word calculations are given in [_proof.md](_proof.md).

**Standing.** Author-recorded by Plasma AI, tier 0. The proof is uniform
in the old repetition count. Its finite controls test actual branch
guards, both conductor signs, zero-weight and zero-lift boundaries,
mechanical rotations, and one complete contained-square census. They
are not a divergent test orbit or evidence of cofinal event supply.

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L886_mechanical_power_renewal_height/evidence/main.py`
and read the proof. The evidence page gives its finite scope.

## Roadmap

The stated local exclusion is proved at author standing. A proposed
bounded-lift renewal on one fixed orbit must reach beyond this local
interval or use a different consumer. The original DEEP inventory,
nonlocal renewal and literal long-address floor remain open in the
linked research. No standing of L528 changes.
