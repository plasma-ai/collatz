---
name: wall/foundations/L586_recorded_transport_pair_form/verification_record
desc: |
  Adopted candidate verification record for the five component lemmas and the
  explicit boundary between those verdicts and the repaired assembly.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-07-29T23:28:42Z
---

# wall/foundations/L586_recorded_transport_pair_form/verification_record

An isolated fresh-context verifier audited the six frozen D1--D3 claims at
commit `000f274e3b86af8167b2a0700c6a80094d9da96b`.  The claim-level
disposition and the verifier-authored executable leg are adopted locally in
this claim; no external worktree or session artifact is required to interpret
or rerun them.

Candidate verdicts in that report:

| Clause | Verdict |
|---|---|
| 1a, germ coboundary splitting | refutation-failed |
| 1b, end-bit formula | refutation-failed |
| 1c, primitive word/component bijection | refutation-failed |
| 1d, disjoint-union factorization | refutation-failed |
| 1e, untransported order generator | refutation-failed |
| 1f, old deletion assembly | refuted-as-stated |

The deletion-form assembly failed because the admitted global bit \(c\) is
itself a factoring invariant while the twins' unmarked word partitions
agree.  L586 classifies the interface by a pair that retains the bit and
proves sharpness of the second coordinate; its statement further covers the
whole line, with the cyclic classification as the eventually-periodic
sub-case.

The report also found that the source artifact's promised exact component
checks lived only at uncommitted scratch paths.  The filing-time repair is the
self-contained primary `evidence/main.py`, whose default output is in its
canonical `output/` home.  The verifier's structurally disjoint integer-orbit
leg is preserved unchanged at `evidence/verify/lot1_integer_orbits.py`, with a
claim-local driver at `evidence/verify/main.py`.

The five surviving component verdicts cover the cyclic component claims
only.  They do **not** verify the pair-form assembly, and they do not touch
the full-interface clauses (sign purity, itinerary injectivity, tail-class
completeness) at all.  L586 remains tier 0 until the whole full-line
statement, including sharpness and scope, survives its own charged pass and
the commissioning parent countersigns.
