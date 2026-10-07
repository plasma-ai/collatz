---
name: theory/g1_tower/L309_tower_forge
desc: |
  L309 (the forge, build-side): integer multi-stage checkpoint
  towers with exact clock control -- the saturated staircase at
  window-rate exactly 2/3 (Q = 0 at every hop, seed ~2^201) and the
  in-band funded staircase at stage-window density exactly 1/2
  (seed ~2^231, depths 5 -> 80 over 150 steps), release control,
  and the wall classification:
  rate 2/3 is LOCK-mortal above log2(62/41), rate 1/2 is
  engineering-limited only. Finite exhibits. Proved by
  construction, verified in vivo.
tags: []
sources: []
id: L309
statement: |
  THE FORGE (build-side; SCOPED with L308). Build-side integer
  multi-stage checkpoint towers exhibited by forward 2-adic
  planting (each demand pins bits of x_0 through the affine word
  map x_j 2^j = 3^{O_j} x_0 + b_j; the word between plants is
  dynamics-forced, so the seed cost is exactly the demand widths):
  (F1) the SATURATED STAIRCASE at window-rate exactly 2/3 with
  Q = 0 at every hop -- entry depths (5, 9, 17, 29, 49, 83) at
  times (0, 6, 18, 36, 66, 117), even-gaps e_i == -t_i (mod 3)
  (t_i the i-th entry depth), a
  202-bit member (seed budget 201 pinned bits = span 117 + final
  climb 83 + 1, exactly 1 bit per planted step); the six entries
  are consecutive pd times, entries 0..4 TIED (each tie bought by
  the next stage's plant) and the last strictly pd (the extension
  obstruction visible at the boundary), all 104 interior odd steps
  fd (tail-loud), every hop Phi-positive, checkpoint rate exactly
  2/3 (3 (83 - 5) = 2 * 117). (F2) the IN-BAND FUNDED STAIRCASE at
  stage-window density exactly 1/2 -- entry depths (5, 10, 20, 40,
  80) at times (0, 10, 30, 70, 150), stage = t_i-climb +
  t_i-even-gap, a 232-bit member (seed budget 231 = 150 + 80 + 1);
  entries strictly pd, every stage window ledger-funded by exact
  integer Phi_pd compare at checkpoint rate exactly 1/2, riding
  the cone with slack, placed inside the committed band by integer
  bracket certificates (29/17 < log2(10/3) < 30/17). (F3) RELEASE
  CONTROL: both members run past their planted horizon with no
  further conditioning -- post-horizon maximum depth 8 (F1) / 12
  (F2), descent to 1 at post-horizon step 1,243 (F1) / 1,224 (F2)
  (the frozen record pinned the same events as absolute orbit
  indices 1,443 / 1,454 under a "post-horizon step" label --
  label repaired, events identical);
  the constructions can fail and the failing inputs are named
  per leg. (FG5) WALL CLASSIFICATION: integer certificates
  62^5 < 41^5 2^3 and 62^29 > 41^29 2^17 place log2(62/41) in
  (17/29, 3/5), so F1's rate 2/3 is ABOVE the elapsed-clock value
  wall -- LOCK-mortal, N* < 15 (n + 1) steps for any n-bit seed
  (realized 117 << 3,045) -- while F2's rate 1/2 is BELOW: no
  committed value obstruction at any horizon, its obstruction is
  the 1-bit-per-step congruence budget only. Both families are
  FINITE exhibits with stated horizons; no inf-horizon realization
  and no divergence modeling is claimed (both members descend).
  [map: T(x) = (3x+1)/2 for odd x, x/2 for even]
status: proved
tier: 0
depends_on: [L305, L308, L521]
created: 2026-07-23T21:20:00Z
updated: 2026-10-07T20:41:07Z
---

# theory/g1_tower/L309_tower_forge

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L309_tower_forge/evidence/_index|evidence/]]: Evidence estate for L309 (the forge): rebuilds both engineered
checkpoint-tower members deterministically from their schedules with
a fresh 2-adic planter and verifies every claimed property in vivo
with a certified exact-integer D3 stack (17 checks).

***

## Significance

This is the build side of the tower confrontation
([[theory/g1_tower/L308_tower_ledger/_index|L308]] is the kill side): it
witnesses, by exact integer construction verified in vivo, that
the walls' slack is real. F1 attains the window-clock cone cap
2/3 exactly -- five consecutive saturated hops chained where the
door's committed witness was one hop -- and realizes the
cash-and-escalate alternation at its fixed point (every tie is
bought by the next stage's plant; the recorded first-run failure
of the last-entry tie demand IS the extension obstruction,
promoted from bug to row content). F2 realizes the committed
funding-window object itself, in-band, at density exactly 1/2.
Prior art is cited loudly: the lane's cascade D-block already
realized integer multi-stage members; the forge's new content is
EXACT CLOCK CONTROL (saturation, and the funded band window),
which cascade members do not pin. The wall-owned coast pins
(L294, L307) are cited by number, never re-staked here; the
lock-pinch content the ledger frame consumes is the
[[theory/g1_tower/L521_lock_pinch_package/_index|L521]] row (the
LOCK-mortality classification reads its clause (e) ceiling), and
the channel content remains consumed by-number content under the
ledger's scope.

## How to verify

Run `evidence/main.py` (exit 0 = green; < 1 s, `--quick` and full
identical -- nothing here is expensive). It rebuilds both members
deterministically from their schedules with a fresh planter,
verifies every claimed property in vivo with the certified D3
stack (entry depths, tie/strictness anatomy, saturation Q = 0,
density, funding compares, seed-bit budgets, post-horizon release,
wall-classification certificates), and additionally re-checks the
saturated-stage exact anatomy on F1's five hops: the
one-affine-step recurrence 2^(t'+e) m' = 3^t m + 2^e - 1, even dv, the OL4
boundary 3 t' >= 5 t + 2 ridden at minimal gap, and the odd-part
drain m'^15 2^g <= m^15 (certificate 3^5 < 2^8).

## Current standing

Both exhibits stand as filed, author-recorded at tier 0: all machine
legs green on re-derivation with the frozen pins reproduced exactly
(seed bits 201/231, interior fd-odd 104, interior pd 15, post-horizon
depths 8/12, post-horizon descent steps 1,243/1,224); rebuilding the
author's own exhibits is author evidence, and no independent review of
this claim is described or recorded here. The claim is fence data with
its obstruction named: horizon ~ seed bits (1 pinned bit per
planted step, independently recomputing the lane's price on a new
construction), plus LOCK-mortality above the value wall regardless
of engineering. The 1 bit/step price is realized-cost data on two
schedules, not a minimality theorem; the band membership of F2 is
certificate-level placement of realized parameters, not a claim
that divergent orbits realize such windows. The saturated-stage
anatomy folded here from the scale ledger (see
[[theory/g1_tower/L308_tower_ledger/scale_ledger|scale_ledger]] under
L308) gives the F1 face its exact local arithmetic: depth parity
constant along fully saturated chains, drain >= g/15 bits per
stage, and the m = 1 endpoint the pure germ point 2^t - 1 with
LTE-readable coast. On 2026-10-07 the statement's even-gap
congruence was corrected from "e_i == -t_i (mod 3)" to the same
congruence with "t_i the i-th entry depth" (read with the entry
times it fails at the first gap, 1 against time 0; evidence/main.py
F1_T, F1_E), and its
LOCK-mortality figure from "117 << 3,030" to "117 << 3,045": the
bound 15 (n + 1) at n = 202, the member r + 2^201's bit length
(evidence/main.py Planter.member), where 3,030 evaluated it at the
201 pinned bits, as the evidence's FG5 line still prints.

**Dependency roles.**
[[theory/g1_tower/L305_arrival_depth_atlas_ii/_index|L305 supplies the D3
profile, pd predicate, and Phi ledger conventions that the two
staircases instantiate and stress-test]].

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim on the structure line as the build side: the integer towers
with exact clock control that witness constructively the slack the
tower ledger names]].

## Roadmap

- [x] Proved by construction, author-recorded at tier 0: both members
  rebuilt deterministically from their schedules and verified in vivo;
  all frozen pins reproduced exactly (seed bits 201/231, interior
  fd-odd 104, post-horizon depths 8/12, descent steps 1,243/1,224).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  paths and date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; no such review of this claim is described or
  recorded here.
- [x] Wall classification certified: F1's rate 2/3 is LOCK-mortal
  above log2(62/41); F2's rate 1/2 is engineering-limited only.
- [x] The post-horizon label repair is disclosed in the statement
  (absolute orbit indices; events identical).
- [ ] The 1 bit/step seed price is realized-cost data on two
  schedules, not a minimality theorem.
- [ ] F1's extension obstruction (the recorded failure of the
  last-entry tie demand) is exhibited at the boundary, not priced.

**Next:**

1. Settle whether 1 pinned bit per planted step is minimal -- the
   congruence budget is the only named obstruction on F2's rate
   1/2.
2. Push a funded staircase past the exhibited horizons under the
   1-bit/step budget: F2 sits below the value wall, so engineering
   is the only fence.
