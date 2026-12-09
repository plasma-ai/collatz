---
name: research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence
desc: |
  Exhaustive exact-word harness for the band form (probe.py over all
  length-14 parity words; both load-bearing mutation controls fire),
  the four-step derivation (proof_audit.md), and the adversarial
  re-derivation (adversarial_audit.md); runner RERUN.sh reproduces
  the exact checks.
tags: []
sources: []
created: 2026-07-29T20:12:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/_index|..]]

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/RERUN.sh|RERUN.sh]]: ...

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/adversarial_audit|adversarial_audit]]: Adversarial re-derivation of the band form from live L325(a) and
L326(iii): tail shift, arbitrary-M quantifier, band endpoints,
strictness, empty-count edge. No gap found; author-side pass only.

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/probe.py|probe.py]]: ...

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/proof_audit|proof_audit]]: Four-step candidate derivation of the band form; the only
non-word import is L581's existing L326(iii)/L325(c) bridge.
Tier-0 lead record.

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/_index|verify/]]: Independent verification lane for the band-form escape route: the proof-audit README and verify_band_form.py, an exact attack leg disjoint from the author probe -- it iterates actual shortcut-Collatz orbits by integer value, shifts the tail origin, recomputes odd returns by the Syracuse valuation primitive, checks the L325(c) tail-factor bridge and the local band assertions, and executes two hypothesis-teeth controls.

***

The runner is `RERUN.sh`; every decision is exact integer or rational
arithmetic, and both load-bearing mutation controls fire.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
