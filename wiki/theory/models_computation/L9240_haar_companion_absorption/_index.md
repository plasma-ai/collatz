---
name: theory/models_computation/L9240_haar_companion_absorption
title: "Haar almost-sure absorption of the affine companion chain"
desc: "A fractional-moment return bound, logarithmic sampled drift and finite translation rules prove absorption."
tags: []
sources: []
id: "L9240"
statement: "For the one-bit S microstep table and integer relative-state transition defined below, start at any (k,N,p,q) in Z x Z x {0,1}^2 and drive the transition by independent fair bits. The chain hits (0,0,0,0) almost surely. Consequently, for every fixed e>=1 and Haar-almost every even x in Z_2, the forced itineraries from x and (x+1)/3^e-1 have finite full-letter prefixes with equal binary counts and equal shadow numerators C, and companion ternary count larger by e."
status: "proved"
depends_on: ["L9238"]
tier: 0
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:05:32Z
---

# Haar almost-sure absorption of the affine companion chain

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9240_haar_companion_absorption/_proof|_proof]]: The exact chain returns to a finite set and every finite state has an absorbing cylinder.

***

Phase 0 is a full \(S\)-letter boundary. Phase 1 finishes an even branch.
A microstep sends \(x\) to \((Ax+B)/2\), consuming its current parity
\(\beta\):

| phase | \(\beta\) | \(A\) | \(B\) | next phase |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 3 | 1 | 0 |
| 1 | 0 | 3 | 0 | 0 |
| 1 | 1 | 1 | -1 | 0 |

Write \(y=3^k x+N/3^{\max(-k,0)}\). The companion parity is
\(\beta'=(\beta+N)\bmod2\). If the two table entries are
\((3^a,B,p')\) and \((3^{a'},B',q')\), set

\[
k'=k+a'-a,\qquad
N'=\frac{3^{a'+\max(-k',0)-\max(-k,0)}N
 +B'3^{\max(-k',0)}-B3^{\max(k',0)}}2.
\]

The exponent in the first term is 0 or 1 and the numerator is even, so this
defines a countable-state Markov chain for every stated initial state.
For the companion pair the initial state is
\((-e,1-3^e,0,0)\). Hitting the specified state is precisely the
[[theory/models_computation/L9238_zero_head_companions/_index|exact companion coincidence]].

**Standing.** Author-recorded proof, tier 0. The recurrence and finite rule
arguments have not received independent mathematical review. Finite checks
validate their algebra and tables; they are not a substitute for the
almost-sure proof.

The theorem quantifies over almost every input bit sequence after each fixed
initial state. It makes no claim for every rational or ordinary integer
input. In particular it supplies no bound for the exceptional normalized
cofactors.

## How to verify

Read [_proof.md](_proof.md), including the sampled stopping-time argument.
The [[research/cofactor_approximation/companion_dynamics/evidence/_index|companion evidence]] retains all 48 translation rules,
checks them by literal replay, and separately checks the relative-state
formula, pause probabilities, phase rules and rational drift constants.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

[[theory/models_computation/L9242_density_one_companion_capture/_index|Finite-cylinder transport]] gives density-one capture of
the normalized family. The every-integer obligation remains open.
