---
name: theory/g0_cycles/L2644_shared_window_admissibility
desc: "An infinite family of primitive changed-forcing sources has fully shared target determinant five but no admissible vanishing block of length three."
tags: []
sources: []
id: L2644
statement: |
  For each integer s>=0 put r=5+140s and form e by repeating
  (1,1,1,1,2,4,3) r times and replacing its first 4 by 8. With K=7r,
  A=13r+4, D=2^A-3^K, S_i=sum_(j<i)e_j,
  rho_e=sum_i 2^S_i*3^(K-1-i),
  b=D/gcd(D,rho_e), this is a primitive positive odd integer 3x+b
  cycle with gcd(K,A)=1, A<2K, D=5 modulo 25 and 5 not dividing b.
  Its unit sequence a_j=2^S_j*3^(-j-1) modulo 5 has whole-period
  sum zero and exactly 2r vanishing consecutive blocks of length three.
  Every such block requires a nonpositive closing exponent for target
  counts (3,5); every phase with positive closing exponent has nonzero
  block sum. Thus full target-determinant sharing and arbitrarily large
  source length do not force an admissible fixed-cell return on the
  changed-forcing domain.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# theory/g0_cycles/L2644_shared_window_admissibility

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2644_shared_window_admissibility/_proof|_proof]]: An infinite family of primitive changed-forcing sources has fully shared target determinant five but no admissible vanishing block of length three. Proof and scope.

***

This obstruction preserves one complete integer source, literal closing exponents and coprime totals. Its forcing varies; it does not supply an ordinary countercycle.



**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L526 and ordinary-source target existence
remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_transport/evidence/_index|shared exact evidence]] records its complete
domains, retained inputs and controls. Finite observations do not replace
the written universal argument.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_transport/_index|ordinary-source transport sketch]] separates its use
from the missing target-existence implication.
