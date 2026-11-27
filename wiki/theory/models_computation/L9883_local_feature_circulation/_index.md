---
name: theory/models_computation/L9883_local_feature_circulation
desc: "Literal returns and a positive 579-edge circulation exclude local-feature reserves and their fixed additive-count extensions."
tags: []
sources: []
id: L9883
statement: |
  Let D be the complete ternary product machine defined by the two transition
  tables and breadth-first numbering in this claim's evidence. It has 20916
  states and reads canonical positive-integer words from the most significant
  end. Put f(n)=(q_D(n),bitlen(n),v2(n),v2(n+1),v2(n+10)), and let C_D(n)
  be its complete vector of transition counts. No finite lexicographic tuple
  whose coordinates are a_i dot C_D(n)+Phi_i(f(n)), with arbitrary real
  vectors a_i and arbitrary real functions Phi_i, strictly decreases on every
  halted shortcut 3n+1 edge n -> T(n) with n>1 and 3 not dividing n.
  In particular, no scalar or finite tuple depending only on f can do so.
  No lower-bound hypothesis is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9883_local_feature_circulation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9883_local_feature_circulation/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

[[theory/models_computation/L9883_local_feature_circulation/evidence/_index|evidence/]]: Exact local-return, full count-circulation, reset and control checks.

***

The [proof](_proof.md) sums an explicit positive circulation. Every edge
in the input is an actual positive-integer shortcut edge, and its two joint
feature tuples are recomputed from those same endpoints.

**Standing: author-recorded, tier 0.** This is a finite exact obstruction to
the displayed certificate class. It neither proves nor refutes Collatz.
The machine is defined here by its two retained tables, originating from
the dense quotient construction described as L7710; no unretained theorem
about that construction is needed.

The broader nonlinear attempt is developed in
[[research/models_computation/nonlinear_divisibility_reserves/_index|the joint divisibility reserve sketch]].

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L9883_local_feature_circulation/evidence/main.py

Both modes reconstruct the machine, the two local returns, three additional
pattern returns, all 579 weighted edges, the reset word, four guard fixtures,
and the required four control cycles. The summation argument supplies the
universal exclusion; the checker uses no solver or cached success flag.

## Roadmap

The stated obstruction has no mathematical gap. Nonlinear functions of the
complete count vector remain outside its scope; the linked sketch studies
that repair. No independent examination or formal proof is asserted.
