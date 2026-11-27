---
name: theory/models_computation/L11865_critical_pascal_boundary_system/_proof
desc: "A finite-row Pascal system with unit injections at the native boundary speed still attains exponential growth nine eighths; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11865_critical_pascal_boundary_system/_proof

***

**Standing.** Author-recorded.

Let kappa=3/log2(9/8) and

    u_m=ceil(kappa*m)=min{u:9^u>=8^(u+m)}, m>=3.

Consider an auxiliary finite-row Pascal system with initial row
(1,0,0,...) and C_(u,m)=1 exactly when u=u_m. It has finite support
at every time, unit injections, and a boundary with the native
logarithmic-height speed 1/kappa. Its bottom is exactly

    B_N=1+sum_(m>=3,u_m+m<N) binom(N-1-u_m,m).

Its ordinary generating function is

    B(z)=1/(1-z)+sum_(m>=3) z^(u_m+m+1)/(1-z)^(m+1).

For real 0<z<1, the latter summands lie between two fixed positive
multiples of [z^(kappa+1)/(1-z)]^m. Hence its radius is the unique
rho satisfying rho^(kappa+1)=1-rho. Since rho=8/9 and
rho^kappa=1/8 solve this identity, nonnegative coefficients give

    limsup B_N^(1/N)=9/8.

Thus a bound using only finite rows, unit boundary injection and this
boundary speed cannot force a strict rate loss.

**Scope.** Set A(k)=floor((k+4)/8). This auxiliary system is not a native orbit. Already
at N=54 its column 3 is 1 while its bottom is 1 and A^3(1)=0.
It fails the exact nonlinear row coherence k_(n,m)=A^m(K_n), and it
does not satisfy the native bottom residue/sign conditions. The test
therefore preserves a precise possible repair: use row coherence,
signed interior carries and the bottom guard jointly. It refutes only
the coarse boundary budget that discarded those correlations.
