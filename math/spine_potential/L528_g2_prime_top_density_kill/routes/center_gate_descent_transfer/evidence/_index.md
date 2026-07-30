---
name: spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence
desc: |
  Machine evidence for the route's three pre-registered probes: the
  admissible-window descent-law leg (identities, mutation and position
  teeth on every guard-satisfying cell), the monomial-window floor leg
  with its D2 dock-death audit (the dock's carry classes saturate — dead
  as posed), and the exhaustive anchored-smallness enumeration with exact
  degeneracy classification (zero events at every rung past (19,12)).
tags: []
sources: []
created: 2026-07-30T05:20:00Z
updated: 2026-07-30T06:03:36Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_admissible_repair.py|e1_admissible_repair.py]]: the admissible-window descent-law leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e1_descent_probe.py|e1_descent_probe.py]]: the shared displayed forms and spine-pair data the descent legs load.

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_dock_audit.py|e2_dock_audit.py]]: the independent D2 dock-death audit (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e2_floor_probe.py|e2_floor_probe.py]]: the monomial-window floor leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/e3_rung_events.py|e3_rung_events.py]]: the exhaustive anchored-smallness enumeration leg (detail below).

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/main.py|main.py]]:
the driver — runs the four sibling legs at their registered domains and
asserts the decisive verdict fields; stdlib only, exact `int`/`Fraction`
arithmetic on every decisive path inside the legs, no floating point.
Exit 0 means every assertion passed (bare run ~3 s).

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

**What none of this checks.** These are finite lead probes: no leg
supplies an asymptotic repulsion statement, none bears on the forcing
joints (the escaping-germ side), and no finite run bears on the center
gate or L528 itself. The route page carries the open gaps.
