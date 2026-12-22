---
name: theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence
desc: |
  Check two disjoint witness classes, their reverse stops
  and the rational bounds on both delayed masses.
tags: []
sources: []
created: 2026-12-16T12:33:09Z
updated: 2026-12-16T12:35:59Z
---

# theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence

[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_index|..]]

[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/main.py --quick
~~~

Both modes take a few seconds and use the same exact calculations.
The [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/_index|reverse-word calculation from L13914]]
supplies the signed offsets and bounds for a given class and shift.
The two new reverse words are checked step by step, including
integrality, first strict crossing, final residue and unit conditions.
The checks include the costs of earlier contacts within the two
classes and of both new families on the full sample.

See the [[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof|proof]] for the
arbitrary insertion length, the comparison with first dates and
the analytic bounds for the omitted offsets and reverse words.
