---
name: theory/spine_potential/L26_schema_v1_reduction/evidence
desc: |
  Machine evidence for L26: block-algebra cross-checks over three
  maps, a standalone exact-arithmetic certificate checker, threshold
  exactness in both directions, stall-guard legs, and mutation
  falsifiability.
tags: []
sources: []
created: 2026-07-23T12:20:00Z
updated: 2026-12-09T06:58:27Z
---

# theory/spine_potential/L26_schema_v1_reduction/evidence

[[theory/spine_potential/L26_schema_v1_reduction/_index|..]]

[[theory/spine_potential/L26_schema_v1_reduction/evidence/main.py|main.py]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/_index|verify/]]: Independent verification records for L26: refutation_review_2/ holds the
fresh-context refutation-charge whole-claim review of the 2026-10-07
repaired statement (verdict refutation-failed; grade PASS, tier 1 asserted
while L24 and L25 stand at tier >= 1 with no stale mark), cited by L26's
tier 1; refutation_review/ covers the 2026-09-18 text and warrants no tier
for the repaired statement. Both decline tier 2 for want of a fidelity audit
of Collatz.L26.claim.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py
```

Pass `--quick` to narrow the B1/B2 ranges and threshold grid; both modes finish
under a second and exit 0 when every check passes. All arithmetic uses exact
Python integers and `Fraction` with standard library imports only.

The program runs six deterministic checks: (B1) greedy determined block windows
and landing classes across `3n + 1`, `3n - 1`, and `5n + 1` at depths 3, 6, and
9; (B2) exact affine form and divisibility for odd starts and lengths 1, 2, 3,
and 5; a standalone `(C1)`–`(C4)` certificate checker with positive and negative
controls; two-sided `(C4)` threshold exactness on a deterministic grid; the
stall-guard bound and its firing mutation without the `floor(gmax/gmin) + 1`
term; and threshold-lowering mutation falsifiability. The checks test finite
instances and controls only; the proof of L26 stands on the card and proof page.
