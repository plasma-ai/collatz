---
name: g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts, surviving fragments, exact reruns, and
  mutation inputs for the preserved disjoint verification legs.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-07-31T07:15:00Z
---

# Independent verification record

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/_index|..]]

Frozen commit:
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  The verifier extracted every
target from that commit and did not read a working-tree target.  The preserved
legs use exact integer or `fractions.Fraction` arithmetic and do not import an
author module.

## Lot A / TRANSPORT2 verdict (verbatim)

- Transport, reconciliation, gcd redundancy, beta inventory, phase/order
  certificates, scoped census counts, zero aggregate improvement, and the
  two-sheet closed form: **refutation-failed** as individual fragments.
- Endpoint-binder consequence: **refuted-as-stated**.
- Candidate verdict on TRANSPORT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

## Lot B / DRIFT2 verdict (verbatim)

- Corrected turn/straight displays, separate beta transport, and combined carry:
  **refutation-failed** as mathematical fragments.
- Claimed `three_twist.py` check count: **refuted-as-stated**.
- Candidate verdict on DRIFT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

Lot A's exact witness is
`(5,3)->(8,5)`, plus sheet, multiplier `3`: `z=[3*5]_13=2` raises the
`t=0` bound from `3` to `8`, while the aggregate remains `3` at interior
`t=1`. Lot B's false surface says four checks; the script executes five:
N2(i), N2(i-b), N2(ii), N2(iii), N2(iv).

Run from the repository root:

```sh
python3 math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/lot_a_disjoint.py
! python3 math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/lot_a_disjoint.py --mutate-drop-negative-multiplier
python3 math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/lot_b_disjoint.py
! python3 math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/lot_b_disjoint.py --mutate-turn-power
```

Each positive command must exit zero with its `LOT_*_DISJOINT_PASS` sentinel.
Each mutation command must exit nonzero at the named check.  These are
candidate verifier verdicts only.
