---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/symbolic_boundary/README
title: Subject (f) harness — symbolic boundary and exact ledger
desc: |
  The verifier's subject-(f) harness note, adopted: the complete symbolic
  quotient-table replacement for the author's forward sweeps, the T1
  ledger check on every all-odd word in bound with its charge-two
  control, and the two fixed-origin states that disprove the exact
  successor-capital consequence.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject (f) harness — symbolic boundary and exact ledger

***

`symbolic_boundary_and_ledger.py` uses exact Python integers. It replaces the
author's large forward `(D,b)` sweeps with a complete symbolic quotient table
modulo `2^(e+1)` and computes fixed-origin representatives by a closed deposit
sum. It also checks the T1 telescoping identities on every all-odd word within
the stated bound.

Rerun, from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/symbolic_boundary/symbolic_boundary_and_ledger.py --max-blocks 12
```

Expected: `SUBJECT F SYMBOLIC BOUNDARY PASS` with 1,024 residue cells, 56 keys
and 8 undecided capital-2 keys; `T1 LEDGER PASS` over the 43 all-odd words (six
containing rides); the charge-two red witness; and the two-state
exact-successor-capital refutation.

The printed pair `(1,2,1,1)` and `(1,2,2,2,1,1)` is a failing input for the
page's unqualified exact-successor-capital consequence inside its displayed
`d=1, psi>=3` twin-ride clause: the filed key is identical and both funded
successor rails equal 1, but the full successor capitals differ (2 against 3).
The printed charge-two witness is the failing input for the T1 ledger leg: an
exact ride drops three plus-rail bits, so the two-bit mutation is rejected.

## Adoption

The leg is adopted with two declared repairs: its docstring's rerun line, like
the invocation on this page, names the committed copy instead of the verifier's
working directory, and its pass banner names the subject rather than the batch
label it was frozen with. No assertion, datum, or verdict path changed.
The route already carries a driver re-implementing this counterexample at
`evidence/util/verifier_counterexample_check.py`; this is the original attack it
came from, kept runnable. The subject verdict — refuted-as-stated, with T1's
exact ledger and T3's parity decision boundary surviving and the
exact-successor-capital increment disproved — is carried on the route page and
in
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/report|the
adopted six-claim batch report]]. Neither the harness nor its adoption asserts a
tier.
