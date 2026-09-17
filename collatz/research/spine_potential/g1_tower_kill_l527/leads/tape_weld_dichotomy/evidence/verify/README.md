---
name: research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/README
title: Independent verification record
desc: |
  Two candidate verdicts on two pinned surfaces: refuted-as-stated on the
  original frozen package (inventory, exact rerun, failing inputs), and
  refutation-failed on the repaired package at pin 078a0492.
tags: []
sources: []
created: 2026-07-31T06:06:58Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

**Candidate verdict: refuted-as-stated.**  The verifier worked from a frozen commit,
used a structurally disjoint exact-arithmetic leg, and exhibited inputs that
make the leg fail.  This page records that result at tier 0; it makes no tier
promotion.

Surviving inventory: Lemmas 0--2 with their qualifiers; clauses (a)--(g);
the exact `(19,12)` `249,944` family count and `0/182/74` all-zero-band
split; lift freedom and the `H>=D` boundary; band vacuity, the integer-slice
restatement, and the null-set fence.  The sole mathematical fall was the
post-`(19,12)` principal-sheet forcing consequence, refuted at `(65,41)` by
the exact `nu=5704` certificate.

Negative controls:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/weld_dichotomy_disjoint.py --expect-counter-x 408327914157482537
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/weld_dichotomy_disjoint.py --expect-family 249943
```

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/weld_dichotomy_disjoint.py
```

Exit 0 with `RESULT PASS` is the positive control.  The negative-control
commands above must exit nonzero at the named check.  The optional first
positional argument is an output directory; it defaults to `output/` beside
the verifier.

## WELDMIN frozen verdict at pin 078a0492

At frozen commit `078a0492eb6911dc3263b4f392ff34aa1f0e526e`, the independent
candidate verdict was **refutation-failed**. Exact reverse enumeration and
greatest-bisimulation deletion reproduced MINGAP; direct modular arithmetic
reproduced the WELD counterexample and no retained clause failed.

`$ARTIFACT_ROOT` is a directory holding the `math/` tree of frozen commit
`078a0492eb6911dc3263b4f392ff34aa1f0e526e` (the layout the leg reads); from the
repository root:

```sh
ARTIFACT_ROOT="$(mktemp -d)"
git archive 078a0492eb6911dc3263b4f392ff34aa1f0e526e math | tar -x -C "$ARTIFACT_ROOT"
```

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/evidence/verify/weldmin_frozen_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/weldmin_frozen.json
```

This records a candidate frozen-pin verdict and makes no tier promotion.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`lot_a_disjoint.py` as `weld_dichotomy_disjoint.py`, `wave5_lot_b_disjoint.py`
as `weldmin_frozen_disjoint.py`. This is path maintenance only, recorded in Git;
no check, datum or verdict was edited.

Preserved labels. `weldmin_frozen_disjoint.py` keeps the verifier's batch label
('Lot B' for WELDMIN) in its module docstring; under the preserved-labels rule
of `wiki/math_authoring.md`, labels inside frozen legs are kept and noted here
rather than rewritten.
