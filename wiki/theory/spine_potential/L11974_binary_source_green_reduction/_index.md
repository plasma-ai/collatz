---
name: theory/spine_potential/L11974_binary_source_green_reduction
desc: "Guarded one-bit deletion and exact source masks reduce the complete Green induction to the residual odd quarter."
tags: []
sources: []
id: L11974
statement: |
  Use T,B_K,f_t,H_n,G,P_q as in L11969.
  At q=1/4 put a=2^(-1/4), b=(3/2)^(1/4), r=a/2,
  E0={x:4 divides x}, E2={x:x=2 mod4}, and for odd x write
  N=v2(x+1),v=(x+1)/2^N; C={x:3^N v=1 mod4}, R={x:3^N v=3 mod4}.
  For x in C,z=(x-1)/2 one has
  T^(N+2)(x)=T^(N+1)(z)=(3^N v-1)/4, with N odd steps on each path,
  and H_n(x)<=D_N+a H_max(n-1,0)(z) for all n>=0,
  with equality for n>=N+2, where
  D_N=(1-a)sum_(j=0..N-2)b^j+[1-a-a^2+(1+a)b]b^(N-1).
  Each class occupies one quarter of B_K for K>=2 and
  d_K=2^(-K)sum_(x in B_K intersect C)D_N(x)<1 for all K>=1.
  For F_X^n(K)=2^(-K)sum_(x in B_K intersect X)H_n(x),
  F_E0^n(K)=1/4+r(F_E0^(n-1)+F_E2^(n-1))(K-1),
  F_E2^n(K)=1/4+r(F_C^(n-1)+F_R^(n-1))(K-1), and
  F_C^n(K)<=d_K+r(F_R^(n-1)+F_E2^(n-1))(K-1), for K>=2,n>=1.
  If the residual supplier of L11975 holds for some theta>=1,
  these transfers and the base in L11973 yield the respective
  budgets (70,95,96,128)theta^K for every K,n, so
  G(K)<=389 theta^K and L529 follows.
status: proved
tier: 0
depends_on: ["L11956", "L11971", "L11973"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11974_binary_source_green_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11974_binary_source_green_reduction/_proof|_proof]]: Complete author argument for L11974 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11974_binary_source_green_reduction/_proof|the retained proof]].

**Dependencies.** These are author premises at their recorded scopes.

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.
- [[theory/spine_potential/L11971_stopped_green_boundary_consumer/_index|L11971]]: Clocks chosen separately for each comparator preserve a complete earlier-time induction and have an exact finite dual.
- [[theory/spine_potential/L11973_finite_green_cut_certificates/_index|L11973]]: A complete finite Green base and six exact boundary packets retain every original window and comparator future price.

**Significance.** [[research/spine_potential/late_source_green/stopped_green/_index|The complete source-paid Green sketch]]
locates this claim, its controls, and the remaining all-band input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/stopped_green/evidence/_index|the exact evidence scope]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/stopped_green/evidence/main.py
```

## Roadmap

The [[research/spine_potential/late_source_green/stopped_green/residual_supplier|residual-source supplier]] remains open.
No quantitative converse from L529, original valuation-weight estimate,
or weaker-keystone classification is asserted.
