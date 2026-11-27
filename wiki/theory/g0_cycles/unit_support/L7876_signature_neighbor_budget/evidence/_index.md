---
name: theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence
desc: |
  Exact finite signatures, signed coset reconstructions, counterexamples and inverse-period checks.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence

[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|..]]

[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py

The driver rebuilds all inputs and every finite result under ignored
output/. A module can read a file generated earlier in that same run;
no saved output or private file is an input. Exact integer and rational
arithmetic is used throughout, including rational matrix ranks. Safety
caps raise errors instead of certifying truncated searches. All declared
domains run by default, with no quick-mode substitution.

The driver covers literal controls, finite coefficient and parity
checks, full jump-set counts through length twelve, corrected prime-width
thresholds, the joint residue-avoidance graph, same-word sign transport,
39 rational disconnected-selector sources, all 1352078 selectors on
the 23-row coprime path, the forward shared-chord census, eleven
conditional complete integer-coset reconstructions, signed triple and
higher-arity closures, the 4993274-candidate height/sign search, and
130 inverse-period phase-seed trials. Every displayed row, support
containment and source coefficient representation is recomputed.

The coset reconstruction imports local Pell arithmetic by repository
path from L7856's retained evidence. Its *completeness* remains
conditional on that claim's finite-index reduction. Similarly the
universal counting theorems L7876 and L7877 are conditional on its label
injection. Successful computation does not independently verify either
premise. Literal identities, finite search counts and L7879's elementary
integrality law need neither premise. The universal arguments are the
written proofs, not extrapolations from these finite tests.
