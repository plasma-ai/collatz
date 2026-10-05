---
name: research/g1_tower/shared_break_ledger_l428/routes/collar_inertness
desc: |
  Open route: split the mantissa m = 3^a m~; on the thin collar
  h(m~) <= d/(C1 (log d)^2), the effective two-log bound caps the
  gap (no crash) and the effective n-log bound caps the next depth
  (no spike), with the degenerate stem m~ = 1 closed exactly by LTE
  -- so the 2-power skeleton can never finance clearance, and under
  the tower horn every financing spike must convert already-held
  mantissa height. The posed sub-problem is the constant
  instantiation; bounds nothing until it lands.
tags: []
sources: []
status: open
created: 2026-07-29T15:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/shared_break_ledger_l428/routes/collar_inertness

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/collar_inertness/evidence/_index|evidence/]]: The exact numerical scan of the exact tube and the finite proxy
collar (fail-loud 256-bit modular arithmetic; wrong-LTE-parity,
forced next-depth, and wrong-carry-sign mutation controls all
firing), and the height-darkness pricing note recording why
effective machinery stops at the collar, with its two exact
reopening conditions.

***

**Status: open.**

**Mechanism.** Split `m = 3^a m~` at an anchor `(d, m)` of the stream of
[[theory/g1_tower/L428_shared_break_ledger/_index|L428]]. On the collar
`h(m~) ≤ d / (C1 (log d)^2)`:

- the effective two-log lower bound (p = 2) caps the gap:
  `g ≤ C0 h(m~) (log d)^2 < (L3 − 1) d` — no crash on the collar;
- the effective n-log bound on the telescoped form caps the next depth:
  `d' ≤ polylog(d)` — no spike from the collar;
- the degenerate stem `m~ = 1` is closed exactly by lifting the exponent.

**Consequence if it lands.** The 2-power skeleton can never finance
clearance: under the tower horn, every financing spike must be converted
from already-held mantissa height — a structural constraint on any upper
law at
[[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]]
entry 7.

**Posed sub-problem.** Instantiate the constants: extract the exact
two-log (p = 2) and n-log constants from their published effective forms,
verify the collar reduction hits the theorems' hypothesis shapes (the
number of logarithms, the height normalizations, the degenerate cases), and
record no-crash and no-spike as statements with explicit `C0, C1` and
domain. The reduction — not the numerics — is the risk: the scan below
validates NO analytic constant.

**Machine evidence (consistency, not proof).** Exact scan, zero failures:
on the tube `m~ = 1`, 199,999 cases (`2 ≤ d ≤ 200000`: the LTE gap formula
exact; for `d ≥ 32`, `100g < 58d` and `d' ≤ bitlength(d)^2`); on the finite
proxy collar `16·bitlength(m~)·bitlength(d)^2 ≤ d`, 645,552 cases
(`a ∈ {0,…,3}`, thirteen odd stems coprime to 3, `32 ≤ d ≤ 30000`); largest
observed gap 19 (at `d = 131072`), largest next depth 17. Wrong-LTE-parity,
forced `d' ≤ 1`, and wrong-carry-sign controls all fire (evidence/probe.py).

**Fences.**

- **Differentiation from the dead Baker-at-mantissas shape:** the
  consumption here is at the gap law's own site — the linear form's carry
  term `−(1 − 2^g)` — with the boundary at the `λ ≥ 1` locus; it asserts
  nothing about bulk orbit-determined mantissas.
- **Height darkness (why the collar is the frontier):** every published
  effective bound pays mantissa height linearly (`λ ≥ 1`, derived at this
  site), and eliminating `m` along the telescope costs term-count blowup —
  bulk mantissas are out of reach, with exactly two recorded reopening
  conditions (evidence/height_darkness_note.md).
- **Pre-registered kill test:** any divergence conclusion built on this
  route runs the creature/covariance check at `3n + c` before it is
  believed.
