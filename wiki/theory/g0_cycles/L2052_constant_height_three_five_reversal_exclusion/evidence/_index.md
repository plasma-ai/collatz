---
name: theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/evidence
desc: "Executable exact author evidence for L2052."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/evidence

[[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/_index|..]]

[[theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/evidence/main.py|main.py]]: ...

***

The exact certificate asset contains all 3125 lexicographically ordered
selectors and 2065 distinct rational dual vectors. `util/dual_certificate.py`
reconstructs the rational constraint matrix, checks every dual sign, every
reduced cost and the bound 6/125. It uses only the standard library and the
shared harness; the floating solver that originally proposed the vectors is
not a verifier dependency. A changed or incomplete selector domain fails.

The scalar modules check all 64<=t<5000 (three reversals) and
106<=t<5000 (five reversals), pin the two and zero survivor sets respectively,
and check the exact infinite-tail base inequalities. Additional tests use
69 three-reversal formula samples and 65 generic unrollings at each of
k=3,5,7. The geometric limiting identity is checked over rational r=8/5
at k=3,5,7,9,15,21; the symbolic identity in the research page covers the
actual logarithm. Shared word code is in L2051. Runtime is about tens of
seconds to a few minutes, chiefly exact certificate replay.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2052_constant_height_three_five_reversal_exclusion/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
