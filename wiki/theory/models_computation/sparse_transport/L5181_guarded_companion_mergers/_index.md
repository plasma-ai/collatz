---
name: theory/models_computation/sparse_transport/L5181_guarded_companion_mergers
title: "L5181: Guarded original-companion mergers and their exact cost"
desc: "Closed returns and maximal common odd runs end in a literal merger with the original half-rank companion, with both quotient clocks retained."
tags: []
sources: []
id: L5181
statement: "Let R=2^j v>2, j>=1, gcd(v,6)=1, H=R-1 and p=R/2-1. Their natural odd prefixes reach X=3Y+2 with Z_0=Y+8=3^(j-1)v+7<8R^2-100. Suppose this pair follows t>=1 legal closed returns C_k, k>=7, each optionally followed by its maximal common odd run G_s, and ends at Z=2 mod4. If h is the number of nonempty common odd runs and epsilon records a nonempty common halving tail after the terminal EE/EO merger, its actual Q clocks are q_X=6t+1 and q_Y=4t+1+h+epsilon-1_(j=1). The exact source difference is a coboundary with ell1 correction norm at most g=q_X+q_Y<=11t+3, and the companion canonical rank is at most R/2. In particular t<=4 satisfies 9^g(R/2)^8<8^g R^8."
status: proved
tier: 0
depends_on: ["L5150", "L5169", "L5162"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# L5181: Guarded original-companion mergers and their exact cost

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_proof|_proof]]: Closed returns and maximal common odd runs end in a literal merger with the original half-rank companion, with both quotient clocks retained.

***

Let R=2^j v>2, j>=1, gcd(v,6)=1, H=R-1 and p=R/2-1. Their natural odd prefixes reach X=3Y+2 with Z_0=Y+8=3^(j-1)v+7<8R^2-100. Suppose this pair follows t>=1 legal closed returns C_k, k>=7, each optionally followed by its maximal common odd run G_s, and ends at Z=2 mod4. If h is the number of nonempty common odd runs and epsilon records a nonempty common halving tail after the terminal EE/EO merger, its actual Q clocks are q_X=6t+1 and q_Y=4t+1+h+epsilon-1_(j=1). The exact source difference is a coboundary with ell1 correction norm at most g=q_X+q_Y<=11t+3, and the companion canonical rank is at most R/2. In particular t<=4 satisfies 9^g(R/2)^8<8^g R^8.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies Q and canonical ranks]], [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies both literal closed words]], and [[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162 consumes the eighth-power payment guard]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The finite calculations and exact
witnesses are checked by [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|the continuation evidence]].
Its computations do not replace the universal mathematical arguments.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its remaining
application gap is described in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits|the source transport continuation]].
No all-source occupation bound or convergence theorem is claimed.
