---
name: theory/g0_cycles/L2671_two_tail_fifth_absorption
desc: "Two full-mode block substitutions absorb the fifth on tails two and three with an explicit strict maximum contraction."
tags: []
sources: []
id: L2671
statement: |
  Let b>0 be odd and let e be the primitive word of a positive odd
  integer 3x+b cycle, cyclically concatenated from 1122 and 11222.
  Put K=len(e) and A=sum(e).
  Replacing these blocks by 2121 and 12122, respectively, gives a
  nonfixed positive odd integer cycle with primitive period at most the
  original K and maximum strictly less than 697/768 times the source
  maximum M. In Y^K=2^A its full forcing and actual cofactor are obtained
  by multiplying those of the source by
  Gamma=(Y^2+8)*(256+64Y-Y^5)/(64Y^2(Y+2)). At every block boundary the
  target state is (697*x-1039*b)/576. The construction retains singular
  source support and all prime powers and count gcds.
status: proved
tier: 0
depends_on: ["L2663"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2671_two_tail_fifth_absorption

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2671_two_tail_fifth_absorption/_proof|_proof]]: Two full-mode block substitutions absorb the fifth on tails two and three with an explicit strict maximum contraction.

***

**Standing.** Author-recorded proof, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

The intermediate may be nonintegral. The actual original integer source pays the complete denominator cost before the target is admitted.

**Dependency roles.** [[theory/g0_cycles/L2663_paired_one_run_descent/_index|L2663 supplies the first full-mode paired smoothing and its boundary law]].

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
