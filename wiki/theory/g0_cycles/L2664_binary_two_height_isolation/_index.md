---
name: theory/g0_cycles/L2664_binary_two_height_isolation
desc: "At nontrivial ordinary source counts, a binary profile cannot preserve D/5 admission under a nonidentity change of at most two heights."
tags: []
sources: []
id: L2664
statement: |
  Suppose a nontrivial positive integer 3x+1 cycle has primitive odd
  period K, exponent total A and D=2^A-3^K divisible by 5. Set N=D/5.
  Let v be any binary word of length K and total A with rho_v=0 modulo N.
  Extend its integer prefix heights cyclically by h_(i+K)=h_i+A.
  Change at most two of the K native heights, extending the changes
  periodically, and suppose the resulting word w still has positive
  letters. If rho_w=0 modulo N, then w=v. A common normalization of
  the heights is immaterial. Thus a binary profile admitted modulo D/5
  but not modulo D cannot repair its missing fifth by changing at most
  two native heights while retaining a positive literal word.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:40:52Z
---

# theory/g0_cycles/L2664_binary_two_height_isolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2664_binary_two_height_isolation/_proof|_proof]]: A bounded nonzero sparse carry cannot vanish modulo D/5; two exact small cells and a qualified logarithmic tail complete the bound.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The infinite
tail consumes [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's qualified effective bound]]
as derived from Rhin's published proposition; it does not verify that
proposition's proof or add a new verification warrant. The proof is in
[_proof.md](_proof.md).

**Conventions.** Binary means that every exponent letter belongs to
{1,2}. For a positive word v, rho_v is its full carry
sum_i 3^(K-1-i)*2^h_i with h_0=0. Negative native heights before common
normalization use inverse powers of two modulo the odd modulus N.
The new word w need not be binary. Original source counts, not arbitrary
rational or changed-forcing counts, are the theorem's premise.

The [[research/g0_cycles/trace_integrality/cofactor_slices/paired_runs|paired-run fifth repair]]
is an application; [[research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair|general coupled repair]]
from other profiles remains outside this obstruction. The
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|retained evidence]]
checks the finite count reduction, its two exceptional cells and exact
tail certificates using:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

## Roadmap

The stated sparse isolation is complete at author standing. More changed
heights, other source-derived profiles and different-count targets remain
open construction choices; this theorem supplies no ordinary target.
