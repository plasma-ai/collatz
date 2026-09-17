---
name: theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness
desc: |
  The independent reviewer's self-contained harness:
  run_all.py drives every bounded exact-arithmetic leg after a
  source-isolation check, common.py carries the local helpers, and
  the four subject legs re-check Subject A (collision kernels and finite
  sections; operator capacity) and Subject B (integer structure; the
  word-first route) by routes structurally disjoint from the author
  constructions they audit.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-17T13:24:44Z
---

# theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/_index|..]]

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/common.py|common.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/run_all.py|run_all.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/subject_a_components.py|subject_a_components.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/subject_a_operator_capacity.py|subject_a_operator_capacity.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/subject_b_integer_structure.py|subject_b_integer_structure.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/subject_b_word_first.py|subject_b_word_first.py]]: ...

***

The harness is deliberately sealed: run_all.py refuses to run unless
every leg imports only the standard library and common.py, so no
project or frozen-artifact code can leak into a verdict. The subject legs
choose constructions the audited pages do not use — algebraic
collision witnesses, an asymmetric cut sweep, integer-side checks
with no 2-adic conjugacy — so shared bug classes are excluded. The four
legs are named by batch subject, and the batch vocabulary of their
docstrings and of the labels they print (which run_all.py matches) was
edited under convention 9; their checks are unchanged.
