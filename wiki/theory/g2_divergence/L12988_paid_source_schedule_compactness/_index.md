---
name: theory/g2_divergence/L12988_paid_source_schedule_compactness
title: "Paid source exchanges and finite branching"
desc: "Exact original-row prices, source-divisor cancellation, and finite branching turn unbounded finite paid extensions into one cofinal schedule."
tags: []
sources: []
id: L12988
statement: |
  Fix n>=1 and its ordinary shortcut-three orbit X_t. Set s_t to the odd count,
  2^t X_t=3^s_t n+C_t, and P_t=3^s_t/2^t. A primitive original (A,B) with
  A>0 and An+B>0 corresponds to q=(An+B)/A. Its complete local value is
  y_t=P_t q and leading coefficient a_t=den(P_t q). For q=2^e 3^f U/V
  with U,V positive, coprime to each other and to6,
  a_t=V 2^max(t-e,0) 3^max(-s_t-f,0).
  For distinct q,q' with q'/q=R/S reduced, their primitive comparison triple
  is (S,-R,R-S), up to overall sign. Writing CS=non6(RS(R-S)), their complete
  price is Jstar=P_t q CS/S and Jstar/max(P_t q,P_t q')=CS/max(R,S).
  The new non6 denominator divides V iff S0=non6(S) divides U; in that case
  V'=V/gcd(V,R0), U'=U R0/(S0 gcd(V,R0)), where R0=non6(R).
  Fix one initial row and payment cut, and fixed positive constants C_a,C_v.
  Every tree of finite schedules at strictly increasing integer cuts, requiring
  both rows of each edge to have leading <=C_a X_t^(3/2) and value in
  (0,C_v X_t], is finitely branching. Any further exact edge restrictions are
  allowed. This tree has arbitrarily long finite paths iff it has an infinite
  cofinal path, with the same initial row and constants. No extension is asserted.
status: proved
tier: 0
lean: Collatz.L12988.claim
depends_on: []
created: 2026-10-30T00:21:54Z
updated: 2026-11-23T20:33:20Z
---

# Paid source exchanges and finite branching

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_proof|_proof]]: Complete author-recorded argument for L12988, with its precise scope.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
states the hypotheses and its imported premises. The declaration named in the
`lean:` field, `Collatz.L12988.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded. No independent examination or solution of L528 is claimed.



## How to verify

Read the statement and [proof](_proof.md). The exact finite checks and their
limits are in [[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/_index|the source-exchange evidence]].
From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|source-exchange sketch]] retains the separate H2-conditioned
finite-extension gap. Finite checks do not prove that supplier.
