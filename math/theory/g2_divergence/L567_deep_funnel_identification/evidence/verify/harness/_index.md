---
name: theory/g2_divergence/L567_deep_funnel_identification/evidence/verify/harness
desc: 'The rerunnable attack harness for L567: verify_l567.py, importing no claim code -- it exhausts the L543 depth-mantissa factorization on odd pairs, searches a bounded box for counterexamples to 3^(2k) != |2^A - 3^K|, enumerates <2> and <8> modulo 3^(2k) checking index 3, and byte-compares the arithmetic rider shared by L566 and L567 -- plus the README rerun and negative-control recipe.'
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L567_deep_funnel_identification/evidence/verify/harness

[[theory/g2_divergence/L567_deep_funnel_identification/evidence/verify/_index|..]]

[[theory/g2_divergence/L567_deep_funnel_identification/evidence/verify/harness/README|README]]: Rerun and negative-control recipe for the earlier batch's subject-3 attack leg verify_l567.py kept in this directory.

[[theory/g2_divergence/L567_deep_funnel_identification/evidence/verify/harness/verify_l567.py|verify_l567.py]]: ...

***

One independent leg and its recipe. Because L567 has no author
evidence, verify_l567.py reconstructs the checkable fragments
directly from the frozen statements: the depth-mantissa
factorization exhausted on odd pairs, the bounded S-unit search box,
the direct <2>/<8> subgroup enumeration at index 3, and the
byte-level comparison of the rider sentence shared with L566 — all
in Python integers, the finite search recorded as attack evidence
rather than a proof of the unbounded assertion. The README states
the rerun and negative-control invocations.
