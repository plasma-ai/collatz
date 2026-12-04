---
name: theory/models_computation/pair_trace/L7831_finite_horizon_escape_count
desc: "The first log2(N) shortcut steps admit a parity-martingale escape count with the affine carry retained."
tags: []
sources: []
id: L7831
statement: |
  For N=2^k, k>=2, and every real A>1, at most 2N^(2-A)
  positive sources y<=N have T^t(y)>N^A for some 0<=t<=k.
  The analogous 3x-1 shortcut count is at most N^(2-A).
  For 3x+1 at A=2 the finite-horizon count is zero.
  No estimate beyond k steps is asserted; the 5x+1 homogeneous
  clock has mean factor 3/2 and does not satisfy this martingale argument.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7831_finite_horizon_escape_count

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7831_finite_horizon_escape_count/_proof|_proof]]: Complete argument and precise limits for L7831.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
