---
name: theory/models_computation/pair_trace/L7841_syracuse_block_norm_obstruction
desc: "The correct Syracuse affine-offset recursion has unrestricted fixed-block Fourier norms approaching one."
tags: []
sources: []
id: L7841
statement: |
  Let G_i be independent with Pr(G_i=a)=2^-a, a>=1, and let
  S_0=0 and S_n=(3S_(n-1)+1)2^-G_n modulo 3^n.
  Its Fourier recursion is phi_n(xi)=sum_(a>=1)2^-a e_(3^n)(xi 2^-a)
  phi_(n-1)(xi 2^-a modulo 3^(n-1)). Let K_n be this operator
  on arbitrary bounded functions at the unit frequencies. For Q=3^n,
  xi=2^M, |K_n K_(n-1) 1(xi)| is at least
  1-(5pi/2)2^M/Q-2(M+1)2^-M. Choosing 2^M comparable to sqrt(Q)
  makes this tend to one. The same holds for every fixed block length,
  so no uniform unrestricted fixed-block contraction below one exists.
  This does not disprove exponential decay of the particular sequence phi_n.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7841_syracuse_block_norm_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7841_syracuse_block_norm_obstruction/_proof|_proof]]: Complete argument and precise limits for L7841.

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
