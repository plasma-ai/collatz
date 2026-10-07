---
name: theory/g0_cycles/L283_degree2_signed_block_verdict/_proof
title: Proof (Lemma D2-3 signed block, decided by gates)
desc: |
  Proof of L283 by five machine legs: A twin cycle gate (6/6
  cycle-ring Motzkin refutations, exact); B sub-family soundness by
  orbit runs; C the sixteen signed decisions with pinned counts,
  structural guard inertness at both signs, and exact death
  certificates; D the canonical exhibit R = a_L + a_E (margin exactly
  K both signs, coboundary equivalence recorded never consumed,
  hunts clean); E twin plain-catalog DEATH restoring the c = -1 side.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:18:12Z
---

# Proof (Lemma D2-3 signed block, decided by gates)

***

Fix K in {2, 4} and a sign c in {+1, -1}, on the T map at m = 0 with
gauge-fixed alpha >= 1. The *signed block* adjoins to the pure
degree-2 window block the r-uniform order-coupled chain columns (the
chain length a_r, the excursion count a_E, their squares, and their
window products) and the attainment-AP guard columns. The sound rows
for the adjoined columns are the INTO-1-realized sub-families: the
committed families restricted to members whose windows are realized
by orbits that enter 1, which is the only regime where the chain
columns' response values are theorems rather than conjecture.

The verdict has two halves, established by five machine legs (A-E),
each exact where it is verdict-bearing.

**Leg A — twin cycle gate (soundness).** The three realized c = -1
cycles, as tuples (r, E, v_0, rho) = (1, 1, 1, 1), (2, 3, 5, 5),
(7, 11, 17, 2363) with least elements v_0 = 1, 5, 17, are re-derived
by direct orbit walk, and every non-1 cycle value is proven never
INTO-1. Injecting each cycle's K-window ring rows into the validity
system yields 6/6 exhibits (K in {2, 4} x three cycles) INFEASIBLE,
with an exact Motzkin refutation carried by the cycle rows at weight
one each — the refutation telescopes syntactically around the ring.
One inventory honesty note: the v_0 = 1 ring's windows contain 1, so
under the non-crossing window inventory of the coboundary lemma the
refutation is carried robustly by the v_0 = 5 and v_0 = 17 rings,
whose windows never contain 1 and are demanded under either
inventory.

**Leg B — sub-family soundness (orbit-run verification).** Every
committed sub-family row (CLIMB_IN1, JUMP_X1_IN1, R1_WINDOW, the
DESC_IN1 rows at t = K + 2 and K + 3, and — at c = +1 only — the
AP_WRONG guard row) is verified against actual orbit runs: realized
members reproduce the row's affine forms in the parameters (t, s)
exactly (chain, guard and valuation-atom entries as integers; the
a_L entries by certified containment within the eta budget
2^(4-s) + 2^-20), and each realized window passes the per-window
coboundary check dE = -K. The rows the LP consumes are therefore
facts about realized orbits, not modeling assumptions.

**Leg C — the sixteen signed decisions.** The decision tree runs at
every (K, sign, column-mode, guard-mode) in {2, 4} x {+1, -1} x
{full, guarded-only} x {ap, apu} — sixteen decisions. The
per-decision (dead, feasible) leaf counts are pinned to the decision
of record: 321/360 at c = +1 (both column modes), 141/180 at c = -1
full, 121/120 at c = -1 guarded-only. LP-life exists: feasible
leaves survive at every decision. Every DEATH leaf carries an exact
Motzkin certificate over Q(L3), independently re-verified. The life
is then gated:

- *Support read.* The full-mode life is carried by the coboundary
  chain columns — the columns whose validity is the conjecture
  itself (leg D). At every guarded-only decision, at BOTH signs, the
  pure-columns-only decision has IDENTICAL leaf counts: the guard
  block is decision-inert, and the life is the pure block's
  committed-row artifact, resolved by plain-row re-adjunction (leg E
  at c = -1; the plain-catalog grid verdict of
  [[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]]
  at c = +1). One delta
  against the decision of record, sharpened rather than
  contradicted: the record read gap x a_L support off its executed
  c = +1 guarded-only vertex, but the LP vertex is not unique and
  its class mix varies with the pivot path — the structural
  pure-only comparison subsumes that reading and is what the
  evidence asserts.
- *Sign-blind ablation.* Verdicts and leaf counts are invariant
  under the ablation envelope: the life does not read the
  sign-specific content of the instance. (Invariance is asserted on
  verdicts and counts, not on vertex supports — see above.)

**Leg D — the canonical exhibit and hunts.** The exact object
R = a_L + a_E has CONSTANT response on every committed sub-family
(all non-constant response keys are asserted zero exactly), with
supremum attained on CLIMB_IN1 at K(L3 - 1) - K: margin exactly K
above the Farkas bar, at BOTH signs (sup response K·L3 - 2K; K = 2
gives eps = 2, K = 4 gives eps = 4). Identical margins at c = +1 and
c = -1 is the sign-blindness of the coboundary class made exact.
Certified-interval violation hunts over family members and random
odd starts find zero violations and zero undecided windows
(HUNT-CLEAN; hunt populations are seed-dependent, the verdict is the
pin). The exhibit's meaning is the honesty core of the claim:
delta-validity of R = a_L + a_E above n_0 over all windows not
crossing 1 is EQUIVALENT to the conjecture at c = +1 (coboundary
lemma plus telescoping), and is realized-FALSE at c = -1 (the leg-A
cycles). The equivalence is recorded and never consumed: no
downstream step treats the exhibit's validity as established, and
hunt-clean is stated as the Collatz-equivalent outcome — the hunt
could only find a witness by finding a non-INTO-1 orbit.

**Leg E — twin plain-catalog decisions (the scoping repair).** The
pure degree-2 plain-catalog decision re-runs at c = -1, m = 0 through
the same code path with only the sign parameter changed: K2_m0 DEATH
(494 dead leaves), K4_m0 DEATH (710 dead leaves), every certificate
exact and independently re-verified. Re-adjoining the plain rows
therefore restores DEATH where the guarded-only c = -1 decisions had
shown pure-only-support life — that life was an artifact of which
rows were committed, not a degree-2 revival. This is the scoping
repair of the claim's correction history: the signed block's
LP-life statement is scoped to the committed sound rows, and
plain-row re-adjunction closes the c = -1 side unconditionally.

**Verdict.** LP-life exists and is one hundred percent
gate-rejected: every feasible leaf is coboundary-supported
(equivalence-gated by leg D), sign-blind under ablation, or killed
outright by plain-row re-adjunction (leg E at c = -1; L282's
plain-catalog grid at c = +1). There is no
checker-hunt-clean, twin-sound, ablation-surviving life. The DEATH
half — no pure or gamma-cross degree-2 certificate beats the Farkas
bar, at any instance of
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]]'s
grid nor at the two c = -1 twins — is unconditional relative to the
committed row set (the same necessary-row scope fence as L282,
stated there).

**Fidelity strengthening.** The decision of record committed exact
trees for the four full+ap decisions only; the remaining twelve were
executed-artifact facts. This rebuild re-runs and exactly
re-verifies ALL sixteen decisions, so the pinned counts above are
re-established certificates, not inherited table entries.

**What survives.** The dual citations of the pure kills concentrate
on the committed recession/crash vocabulary and name no missing row
family; higher degree re-runs the same coboundary degeneration. The
one materially different direction this verdict points at is
r-uniform value floors with sound rows not conditioned on INTO-1
realization — certified mu floors for all r, so that guard-carrying
columns get sound rows on arbitrary windows and the coboundary trap
does not apply. That is a program for the walk-lane custody, not a
degree-2 respawn; reopening this lane requires exactly that new
mechanism.
