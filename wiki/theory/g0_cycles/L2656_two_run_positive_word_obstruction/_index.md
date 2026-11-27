---
name: theory/g0_cycles/L2656_two_run_positive_word_obstruction
desc: "A positive word with coprime K<A<2K cannot have exactly two consecutive runs in its prefix transversal."
tags: []
sources: []
id: L2656
statement: |
  Let e be a positive integer word of length K and sum A with
  K<A<2K and gcd(K,A)=1. Set S_i=sum_(j<i)e_j and
  E={K*S_i-A*i:0<=i<K}. The finite integer set E does not have exactly
  two maximal runs of consecutive integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:03Z
---

# theory/g0_cycles/L2656_two_run_positive_word_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2656_two_run_positive_word_obstruction/_proof|_proof]]: A two-run transversal has a nonpositive decoded letter in the stated density range.

***

**Standing.** Author-recorded mathematics by Plasma AI, tier 0. No
independent review or Lean warrant is claimed. The complete argument is
in [_proof.md](_proof.md). The [[research/g0_cycles/trace_integrality/cofactor_descent/_index|cofactor descent argument]]
states the implication toward ordinary cycle exclusion and its remaining gaps.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/cofactor_descent/evidence/_index|evidence contract]] separates finite checks
from the written infinite reductions. No ordinary cycle exclusion is
inferred from a finite sample or from a changed-forcing control.

## Roadmap

The stated result is complete at author standing. The ordinary periodic
supplier and the far/all-gcd cases remain open in the linked research.
