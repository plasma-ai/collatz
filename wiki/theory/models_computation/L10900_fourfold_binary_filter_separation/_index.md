---
name: theory/models_computation/L10900_fourfold_binary_filter_separation
title: "Fourfold binary filter separation"
desc: "Direct geometric separation is open beyond the all-unit-root case; finite searches do not supply a universal selector."
tags: []
sources: []
id: L10900
statement: |
  Open inequality: for every nonzero binary word of length B with
  minimum primitive rational forward recurrence F in Z[X] of degree h>=1
  and B>=4h, lambda=243/128 satisfies lambda^(B-h)|F(lambda)|>||F||_1.
  The leading coefficient is positive; denominator clearing and primitive
  content are included in F.
status: open
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# Fourfold binary filter separation

[[theory/models_computation/_index|..]]

***

**Statement.** Open inequality: for every nonzero binary word of length B with minimum primitive rational forward recurrence F in Z[X] of degree h>=1 and B>=4h, lambda=243/128 satisfies lambda^(B-h)|F(lambda)|>||F||_1. The leading coefficient is positive; denominator clearing and primitive content are included in F.

[[research/models_computation/source_sensitive_nonvanishing/selection_limits|The selection analysis]] gives finite first tests and three exact failure points. [[theory/models_computation/L10895_finite_binary_recurrence_height/_index|The height theorem]] does not by itself pay factor-four evaluation.

**Standing.** Unproved. A proof would improve a restricted source consumer; the high-complexity supplier would remain missing.

**Verification.** Open proposal with author finite checks; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

- [ ] Prove the fourfold geometric separation inequality $\lambda^{B-h}|F(\lambda)| > \|F\|_1$ for minimum primitive recurrences at $B \ge 4h$ beyond the all-unit-root case, or construct a counterexample.
- [ ] Pair a proof with the restricted source consumer in [[research/models_computation/source_sensitive_nonvanishing/selection_limits|the selection-limits analysis]] while separately addressing the high-complexity supplier.
