---
name: theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing
title: "L11305: a single normal window forces a useful value"
desc: "The natural 2-adic state coefficients forbid column membership; integer cheap spanning then contradicts the full divisor floor."
tags: []
sources: []
id: L11305
statement: "Let q=2^a with a>=1, p>q odd, c=p-q, and let binary digits and 2-adically integral rational states satisfy q y_(n+1)=p y_n+c e_n through the states m+2N-1. Put M=(e_(m+r+i))_(r,i<N), D=det M and x=M^(-1)(y_(m+r))_(r<N). If D is nonzero, then v2(x_i+(c/p)(q/p)^i)>=N a-v2(D), and v2(x_i)=i a whenever i a<N a-v2(D). For 1<=k<N with k a<N a-v2(D), the state vector is outside the first k columns of M. If all states are ordinary integers, every integral Q-spanning set of the k-column relation kernel contains a row lambda with nonzero Phi=sum lambda_r y_(m+r), q^k dividing Phi, and W=sum |lambda_r y_(m+r)|>=q^k. If a common odd denominator d clears the states, the correct lower price is d W>=q^k."
status: proved
tier: 0
depends_on: ["L11295"]
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:11:02Z
---

# L11305: a single normal window forces a useful value

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_proof|_proof]]: The natural 2-adic state coefficients forbid column membership; integer cheap spanning then contradicts the full divisor floor.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

The claim uses the actual endpoints of one path. Its nonvanishing is forced at one order; no chain of consecutive normal orders is needed. The [[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|complete window pullback]] preserves both original coordinates and divides value and price by the same full content. An unpriced extension to odd-denominator states is false; the proof retains an explicit example.

## Roadmap

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|normal-window sketch]] states the remaining native height and uniform-shift obligations. The stated finite and algebraic conclusions are complete; they do not prove native exclusion.

Read [_proof.md](_proof.md) and run the focused exact evidence from the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/_index|evidence scope]] distinguishes the finite checks from the unbounded proof.
