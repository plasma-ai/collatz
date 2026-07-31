---
name: frontier
desc: |
  The node's working frontier state and instrument facts: settled V-range,
  the V=26 obstruction, dead routes, the live search levers, and seat
  calibration.
tags: []
sources: []
created: 2026-07-31T08:05:00Z
updated: 2026-07-31T08:05:00Z
---

# frontier

## State of the charge (as filed through 72.3)

- **Settled: V ≤ 25**, by exact rooted witnesses, filed on
  `math/spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/`
  (n25 = 1023186548584017913, 60 bits, settles every V in 1..25 alone;
  n24 = 30877535909344329 an independent second instance for V ≤ 24).
  All tier 0; evidence green from the committed home (verified 4×:
  ATTACK, CONVERGE, RESOLVE, REVIEW independent implementations).

- **V = 26 first unresolved.** n25's blocker (33,25,26) is FORCED by the
  design: depth-D design caps any anchor exiting ≥ 2 clocks early at
  clearance 3D − 4; D = 10 at V = 25/26 gives exactly 26. Compliance at
  V = 26 needs D ≥ 11 (the V = 28 design already uses D = 11 — an
  informed target: a hit there settles three thresholds at once).
- **Exhaustive least-witness frontier** (weld_deficit_certificate):
  V ≤ 21 by search, dry boundary for V = 22 at 2.32e11.

## Dead routes (do not re-run)

- Guarded rooted reverse search at root a = 873957452025164307455,
  V = 26: **frozen from depth 68** (freeze theorem + exact enumeration
  to 1900). No depth helps. K-count unsatisfiable at that root at every
  depth (bound ≥ 2^44 − 1 vs width cap ~33220).
- The uniformity pin's original growth form is the WRONG target: the
  honest re-pose is a positive pass-density statement A_h/O_h > 0
  sustained (width identity E_{h+1} = E_h + A_h). The guarded three-lift
  system spillover is re-posed accordingly (radioed up at 72.3 COMMIT).
- CONVERGE's general slope argument for freeze-universality: WITHDRAWN
  (gap: D3 mass regeneration). Do not cite. Freeze generality across
  roots/thresholds is a conjecture, verified at one root only.

## Live levers for the V = 26 push (72.4 charge, extension granted)

- Beam search is 3 bits short (best = bitlength − h reached 3 at
  V = 26 and V = 28/D = 11; hash-seed diversification halved the gap
  from 6 at equal width). Next discriminating experiment: ONE wider run
  (~8× width ≈ 3e5 states) to tell width limit from structural floor;
  or 8–25 parallel hash-seed variants at current width.
- Root minimisation for K-count: the pigeonhole bound falls fast with
  L = ⌊log₃ a⌋; certificates show a 36-bit seed carrying V = 19.
- Cite `leads/lift_bit_law_of_record` (parent's 3.13 wave) only after it
  arrives at a PREPARE parent-merge — NOT on this branch as of 72.3.

## Instrument and calibration notes

- `evidence/util/` probes: probe_audit.py (attack scratch) is
  location-bound (`Path(__file__).parent/"runs"`); parameterise before
  any tracked shipping.
- macOS `pgrep -c -f` unsupported — poll with `ps` (a 72.3 CONVERGE
  near-miss).
- Seat spend 72.3: ATTACK $18.1/3808s (plan line $10), CONVERGE $12.2
  (line $5) — detached seats carried the problem further (freeze
  finding, beam diversification); RESOLVE + REVIEW within lines. Price
  detached verification ≥ $10 when the product carries a new theorem.
- Budget: extension GRANTED at 72.3 (+$150, cap $450 on disk,
  parent radio 9D65C6DC).
