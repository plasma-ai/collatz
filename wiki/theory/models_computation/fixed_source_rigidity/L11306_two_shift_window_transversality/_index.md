---
name: theory/models_computation/fixed_source_rigidity/L11306_two_shift_window_transversality
title: "L11306: two shifted column memberships force a zero state vector"
desc: "Disjoint full-rank digit-column blocks exclude two simultaneous state memberships, giving a two-window integer-price closure."
tags: []
sources: []
id: L11306
statement: "Let q y_(n+1)=p y_n+c e_n over Q, with p q c nonzero. Define H_(m,R,k)=(e_(m+r+i))_(0<=r<=R,0<=i<k) and Y_m=(y_(m+r))_(0<=r<=R). If 1<=k<=j, R+1>=j+k, rank H_(m,R,j+k)=j+k, Y_m belongs to col H_(m,R,k), and Y_(m+j) belongs to col H_(m+j,R,k), then Y_(m+j)=0. In particular, for an ordinary positive binary path with q a power of 2, p>q odd and c=p-q, a nonzero N-by-N Hankel determinant and k=floor(N/2), j=ceil(N/2) forbid Q-spanning integral sets of price below q^k at both shifts m and m+j through the endpoint m+2N-1."
status: proved
tier: 0
depends_on: ["L11305"]
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:11:02Z
---

# L11306: two shifted column memberships force a zero state vector

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11306_two_shift_window_transversality/_proof|_proof]]: Disjoint full-rank digit-column blocks exclude two simultaneous state memberships, giving a two-window integer-price closure.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

The column-space implication uses no integrality. The integer corollary uses the same divisor floor as [[theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_index|the single-window closure]], and its complete price remains part of the conclusion.

## Roadmap

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|normal-window sketch]] states the remaining native height and uniform-shift obligations. The stated finite and algebraic conclusions are complete; they do not prove native exclusion.

Read [_proof.md](_proof.md) and run the focused exact evidence from the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/_index|evidence scope]] distinguishes the finite checks from the unbounded proof.
