---
name: research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/README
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

[[research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/_index|..]]

Frozen commit:
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  The verifier extracted every
target from that commit and did not read a working-tree target.  The preserved
legs use exact integer or `fractions.Fraction` arithmetic and do not import an
author module.

## Subject A / TRANSPORT2 verdict (verbatim)

- Transport, reconciliation, gcd redundancy, beta inventory, phase/order
  certificates, scoped census counts, zero aggregate improvement, and the
  two-sheet closed form: **refutation-failed** as individual fragments.
- Endpoint-binder consequence: **refuted-as-stated**.
- Candidate verdict on TRANSPORT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

## Subject B / DRIFT2 verdict (verbatim)

- Corrected turn/straight displays, separate beta transport, and combined carry:
  **refutation-failed** as mathematical fragments.
- Claimed `three_twist.py` check count: **refuted-as-stated**.
- Candidate verdict on DRIFT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

Subject A's exact witness is
`(5,3)->(8,5)`, plus sheet, multiplier `3`: `z=[3*5]_13=2` raises the
`t=0` bound from `3` to `8`, while the aggregate remains `3` at interior
`t=1`. Subject B's false surface says four checks; the script executes five:
N2(i), N2(i-b), N2(ii), N2(iii), N2(iv).

Run from the repository root:

```sh
python3 collatz/research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/transport2_disjoint.py
! python3 collatz/research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/transport2_disjoint.py --mutate-drop-negative-multiplier
python3 collatz/research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/drift2_disjoint.py
! python3 collatz/research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/drift2_disjoint.py --mutate-turn-power
```

Each positive command must exit zero with its `LOT_*_DISJOINT_PASS` sentinel.
Each mutation command must exit nonzero at the named check.  These are
candidate verifier verdicts only.

## FIFTH frozen verdict at pin 078a0492

At frozen commit `078a0492eb6911dc3263b4f392ff34aa1f0e526e`, the independent
candidate verdict was **refutation-failed**. Backwards generation of each
global 3-smooth witness reproduced the repaired denominator/binder surfaces
without sharing the author's per-offset enumeration order.

`$ARTIFACT_ROOT` is a directory holding the `math/` tree of frozen commit
`078a0492eb6911dc3263b4f392ff34aa1f0e526e` (the layout the leg reads); from the
repository root:

```sh
ARTIFACT_ROOT="$(mktemp -d)"
git archive 078a0492eb6911dc3263b4f392ff34aa1f0e526e math | tar -x -C "$ARTIFACT_ROOT"
```

```sh
python3 collatz/research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/evidence/verify/fifth_frozen_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/fifth_frozen.json
```

This records a candidate frozen-pin verdict and makes no tier promotion.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`lot_a_disjoint.py` as `transport2_disjoint.py`, `lot_b_disjoint.py` as
`drift2_disjoint.py`, `wave5_lot_c_disjoint.py` as `fifth_frozen_disjoint.py`.
This is path maintenance only, recorded in Git; no check, datum or verdict was
edited.

Preserved labels. `transport2_disjoint.py` and `drift2_disjoint.py` keep the
verifier's batch labels ('Lot A' for TRANSPORT2, 'Lot B' for DRIFT2) in their
module docstrings; under the preserved-labels rule of `wiki/math_authoring.md`,
labels inside frozen legs are kept and noted here rather than rewritten.
