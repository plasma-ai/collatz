---
name: theory/models_computation/pair_trace/L7813_finite_exit_trace
desc: "Finite height-exit traces have exact threshold elimination and the same divergent-source boundary as the original trace."
tags: []
sources: []
id: L7813
statement: |
  For integer X>=1 let tau_X(y) be the first visit of the positive shortcut
  orbit of y to [X,infinity), with tau=0 for y>=X. Put
  K(X)=sum_(tau_X(y)<infinity) L_tau_X(y)(y)^(-2).
  Every contribution from y<X is decided by a finite functional graph
  on [1,X), so K(X) is zeta(2) plus an explicitly computable rational.
  It is nonincreasing, has source tail at most 1/Y, and bounds
  mu_M([X,infinity)) for every M. Using L6000,
  lim_X K(X)=sum_(y divergent)L(y)^(-2); hence K(X)->0 iff L529,
  equivalently uniform tightness of the original trace.
  With the finite record polynomial P_N of L7809, put B_N=P_N(1,1)/N^2.
  Set eta_N=0 if S(N) is cemetery, otherwise
  eta_N=(kappa_N*N/S(N))^2. Then
  K(N+1)=K(N)-(1-eta_N)B_N exactly.
status: proved
tier: 0
depends_on: [L6000, L7552, L7809]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7813_finite_exit_trace

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7813_finite_exit_trace/_proof|_proof]]: Proof of L7813 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

Finite computability and monotonicity do not establish vanishing.
The affine map \(U(n)=2n+1\) has analogous finite first-exit calculations
but retains a positive limiting source mass.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 makes the completion of each hypothetical divergent source finite]]; [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 identifies the original trace and its tightness characterization]]; [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 supplies the complete finite record families for threshold elimination]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
