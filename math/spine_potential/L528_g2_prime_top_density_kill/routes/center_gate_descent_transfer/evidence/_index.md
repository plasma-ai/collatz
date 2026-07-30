---
name: spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence
desc: |
  Machine evidence for the route's pre-registered probes: the
  admissible-window descent-law leg with its exact guard-boundary
  extension, the monomial-window floor legs (three-rung and exhaustive
  twelve-rung through the 1040-bit conductor), the D2 dock-death audit
  plus the sign-sensitive dock candidates' null-calibrated and
  per-seam-fibre audits (all three candidate states die), and the
  exhaustive anchored-smallness enumeration with exact degeneracy
  classification.
tags: []
sources: []
created: 2026-07-30T05:20:00Z
updated: 2026-07-30T07:55:20Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_admissible_repair.py|e1_admissible_repair.py]]: the admissible-window descent-law leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_descent_probe.py|e1_descent_probe.py]]: the shared displayed forms and spine-pair data the descent legs load.

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_guard_boundary.py|e1_guard_boundary.py]]: the exact guard-boundary extension of the descent leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_audit.py|e2_dock_audit.py]]: the independent D2 dock-death audit (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_seam_fibres.py|e2_dock_seam_fibres.py]]: the per-seam fibre census closing the S1 rescue reading (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_sign_null_audit.py|e2_dock_sign_null_audit.py]]: the null-calibrated adversarial audit of the candidate states (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_sign_states.py|e2_dock_sign_states.py]]: source of record for the sign-sensitive dock candidate states S1/S2/S3 and their breadth census (superseded by the two audit legs, which carry the verdict).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_floor_exhaustive.py|e2_floor_exhaustive.py]]: the exhaustive twelve-rung floor leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_floor_probe.py|e2_floor_probe.py]]: the monomial-window floor leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e3_rung_events.py|e3_rung_events.py]]: the exhaustive anchored-smallness enumeration leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/main.py|main.py]]:
the driver — runs the sibling legs at their registered domains and
asserts the decisive verdict fields; stdlib only, exact `int`/`Fraction`
arithmetic on every decisive path inside the legs, no floating point.
Legs whose registered verdict is falsified-as-probed exit 1 by design;
the driver accepts that exit and asserts their JSON verdict fields.
Exit 0 means every assertion passed (bare run ~25 s).

***

**Leg 1 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_admissible_repair.py|e1_admissible_repair.py]]
(loads
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_descent_probe.py|e1_descent_probe.py]]
for the shared displayed forms).** The descent-law check on the
admissible domain: at the seven nontrivial spine pairs, both signs, with
the carried 3-index split at (149,94), for every T ∈ {4,8,16,32,64}
satisfying the admissibility guard 2^T < D_{k−1} (46 cells; 34 skipped
by the guard), the congruence chain (D1)/(D2)/(D2f)/(D4a)/(D4b) holds at
every offset, the family and received-arc normalized minima agree within
3^b·2^T/(D_k·D_{k−1}), the displayed-form mutations (M1, M2) break in
every cell, and in EVERY cell at least one of 32 fixed-seed random arcs
leaves the position-only tolerance — the descent law is position-aware
on its admissible domain, never vacuous. The guard is part of the
statement: on the unguarded grid (T up to 256) the tolerance is vacuous
at 16 large-T cells and the position teeth cannot bite there — that
unguarded instantiation is recorded dead on the route page. A wider run
of the same displayed forms (T ∈ {16,64,256}, 8 arcs) passed every law
cell and reproduced the recorded 18/18 windowed-table rows including the
tight 549 row, with the depth-budget law exact at T = 2^16 and the
loss-model mutation (M6) convicted.

**Leg 2 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_floor_probe.py|e2_floor_probe.py]].**
The monomial-window floor at (19,12), (65,41), (84,53): for labels
u ∈ {D_{k−1}, |e′_k|}, both signs, every monomial 3^b·2^i ≤ D_k/2, the
representative z = rep_{D_k}(±3^b·2^i·u^{−1}) satisfies the exact
inequality z·|u| ≥ D_k − 3^b·2^i (stronger per-cell than the coarse
D_k/(2·D_{k−1}) floor). The u = 1 smooth-label mutation exhibits m = 0
exactly; all eleven rotations of the twin shortcut cycle return with
carry c_w = 139m; the load-bearing (19,12) cell shows windowed minimum
361 against exact stronger floor 3697/139, coarse floor 26, and
full-orbit collapse to 1 at exponent 231. Scope: only the two canonical
labels are probed — no claim on wider label sets.

**Leg 3 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_audit.py|e2_dock_audit.py]].**
The D2 dock-death audit, independently implemented (direct big-integer
tame tests, direct per-N state sets, carry ledger verified at every
prefix, pd checked both from the D3 recurrence and the suffix maximum):
odd seeds < 2^16, tame returns N ∈ [64,128], depth-≤2 horizon 38. The
driver asserts the DEATH read: deduped docked events occupy more than
the pre-committed 0.9·7153 carry classes (6,637 of 7,153 on this domain
— the dock's carry-class compression is dead as posed). A full C++ scan
of all 2,097,152 odd seeds at N ∈ [64,512] fills ALL 7,153 classes
(2,799,430 deduped events, 1,675,895 reduced configurations against the
declared polylog census 169), with the same-(N,O) shuffled control
matching (exact sample TV 85450/1000000 ≤ 1/5) and the twin map
identically saturated — the killed dock and its census are recorded on
the route page.

**Leg 4 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e3_rung_events.py|e3_rung_events.py]].**
Exhaustive anchored-smallness enumeration at (C,w) = (1000,10) on the
nine spine rungs through (149,94), both signs, all representatives
0 < y ≤ C, exact divisibility and proper-subsum degeneracy tests on
every event: 34,183 events total — 23,200 at (5,3), 10,934 at (8,5), 49
at (19,12), and ZERO at every rung from (27,17) on; no coefficient tuple
recurs across all eight nontrivial rungs; the thirteen y = 1 hits of the
(19,12) principal coset all fail the w = 10 window clause (the
window/degeneracy machinery excludes the known small element). A wider
run of the same enumeration extended six rungs through (1054,665) with
zero further events and classified all 125 non-t=0 degeneracies into the
four predicted cancelling-pair types.

**Leg 5 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_guard_boundary.py|e1_guard_boundary.py]]
(loads
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_descent_probe.py|e1_descent_probe.py]]).**
The exact guard-boundary extension of Leg 1: the 46 registered
admissible cells PLUS the 16 boundary cells at the unique largest
admissible width T_∂ = ⌊log2(D_{k−1}−1)⌋ per pair, every offset
0 ≤ t < T, both directed normalized transport inequalities (D4)
recorded separately, exact per-cell fuzz 3^b·2^T/(D_k·D_{k−1}). Zero
identity, transport, or normalized-minimum failures anywhere. The only
recorded failures are the two pre-committed M5-position-empty rows at
the finite calibration cell (5,3)→(8,5), T = 2, both signs — there the
representatives of ⟨2⟩ mod 5 alternate 1,2, every length-two arc has
minimum 1, and the normalized difference |3/13 − 1/5| = 2/65 sits
inside the boundary fuzz 4/65, so no arc can escape: a structural
scope fact about position teeth at the smallest modulus, not a
descent-law failure. Consequence carried to the route page: the
position-teeth clause is evidence at the registered nontrivial cells,
never a hypothesis or conclusion of the algebraic descent equivalence,
and the (5,3)→(8,5), T = 2 cell is the listed calibration exception.

**Leg 6 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_floor_exhaustive.py|e2_floor_exhaustive.py]].**
The exhaustive floor scan on the twelve-current-rung expanded chain
from (19,12) through (1054,665) (the 1040-bit conductor): both signs,
both canonical labels u ∈ {D_{k−1}, |e′_k|}, every monomial
3^b·2^i ≤ D_k/2 — 616,240 monomials, 2,464,960 signed label-monomial
cells before exact label coincidences, ZERO floor failures, zero
label-scope or gcd failures; the u = 1 mutation exhibits m = 0 at every
rung; all eleven twin-cycle rotations return with c_w = 139m. Scope:
exactly the two-label family, nothing wider.

**Leg 7 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_sign_null_audit.py|e2_dock_sign_null_audit.py]]
(states defined in
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_sign_states.py|e2_dock_sign_states.py]]).**
The null-calibrated adversarial audit of the three sign-sensitive dock
candidate states at the registered odd-seed domain < 2^16 (full scan,
36,233 deduped events): S2 (anchor sign, sgn e′) and S3 (reservoir
sign) take exactly ONE added-datum value on the positive census — they
are map tags, bijective to the dead carry partition, not strictly
stronger states; S1 (seam valuation ν2(x_N+1) at the docking time) is
nonconstant (10 values) but its incremental genuine-vs-shuffle TV
6969/36233 does not beat the eight-replica same-support null battery
(max 8192/36233) — the apparent signal is no larger than the exact
sparsity cost of appending any same-support datum. A wider run at
< 2^18 (139,913 events, 14 seam values) reproduces the kill:
incremental TV 17891/139913 against null max 20053/139913.

**Leg 8 —
[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_seam_fibres.py|e2_dock_seam_fibres.py]].**
The per-seam fibre census at the registered odd-seed domain < 2^18,
closing the S1 rescue reading: every bulk seam fibre (d = 0..5, each
with ≥ 1% of the 139,913 events) occupies 1,781–7,104 carry classes —
all far above the declared 169-class dock target; 0 of 6 bulk fibres
pass. The rare deep-seam fibres (d = 9..13, 93 of 139,913 events)
fall below 169 classes and are the recorded UNFORCED loophole: without
a theorem forcing cofinal docked returns into rare increasing-depth
seam fibres — which no finite-prefix census supplies — the census
neither uses nor rules out that reading.

**What none of this checks.** These are finite lead probes: no leg
supplies an asymptotic repulsion statement, none bears on the forcing
joints (the escaping-germ side), and no finite run bears on the center
gate or L528 itself. The route page carries the open gaps.
