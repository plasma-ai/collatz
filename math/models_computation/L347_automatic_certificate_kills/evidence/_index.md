---
name: models_computation/L347_automatic_certificate_kills/evidence
desc: |
  Machine evidence for L347: family and block form re-derived
  (|F| = 2587, cmax = 35, exact u (0,0)^t v at every window point),
  the solver-free 3-state kill (4.25M complete machines, zero
  survivors at all six exponents, relaxed-closure variant, the exact
  40-survivor residue control at m = 33), the collapse lemma
  forward/backward with mutation controls, pumping mechanics on
  random machines, the two-state control, and pinned-asset
  consistency for the SAT-derived N = 4 window. Quick ~5 s, full
  ~30 s.
tags: []
sources: []
created: 2026-07-23T21:23:11Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L347_automatic_certificate_kills/evidence

[[models_computation/L347_automatic_certificate_kills/_index|..]]

[[models_computation/L347_automatic_certificate_kills/evidence/main.py|main.py]]:
Re-derives the valid chain family of the offsets {1, ..., 79} at depth 25 with
its exact block form, then exhausts all 4,251,528 complete 3-state machines
against the family obligations -- zero survivors at every window exponent in
[38, 44), the m = 33 control leaving exactly 40 -- plus the Lemma C collapse
identity checked forward, backward, and under mutation against raw orbits, the
Theorem P pumping bookkeeping, the 2-state control, and the pinned K4 asset
provenance (the twelve SAT window verdicts are consumed, not re-run). Exact
integer arithmetic in every verdict path; runtime as measured on the claim
page.

***

Entry point `main.py` (`--quick` for the reduced sweep). The leg
inventory, expected verdicts, and the re-run/pinned split for the
N = 4 window are documented in the module docstring and on the claim
page. Exit 0 iff all checks pass; exact integer arithmetic in every
verdict-bearing path; deterministic (fixed seeds).

The pinned inputs under `assets/` are provenance records of the
original SAT-derived window runs (N = 3 and N = 4 verdicts + cores)
and the nine-obligation core used by the residue control; `main.py`
checks their consistency against the re-derived family but does NOT
re-establish the twelve N = 4 UNSAT verdicts — that requires a SAT
solver (see the claim page's scope note).
