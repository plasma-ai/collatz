---
name: theory/g1_tower/L3319_odd_unit_head_obstruction/evidence
desc: |
  Exact checks of both residual recurrences, the coefficient and positive-head
  bounds, the forced literal recurrence, and the original cyclic roots.
tags: []
sources: []
created: 2026-10-28T04:50:25Z
updated: 2026-10-28T05:05:42Z
---

# theory/g1_tower/L3319_odd_unit_head_obstruction/evidence

[[theory/g1_tower/L3319_odd_unit_head_obstruction/_index|..]]

[[theory/g1_tower/L3319_odd_unit_head_obstruction/evidence/heads.json|heads.json]]: ...

[[theory/g1_tower/L3319_odd_unit_head_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3319_odd_unit_head_obstruction/evidence/main.py
```

The deterministic driver reconstructs the countermodel, verifies exact
residual identities at both dyadic points, and checks the inequalities
at explicit degrees without floating-point decisions. It also checks
the finite polynomial-head inequality on positive series, reconstructs
the forced literal recurrence for seed seven, and retains the minus-sign
and multiplier-five cyclic roots. The two explicit rows in
[heads.json](heads.json) belong to literal clock-one sources with one
support defect at index twelve, or a defect at every multiple of twelve.
The driver reconstructs their entire source prefixes, certifies the
omitted infinite tails, and checks both positive-head certificates and
paid margins using all original-prefix coefficients and evaluated content.
Runtime is a few seconds; no quick
mode or cached output supplies evidence. The proof supplies the theorem
for every D>=256 and the two infinite limiting identities.
