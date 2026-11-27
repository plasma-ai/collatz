---
name: theory/models_computation/pair_trace/L7801_ternary_green_boundary
desc: "The ternary Green function has an exact odd-count boundary; its high-conductor tail retains every fixed divergent source."
tags: []
sources: []
id: L7801
statement: |
  Put p=3/2, a=2^(-p), b=(3/2)^p, q=a+b/3<1, C=1/(1-q),
  and Pf(x)=a f(2x)+b 1_(x=2 mod3) f((2x-1)/3) on Z_3.
  Gamma=sum_(m>=0) P^m 1 is nonnegative Haar-integrable with integral C
  and Gamma(-1)=infinity. At a noncyclic positive integer x it equals
  the first-hit sum F_p(x); at a cyclic positive x of return clock A it
  equals F_p(x)/(1-A^p), and hence is finite at every positive integer.
  Let d=1/(1-a), Rf=b sum_(e>=0) a^e 1_(2^e x=2 mod3)
  f((2^(e+1)x-1)/3), A_j=R^j 1 and rho=b/(3(1-a))<1.
  Then Gamma=d sum_(j>=0) A_j, A_j is periodic modulo 3^j,
  and the conditional Haar mean J_k of Gamma modulo 3^k is
  J_k=d sum_(j<k) A_j+C A_k. If k(x) is least with 3^k>x,
  Q_k=d sum_(j>=k) A_j, then Q_(k(x))(x)/x^p tends to zero
  on noncyclic positive integers iff L529, using L6000.
  The averaged identity integral Q_k=C rho^k does not prove that limit.
status: proved
tier: 0
depends_on: [L7800]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7801_ternary_green_boundary

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7801_ternary_green_boundary/_proof|_proof]]: Proof of L7801: The ternary Green function has an exact odd-count boundary; its high-conductor tail retains every fixed divergent source.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800 identifies first-hit finiteness and the coercivity equivalence]].

## Verification

Read the statement and its proof with their scope restrictions. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence preserves exact finite witnesses and omitted-source bounds]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish an infinite Bellman inequality or an
asymptotic no-divergence assertion.

## Roadmap

The stated result is proved at tier 0. The global source-age Bellman assertion remains open; this claim does not prove no divergence. The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch locates that open step]].
