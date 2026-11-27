---
name: theory/models_computation/L7710_exact_minplus_word_quotients/evidence
desc: "Small defining matrices, complete word tables, finite weighted correspondence certificates, and exact replay."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7710_exact_minplus_word_quotients/evidence

[[theory/models_computation/L7710_exact_minplus_word_quotients/_index|..]]

[[theory/models_computation/L7710_exact_minplus_word_quotients/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/main.py`.
Full and quick modes have identical coverage and normally take under a
minute. Python integers check every retained table and potential identity;
Z3 checks six unbounded linear-integer invariant implications. Any unknown
solver result fails the check. The entry point writes nothing.

The small matrix inputs arose from finite edge synthesis. The tables and
potential certificates are inputs whose entire mathematical meaning is
recomputed by the checker. The 20916-state product is regenerated, not
stored as a success summary. Literal evaluations through 10000 and the
two infinite-family formulas at selected exponents supplement the
[all-word proof](../_proof.md). They do not replace it or prove Collatz
descent. All evidence is author-recorded.
