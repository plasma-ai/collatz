---
name: theory/g0_cycles/L2643_bounded_lift_rank_rotation
desc: "An ordinary source with maximum less than eight times its minimum has a transitive mechanical rank permutation after canonical dyadic lifting."
tags: []
sources: []
id: L2643
statement: |
  Let a primitive nontrivial positive integer odd 3x+1 cycle have K
  states, exponents e_i, A=sum(e_i), minimum m and maximum M. If M<8m,
  put r_i=floor(log_2(M/x_i)), z_i=2^r_i*x_i and
  v_i=e_i+r_i-r_(i+1). The z_i are distinct integers in (M/2,M],
  r_i is in {0,1,2}, and v_i is in {1,2}. Sorting z_i increasingly,
  the actual successor permutation is rank j -> j+(A-K) modulo K;
  in particular gcd(K,A)=1. If q=#{i:r_i>0}, the positive cyclic gaps,
  including 2*z_min-z_max, have an unforced run of at least
  floor((K-1)/(2*q+1)) rows. Consequently
  3^floor((K-1)/(2*q+1))<=M. The complete mixed-forcing finite
  reduction in the proof separately excludes q=1,2,3, consuming
  L328's published-source-qualified effective measure.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-27T00:00:00Z
updated: 2026-12-04T05:46:56Z
---

# theory/g0_cycles/L2643_bounded_lift_rank_rotation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_proof|_proof]]: An ordinary source with maximum less than eight times its minimum has a transitive mechanical rank permutation after canonical dyadic lifting. Proof and scope.

***

The small ordinary additive term preserves numerator ordering for heights
at most two. Changed forcing can reverse that order, so this is not a
claim about every integral rational-cycle scaling. It provides a sharper
normal form in a restricted class, alongside the unrestricted gap graph.

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The universal ordinary-source supplier and
L526 remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|shared exact evidence]] states the complete
finite domains and controls. The written argument supplies each reduction
from an unbounded source to the finite arithmetic; the checker does not
infer such reductions from a census.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic sketch]] records the remaining
ordinary target-existence problem and the tested repairs.
A reported extension of the coprimality clause from `M<8m` to `M<=9m`, which a second reader judged to stand, is on
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|the source-arithmetic sketch, beside its item 2]].
The rank rotation is not extended there.
