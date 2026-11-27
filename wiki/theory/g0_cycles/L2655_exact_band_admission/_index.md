---
name: theory/g0_cycles/L2655_exact_band_admission
desc: "Full-determinant admission exactly characterizes a literal integer return at any fixed finite height."
tags: []
sources: []
id: L2655
statement: |
  Fix a positive integer schedule v of length K, A=sum(v), D=2^A-3^K>0,
  and an integer H>=0. Put S_i=sum_(j<i)v_j and c_i=3^(K-1-i)*2^S_i.
  There is a positive integer periodic return Z with actual heights
  h_i=nu_2(Z_i)<=H and 2^v_i*Z_(i+1)=3Z_i+2^h_i if and only if
  some h in {0,...,H}^K satisfies v_i-h_i+h_(i+1)>=1 for every cyclic
  index and D divides sum_i c_i*2^h_i. Every such return satisfies
  B_i<=Z_i<=2^H*B_i, where B is the positive rational periodic solution
  with unit forcing. No coprimality of K,A is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:03Z
---

# theory/g0_cycles/L2655_exact_band_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2655_exact_band_admission/_proof|_proof]]: Full-determinant admission is equivalent to a positive literal integer return at any prescribed finite height.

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
