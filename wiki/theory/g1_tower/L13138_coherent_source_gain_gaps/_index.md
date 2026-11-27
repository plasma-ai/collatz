---
name: theory/g1_tower/L13138_coherent_source_gain_gaps
title: "Coherent source lifts cannot have eventually frequent good gains"
desc: "A paid infinite nearest-CRT path has a fixed nineteen-point correction alphabet; each fixed-threshold good-gain set is not eventually syndetic."
tags: []
sources: []
id: L13138
statement: |
  Fix one infinite sequence of consecutive complete even blocks of
  a positive shortcut orbit, its unchanged integer C=x0+1 and entire
  initial prefix a with least denominator3^G. Write the literal deposits
  u_j=2^T_j(2^r_j-1)/3^L_j and suppose sum_j u_j is finite and
  2 sum_j u_j<C+a. In Q(eta), eta^2+eta+3=0, set
  t_j=floor(2j/5), m_j=L_j-G+j-v3(2^r_j-1) and
  Phi_j=2^t_j(2^r_j-1)eta^m_j/3^L_j. Starting at alpha_0=a,
  at every stage choose any minimum-modulus correction c_j in theta O,
  theta=eta/3, that forces v2(C+alpha_(j+1))>=t_(j+1) and
  v_pi(alpha_(j+1))>=j+1-G for alpha_(j+1)=alpha_j+Phi_j c_j.
  Every stage exists, |Phi_j c_j|<=2u_j, and all c_j belong to the
  nineteen points d+e theta with d=-1,e=-3..2; d=0,e=-3..3;
  d=1,e=-2..3. Their nonzero prime support is contained in2,3,5.
  Consequently x_j=C+alpha_j converges complexly to a nonzero limit
  while v2(x_j) tends to infinity. Let J_j be the full primitive norm
  quadratic of X+alpha_j. For every fixed real g0 and positive integer
  K, all sufficiently late n<m<=n+K with both primitive gains at least
  g0 have alpha_n=alpha_m. In particular the set of indices with
  (v2(J_j(C))-log2||J_j||_1)/2>=g0 is not eventually syndetic.
  The published premise is Evertse1984 Theorem1. No density-zero,
  eventual-decay, finite-good-set or independent-window conclusion
  is asserted; arbitrarily separated good indices remain outside it.
status: proved
tier: 0
depends_on: [L13120]
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:19:30Z
---

# Coherent source lifts cannot have eventually frequent good gains

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13138_coherent_source_gain_gaps/_proof|_proof]]: Complete author argument with original source, full content and explicit scope limits.

***

**Standing and verification record.** Author-recorded, tier 0. The
complete [proof](_proof.md) and retained exact tests support the stated
scope. No independent whole-statement review, formal verification or
solution of L527 is claimed. The infinite non-syndeticity deduction uses the published
[[../library/evertse_1984_sums_of_s_units/theorem_1|fixed-length S-unit case of Evertse1984 Theorem1]]
at its recorded read scope. Its proof is not reverified here,
and no effective onset or uniformity in relation length is used.

**Role.** This constructs an infinite paid path but blocks the proposed eventually frequent-price use. Cofinal separated choices and growing full-image selections remain open.

**Dependency roles.** [[theory/g1_tower/L13120_complete_source_crt_guarantee/_index|L13120 supplies the complete local coset and its paid covering bound]].

**How to verify.** Read the proof and its explicit premises, then run
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|shared exact evidence contract]]
states the finite domains, full source witnesses, arithmetic and limits.
The infinite deductions rest on their written proofs, not finite tests.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/source_image_prices|complete source-image price sketch]]
keeps the cofinal original-price estimate open at its exact scope.
