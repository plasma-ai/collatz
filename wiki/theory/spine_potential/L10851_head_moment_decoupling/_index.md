---
name: theory/spine_potential/L10851_head_moment_decoupling
desc: "Incoming-law Holder decoupling is sufficient, and its existential moment condition is exactly a sub-three-quarter polynomial head bound."
tags: []
sources: []
id: L10851
statement: |
  Use the positive sampled half-reset law b=w+Qb of L10843, sigma=7/20,
  w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
  W_H=sum_(B_H)w, I=b-w, and a(z)=sum_(3<=g<gamma(z))lambda_tau_g(z)^sigma.
  Then W_H<=8*2^(-3H/4), I(z)<=C*2^(-3H/4) on B_H,
  and I(z)/w(z)<=C*2^H*2^(-(7/5)v_3(z+1)). For q>1 and
  M_(H,q)=(sum_(B_H)w*a^q/W_H)^(1/q),
  sum_(B_H)b*a<=C_q*2^((1/q-3/4)H)*M_(H,q).
  There exist finite q>4/3, delta>0 and C such that
  M_(H,q)<=C*2^((3/4-1/q-delta)H) for all H>=0 if and only if
  there exist C and kappa<3/4 such that a(z)<=C*(z+1)^kappa for all z>=1.
  Either condition implies sum_z b(z)a(z)<infinity, hence D<infinity
  and the author-recorded L529 consumer. If b^(N) retains originals m<2^N,
  then for H<N, (b-b^(N))(B_H)<=8*2^(sigma(H+1)-(sigma+3/4)N)
  /(1-2^(-(sigma+3/4))).
status: proved
tier: 0
lean: Collatz.L10851.claim
depends_on: [L10843, L10835, L10836]
created: 2026-10-29T00:04:10Z
updated: 2026-11-24T18:27:42Z
---

# theory/spine_potential/L10851_head_moment_decoupling

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10851_head_moment_decoupling/_proof|_proof]]: Incoming-law Holder decoupling is sufficient, and its existential moment condition is exactly a sub-three-quarter polynomial head bound. Complete argument.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10851.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its Lean proof uses
the renewal law and band payments of L10843, the diagonal definitions and consumer of
L10835, and the orbit calculus of L10836. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no independent
examination is claimed, so the tier stays as recorded.

The moment condition is sufficient. Its existential form is equivalent to a polynomial head bound, not established as equivalent to L529.

**Dependency roles.** [[theory/spine_potential/L10843_sampled_half_descent_renewal/_index|L10843 supplies the incoming law, band budget and paid early ages]]. [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 supplies the author-recorded consumer D finite implies L529]].

The [complete argument](_proof.md) gives the proof and its scope.

**Significance.** [[research/spine_potential/late_source_green/source_moments/_index|The original-source moment sketch]] explains how this statement changes the route to L529.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/source_moments/evidence/_index|exact and finite evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The finite diagnostics prove no uniform source estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked sketch retains the unresolved complete-source estimate.
