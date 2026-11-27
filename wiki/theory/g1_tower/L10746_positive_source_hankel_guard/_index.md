---
name: theory/g1_tower/L10746_positive_source_hankel_guard
desc: "The complete binary-defect original-source Hankel pencil has positive definite leading and constant matrices, hence only negative roots and a nonzero value at every positive integer."
tags: []
sources: []
id: L10746
statement: |
  Let epsilon_k be any binary sequence for k>=0, E_k=sum_(j=0..k)epsilon_j,
  r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
  c0=-51/5, c1=(56/5)(32/27)^5 and c=16r^7. Define
  f_k=r^E_k q^binom(k,2)(c0 z0^k+c1 z1^k), h_k=sum_(j<k)f_j,
  w_k=q^(-binom(k,2))r^(-E_k) and A_k(X)=w_k(27X+35+c h_k).
  For a>=1 and N>=1 set D_N,a(X)=det(A_(a+i+j)(X))_(0<=i,j<N).
  Its leading and constant coefficient matrices are symmetric positive
  definite. D_N,a has degree N, all roots negative real, and every
  coefficient positive. If P_N,a is its primitive integer polynomial
  after full positive row clearing, then P_N,a(M)>0 for every positive
  integer M and ||P_N,a||_1=P_N,a(1). The proof uses the published
  Craven-Csordas Theorem 2.2 at the recorded claims-checked reading scope.
  No arithmetic lower bound on source gain is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10746_positive_source_hankel_guard

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10746_positive_source_hankel_guard/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

The positive-definiteness argument consumes [[../library/craven_csordas_1998_strict_total_positivity/theorem_2_2|the published adjacent-entry criterion]] at claims-checked reading depth.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
