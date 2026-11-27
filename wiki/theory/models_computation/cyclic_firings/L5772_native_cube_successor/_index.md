---
name: theory/models_computation/cyclic_firings/L5772_native_cube_successor
desc: Native-input stabilization parametrizes transient stable states, and two complement operations enumerate each stable lattice fiber in order.
tags: []
sources: []
id: L5772
statement: |
  Let r>=1, odd m>=3 and integers Q_i>=2 satisfy product(Q_i)>m^r
  and gcd(m,product(Q_i))=1. Set (Lv)_i=Q_i v_i-m v_(i-1),
  b=Q-1, S={c integral: 0<=c_i<Q_i}, and tau(c)=stab(c+1).
  Stabilization Phi maps {0,...,m-1}^r bijectively to the nonperiodic
  states T of tau. Define F(c)=b-c and, for t in that native cube,
  G(Phi(t))=Phi((m-1)1-t). In every class modulo LZ^r its stable
  representatives are totally ordered by declaring c above c' iff
  c-c'=Lw for an integer w>=1. Whenever F(c) belongs to T,
  G(F(c)) is the immediate next lower representative; otherwise
  c is the lowest representative. The highest representative of
  each class is its unique periodic state.
status: proved
tier: 0
depends_on: [L5770]
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---

# theory/models_computation/cyclic_firings/L5772_native_cube_successor

[[theory/models_computation/cyclic_firings/_index|..]]

[[theory/models_computation/cyclic_firings/L5772_native_cube_successor/_proof|_proof]]: An elementary recurrence count, reverse stabilization, and least action prove the native bijection and exact successor.

***

Bounds on vector coordinates are coordinatewise; the displayed ordering
of stable representatives is defined by their firing-vector difference
and is not coordinatewise ordering. Periodic means periodic for
\(\tau\), not merely eventually periodic. The hypothesis on the gcd holds
for dyadic thresholds and odd \(m\), and for the even-threshold control
\(Q=(10,2,2,2,2,4,4,2,4)\), \(m=3\).

**Dependency role.**
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770
supplies finite stabilization and the least-action comparisons]], including
comparisons with complete reverse scripts. The [_proof.md](_proof.md)
proves the recurrence count and the native coordinates without importing
a general sandpile theorem.

**Standing.** Author-recorded proof, tier 0. Neither independent review nor
a cycle-exclusion conclusion is asserted. The successor is an auxiliary
map between stable states, not a legal firing from a stable state.

**Verification.** From the repository root run:

    uv run --no-sync python wiki/research/models_computation/firing_dependencies/evidence/main.py

The [[research/models_computation/firing_dependencies/evidence/_index|finite
evidence enumerates native inputs and stable fibers independently]] for the
specified fixtures. It also includes an actual production-three return
with a threshold 10, which rules out a conclusion based only on evenness.

## Roadmap

The stated coordinates and successor are proved at author standing.
[[research/models_computation/firing_dependencies/transfers|The unit-return
application gives canonical legal chunks but no contradictory bound on
their number or arithmetic]]. That missing theorem remains open.
