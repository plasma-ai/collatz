---
name: theory/spine_potential/L315_reaching_one_iff_kills
desc: |
  L315 (reaching-one iff): the charter conjecture is equivalent to
  the conjunction of the three kills -- G0 (no nontrivial T-cycles,
  L526), G1 (tower kill, L527), and G2' (top-density kill, L528).
  The program's three-front decomposition as one claim; the
  equivalence is kernel-proved (`Collatz.L315.claim`; author-recorded
  at tier 0, no fidelity audit retained) while all four component
  targets stay open. Proved; map: C/T.
tags: []
sources: []
id: L315
statement: |
  Every positive C-orbit reaches 1 if and only if all three kills
  hold: (G0) every positive T-periodic point is 1 or 2 (the L526
  statement); (G1) no divergent positive T-orbit has its checkpoint
  depths tending to infinity along pd times (the L527 statement);
  and (G2') no divergent positive T-orbit has a bounded-depth pd
  subsequence (the L528 statement). [map: C/T]
status: proved
tier: 0
lean: Collatz.L315.claim
depends_on: [L526, L527, L528, L529, L25]
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L315_reaching_one_iff_kills

[[theory/spine_potential/_index|..]]

***

**Significance.** This is the program's mission decomposition stated as a
single claim: the charter conjecture (Core's `CollatzConjectureC`) is
equivalent to killing the three ways it could fail -- a nontrivial cycle
([[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]), a divergent
orbit realizing the tower horn
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]), or a divergent orbit
realizing the top-density horn
([[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]). The
Lean statement is literally the iff between `CollatzConjectureC` and the
conjunction of the three sibling statement shells, so proving the three
kills -- or refuting one -- moves the target itself.

**Route to a proof.** The forward direction is elementary: if every
C-orbit reaches 1, the
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] bridges carry
reaching-1 to the T-side, where the orbit is trapped in the trivial cycle
{1, 2} -- killing nontrivial cycles and divergence at once (the horn kills
follow since divergence has no witness at all). The backward direction is
an orbit pigeonhole: an orbit that does not tend to infinity repeats a
value, hence contains a periodic point; by G0 that point is 1 or 2, so the
orbit reaches 1, and G1 + G2' exhaust divergence because the horns
partition classically (H1 is literally not-H2; the partition is
kernel-proved as `Collatz.L527.h1_iff_not_h2`) -- the divergence
notion they exhaust is
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529's shared
no-divergent-orbit shell, which the kernel assembly consumes as the
face the two horn kills conjoin to]]. The full assembly is
kernel-proved as `Collatz.L315.claim` in this claim's proof module: the
two orbit atoms it needs (the cycle through 1; the orbit pigeonhole
dichotomy) live in the claim's namespace, and no amortization apparatus
is consumed -- the equivalence layer is anchor-free.

**Standing.** Proved, and author-recorded at tier 0: the declaration
named in the `lean:` field, `Collatz.L315.claim`, is kernel-proved,
type-checks against its statement shell, and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
kernel statement is literally `CollatzConjectureC <-> (L526.statement /\
L527.statement /\ L528.statement)`: the equivalence between the charter
conjecture and the conjunction of the L526, L527 and L528 statement
shells. No independent whole-statement fidelity audit of that declaration
is retained in this repository, so the kernel proof does not raise the
tier, and the claim stands as author-recorded until a fidelity-audit
record and grade are filed under `evidence/verify/`. The four component
targets it relates -- the charter conjecture and the three kills -- all
remain open; the standing is the equivalence's, never theirs.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the program's three-front decomposition: the
kernel-proved equivalence binding the charter conjecture to the
chapter's three kill shells, which stay open by design]].

## Roadmap

- [x] The equivalence proved: `Collatz.L315.claim` is kernel-proved and
  passes the axiom audit.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L315.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. Until then
  the card is author-recorded at tier 0.
- [x] The assembly is anchor-free: the
  [[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] bridges
  forward, the orbit pigeonhole plus the kernel-proved horn partition
  (`Collatz.L527.h1_iff_not_h2`) backward.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/top_density_front/_index|top_density_front]]
  (G2', first by board rank) -- ways in on L528's doors.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/cycle_front/_index|cycle_front]]
  (G0) -- ways in on L526's doors.
- [ ]
  [[research/spine_potential/reaching_one_iff_kills_l315/doors/tower_front/_index|tower_front]]
  (G1) -- ways in on L527's doors.

**Next:**

1. Push the fronts in board order -- top-density, cycle, tower -- each
   through its shell's own ranked doors; proving the three kills, or
   refuting one, moves the target itself.

## Research

Approaches and exploratory work concerning L315 are collected in
[[research/spine_potential/reaching_one_iff_kills_l315/_index|its research collection]].
