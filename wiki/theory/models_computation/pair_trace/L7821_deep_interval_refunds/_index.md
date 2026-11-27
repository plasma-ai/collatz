---
name: theory/models_computation/pair_trace/L7821_deep_interval_refunds
desc: "Finite positive inverse templates and complete interval donors produce arbitrarily deep noncyclic resets."
tags: []
sources: []
id: L7821
statement: |
  For any positive integer q, its inverse affine tree retaining only words
  whose every nonempty inverse-prefix coefficient 2^m/3^o is less than
  one is finite. For some K and explicit finite affine thresholds, every
  sufficiently large Z=q mod 3^K has exactly this complete first-hit
  inverse tree inside [1,Z], with constant unaged record mass M_q.
  For the free sibling supplier Rhat_z that includes every source y<=
  Y_z=max(128z,z^3) whose first path to z enters through 2z and stays
  at most y, plus the self-source and exact pure-dyadic tail beyond Y_z,
  0<=R_0(z)-Rhat_z<=1/z, where R_0 is the full free supplier.
  The paid recurrence W_z=1+max(0,g_z^6 A_z-Rhat_z) has, for every r>=1,
  arbitrarily large noncyclic power-of-two endpoints Z with an actual
  r-record all-odd incoming cohort, U_Z=M_(3^r-1)>=(9/4)^r, and W_Z=1.
  Along each such fixed-template family U_g,Z tends to M_(3^r-1).
  Consequently no constant c>0 satisfies W_z>=c U_z or W_z>=c U_g,z
  for all noncyclic endpoints. This does not establish W_z/z^2->0.
status: proved
tier: 0
depends_on: [L7818, L7820, L7809]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7821_deep_interval_refunds

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7821_deep_interval_refunds/_proof|_proof]]: Proof of L7821 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 proves payment and the exact coercivity criterion]]; [[theory/models_computation/pair_trace/L7820_guarded_refund_comparison/_index|L7820 supplies the guarded one-block construction being extended]]; [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 identifies the full first-record mass with actual interval ancestors]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite witnesses and omitted-source enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

Finite checks support the stated arguments; they do not prove the global
coercivity assertion or no divergence.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining fixed-source obligation]].
