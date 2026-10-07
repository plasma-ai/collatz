---
name: theory/g0_cycles/L283_degree2_signed_block_verdict
desc: |
  Signed-block verdict (Lemma D2-3): adjoining r-uniform order-coupled
  chain and guard columns to the pure degree-2 block (K in {2,4}, both
  signs) yields LP-life on the sound INTO-1-realized rows, 100 pct
  gate-rejected: sign-blind under ablation, canonical exhibit
  R = a_L + a_E Collatz-equivalent at c = +1 and realized-false at
  c = -1 (cycle-ring Motzkin refutation 6/6), plain-row re-adjunction
  restores DEATH.
tags: []
sources: []
id: L283
statement: >
  Under the T map at both signs c = +-1 (K in {2, 4}, m = 0,
  gauge-fixed alpha >= 1), adjoining the r-uniform order-coupled
  chain columns (a_r, a_E, their squares and window products) and the
  attainment-AP guard columns to the pure degree-2 block produces LP
  feasibility (LP-life) on the sound INTO-1-realized sub-family rows,
  and every such life is gate-rejected: full-mode life is carried by
  the coboundary chain columns, and at every guarded-only decision
  (both signs) the pure-only decision has identical counts, a
  committed-row artifact resolved by plain-row re-adjunction (DEATH
  on re-adjoining the plain rows at c = -1; L282's plain-catalog
  grid verdict at c = +1); it survives the sign-blind ablation
  envelope; and the canonical exact exhibit R = a_L + a_E (margin
  exactly K above the Farkas bar at both signs) has validity
  Collatz-equivalent to the conjecture at c = +1 and realized-false
  at c = -1 (cycle-ring exact Motzkin refutation, 6/6 INFEASIBLE).
status: proved
tier: 0
depends_on: [L281, L282]
created: 2026-07-23T20:20:00Z
updated: 2026-10-07T20:45:47Z
---

# theory/g0_cycles/L283_degree2_signed_block_verdict

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L283_degree2_signed_block_verdict/_proof|_proof]]: Proof of L283 by five machine legs: A twin cycle gate (6/6
cycle-ring Motzkin refutations, exact); B sub-family soundness by
orbit runs; C the sixteen signed decisions with pinned counts,
structural guard inertness at both signs, and exact death
certificates; D the canonical exhibit R = a_L + a_E (margin exactly
K both signs, coboundary equivalence recorded never consumed,
hunts clean); E twin plain-catalog DEATH restoring the c = -1 side.

[[theory/g0_cycles/L283_degree2_signed_block_verdict/evidence/_index|evidence/]]: Machine evidence for L283: legs A-E of the signed decision layer
re-implemented from scratch -- exact cycle-ring Motzkin refutations,
sub-family soundness by orbit runs with coboundary checks, sixteen
signed decisions with pinned counts and independent exact
re-verification, the canonical exhibit's exact margin and certified
hunts, and twin plain-catalog DEATH decisions. Quick = K2 battery;
full = K in {2,4}.

***

## Significance

This is the escape-hatch audit for the degree-2 program that
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]] closes on the
pure block: adjoining the order-coupled chain columns and the attainment guards
is the natural way a quadratic certificate could still come alive, and it *does*
— LP-life exists on the sound rows. The verdict is that every such life is an
artifact of the adjoined bookkeeping, not of window dynamics: the guard block is
decision-inert at both signs (pure-only decisions carry identical counts), the
coboundary chain support telescopes to a Collatz-equivalence that is recorded
and never consumed, the c = -1 side of the canonical exhibit is refuted exactly
on the cycle ring, and re-adjoining the plain catalog rows returns DEATH. The
one genuine survivor routes to the walk-lane program as prose; it is not a
degree-2 respawn.

## How to verify

Run `evidence/main.py` (`--quick`, the default, runs the K = 2
battery in under a minute; `--full` runs the whole battery, K in
{2, 4}, roughly four to five minutes). Legs A–E re-implement the
signed decision layer from scratch on
[[theory/g0_cycles/L281_degree2_window_engine/_index|L281's degree-2 window
engine]] — the stepper, response-polynomial, and guard machinery this
audit re-implements rather than re-derives:
exact cycle-ring Motzkin refutations, sub-family soundness by actual
orbit runs with per-window coboundary checks, the sixteen signed
decisions with pinned dead/feasible counts and independent exact
re-verification of every DEATH leaf, the canonical exhibit's exact
margin and certified-interval hunts, and the twin plain-catalog
DEATH decisions. Floats propose; exact reconstruction over Q(L3)
decides.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter lists this verdict
in its claim index beside L281's window engine and L282's
pure-block verdict; its prose names only the engine]].

## Standing

Proved: the full battery is green with every recorded count pinned. Two fidelity
strengthenings over the source record are stated in
[[theory/g0_cycles/L283_degree2_signed_block_verdict/_proof|_proof]]: all
sixteen signed decisions are re-run and independently re-verified here (the
source committed four trees and recorded the rest as executed-artifact facts),
and the guard-inertness reading is made structural (identical pure-only counts
at both signs) rather than a vertex diagnostic, which is pivot-path dependent.
Author-recorded (tier 0): no independent verification record (subject paths,
date, scope, verdict) is retained under `evidence/verify/`; the standing rests
on the proof and evidence named here. On 2026-10-07 the statement's support
clause was corrected from "its support is coboundary chain columns or gap x a_L"
to the structural reading the proof and evidence assert (full-mode life
chain-carried; identical pure-only counts at every guarded-only decision, both
signs, resolved by plain-row re-adjunction at c = -1 and by L282's grid at
c = +1), since the gap x a_L vertex support is pivot-path dependent and not
asserted ([[theory/g0_cycles/L283_degree2_signed_block_verdict/_proof|_proof]]
leg C, *Support read*; `evidence/main.py` leg C, check C2).

## Roadmap

Closed — nothing open; every LP-life is gate-rejected, and the one
genuine survivor routes to the walk-lane program as prose, not as a
degree-2 respawn.
