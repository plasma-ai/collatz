---
name: theory/models_computation/L9239_completed_capture_clocks
title: "Completed clocks classify two fixed-center capture languages"
desc: "Exact all-depth criteria expose permanent failures of initial minus-one and fixed minus-three heads."
tags: []
sources: []
id: "L9239"
statement: "For an S trajectory actually completed to 0, let a_z,b_z be its counts to first arrival and J(z)=b_z-2a_z. (i) If n is odd, 1<=e<=v2(n+1), m=(n+1)/2^e-1, and both trajectories complete, an excess-e zero head on n's post-odd-run tail exists iff J(n)-J(m)=e. (ii) For completed nonnegative n,m, a literal co-orbit equality whose two affine extensions agree at -3 exists iff n+3=q2^A3^B and m+3=q2^i3^j with gcd(q,6)=1, A,B,i,j>=0, and J(n)-J(m)=A+2B-i-2j. (iii) For even x in Z_2 and x_e=(x+1)/3^e-1 whose forced trajectories both complete, an excess-e companion coincidence exists iff J(x)-J(x_e)=2e. In particular initial minus-one capture fails forever at n=3; fixed minus-three capture by every smaller ordinary donor fails forever at n=13."
status: "proved"
depends_on: ["L9238"]
tier: 0
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:05:32Z
---

# Completed clocks classify two fixed-center capture languages

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9239_completed_capture_clocks/_proof|_proof]]: Zero padding gives exact necessary and sufficient count identities.

***

Use the literal map and counts of
[[theory/models_computation/L9238_zero_head_companions/_index|the companion equivalence]]. Padding a completed trajectory
by \(u(0)=0\) changes \((a,b)\) by \((1,2)\) and preserves \(J\).
No completed clock is assigned to an unfinished trajectory.

A fixed \(-3\) capture requires equality of the two affine extensions
at \(-3\), in addition to their actual endpoint equality. Heads with a
nonzero shadow displacement are outside this language. The counterexample
at 13 does not exclude such heads or ordinary descent.

**Standing.** Author-recorded proof, tier 0; no independent review or formal proof.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/companion_dynamics/evidence/_index|companion evidence]] completes every trajectory used in its
census and rechecks the finite counterexamples.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

[[theory/models_computation/L9241_normalized_companion_donors/_index|Explicit normalized donors]] permit asynchronous meetings,
which need not satisfy these clock identities.
