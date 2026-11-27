---
name: theory/models_computation/pair_trace/L7820_guarded_refund_comparison
desc: "An unbounded guarded donor supplier is confined to shallow endpoints and preserves a uniform unaged fraction."
tags: []
sources: []
id: L7820
statement: |
  For z=2 mod 3 let k=v_3(4z+1). For 1<=j<=k put
  u_j=2^j(4z+1)/3^j-1 and y_j=2^m_j u_j, with m_j the least
  nonnegative integer such that y_j>=4z.
  Keep the word 0^m_j 1^j 00 exactly when it first hits z at its end,
  and put R_*(z)=4/3+(4/3)sum_kept(3^j/2^(m_j+j+2))^2.
  It is a record-free actual-source sibling supplier. For k>=6,
  R_*>=4/3+(k-1)(1-2^(-k))^2/48, and it is unbounded even on
  noncyclic odd edges. However, targets z=2 or 5 mod 9 have only the
  odd-parent old source, while every deeper target z=8 mod 9 has
  R_*=265/192. The recurrence W_z=1+max(0,g_z^6 A_z-R_*(z)) therefore
  satisfies W_z>=c U_g,z+d>=c exp(-2K)U_z+d for every z,
  c=118696940/2186170047, d=1800404992/2186170047, with U,U_g and
  K as in L7819. It is paid but does not escape positive unaged comparison.
status: proved
tier: 0
depends_on: [L7818, L7819]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7820_guarded_refund_comparison

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7820_guarded_refund_comparison/_proof|_proof]]: Proof of L7820 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 proves Bellman payment for a guarded sibling supplier]]; [[theory/models_computation/pair_trace/L7819_refund_cap_obstructions/_index|L7819 supplies the unaged carry-product comparison]].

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
