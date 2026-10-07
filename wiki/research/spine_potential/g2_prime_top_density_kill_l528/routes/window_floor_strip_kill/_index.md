---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/window_floor_strip_kill
desc: |
  One step before its dyadic summation, the L683 dossier (tier 0)
  contains a strictly stronger per-window theorem — WINDOW-FLOOR:
  N_J <= 8(J+1)*2^{J*delta2} points per dyadic block, J >= 29, with
  sharp in-tree exponent delta2 = 138/139. Composed with the
  realized height law through MASTER it empties every growth
  exponent in (1, 139/138) and every eventual envelope (little-o) —
  a census instrument, not a kill; it
  discharges L565's conclusion (filed as L651, tier 0, at the
  conservative exponent 139/140).
tags: []
sources: []
status: open
created: 2026-07-31T17:35:00Z
updated: 2026-10-07T20:55:39Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/window_floor_strip_kill

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

***

**Status: a census instrument — a forced-law supplier, not a kill and not a
map (tier 0 throughout, author-recorded). The L528 program consumes it; the
mint of WINDOW-FLOOR as its own claim row is a separate decision — this entry
poses, it does not mint. Not an end-to-end map: L528's map shelf remains
empty.** On 2026-10-07 the blocks at which the per-window bound first beats
the trivial count (Honest limits) were corrected from the floored-exponent
values 2801/1808 to the exact-exponent values 2901/1935.

## WINDOW-FLOOR (the unminted theorem inside L683)

The L683 dossier (tier 0; row read live in `wiki/lemmas.md`) proves its
reciprocal-sum bound by a dyadic summation. EXACTLY ONE STEP before
that summation, its own legs already establish the strictly stronger
per-window statement: for every divergent shortcut-T orbit and every
dyadic block [2^J, 2^{J+1}) with J ≥ 29,

N_J ≤ 8(J+1)·2^{J·δ2}

orbit points fall in the block, with constants map-level and orbit-uniform —
independent of window, transversal, orbit, and height. Strictly stronger
than L683's summed form (convergence alone admits per-block pileup); ZERO
new mathematics. Source-fidelity re-read (exact, against the live dossier
and its runnable b1/b2 legs, pinned ranges J = 29..400 and depth 29..200):
ZERO discrepancies — at a = k = 2^J, GT(6) gives
N_J ≤ 2(J+1)(2^{(1−δ1)J} + 3·2^{δ2·J}) ≤ 8(J+1)·2^{δ2·J}; the coefficient 8
is an immediate exact collapse (not literally printed in the leg — the
collapse is one inequality, A ≤ B ⟹ 2(A+3B) ≤ 8B). Mutation control:
coefficient 6 fails (subtracting 6B leaves 2A > 0). Warrant note: the
collapse's machine warrant is the same-rounding integer sweep in
`../../leads/ledger_census_power_saving/evidence/converge_independent.py`
(section B, J = 29..400) plus the hand walk.
Related import ground:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]].

**The exponent.** The dossier's recorded `δ2 = 199/200` is a nats-to-bits
rounding of its own Chernoff certificate (`r ≤ e^{-1/200}` read off as
`2^{-1/200}`); the sharp in-tree value at the dossier's own parity threshold
is **`δ2 = 138/139`** (`q = 139` holds, `q = 138` fails, exact integer
certificates), with a conservative `139/140` variant needing only b2's two
printed certificates. Full derivation, downstream-consumer closure, and the
owed source-level re-read (named, not assumed away) are on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving/_index|ledger_census_power_saving]].
No edit to L683's dossier is proposed here — its constants belong to that
claim's own record. The ruling of record from independent verification on
ledger_census_power_saving is CONSERVATIVE at the consumer: no frozen
source statement carries `138/139`, so
[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]]
(tier 0) consumes the census only at `139/140`; the `138/139` figures on
this page are candidate material at that rung, and at `139/140` the strip
is `(1, 140/139)`.

## The strip kill (the composition this route poses)

Compose WINDOW-FLOOR with the realized height law of the post-FLOOR corner
(NT ∧ H2 ∧ convergent ledger). **Height carrier (repaired):** MASTER —
`2^{N_j}x_{r_j} = 3^{D_j}n + c_j`, hence `x_{r_j} = 2^{ρ_j}(n + Γ_j)` with
`Γ_j = c_j/3^{D_j}` and `Γ_∞ < ∞` by discrete Gronwall over FLOOR — carried
by L10(a′), tier 1, and L115(i), tier 0 (read live; see
ledger_census_power_saving).
Fallback carrier: L379's plus-lane f-bracket with L647's anchor factorization
and finite bank — correct, but cited at TIER-0 COMPOSITION grade (inside L647
those items sit in the HYPOTHESES BANK labeled "FORCED PACKAGE, tier-0
compositions", not in the CLAIM itself). The original citation here — L146 P3
deposit positivity as the height carrier — was WRONG twice over (L146(P3) is
the orbit-affine presentation, not the forward anchor factorization; and the
composition needs the upper bound `P_j ≤ P_∞`/`Γ_j ≤ Γ_∞`, not positivity,
which yields only a lower height bound). L146 stays cited for sign-datum
attribution only.

The composition EMPTIES every growth exponent in (1, 139/138) and every
eventual anchor-height envelope `H(n)` with
`(1 + log H(n))·H(n)^{δ2} = o(n)` from the corner — regular variation is
unnecessary (the envelope criterion subsumes the RV
index-1 statement), REVERSING the recorded verdict of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
("the sieve buys no margin": that verdict priced FLOOR-only
instruments; the per-window form is what buys the margin). The sharper,
strictly stronger form of this exclusion is the LEDGER-CENSUS summability
law (`Σ_j 2^{-sρ_j} < ∞` for every `s > δ2`), which excludes ledger words
with no envelope at all — see ledger_census_power_saving, where the
instrument's exact reach (non-summability, in both directions) is charted.

**Exponent-margin probe (not a certificate).** At c = 251/250, J = 200000,
the normalized grammar occupancy exceeds the census cap by 177 bits, and
extended rows chart the margin collapse as c ↓ 139/138. This table is an
exponent-margin PROBE in the normalized grammar coordinate: it is NOT an
orbit-uniform finite-J certificate — the height constant carries the
per-orbit `(n + Γ_∞)`, unbounded across orbits, and the import lead itself
records orbit-uniformity of the summed bound as OPEN. The orbit-by-orbit
asymptotic exclusion stands. (Uniformity language is kept exactly where it
is earned: the order-statistic byproduct below rides the census, whose
constant is absolute, and IS orbit-uniform.) Controls: schedule
perturbation and the β → 1 truncated-constant control behaved —
convergence-only formulations buy nothing (layer separation demonstrated).

## Honest limits

The c = 2 flagship enemy survives (1/2 < 138/139); the instrument is
currency-blind past exponent 139/138, with a hard ceiling at 20/19 while
δ1 = 1/20 stands (no Chernoff-side improvement can pass it). Ghost
calibration: the ghost satisfies FLOOR and WINDOW-FLOOR — floor-only kill
readings are dead, and the tower is mass-cheap (the reciprocal tail GT-TAIL
Σ_{x_p ≥ 2^J} 1/x_p ≤ 3200(J+400)(399/400)^J is a CEILING, no pinch —
obstruction named, not hidden). Two scope facts: the
per-window bound first beats the trivial N_J ≤ 2^J at J = 2901 (recorded
exponent) / J = 1935 (sharp exponent), by exact integer comparison of
8(J+1)·2^{δ2·J} with 2^J (the floored-exponent variant 2^{⌊δ2·J⌋} crosses
at 2801 / 1808) — the crossing probes need large J
by design, at no cost to the census (the head is paid with an absolute
constant); and window-splitting is a DEAD END (covering a block by windows
of length 2^{αJ} gives exponent 1 − α(1−δ2), minimized at α = 1 — the
full-block choice is already optimal within GT(6); recorded so it is not
re-derived).

## L565 and the financing program (re-adjudicated)

L683 supersedes L565 only as a route to FLOOR on divergent orbits — and the
census discharges L565's conclusion itself (`Σ_j j R_j 2^{-j} < ∞`,
filed as L651, tier 0, at the conservative exponent; absolutely and
orbit-uniformly: runs inject into block values by
maximality; see ledger_census_power_saving), retiring the five-clause
financing schema as a route to its own target. L565's clause apparatus (the
window classes and the weighted HIGH/DECAY interface) remains a set of
unfinanced hypotheses (L565 is proved, tier 0, only as a conditional
schema) and no longer has the ledger as its payoff; any future consumer
must name another. Why the broad as-written supersession stays rejected:
L565 concludes, under its five hypotheses, `Σ_j jR_j2^{-j} < ∞`, from
which "L343(c) and L330(a) imply finite run mass and the reciprocal-sum
floor" — FLOOR is a strict consequence of L565's conclusion, so
superseding FLOOR cannot supersede L565.

## Byproducts (durable either way)

Uniform speed laws — the k-th smallest orbit point ≥
c(k/log²k)^{139/138}, an orbit-uniform order-statistic lower bound obtained
by specializing the Garcia–Tal window census to (M,d) = (3,2) (the
per-window bound is source mathematics — Garcia–Tal Theorem 1's proof
supplies GT(6) before the summation; per the published-frontier baseline
clause (a), the statement is unpublished while the technique is published —
recorded as the grade, not as novelty); the escape clock (a divergent orbit
spends ≤ C(1+log₂X)X^{δ2} steps below X, C absolute); eventual count
hypotheses for g2p window classes supplied free for occupancy-dominated
classes.

## Placement among the L528 routes

A census instrument, ranked below the H2 pinch,
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/board_composition_path/_index|board_composition_path]],
the F3 all-scale lock, and DIV-CLOSE; above D2 slow-renewal. In the band
coordinate (the same `c` as
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_coordinate_end_to_end_map/_index|band_coordinate_end_to_end_map]],
via MASTER), this route closes the `c ∈ (1, 139/138)` slice of cells
**B ∪ D simultaneously, grammar-universally and audit-free** — where cell
B's much longer reach to c* ≈ 3.1167 is restricted to the gap-one
depth-{1,2} grammar behind live audit gap g1, and cell D is a structured
open gap; `band_escape_entropy_pinch` and `complexity_deficiency_band_kill`
sit on the same band family. The routes index's maps-of-record ordering is
unchanged. `event_stream_reload_floor` remains OPEN, ranked
below this route until its inter-event cluster charge law is posed
theoremically, above D2.

## Lens

Sign-site: the +1 enters through the deposit channel — MASTER's `c_j`
(equivalently `Γ_j = c_j/3^{D_j}`, strictly increasing by the deposit
recursion) is the accumulated +1 mass, and the composition consumes the
genuine-T deposit law plus the realized height law, exactly what the ghost
lacks. L146 (tier 0) is the sign-datum attribution. Twin: no twin floor is
filed; the composition is +1-lane only and honestly un-taxed there.

## What would sharpen it

(i) The mint decision on WINDOW-FLOOR (J ≥ 29 and constants
fences; evidence = the existing legs re-scoped plus the crossing
certificates — the fidelity re-read above is the prerequisite, green; the
exponent question — filed 199/200 vs sharp 138/139 vs conservative
139/140 — rides the mint decision with the owed source re-read named);
(ii) with the row minted, this composition tightens from pose to
held-link chain and should be re-assessed;
(iii) the threshold re-optimization toward the 20/19 ceiling (needs the
source's δ1(θ) dependence — a source-read task, see
ledger_census_power_saving); (iv) the scale-aligned bounded-multiplicity
window-to-value bridge that would make the census a count supplier for
L565's clauses (2)(i)/(ii) as written.
