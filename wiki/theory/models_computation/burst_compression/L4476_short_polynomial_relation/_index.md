---
name: theory/models_computation/burst_compression/L4476_short_polynomial_relation
title: "A short integral polynomial relation of degree at most n squared"
desc: "The Toeplitz degree envelope, polynomial kernel degrees and box counting give one bounded relation, without supplying a short escaping family."
tags: []
sources: []
id: L4476
statement: |
  For integers n>=1, M>=2n and any binary word on [M-2n,M+n), put
  u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k},
  1<=i<=n, 0<=k<=2n, where C is any compatible prefix-sum sequence.
  There exist R_0,...,R_{2n} in Z[Y], not all zero, satisfying A(Y)R(Y)=0,
  deg(R_k)<=n^2 and every coefficient bounded in absolute value by (2n+1)^7.
  They may be chosen with (R_0(8/9),...,R_{2n}(8/9)) nonzero.
  If K_L is the Q-space of polynomial kernel vectors of degree at most L,
  then dim K_L>= (n+1)(L+1)-D_n for L>=0, where
  D_n=n*(n+1)*(n+2)/6+(n+1)*max_{integer 0<=t<=n} t*(3n/2-t).
  Evaluation at any rational q has rank dim K_L-dim K_{L-1}, with K_{-1}=0.
status: proved
tier: 0
lean: Collatz.L4476.claim
depends_on: ["L4470", "L4471"]
created: 2026-10-28T01:32:00Z
updated: 2026-11-23T16:45:28Z
---

# A short integral polynomial relation of degree at most n squared

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_proof|_proof]]: A maximal-minor degree bound controls filtered kernel dimension; counting controls one integral relation.

***

**Statement.** For integers n>=1, M>=2n and any binary word on [M-2n,M+n), put u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k}, 1<=i<=n, 0<=k<=2n, where C is any compatible prefix-sum sequence. There exist R_0,...,R_{2n} in Z[Y], not all zero, satisfying A(Y)R(Y)=0, deg(R_k)<=n^2 and every coefficient bounded in absolute value by (2n+1)^7. They may be chosen with (R_0(8/9),...,R_{2n}(8/9)) nonzero. If K_L is the Q-space of polynomial kernel vectors of degree at most L, then dim K_L>= (n+1)(L+1)-D_n for L>=0, where D_n=n*(n+1)*(n+2)/6+(n+1)*max_{integer 0<=t<=n} t*(3n/2-t). Evaluation at any rational q has rank dim K_L-dim K_{L-1}, with K_{-1}=0.

**Current verification record.** Author-recorded, tier 0. The declaration
named in the `lean:` field, `Collatz.L4476.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
verification record is retained, so the card stays author-recorded (tier 0).
The Lean proof uses L4471 for the full row rank of the local matrix.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|exact refinements checker]] retains the local words, complete coefficients, denominators, full evaluated gcds and finite coverage. Finite tests do not replace the infinite argument.

The [complete proof](_proof.md) gives both the degree estimate and the integer
coefficient bound. It proves one relation. It does not bound a family that
escapes an arbitrary evaluation line.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the paid specialization corollary]]. [[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies full row rank after translating the finite local word to its stated anchor]]. The proof explains this translation; no orbit or height is moved.

## Roadmap

The [[theory/models_computation/burst_compression/L4477_degree_square_full_span/_index|degree-square full-spanning assertion is false]], even though
the witness still has two independent evaluated pairs. The
[[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|paired supplier]] asks for exactly the remaining quantity,
with the entire original denominator paid. Its cofinal height bound is open.

The degree envelope also supports
[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|six uniformly paid independent integer directions]]
after coefficient-cube counting and primitive exterior specialization.
That result bounds a fixed-rank subspace, not a whole polynomial basis,
and leaves the source-functional choice open.
