---
name: theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions
title: "L11307: fixed binary words with exponentially expensive normal spans"
desc: "Explicit integer carry systems force norm conductors at every odd normal order and refute word-only subexponential spanning at native GE-payable aspects."
tags: []
sources: []
id: L11307
statement: "For a binary word e, let Gamma_k(m,N) be the least maximum l1 height among integral Q-spanning sets of ker(e_(m+r+i))^t, r<N,i<k. The word defined by z_0=100,z_1=z_2=z_3=0, e_n=z_n mod2 and 2z_(n+4)=2z_(n+3)-z_n+e_n is not eventually periodic. If t is the larger squared modulus of a conjugate pair of 2X^4-2X^3+1, then 26/25<t<21/20, and for every m>=0, 1<=k<N and odd D_N(m), Gamma_k(m,N)>=[2^k/(10^12 t^(m+N-1))]^(1/4). Odd normal orders are cofinal at every fixed shift. Hence word-only subexponential spanning at aspect k/N->kappa is false for every kappa>log2(t), including every aspect large enough for the geometric integer-price consumer at 243/128. Two additional positive ordinary-state controls give corresponding lower bounds [2^k/(24 rho^(m+N-1))]^(1/2) for rho=(1+sqrt(17))/4, and [2^k/(C rho4^(m+N-1))]^(1/4) for some fixed C>0 and rho4 the positive root of 2X^4-2X-1."
status: proved
tier: 0
depends_on: ["L11292"]
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:11:02Z
---

# L11307: fixed binary words with exponentially expensive normal spans

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/_proof|_proof]]: An exact quartic norm gives a fixed-word conductor at every odd normal order.

[[theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/positive_controls|positive_controls]]: Quadratic and quartic carry systems refute the half-, quarter- and fifth-order word-only repairs.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

Here D_N(m)=det(e_(m+r+i))_(0<=r,i<N). An odd normal order means
D_N(m) is odd. The spanning height is minimized over integral sets
spanning the full rational relation space, rather than over one chosen
HNF or LLL output.

The counterexample is one infinite word from one unchanged four-state integer source. Its states are signed; the quantified word-only assertion has no positive-state restriction. The two positive-state variants are proved on [positive_controls.md](positive_controls.md). None is asserted to be a native scalar survivor. [[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|The first-discrepancy construction]] supplies cofinal odd normal orders once nonperiodicity is proved. A small exponential upper rate and source-aware useful-row bounds remain open.

## Roadmap

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|normal-window sketch]] states the remaining native height and uniform-shift obligations. The stated finite and algebraic conclusions are complete; they do not prove native exclusion.

Read [_proof.md](_proof.md) and run the focused exact evidence from the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/_index|evidence scope]] distinguishes the finite checks from the unbounded proof.
