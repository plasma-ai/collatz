---
name: wall/wallb/d2_d3/L202_schedule_uniform_kill/evidence
desc: |
  Fresh machine evidence for L202 on the shared harness: the
  enclosure selftest, the cancellation identity per-coordinate in
  Q[L_q] at q in {3, 5, 9}, the D3-UK battery (8 parameter-sign
  instances x 12 schedules, every instance killed via the proof's
  named case with an exact member certificate), and the q-sweep
  witnesses at q in {5, 9}. Runtimes: --quick ~0.1 s (6-schedule
  battery); full ~0.1 s (all 12). Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T03:40:09Z
updated: 2026-07-25T00:56:51Z
---

# wall/wallb/d2_d3/L202_schedule_uniform_kill/evidence

[[wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|..]]

[[wall/wallb/d2_d3/L202_schedule_uniform_kill/evidence/main.py|main.py]]: Exact
integer/Fraction verification with certified L_q enclosures
re-proved at every run: the enclosure selftest, the cancellation
identity per-coordinate in Q[L_q] at q in {3, 5, 9}, the D3-UK
battery (8 parameter-sign instances x 12 schedules, each killed
via the proof's named case with an exact member certificate), and
the q-sweep anchor witnesses at q in {5, 9} with persistence at
t + 60. Both modes ~0.1 s.

***

The single `main.py` vendors the trimmed door-3 exact core (the
family constructors, the Q[L_q] limit-expression layer with the
certified enclosure ladder, the one-sided correction bounds) — a
fresh re-derivation per the evidence self-containment ruling. The
enclosure 84/53 < L3 < 485/306 is re-proved at every run before any
sign decision; all arithmetic is exact (integers and Fractions).

Checks: H1 enclosure selftest (and L_q > 1 at q in {3, 5, 9}); H2
the cancellation identity E_C + (L_q - 1)E_D + K*B1 + K(L_q - 1)B0
= 0 per-coordinate in Q[L_q] across the K grid and q in {3, 5, 9};
H3 the D3-UK battery — 8 parameter-sign instances x 12 schedules (a
fixed constant, a c/t^p grid, c*2^{-t} decays, and the L201
survival exhibit delta_C), every instance killed via the proof's
NAMED case (DESC / JUMP_X1 / JUMP_X / far-CLIMB) with an exact
member certificate, direction and DESC kills consuming only
delta > 0; H4 the q-sweep witnesses at q in {5, 9} with persistence
at t + 60 (mechanism only — fence F5).

Mechanical-gate note: the runtime cross-check of the vendored
window evaluator against the canonical evaluator in L167's landed
evidence runs once for the d3 lane, in the L201 evidence (its leg
G7); this suite shares that evaluator core and does not duplicate
the gate — the substitution is stated here per the lane's evidence
ruling.

Runtimes: `--quick` ~0.1 s; full ~0.1 s. Exit 0 = green.
