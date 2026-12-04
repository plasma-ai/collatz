---
name: theory/g0_cycles/L368_locked_block_exclusion
desc: |
  L368 (locked-block exclusion): for every j >= 1 no cycle of the
  Syracuse map has all its odd points in one dyadic block
  B_j = [2^j, 2^{j+1}) -- unconditional, uniform in j and in cycle
  length; the only single-block cycle is {1} in B_0. Theorem Lambda
  (aperiodic backchain forbids genuine orbits), Theorem E (lock =
  death, one attracting cycle), Theorem S (trichotomy is a
  dichotomy); twin inventory exactly {1} and {5, 7}. Lock frontier
  j = 17-20/23 exact, 24 interval, 25 negative. Proved; map: Syr.
tags: []
sources: []
id: L368
statement: |
  Let Syr(x) = (3x+1)/2^{v2(3x+1)} be the Syracuse map on odd
  positive integers and B_j = [2^j, 2^{j+1}) the dyadic blocks.
  (i) Unconditional single-block exclusion: for every j >= 1, Syr
  has no periodic orbit all of whose points lie in B_j; the only
  single-block cycle is the fixed point {1} in B_0. No lockedness
  hypothesis, no verification floor, no rotation-theory import --
  uniform in j and in cycle length. (ii) Stronger real form: for
  j >= 2 every genuine periodic orbit of the block circle map f_j is
  Christoffel-coded with points x_r = rho_r/D, D = 2^{q+t} - 3^q >=
  5, so no genuine periodic orbit of f_j contains an integer.
  (iii) Theorem Lambda: if the gamma-backchain of f_j is infinite
  and aperiodic, f_j has no genuine periodic orbit; case (iii)
  forces an irrational rotation number. (iv) Theorem E (lock =
  death): if the backchain dies at depth kd, f_j has exactly one
  genuine periodic orbit; it is attracting, of period q = kd + 2,
  and visits each arc of the cut partition exactly once.
  (v) Theorem S: gamma is never f_j-periodic -- the seam-degenerate
  case is empty, so every block j >= 2 is exactly one of DEATH
  (locked, with its unique attracting cycle) or FREE (cycle-free).
  (vi) Twin rigidity: the only in-block cycles of the 3n-1 twin are
  {1} in B_0 and {5, 7} in B_2, at determinant -1. (vii) Lock
  frontier of record: j = 17 (q = 314,323), j = 18 (q =
  1,568,444), j = 19 (q = 739,597), j = 20 (q = 3,894,297), j = 23
  (q = 1,867,829) at exact-integer grade (the grade certifies the
  cycle half; death is interval grade), j = 24 at interval grade
  (q = 72,788,200; zero letter mismatches), j = 25 an honest
  negative (no backchain death within 2.5e8 steps); j = 21/22
  exact upgrades are not credited. [map: Syr]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:20:00Z
updated: 2026-12-04T02:53:16Z
---

# theory/g0_cycles/L368_locked_block_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L368_locked_block_exclusion/_proof|_proof]]: The complete proof of L368: letter forcing and the integer
sandwich, the finite rank-rotation lemma replacing the Poincare
step, all-rotation coprimality by transport + adjacent swap, the
mod-8 Catalan endgame, the twin autopsy; then the block circle
map -- the inverse-collapse lift, Theorem Lambda by crossing
parity, Theorem E (lock = death), Theorem S (dichotomy), and the
lock frontier's grade semantics.

[[theory/g0_cycles/L368_locked_block_exclusion/evidence/_index|evidence/]]: Machine evidence for L368, exact arithmetic throughout: letter
forcing and the integer sandwich exhaustively both signs, the
word combinatorics with all-rotation coprimality and the twin
loophole exactly located, the Catalan endgame, direct in-block
inventories, the circle-map lemma stack, the lock census at the
death blocks j = 2..13, and frontier corroboration at the
recorded exact-grade lock parameters (quick ~ 5 s; full ~ 2-6
min).

***

**Significance.** Every nontrivial Syracuse cycle must visit at least two
binades: the one-block cycle class is empty, at every block at once, with
no conditionality of any kind. The proof mechanism is the reason this
matters beyond the statement: a hypothetical in-block orbit is a finite
periodic set on which the two branch images are order-separated (the +1's
quarter-shift gap, integer margins at integer points), so the orbit
*self-certifies* its own rank rotation and Christoffel coding by a finite
counting argument -- the block map's rotation number never enters. The
classical Poincare import that gated the conditional predecessor of this
statement is not repaired; it is eliminated. Downstream, the coding fixes
the 2-3-adic ledger (gcd(rho, D) = 1 at every rotation), and the two
smallnesses are jointly unsatisfiable except at |D| = 1, which dies mod 8
on the +1 branch. The companion circle-map theorems settle the lock
trichotomy: lock = death with a unique attracting genuine cycle (Theorem
E), the seam-degenerate case is empty (Theorem S), and a free backchain
forbids genuine cycles outright with irrational rotation number (Theorem
Lambda). Consequences priced elsewhere in the corpus: the escape branch of
per-block dwell caps is empty at every block, and "no integer cycle point"
hypotheses on locked-block corollaries are discharged j-uniformly. On the
twin side, the rigidity inventory (vi) settles the in-block cycle question
left open on the twin dwell cap
[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413]]: it empties L413(c)'s
eventually-periodic alternative for every j >= 3 (the twin cap holds per
run outright there), collapses L413(d)'s in-block twin cycle sparsity bound
to zero, and certifies {5, 7} at j = 2 as the complete exception list the
dwell-cap pair's consumers must name.

**Scope fence.** Nothing here touches cycles meeting two or more binades -- the
residual class of the cycle face (see the
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/_index|multi_block_cycles]]
door). The in-block class has ~0.58q falling runs, the complementary geometry to
the few-descent-runs classes handled by the Hercher-side instruments (L119,
L183); neither statement consumes the other.

**How to verify.** Re-run
[[theory/g0_cycles/L368_locked_block_exclusion/evidence/_index|evidence/]]
(`main.py --quick` ~ 5 s; full ~ 2-6 min): letter forcing and the integer
sandwich exhaustively at small blocks both signs, the word combinatorics
and all-rotation coprimality with the twin loophole exactly located, the
Catalan endgame both branches, direct in-block inventories, the circle-map
lemma stack exact at j = 2..24, the lock census at the certified death
blocks j = 2..13 (backchain death, arc structure, the genuine cycle
rebuilt independently from the Christoffel word, the alternating zero
census), and frontier corroboration at the recorded exact-grade lock
parameters. Then read [_proof.md](_proof.md), which is self-contained: the
integer exclusion needs only secs 2-5 (sec 6 the twin); Lambda/E/S need only
the map facts re-proved in sec 7.

**Standing.** Proved, with the proof re-derived from scratch in
[_proof.md](_proof.md) and every machine leg re-runnable in `evidence/`. The
lock frontier rows are bookkeeping of record, not premises: the exclusion
theorem is uniform in j and consumes no lock certificate. The frontier grades
are kept honest -- "exact" certifies the locked cycle's Christoffel system
exactly; the death half of those locks is interval grade; j = 21/22 exact
upgrades were run but never credited (progress lines only, no PASS record), and
they stay uncredited here; j = 25 is a negative (no death found within the
recorded cap), not a claim either way. Re-running the deepest frontier
certificates step-for-step requires compiled big-integer arithmetic (the
record's route); the evidence here re-derives every lock through j = 13 exactly
and corroborates the deep frontier at the recorded parameters (gcd(p, q) = 1 and
D positive, the letter sum, and in-blockness with matching letters at x_0 and
sixteen sampled rotations; no step-by-step closure). Author-recorded (tier 0):
no independent verification record (paths, date, scope, verdict) is retained
under `evidence/verify/`; the standing rests on the proof and evidence named
here. The death depth kd of item (iv) and the recorded frontier index k* of
[_proof.md](_proof.md) sec 12 differ by one: k* = kd + 1, so the period is
q = kd + 2 = k* + 1 (the convention of the evidence's lock table).

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the exclusion front: the unconditional,
j-uniform emptiness of the one-block cycle class -- the elementary
exclusion that widens the front beyond the W92* crown]].

## Roadmap

- [x] Single-block exclusion proved unconditional, uniform in j and in cycle
  length -- the Poincare import eliminated, not repaired.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths and date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [x] Lock trichotomy settled as a dichotomy (Theorems Lambda, E, S);
  twin inventory exactly {1} and {5, 7}.
- [x] Lock frontier recorded at honest grades: j = 17-20/23 exact, j = 24
  interval, j = 25 an honest negative; j = 21/22 uncredited pending a
  PASS record.
- [ ] Extend the rank-rotation mechanism past one binade -- the
  three-letter/interval-exchange question:
  [[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/_index|multi_block_cycles]].
- [ ] Credit, upgrade, and extend the lock certification frontier:
  [[research/g0_cycles/locked_block_exclusion_l368/doors/lock_frontier/_index|lock_frontier]].
- [ ] Kernel-formalize the proof's planks (dormant):
  [[research/g0_cycles/locked_block_exclusion_l368/doors/lean_planks/_index|lean_planks]].
- [ ] Neither this page nor the proof names Knight 2026 or L375. Proposition
  S7 of the proof, gcd(rho(w),|D|)=1 for every rotation of the Christoffel
  word, is the coprimality that L375(i) states. Its argument compares two
  rotations that differ by one adjacent swap, which is the mechanism that
  [[../library/knight_2026_high_cycles/theorem_5_4|the Knight 2026 source card records for the proof of Knight's Theorem 5.4, that no high cycle consists of integers; the proof was read there and not verified]].
  A prior-art paragraph that states the relation to both, as L375 and L2636
  carry for Knight, would close this.

**Next:**

1. The multi-block door's open question -- does a three-letter analog
   of the adjacent-swap/smooth-difference module exist? Any success bites
   directly into the residual class from the opposite side to the
   Hercher-side instruments.
2. Credit j = 21/22 at the lock frontier: parameters are recorded, only
   a fresh certified cycle-half run is missing -- the cheapest frontier
   move.
3. The afternoon-sized Lean planks (rotation-transport identity, mod-8
   closure) before the rank-rotation counting lemma, the plank that
   would certify the proof's novel step.

**Reported on item 1.** *Report, not derived here.* A computation
that is not in the repository, and was not rerun here, reports that
the conclusion of Proposition S7 of the [proof page](_proof.md),
`gcd(rho(w), D) = 1`, fails on the words of
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation|the three-band class, where a cycle in three adjacent dyadic bands has the exponents `e_i = c_i + b_i - b_(i+1)`]]:
of 1,719,116 such words with `K <= 12`, 125,565 have
`gcd(rho(e), D) > 1` and none has D dividing `rho(e)`. The first
failure is at `(K, t) = (7, 5)`, where `e = (2,1,3,1,1,1,3)`,
`D = 1909 = 23 * 83` and `rho(e) = 6509 = 23 * 283`; this one example
can be checked by hand. S7 itself, for the rotations of the
Christoffel word, is not touched, and no second reader has read the
computation.

## Research

Approaches and exploratory work concerning L368 are collected in
[[research/g0_cycles/locked_block_exclusion_l368/_index|its research collection]].
