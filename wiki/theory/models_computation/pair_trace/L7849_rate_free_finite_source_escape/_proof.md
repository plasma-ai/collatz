---
name: theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape/_proof
desc: "Complete argument and precise scope for L7849."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape/_proof

***

Let F map the positive integers to themselves and put M_F(y)=sup_t F^t(y).
For y<=N, let e_N(y) indicate exit from [1,N] before a repeated state.
A repeated state closes the deterministic orbit, so a finite graph on
[1,N] decides this event. A source above N belongs to the original tail.
Consequently, exactly,

    C_N = sum_(y<=N) y^(-2)e_N(y) + sum_(y>N)y^(-2)
        = sum_(y>=1) y^(-2) 1_{M_F(y)>N}.

Each summand decreases to y^(-2)1_{M_F(y)=infinity} and is dominated by
y^(-2). Summable domination therefore gives

    lim_N C_N = sum_(M_F(y)=infinity) y^(-2).

Every weight is positive, so the limit is zero exactly when all orbits are
bounded. This proof uses finite-state determinism and the original summable
measure, without a predecessor-thickness premise or a time cutoff.

For a scope counterexample put a_k=2k+1 and b_k=2^(2^k), k>=1. Define
F(a_k)=b_k, F(b_k)=1, and F(n)=1 otherwise. The odd a_k and even b_k are
pairwise disjoint, so this defines a map. Every orbit reaches 1, but
M_F(a_k)=b_k exceeds every polynomial in a_k. Thus the qualitative
finite-cut criterion itself forces no polynomial excursion rate. This is
not a counterexample to a specifically Collatz arithmetic estimate.

For the shortcut map, an unbounded deterministic orbit has no repeated
state and hence eventually leaves every finite set; unboundedness and
divergence agree. The same criterion therefore characterizes L529. It is
not identified with the signed paid optimum or its individual source terms.
For 3x-1 and 5x+1 it preserves every ordinary finite cycle. On the strictly
growing control U(n)=2n+1, C_N=zeta(2) for every N, so it does not falsely
exclude divergence by a strict-loss argument.
