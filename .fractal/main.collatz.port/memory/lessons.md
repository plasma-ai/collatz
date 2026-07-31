---
name: lessons
desc: |
  Durable method calibration for this node: the deep-regime pre-test,
  the out-of-sample trap on structurally correlated rungs, and the
  local gate conventions that bit once.
tags: []
sources: []
created: 2026-07-30T21:23:55Z
updated: 2026-07-30T21:23:55Z
---

# lessons

- **Deep-regime pre-test before statement selection.** On the transport
  spine, the fragile regime of any windowed-minimum statement is
  2^v >~ P_k, and it is decidable at every rung through (149,94) by a
  finite anchor-membership certificate — no coset enumeration, no
  discrete log, seconds of compute. Any candidate statement gets this
  test BEFORE selection. (The S2 selection ran two rungs exhaustively
  and still missed the failure.)
- **Out-of-sample means varying the controlling invariant.** The two
  enumerated rungs (19,12) and (27,17) share unit-quotient index 4, which
  is exactly the invariant that decides whether small chain heads at the
  critical threshold are anchors. "Two-rung-checked" was not
  out-of-sample; identify the controlling invariant and vary IT.
- **Poisson benchmarks with slack-1 cells prove nothing.** Deepest cells
  of an enumerated table can be structurally forced (anchor-locality is
  built into the lattice definition: unit q*3^gamma values are Zone I by
  construction), so apparent tightness there carries no evidential
  weight.
- **Display gate:** never file a truncated decimal (`a/b = 1.57107` is a
  ROUND-DOWN offender). Use the exact rational alone, or bracket it by
  exact rationals verified by cross-multiplication.
- **Hand-prose counts drift.** The L568 leads/_index body carries a
  hand-maintained lead count that upstream merges had already let drift;
  when filing onto a shared ladder, recount and correct in the same pass.
- **Evidence stays stdlib-only.** Scratch venvs (`tmp/keyhole-venv`)
  never become filed dependencies; filed probes run on bare python3.
