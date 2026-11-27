---
name: theory/models_computation/growing_burst_arithmetic/L8181_finite_signed_window_descent
title: "L8181: Finite signed-window price and conditional integral descent"
desc: "Finite signed-window price and conditional integral descent."
tags: []
sources: []
id: "L8181"
statement: "Put P=243, Q=128, R=115, rho=P/Q and lambda=Q/P. Let Q y_(j+1)=P y_j+R epsilon_j be a finite positive integer path, epsilon_j in {0,1}, of length L>=m+J-1, where m>=1 and J>=1. For nonzero c in Z^J satisfying sum_(i<J) c_i epsilon_(i+k)=0 for 0<=k<m, put S(c)=sum c_i y_i, C_L=lambda^L y_L and c(z)=sum c_i z^i. Then Q^m divides S(c), y_0<=C_L<y_0+1, and |S(c)-C_L c(rho)|<=||c||_1 lambda^m. Thus y_0|c(rho)|>||c||_1 lambda^m implies S(c) nonzero and Q^m<(y_0+1)|c(rho)|+||c||_1 lambda^m. If c(rho)=0 and J>=2, write c=(Qz-P)d with d integral. Then ||d||_1<=||c||_1/115 and d belongs to the next (m+1,J-1) window kernel if and only if S(c)=0. No nonzero c satisfies both 2(y_0+1)||c||_1 rho^(J-1)<Q^m and ||c||_1 Q^(J-1)lambda^m<y_0."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# L8181: Finite signed-window price and conditional integral descent

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8181_finite_signed_window_descent/_proof|_proof]]: Complete author argument and exact scope.

***

Put P=243, Q=128, R=115, rho=P/Q and lambda=Q/P. Let Q y_(j+1)=P y_j+R epsilon_j be a finite positive integer path, epsilon_j in {0,1}, of length L>=m+J-1, where m>=1 and J>=1. For nonzero c in Z^J satisfying sum_(i<J) c_i epsilon_(i+k)=0 for 0<=k<m, put S(c)=sum c_i y_i, C_L=lambda^L y_L and c(z)=sum c_i z^i. Then Q^m divides S(c), y_0<=C_L<y_0+1, and |S(c)-C_L c(rho)|<=||c||_1 lambda^m. Thus y_0|c(rho)|>||c||_1 lambda^m implies S(c) nonzero and Q^m<(y_0+1)|c(rho)|+||c||_1 lambda^m. If c(rho)=0 and J>=2, write c=(Qz-P)d with d integral. Then ||d||_1<=||c||_1/115 and d belongs to the next (m+1,J-1) window kernel if and only if S(c)=0. No nonzero c satisfies both 2(y_0+1)||c||_1 rho^(J-1)<Q^m and ||c||_1 Q^(J-1)lambda^m<y_0.

## Standing and scope

The [complete author argument](_proof.md) records the proof.
This claim is tier 0, with no independent review or formal verification.
Its application to an infinite positive Collatz source remains open.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|exact finite evidence]] retains the required
inputs and checks every stated computational witness. Its finite domains do
not establish an infinite-orbit conclusion. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed
descent sketch]] states the operation enabled and the remaining target gap.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

The stated finite proposition is proved at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|remaining research obligation]] is the joint input-height and source-nonzero escape estimate, not the local division.
