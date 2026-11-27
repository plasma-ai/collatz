---
name: theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment
desc: A logarithmically growing formal run word defeats linear depth payment even with the state-eliminated integer height bounds.
tags: []
sources: []
id: L12614
statement: |
  Let w be an infinite binary word with finite one-runs and infinitely
  many ones and zeroes. Let d_n be the number of consecutive ones
  remaining at n, S(N)=sum_{n<N}w_n, Z(N)=N-S(N),
  D(N)=sum_{n<N}d_n, and
  W_n=max_{h>=0}(sum_{i=n}^{n+h-1}d_i-2h-(S(n+h)-S(n))^2).
  Suppose every W_n and E_n=max_{t>=0}(3d_{n+t}-2t) is finite,
  E_n tends to infinity, and for some fixed integer B>=1,
  d_n<=B+(2/3)S(n)-(1/2)Z(n),
  D(N)<=B S(N)+S(N)(S(N)-1)/3, and
  0<=W_0<=3/8 max(B-7/3,0)^2.
  Then there are finite constants C,G such that
  W_N-W_0+D(N)-2N <= G+CN for every N>=0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_refutation|_refutation]]: Verification of the formal H1 word, fixed eliminated height bound, finite tail potentials, and failure of every linear payment.

***

**Standing.** Refuted at author standing, tier 0, by the formal word
$\prod_{j\ge1}1^{\lceil\log_2(j+1)\rceil}0$ with $B=3$.
The [refutation](_refutation.md) verifies all infinite hypotheses and
the divergent depth average. No independent review is recorded.

The word also satisfies the sharper eliminated height inequality
$d_n\le3+\log_2(3/2)(S(n)-Z(n))$. Its actual-continuation accounting
identities hold literally as identities on the depth tape. These facts
still do not give the conclusion.

This is a formal-word counterexample, not a positive integer orbit.
Its first four letters require source residue $9\pmod{16}$, so no
positive source below $2^3$ realizes even that prefix. It locates the
missing source-integrality input in
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613's open payment]].

## How to verify

Read the infinite construction and run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

The finite witness at $N=103$ refutes the particular budget
$G=6,C=0$. The infinite argument refutes every finite linear rate.

## Roadmap

The relaxed implication is refuted. A repair must retain compatibility
with one ordinary source of the claimed height, as in the linked
complete source-contact construction.
