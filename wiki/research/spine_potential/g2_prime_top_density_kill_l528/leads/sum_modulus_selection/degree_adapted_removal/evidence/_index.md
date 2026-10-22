---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/evidence
desc: |
  Exact least-scale and polynomial-cancellation checks, including unequal
  degree allowances, a correction coset, and both outputs on the fully
  rechecked qualifying r=891 source. No asymptotic selection is tested.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T03:29:17Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`, from
the repository root. The default and `--quick` have the same complete
finite coverage and take several seconds. Every guard remains active
under `python -O`; failure returns a nonzero exit code. Nothing is written.

The input is the existing literal
`c_local_removal/evidence/assets/removal.json.gz`, relative to the
sum-modulus selection folder. The unchanged `c_local_removal/evidence/main.py`
checks its sign channels, balanced orders, actual F_5 jump, both ranks,
complete signed scan and original scalar failure/repair. Its runtime
helper is `primitive_order_basis/evidence/util/primitive.py`. The new
checker calls that full input check, then constructs the degree-adapted
multipliers independently. The older checker's separate r569/570
calibration is not part of this entry point.

The small domain consists of the 2016 coprime nonzero pairs
-10<=u<=10, 1<=v<=10 and independent allowances 0<=k_U,k_V<=3.
It checks the least 3-adic scale, both represented evaluations, digit
norms and corrections. The large input checks actual degree, integral
division, order, determinant, content, coefficient height and modular
escape. It distinguishes the multiplier cost bound from actual output
height: the unrecombined canonical output has 4840 bits, while its
triangle bounds have 5263 bits. The row change recovers the 1321-bit
selector. Negative controls reject an invalid denominator, too small a
scale and a zero coset direction passed off as factor removal.

Python's standard library, python-flint with one thread, and the shared
`tools.Checker` and `evidence_parser` are the declared dependencies.
No discovery search, private witness, random source, cached success,
library PDF or external theorem is required. The whole-family count
and its exact budget comparison have written noncomputational proofs
on their owning page; this checker confers no additional scope on them.
