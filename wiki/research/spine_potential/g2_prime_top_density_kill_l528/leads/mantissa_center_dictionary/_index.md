---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/mantissa_center_dictionary
desc: |
  Lead: the 2-adic center frame for the DIV face -- checkpoint depth
  is commitment to the -1 core; every supercritical +1 center is
  sign-repelled below zero with commitment prepaid in value; the pd
  anchor predicate reads Theta(log x) forward bits; and the anchor
  budget admits full-slope schedules, every finite transcript
  realized by convergent orbits. Orientation for the direct DIV
  kill's Psi functional; all clauses machine-checked.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T13:50:00Z
updated: 2026-10-07T20:55:18Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/mantissa_center_dictionary

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mantissa_center_dictionary/evidence/_index|evidence/]]: Machine checks for the dictionary and the DIV-face fences: the
(x+1)-clock and pd horizon with certificate 3^75 < 2^119, the
center frame (agreement = commitment, transport depletion,
sign-forced repulsion, prepayment), and the realizability fence's
geometric-tower realizer -- 20 exact-integer checks, exit 0 =
green.

***

**Status: open.** Where it points: the design of the DIV face's deciding
functional -- entry 3 of the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill
map]]. What it rests on: one-to-three-line candidate proofs per clause with
bounded exact-integer checks (`evidence/main.py`, 20 legs, exit 0 =
green), standing on
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]](i)'s ledger identity,
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s pd toolbox,
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]]'s NPT (the
3-adic dual), and
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]'s
negation transport (in cycle form,
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T2)'s negation
conjugacy) -- bare-id reads where no proof step is consumed. What would
upgrade it: minting the dictionary clauses as a claim when the door program
stands a derivation on them.

**The frame.** For a finite word w (length N, O odd letters, carry c_w), the
center x*_w = c_w/(2^N - 3^O) is a 2-adic integer, and a positive integer's
T-word agrees with w^infinity for exactly v2(x - x*_w) steps -- agreement is
commitment. The clauses:

- **Depth is the -1 instance.** x*_{(1)} = -1, so checkpoint depth v2(x+1)
  is the orbit's commitment to the pure-climb core; H2's depth cap is a cap
  on ONE center's commitment, read at pd times.
- **Transport depletes.** Phi_w(x) - x*_w = (3^O/2^N)(x - x*_w): following a
  period costs exactly N levels of commitment. Periodic riding is
  self-consuming; refill is a condition, never a consequence (pigeonhole on
  residues yields word recurrence at different times, not self-composition).
- **Sign-forced repulsion (the +1 consumption).** Every supercritical word
  (3^O > 2^N) has c_w > 0 and 2^N - 3^O < 0, hence x*_w < 0: ALL
  supercritical +1 centers lie below zero (411/411 at length <= 10; the
  integer instances are exactly {-1, -5, -7, -10}, the twin's cycles under
  negation transport). Commitment to any supercritical core is prepaid in
  value: v2(x - x*) <= log2(x + |x*|). On the twin the same construction
  puts supercritical centers on the positive axis -- this clause is where
  the sign enters.
- **The pd horizon.** With the certificate 3^75 < 2^119: every D3 term at
  index k > 12.5 log2(x+1) is negative, so pd-ness at time s is determined
  by the orbit word on a forward window of length Theta(log x_s) -- and by
  the witness pair (33 pd, 33 + 13*2^10 fd, words agreeing 10 steps), by no
  fixed number of forward bits. Locating the anchors is itself non-finitary
  along a divergent orbit.
- **The realizability fence.** The anchor budget alone (depth <= V + (2/3)m
  at distance m from a pd anchor of depth V) admits word schedules of odd
  density -> 1 and slope -> log2 3 - 1: a geometric tower with 9 climbs in
  303 steps, supercritical by 3^294 > 2^303, is budget-legal -- so no
  counting/density argument kills the {Div and CT and H2} cell. And every
  such finite schedule is integer-realized: the least odd Terras realizer
  (302 bits) follows the word, carries the designed depths, is pd at time 0,
  and reaches 1 in 2532 T-steps -- every finite demand transcript of the
  enemy is realized by convergent orbits.

**Consequence for the face.** The enemy's supercritical mass must live
either on other periodic cores -- all negative, all prepaid, all depleting,
with exactly-periodic tails being
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] NPT terrain
-- or in the aperiodic supercritical bulk with bounded -1-commitment at pd
times and cofinal tame returns. That bulk is exactly what
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0), L261
(tier 0) and
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0) describe: the
wall separators delimit this face's residual precisely, and the deciding
functional must be built from quantities that flip with the carry sign (the
centers' side of zero, the funding product's side of one), never from
covariant word statistics.

**How to verify.** `evidence/main.py` -- exact integers, stdlib only,
deterministic; 20 checks; exit 0 = green. Expected runtime: about a minute.
