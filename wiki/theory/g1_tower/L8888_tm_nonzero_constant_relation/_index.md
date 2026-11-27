---
name: theory/g1_tower/L8888_tm_nonzero_constant_relation
title: "Nonzero-constant short relations for the strict Thue\u2013Morse source"
desc: "The calibrated open arithmetic step is a cofinal height bound outside the zero-constant hyperplane, with all source coefficients retained."
tags: []
sources: []
id: L8888
statement: |
  Let tau(j) be the parity of the number of binary one bits of j,
  d_0=2, d_(j+1)=d_j+1+tau(j), S_0=0, S_(j+1)=S_j+d_j, and
  f(x)=1+sum_(j>=1)2^{j-1}x^{S_j}. For unbounded positive integers L,
  there is A in Z[x] with deg A<=L, A_0>0,
  A_1=...=A_floor(L/5)=0, max |A_i|<=2^{L/10}, and
  [Af]_n=0 for every L<n<=floor(17L/10).
status: open
depends_on: [L8884]
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# Nonzero-constant short relations for the strict Thue–Morse source

[[theory/g1_tower/_index|..]]

***

The complete strict Thue–Morse word has $g_j=1$. Its coefficients
through degree $N$ have height $2^{O(\sqrt N)}$, since $S_j\ge j(j+3)/2$.
Its real weighted finite sums are bounded. The parameters
$\rho=17/10$, $\theta=1/5$, $\sigma=1/10$ satisfy the strict conditions
of [[theory/g1_tower/L8884_paid_short_relation_consumer/_index|the paid relation consumer]]. Thus this proposition would
exclude negative ordinary integer banks for this calibration.

Actual polynomial certificates at $L=80,160,240,320,480$ meet the
statement's finite bounds. The first two nontrivial gaps remain: proving
this cofinally, and transporting a successful calibration to arbitrary H1
words with all shallow letters. Neither is supplied by pairwise formal
independence or a finite-system Mahler theorem. No claim that this open
statement is strictly weaker than L527 has received independent review.

**Standing.** Open; the finite certificates do not establish the
cofinal assertion. No independent review is claimed.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

Prove the cofinal relation with a nonzero constant coefficient. The
[[theory/g1_tower/L8889_short_kernel_hyperplane_obstruction/_index|hyperplane obstruction]] explains why generic short-vector
counting does not supply that coordinate. A separate arbitrary-H1 bridge
remains necessary.
