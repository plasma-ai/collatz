---
name: theory/g2_divergence/L4898_binary_run_repair_prices
title: "Exact prices for a first-switch source repair"
desc: "The complete run and the original coset determine exact repair prices; finite witnesses defeat both a uniform first-switch contraction and its immediate continuation."
tags: []
sources: []
id: L4898
statement: |
  Put p=243,q=128,R=115. At a positive ordinary run start write
  z=q^r a-e, e in {0,1}, r>=1, 0<a<R, with
  q^r a=106+e modR and p^r a=2e-1 modq.
  The contraction H=2z-z'=(2q-p)q^(r-1)a-e retains the
  first r-1 symbols. Preserving that prefix and z=106 modR,
  its two legal next-symbol lifts are j=a or 2a modq in
  Y=H+R q^(r-1)j. The two least positive repaired sources
  are z and q^(r-1)(pa mod(Rq))-e. For a<=60 neither is
  smaller than z. The family a=37,e=0,r=297+352m, m>=0,
  has this obstruction and an actual prefix M1^r M0.
  For (a,e,r)=(111,0,156),(97,1,328), the smaller repair
  exists but exits the binary language at the following block;
  every positive source retaining that new prefix and extending
  it by a legal next block exceeds z.
status: proved
tier: 0
depends_on: [L4895]
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:23:11Z
---

# Exact prices for a first-switch source repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4898_binary_run_repair_prices/_proof|_proof]]: The complete run and the original coset determine exact repair prices; finite witnesses defeat both a uniform first-switch contraction and its immediate continuation.

***

**Standing.** Author-recorded, tier 0; no independent review or
formal verification is claimed. The [proof](_proof.md) gives the full
argument. The complete run and the original coset determine exact repair prices; finite witnesses defeat both a uniform first-switch contraction and its immediate continuation.

**Dependency role.**
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895 supplies the binary block convention and ordinary-source cylinder interface]].
The algebraic arguments are written
out here; no aperiodic exclusion premise is used.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/_index|The fixed-source research sketch]]
identifies the missing all-depth integrality step. This claim restricts a
specified proposed mechanism; it proves neither GE_bin nor L528.

## How to verify

Read the proof and run the shared exact evidence:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py

The evidence replays finite ordinary witnesses and exact rational
identities. The quantified conclusions rely on the written proof, not on
extending the finite tests.
