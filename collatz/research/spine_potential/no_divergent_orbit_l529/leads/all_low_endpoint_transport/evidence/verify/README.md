---
name: research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts, surviving fragments, exact reruns, and
  mutation inputs for the preserved disjoint verification legs.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/_index|..]]

***

Frozen commit:
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  The verifier extracted every
target from that commit and did not read a working-tree target.  The preserved
legs use exact integer or `fractions.Fraction` arithmetic and do not import an
author module.

## Subject D / ALET verdict (verbatim)

- Theorem 1 and its low-branch consequence, dictionary and endpoint ceiling,
  boundary law, scope-fenced Corollary 5, Theorem D, and digit formula:
  **refutation-failed** at their stated unconditional/conditional scopes.
- Candidate verdict on ALET as one filed package: **refutation-failed**.
  This is only a verifier candidate verdict; no tier action is asserted.

The independent endpoint automaton checked the all-low
theorem, digit formula, anchor dictionary, boundary implication, and false
converse witnesses. Conditional L601 and transfer-page scopes remain explicit.

Run from the repository root:

```sh
python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/alet_disjoint.py --max-word-length 17
! python3 collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/evidence/verify/alet_disjoint.py --max-word-length 8 --mutate-drop-letter
```

Each positive command must exit zero with its `*_DISJOINT_PASS` sentinel.
Each mutation command must exit nonzero at the named check.  These are
candidate verifier verdicts only.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check;
their printed sentinels and docstrings name the subject rather than the batch
label they were frozen with, and no check, datum or verdict was edited.
