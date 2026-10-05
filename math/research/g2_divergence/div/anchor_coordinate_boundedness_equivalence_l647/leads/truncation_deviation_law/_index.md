---
name: research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/truncation_deviation_law
desc: |
  The letter-level digit law (candidate, tier 0): the N-th binary
  digit of nu(w) is eps_N = omega_N XOR parity(y_N) on the
  truncation orbit y_N = T^N(R_N); zero runs = truncation
  coincidence; the digit-minimizing flow has exactly two
  attractors.  Designed lead: digit density >= c > 0 on the
  bounded-run family via a deterministic run-exit mechanism.
  Exhaustive min-Phi census through j = 24: +10.5 bits from j = 20
  to 24, twin bounded.  The compactness gap is named in-statement.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-01T06:00:00Z
updated: 2026-09-07T06:00:46Z
---

# research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/truncation_deviation_law

[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/_index|..]]

[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/truncation_deviation_law/evidence/_index|evidence/]]: The exhaustive min-Phi census on the bounded-run family
(d_i, g_i) = (2+eps_i, 1): every nonempty prefix through depth 24
(33,554,430 codes, exact integer arithmetic, the lift recurrence
audited at every node by an independent carry satisfying
3^D n_min + c = 2^N y), reproducing every recorded exact minimum
(log2 min Phi rising 47.42 to 57.94 from j = 20 to 24), zero
codes with Phi <= 1024 at any j = 5..24, and the sign-flipped
twin's exact bounded analog 5(8/9)^j.

***

**Status: open.  Tier 0 (author-recorded).**  A letter-scale exact law
with a designed successor on
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]]'s
ladder (row read live at tier 0), in the coordinates of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (tier 0, read
live).  Everything below is candidate structure or exact finite
census; nothing has a non-author audit.

**The digit law (exact, two-line derivation from the cylinder
recurrence).**  With L601's notation — `R_N` the least nonnegative
residue of the length-`N` prefix cylinder and
`y_N := T^N(R_N) = (3^{O_N} R_N + C_N)/2^N` the truncation orbit value,
an exact integer — and `eps_N` the `N`-th binary digit of `nu(w)`:

    (D)  eps_N = omega_N XOR parity(y_N),   R_{N+1} = R_N + eps_N 2^N;
    (J)  a digit at N teleports the truncation value by exactly
         +3^{O_N}: at eps_N = 1 the state entering step N is
         y_N + 3^{O_N}, whose parity then matches omega_N; at
         eps_N = 0 the truncation simply follows T.

Zero runs are truncation coincidences: `nu(w)` has a zero digit at `N`
exactly when the word's letter agrees with the truncation orbit's
parity there.  Dedupe, loud: THEOREM A / COROLLARY B of
[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]]
(tier 0) hold this mechanism at window scale; (D) is COROLLARY B
refined to every letter (both parities, zeros included), and (J) — the
exact `+3^{O_N}` impulse — is the one genuinely new exact law here.
The underlying cylinder arithmetic is classical (Bernstein;
Bernstein–Lagarias), as the bridge lead's prior-art record states.

**The two-attractor exhibit (what termination forces).**  Engineered
zero-digit steering has exactly two attractors, both measured exactly:
follow-the-truncation (always `omega_N = parity(y_N)`) stabilizes `R`
at a positive integer whose orbit the word must copy — NT dies and the
word leaves the corner class; myopic digit-minimizing on the
bounded-run family locks into the constant `(2,1)` word, whose seed is
`-5` exactly — co-finitely all-ones digits, the supercritical periodic
core of [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s T2
(tier 0), realized on the 3x-1 lane as 5 -> 7 -> 10.  The plus-lane
enemy must thread between the attractors forever; a beam adversary
between them bottoms out at ones-density `0.2305` (spread
0.2305–0.2316), matching the per-block run-exit heuristic (~0.23).

**The designed lead (missing mathematics, stated).**  What must exist:
a deterministic run-exit theorem — digit density `>= c > 0` on the
bounded-run family — whose finite checkable core is the
NON-INVARIANCE assertion at conductor scale `2^5`/`3^3`: classify
clean-block states via (D)/(J) and prove the clean set is not
forward-invariant.  What it delivers: infinitely many nonzero digits on
the family, i.e. L647's criterion on the bounded-run cell, by a
mechanism that never counts — it forces.  First construction step: the
finite state classification at the named conductor, with the beam floor
0.2305 as the calibration.

**The census record (exhaustive; the compactness gap named).**  Over
the bounded-run family `(d_i, g_i) = (2 + eps_i, 1)`: every code
enumerated exactly through `j = 24` — 33,554,430 nonempty prefixes,
exact integer arithmetic, the fast lift recurrence audited at every
node by an independently updated carry satisfying
`3^D n_min + c = 2^N y`.  Exact endpoints: `log2 min Phi_j = 47.42` at
`j = 20` rising to `57.94` at `j = 24` — an increase of
`10.519029523080` bits, so the pre-registered `<= 1`-bit plateau
counter-signal is FALSE; no code has `Phi_j <= 1024` at any
`j = 5..24`; the sign-flipped periodic twin has the exact bounded
analog `5 (8/9)^j`, decreasing.  The compactness gap, part of this
entry: the minimizing code CHANGES with depth (changing ancestries), so
the exhaustive table exhibits growth without producing any coherent
infinite enemy — the census proves no divergence statement and none is
read from it.

**Lens.**  The `+1` enters through the two attractors swapping under
deposit sign: on the twin lane zero-digit steering SUCCEEDS (the `+5`
core is realized), so the whole two-attractor tension is a plus-lane
fact — declared as the sign-site.  Integrality is consumed via the
stabilization horn (the follow-the-truncation attractor stabilizes at
an INTEGER).

**What would sharpen this.**  The finite non-invariance assertion at
conductor `2^5`/`3^3` (the posed sub-problem — a finite check that
would convert the beam floor into a theorem on the family); extending
the census's audited recurrence to adjacent families; and the (D)/(J)
law composed with the jump-law identities already recorded on this
ladder's bridge entry.

**What is not claimed.**  No digit-density theorem (the run-exit
mechanism is designed, not proved); no divergence or growth statement
from the census (the compactness gap forbids it); no window-scale
novelty beyond (J) (dedupe above); no twin statement (the twin control
is a break exhibit, not a theorem); plus lane only.

## Adversarial review record

**Standing.**  This card has survived one hostile fresh-parameter
review by the work's own reviewer; the card stays **tier 0** (an
author-side review, not an independent fresh-context verification).

**Review facts of record.**  An independent implementation of the
exact (D)/(J) truncation law at fresh digit parameters (66,628 cells,
two discriminating mutation controls, both rejected) reproduced the
law exactly; the filed evidence main re-ran green in place, its
exhaustive census re-visiting all 33,554,430 nodes and reproducing the
recorded `j = 20..24` minimum growth (10.519 bits) from exact
endpoints.  The card's own limitation held under audit and is
confirmed as the honest scope: the designed density mechanism remains
unproved, and no density inference rides the finite census.
