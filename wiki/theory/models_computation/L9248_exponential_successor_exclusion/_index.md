---
name: theory/models_computation/L9248_exponential_successor_exclusion
title: "Exponential cofactors are not closed under boundary successors"
desc: "A ternary valuation excludes every exponential-cofactor successor once the current boundary exponent is at least two."
tags: []
sources: []
id: "L9248"
statement: "Let B=3^s*w-1>0 be an even S-boundary with s>=0 and positive odd integer w. Put epsilon=1 if B=0 mod4 and epsilon=0 otherwise, t=v2(3^(s+epsilon)*w+1)-2 and wprime=(3^(s+epsilon)*w+1)/2^(t+2). The next even boundary after its even step and following odd run is 3^t*wprime-1. If s+epsilon>=2 then v3(1+2^(t+3)*wprime)=1, so wprime cannot equal (9^(2^t*v)-1)/2^(t+3) for any positive integer v."
status: "proved"
tier: 0
depends_on: ["L9233"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Exponential cofactors are not closed under boundary successors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9248_exponential_successor_exclusion/_proof|_proof]]: A ternary valuation excludes every exponential-cofactor successor once the current boundary exponent is at least two.

***

The [[theory/models_computation/L9233_exact_cofactor_centers/_index|actual
boundary-pair representation]] is retained. The failure concerns closure of
the special exponential subfamily even after allowing an arbitrary positive
unit in its exponent. It does not refute a larger retained-state argument.
For example \(B=8=3^2-1\) has an \(u\) step to six, so
\(t=0,w'=7\) and \(1+8w'=57\) has ternary valuation one.


**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. Finite executable checks do not certify the
infinite argument or universal convergence.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/donor_extensions/evidence/_index|donor-extension evidence]] replays the stated
finite examples and identities, using actual cofactor residues and exact
affine equalities. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

## Roadmap

The subfamily exclusion is complete at author scope. [[research/cofactor_approximation/_index|Retained-cofactor transfer]] requires a larger state family and a rule preserving payment for the unchanged original.
