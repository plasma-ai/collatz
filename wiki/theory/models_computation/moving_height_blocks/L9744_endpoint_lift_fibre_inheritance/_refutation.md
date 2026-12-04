---
name: theory/models_computation/moving_height_blocks/L9744_endpoint_lift_fibre_inheritance/_refutation
desc: |
  Backward inheritance of an empty unpaid fibre under a native endpoint insertion is false at the same original-source cutoff.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9744_endpoint_lift_fibre_inheritance/_refutation

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

Take z=3049, J=2. Complete native enumeration of all 1,524 odd originals
3 through 3049 gives F_2(3049;3049)=empty. But

    1055 -> 10151 -> 12197 -> 21991,
    12197=4*3049+1,
    B(3049)=B(12197)=21991.

Every displayed endpoint is at least the unchanged original 1055, which is
below both 3049 and 21991. Also 3 does not divide 3049. The lifted fibre at
cutoff 3049 is exactly {1055,2111}. These exact finite facts are rebuilt in
evidence/util/bellman_checks.py, including the native words and all local
carry identities.

The first two words of 1055 are (1,1,1,1,2,2,1,1,1) and
(1,1,2,1,2,2,1,1,3), with (t,A,C)=(9,11,23683) and (9,14,33515).
The block of 3049 has word (2,1,1,1,2,1,1,1,1,2) and (t,A,C)=(10,13,109871).
Its lift changes the first valuation to 4, gives A=15,C=380435, and keeps
the endpoint 21991. Thus every required height and valuation is native.

The refutation concerns incoming prefixes to different family members.
It leaves intact forward minimum-source dominance after paths meet at one
identical endpoint. A valid repair queries their common next boundary or
uses the finite parameter cutoff, without copying the base member's empty
incoming fibre to its lifts.
