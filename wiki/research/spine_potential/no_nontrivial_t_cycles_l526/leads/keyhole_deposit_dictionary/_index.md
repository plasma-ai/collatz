---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/keyhole_deposit_dictionary
desc: |
  Instrument lead (cycle face): at a word's own rung the bridge
  numerator of the periodic seed IS the deposit mod 2^E, oriented by
  c*eps (L147(c) side selection); integral cycle iff D | rho, seed
  rho/D; residue = [-3^r k] mod D, overflow k < (3/2)^r -- a
  rung-uniform deficit of ~E - 0.585 r bits. Dead as a
  corner-cell exclusion; the value is the dictionary row plus two
  fences: the D = 1 stratum is keyhole-invisible, and per-height
  ladders are identically raw LOCK (no early pruning). Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T20:57:15Z
updated: 2026-10-07T20:55:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/keyhole_deposit_dictionary

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Instrument lead, tier 0 (author-recorded), for use on the cycle
front.** Exact laws, machine-verified (16,354 oriented-deposit
instances over all 8,177 words of lengths 2-12 at both signs, with an
independent realization cross-check; exhaustive integral-cycle criterion
both directions on the same box; deterministic mutation controls fail
closed). No script behind these counts or the ones below is retained
beside this page; the figures are author-recorded. Held inputs at live
standing: L146(P3)/L147(c) (tier 0); keyhole fiber laws (tier 0, cited
as leads).

## The dictionary

Length-E word w with r >= 1 ones, deposit rho(w) (word-determined,
c-free, L146 P3), den = 2^E - 3^r, eps = sgn(den), D = |den|.

- **A1 (deposit visibility, oriented).** At the word's own rung, the
  bridge numerator of the periodic seed nu_c(w^inf) = c rho/den is
  exactly [c eps rho(w)]_{2^E}. On every EXISTING integral cycle
  L147(c) forces c eps = +1; the plus-side exclusion problem is exactly
  emptiness of the eps = +1 side -- the orientation c eps is where the
  +1 lives on this face.
- **A2 (integral-cycle criterion, zero seed freedom).** nu_c is an
  integer iff D | rho, and then x_0 = rho/D: a cycle word is exactly a
  word whose deposit is divisible by its own conductor; the seed is the
  quotient.
- **A3 (overflow law).** r(x_0) = [-3^r k] mod D with
  k = floor(rho/2^E) < (3/2)^r and x_0 = (2^E k + Xhat)/D exactly. The
  keyhole splits the deposit into a low window (E bits) and a high
  overflow (~0.585 r bits): the home-rung residue set of any
  hypothetical cycle is at most (3/2)^r twisted values out of D ~ 2^E
  -- a rung-UNIFORM deficit of ~E - 0.585 r bits at every (E,r). Every
  rotation of a nontrivial cycle above the fiber scale has k >= 1: no
  orbit point shows the innocent r = 0 at the home rung.
- **A4 (deposit stream).** Around an integral cycle the rotated
  deposits obey rho -> rho/2 (even), (3 rho + c D)/2 (odd): at
  conductor scale the map's additive constant IS the conductor,
  carrying the map's own sign.
- **Matched-conductor collapse (bookkeeping, rendering-grade).** At the
  cycle's own conductor, mu_0 := D_c x_0 = eps_c rho_n: the cycle
  seed's numerator tower is literally the 2-adic expansion of the
  deposit stream, and LOCK divisibility is the tower's denominator
  clearing (verified on the 11-step twin cycle: D_c = 139,
  rho = 2363 = 139*17, tower equality checked to height 60). A
  fixed-point/transducer rendering (cycle = synchronized loop of its
  own conductor's division automaton) is EQUIVALENT to the cycle
  equation -- rendering only.

## Honest assessment and fences

- As a corner-cell exclusion instrument this adds nothing beyond the
  known endpoint: reading the pivot mod 2^h IS the forward orbit, and
  h = E is the recorded wall's endpoint. The value is the exact
  vocabulary bridge (deposit <-> bridge-numerator/residue/lift), which
  neither the corner pages nor the keyhole pages previously spoke,
  plus the rung-uniform deficit framing.
- **No early pruning exists (identity, not evidence).** Writing
  rho = low + 2^m high, the per-height congruence
  low === -2^m high (mod D) is logically equivalent to D | rho at every
  height: if the high part is unknown from the prefix the test is
  unavailable, and if known the test is raw LOCK. Exact controls over
  24,776,696 word/height instances found zero strict early prunes
  because the algebra forces zero. Any leverage claim for per-height
  ladders or division-automaton synchrony over raw integrality is
  false.
- **The D = 1 fence (statement obligation).** Three of the four named
  twin cycles and the trivial cycle's base rung live at conductor 1 --
  inadmissible; a keyhole cycle statement quantifies over admissible
  rungs and CANNOT see the Catalan-adjacent stratum: it must close
  D = 1 by a named separate link (classical: 2^E - 3^r = +-1 has only
  the tiny solutions, cited as context) or be false-by-omission.
- The trivial cycle occupies the one fiber no ladder can split (the
  universal {0,1} collision); it is keyhole-invisible in the strongest
  sense.

## Rendering map (navigation only)

1. L147(c) (tier 0) -- the side law: the cycle conductor is a keyhole
   conductor, D | rho, x_0 = rho/D.
2. The matched-conductor collapse above (tier 0) -- tower = deposit
   stream; per-height ladder = LOCK verbatim (fence above).
3. Ladder rigidity (tier 0, cited as lead) -- the reading family
   determines the seed up to a bounded translate run.
4. Two-rung decoding at tight heights (tier 0, cited as lead) -- the
   fixed-point equation w = parity(rho(w)/D(w)) expressible in keyhole
   readings of word data.
5. GAP (open on the cycle front) -- a word-combinatorial obstruction to
   the synchronized loop STRICTLY stronger than integrality of rho/D.
   That gap is L526's open core; this map contributes rendering and the
   finite-state framing only.

## Lens

Completion pair: R-side = the overflow k (the same datum as the
classical cycle-minimum ceiling); Z_2-side = the low window; Z_3
through the conductor arm 3^r and the twist -3^r. The +1 enters as the
orientation c eps (A1) and the +c D stream constant (A4). Ghost:
consumes D | rho on the actual integer x_0 = rho/D -- LOCK divisibility
of the accumulated deposit, not a seed re-coordinatization. Twin:
breaks at c = -1 exactly through side selection -- verified on the twin
17-cycle at admissible (11,7); everything else in the face (D, rho, k
bounds) is exactly sign-blind, so an argument whose steps use only
those data transports verbatim to the twin and is pre-killed; the sign
must be spent on the orientation.
