---
name: research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence
desc: |
  Exact finite probes for the dead rj_affine mechanism: the positive
  Haar frequencies of the finite-horizon shallow-record proxy with a
  firing drift mutation, non-Haar Bernoulli affine-balance laws with a
  firing carry-sign mutation, and the guarded-corridor control verifying
  the w* claims on an exact prefix with a firing short-guard mutation.
  Stdlib only; exact rational predicates.
tags: []
sources: []
created: 2026-07-31T13:48:03Z
updated: 2026-09-17T09:33:17Z
---

# research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/verify/_index|verify/]]: Preserved exact verifier of the later independent cycle (report commit
61bdc604) and frozen-surface candidate verdict for WSTAR.

***

Run from the repository root:

```sh
python3 \
  collatz/research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/main.py \
  /tmp/rj_affine_evidence
```

The Haar leg checks all 408 cells \(V=1,\ldots,8\),
\(W=10,\ldots,60\), exact positivity and nesting, four exhaustive small
cells, and a drift mutation that changes every frequency. The affine-balance
leg checks the Bernoulli \(p=1/3\) countermodel through modulus \(2^{12}\):
finite parity-vector bijectivity, projective invariance, the plus-carry
balance, non-Haar odd mass, and the wrong-carry control. The guarded-corridor
leg builds \(w^*\) at six enumeration passes (240 blocks) and verifies all
four claims of the lead page's witness section on the certified prefix —
gadget regions pd-free, the guard pd-depth bound, the per-block minimum
pd-depth floor \((6j+2)/5\), and the factor-language census with occurrence
counts — plus the short-guard mutation, which must destroy H1. The pd
computation is conservative (a later anchor only adds a killer), and the
factor census reads only \(K \le\) passes; the out-of-horizon \(K\) is
reported as scope, never counted. Finite checks shadow the arguments; they do
not prove the infinite positional H1 statements or the Bernoulli
entropy/ergodicity facts.
