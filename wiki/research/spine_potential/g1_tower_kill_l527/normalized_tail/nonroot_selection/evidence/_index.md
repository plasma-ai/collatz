---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence
desc: "Exact finite source-packet, signed-transfer, nonroot-selection and certificate-scope checks, including both controls and full-prefix modifications."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:37:10Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence/main.py|main.py]]: ...

***

From the repository root, with its prepared Python environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence/main.py
```

The default runs all six suites. `--suite packets`, `directions`,
`scope`, `records`, `tails` or `precision` selects a stated subset;
`--suite claims` runs `packets` and `directions` together.
There is no reduced `--quick` mode. The arithmetic dependencies are
the repository's `python-flint`, rational/integer utilities from
L3348 and L3350, the signed chart implementation from L3351, and
the shared `Checker`. Paths resolve from these files, not the current
directory. Checks also run under `python -O`. A failed obligation
raises an exception or returns a nonzero checker result. No output
file or cached success is an input.

The full run is intended to take under a minute and less than 2 GiB;
the exact elapsed time depends on the machine. All large objects are
recomputed from the finite parameters in the utility modules. Logarithms
are diagnostics; no proof obligation uses floating-point comparisons.

## Checked coverage

- `packets`: 44 cases. Empty-prefix guarded minima at orders
  6,12,24,48 in all three controls; early-deposit complete kernels,
  image indices, contact divisors, Hankel identities, explicit lifts
  and costs through order 48; the exponential guard-gap family at
  orders 6,12,24,48,72. Initial even gaps 1,2,3,4 are represented.
- `directions`: 74 rows. Exact signed chart transfers, including
  verified positive integer finite realizers in all three controls;
  unrestricted and prime-guard Gauss reductions; exact bank-root
  tests and full dyadic congruences. Actual seeds are 27 and 6171,
  signed 17 and five 7, at orders 8,16,24,32,48. Formal clocks and
  modified continuations retaining prefixes of lengths 8 and n/2
  use orders 16,24,32,48. Every positive certificate checks the
  exact squared-norm inequality and the independent full-residue
  mismatch at the proposed bank. Rank loss is reported explicitly.
- `scope`: width strictness and finite-valued certificate boundary
  examples; bank-root certificates allowing zero at the dyadic
  source; the rank-one odd-run Hankel test; a positive single-cut
  margin; complete prefix-pullback gcds on 1107 primitive pairs;
  256 blocks of the logarithmic-depth formal envelope in each control.
- `records`: independently constructs raw chart Hankel polynomials
  and normalized affine pencils, clearing all denominators and
  dividing the complete coefficient gcd. The logarithmic-depth
  clocks use deterministic seed 7 and orders 2--5 for a=3,5;
  the balanced three clock uses orders 2,3. Full-prefix bits certify
  the displayed selected valuations exactly. The two families are
  not identified with each other or with L1467.
- `tails`: complete specialized contact lattices on the declared
  tails of seeds 27,6171, signed 17 and five 7. Retains each actual
  tail bank; no prefix-free gain is inferred.
- `precision`: independently recomputes the full-source residue to
  check precision 2n+J_(n-1), selected exact valuations and actual-bank
  ceilings at orders up to 48. It distinguishes uniform precision
  from image index and selected valuation.

These are author checks of finite inputs. The all-order theorems are
the written proofs of
[[theory/g1_tower/L3378_prefix_contact_cancellation/_index|L3378]]
and [[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379]].
The checks do not establish the cofinal H1 estimate, a normal-cut
frequency bound, or any future property of the finite realizers.
