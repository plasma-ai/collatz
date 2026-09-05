---
name: theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness
desc: |
  The independent verification wave's self-contained harness:
  run_all.py drives every bounded exact-arithmetic leg after a
  source-isolation check, common.py carries the local helpers, and
  the four lot legs re-check Lot A (collision kernels and finite
  sections; operator capacity) and Lot B (integer structure; the
  word-first route) by routes structurally disjoint from the author
  constructions they audit.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/_index|..]]

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/common.py|common.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/lot_a_components.py|lot_a_components.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/lot_a_operator_capacity.py|lot_a_operator_capacity.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/lot_b_integer_structure.py|lot_b_integer_structure.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/lot_b_word_first.py|lot_b_word_first.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/run_all.py|run_all.py]]: ...

***

The harness is deliberately sealed: run_all.py refuses to run unless
every leg imports only the standard library and common.py, so no
project or frozen-artifact code can leak into a verdict. The lot legs
choose constructions the audited pages do not use — algebraic
collision witnesses, an asymmetric cut sweep, integer-side checks
with no 2-adic conjugacy — so shared bug classes are excluded.
