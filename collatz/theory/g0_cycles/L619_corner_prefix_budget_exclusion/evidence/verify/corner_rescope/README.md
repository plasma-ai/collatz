---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/README
title: L619 independent verification harness
desc: Rerun instructions and leg inventory for the batch subject-5 harness preserved for L619.
tags: []
sources: []
created: 2026-07-30T17:40:31Z
updated: 2026-09-05T00:54:50Z
---

# L619 independent verification harness

***

These programs are verifier-owned, standard-library-only, and use exact integer
or rational arithmetic.  They do not import the frozen author's implementation.
Run the complete battery from the repository root:

```sh
env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/run_all.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l619/harness
```

`run_all.py` runs every real leg and then its planted control.  A real leg must
exit 0; its control must print `CONTROL FLIPPED` and exit nonzero.  Individual
legs accept `--control`; `leg5_author_run.py` additionally needs `--repo-root`
and `--out-dir`.

The disjoint routes are:

- `leg1_mechanism.py`: deterministic 127-bit orbit sampling to all prefix
  lengths through 122, with independent affine, budget-sum, and integer-pair
  states.
- `leg2_swap_rmin.py`: cell-first enumeration of all feasible small
  `(A,K,k,f)` tails, rather than enumeration of completed words.
- `leg3_caps_chain.py`: a rigorous exact-rational logarithm enclosure certifies
  the enormous power comparison defining the floor without constructing
  `2^A` or `3^K`.
- `leg4_closure_exclusion.py`: formal-word affine closure enumeration and
  independent replay of every positive integral closure through length 14.
- `leg5_author_run.py`: frozen-byte extraction and reproducibility grading of
  the author's separate evidence program.

