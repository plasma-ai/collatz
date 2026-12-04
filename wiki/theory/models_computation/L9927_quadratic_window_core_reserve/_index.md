---
name: theory/models_computation/L9927_quadratic_window_core_reserve
title: "A total quadratic-window reserve and its exact payment gap"
desc: "A total natural orbit-window reserve pays all shorter-image cores; its remaining payment is exactly quotient-tail domination and, globally, score-peak capture."
tags: []
sources: []
id: "L9927"
statement: "For h=bitlen, phi(1)=0 and phi(x)=h(x)^2 otherwise, define V_L(x)=max(phi(T^j(x))+j) over 0<=j<=L through the first halt, N(m)=2h(m)^2 and F_2(m)=V_{N(m)}(m) on odd units, with F_2(1)=0. Then h(m)^2<=F_2(m)<=4h(m)^4+4h(m)^3+3h(m)^2 for m>1. With m+1=2^k*u, E=3^k*u-1=2^a*z, w=k+a and L=N(m)-w>=0, one has F_2(m)=max(h(E)^2+k,w+V_L(z)). Core payment is equivalent to every additional target-window score at L<j<=N(z) being at most max(h(E)^2-a,V_L(z)); empty tails impose no condition. All h(z)<h(m) cores pay. Payment on every odd unit is equivalent to W(m)=F_2(m) for every such m, where W is the supremum over the entire halted orbit. This global condition remains unproved and would imply the full conjecture and the displayed quartic stopping bound."
status: "proved"
tier: 0
depends_on: ["L9916"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# A total quadratic-window reserve and its exact payment gap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9927_quadratic_window_core_reserve/_proof|_proof]]: A total natural orbit-window reserve pays all shorter-image cores; its remaining payment is exactly quotient-tail domination and, globally, score-peak capture.

***

**Statement.** For h=bitlen, phi(1)=0 and phi(x)=h(x)^2 otherwise, define V_L(x)=max(phi(T^j(x))+j) over 0<=j<=L through the first halt, N(m)=2h(m)^2 and F_2(m)=V_{N(m)}(m) on odd units, with F_2(1)=0. Then h(m)^2<=F_2(m)<=4h(m)^4+4h(m)^3+3h(m)^2 for m>1. With m+1=2^k*u, E=3^k*u-1=2^a*z, w=k+a and L=N(m)-w>=0, one has F_2(m)=max(h(E)^2+k,w+V_L(z)). Core payment is equivalent to every additional target-window score at L<j<=N(z) being at most max(h(E)^2-a,V_L(z)); empty tails impose no condition. All h(z)<h(m) cores pay. Payment on every odd unit is equivalent to W(m)=F_2(m) for every such m, where W is the supremum over the entire halted orbit. This global condition remains unproved and would imply the full conjecture and the displayed quartic stopping bound.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have not received independent examination or Lean verification.
The stated scopes do not assert a solution of the Collatz conjecture.

**Dependency roles.** [[theory/models_computation/L9916_odd_core_rank_normalization/_index|L9916 supplies the complete-core interpretation and the conditional extension to the full map]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py
```

The evidence uses exact integers and rational arithmetic and retains its
checks under `python -O`. Finite first tests are not an all-input certificate.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|research sketch preserves the distinct all-input construction gap]].
