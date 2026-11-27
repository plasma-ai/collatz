---
name: theory/g1_tower/L13120_complete_source_crt_guarantee
title: "Complete source CRT cosets and their covering guarantee"
desc: "The entire quadratic correction coset, sharp covering radius and full primitive content yield a bounded generic guarantee at every bulk schedule."
tags: []
sources: []
id: L13120
statement: |
  Fix an integer C>=2. Let eta^2+eta+3=0, O=Z[eta], theta=eta/3 and pi=(eta).
  If alpha,Phi are in O[1/3], v_pi(alpha)>=q=v_pi(Phi), and
  v2(C+alpha)>=t=v2(Phi), then for integers b>=0,s>=1 all
  c in theta O forcing v2(C+alpha+Phi*c)>=t+b and
  v_pi(alpha+Phi*c)>=q+s form one full coset
  c0+2^b eta^s theta O, of index4^b3^s in theta O. It contains
  a point of complex modulus at most R*2^b*3^((s-1)/2), where
  R=3/sqrt(11) is the sharp covering radius of O. For any alpha
  with least denominator3^h, the entire content of Norm(3^h X+3^h alpha)
  is1 if h=0, and3^kappa for kappa=min(h,2h+v_pi(alpha)+v_pi'(alpha))
  if h>0. For a finite consecutive literal source window with full
  prefix a of least denominator3^G, choose b_j>=0,s_j>=1,w_j>0,
  B_j=sum_{i<j}b_i, S_j=sum_{i<j}s_i, m_j=L_j-G+S_j-nu_j,
  beta_j=ceil(log2(R*3^((m_j+s_j-1)/2)/w_j)) and
  t0=min(v2(C+a),min_j(T_j-beta_j-B_j-b_j)). If t0>=0,
  the nearest-coset construction has binary order at least B*=t0+B_k,
  good-prime order at least S_k-G and displacement at most
  M=sum_j w_j*2^T_j(2^r_j-1)/3^L_j. Set
  H=max(G,max_j(L_j-nu_j+1)), K0=min(H,H-G+S_k), and
  g_cov=B*-(H-K0/2)log2(3)-log2(1+a+M). Whenever C+alpha_final!=0,
  the full primitive norm gain g is at least g_cov, while
  2^(2g_cov)<11/9 for EVERY window length, digit schedule and weights.
  This upper bound is only on the LOWER guarantee g_cov, not on g.
  If late windows have bounded weights and their real literal deposits
  have summable tails, g_cov tends to minus infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:19:30Z
---

# Complete source CRT cosets and their covering guarantee

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13120_complete_source_crt_guarantee/_proof|_proof]]: Complete author argument with original source, full content and explicit scope limits.

***

**Standing and verification record.** Author-recorded, tier 0. The
complete [proof](_proof.md) and retained exact tests support the stated
scope. No independent whole-statement review, formal verification or
solution of L527 is claimed.

**Role.** The full local lattice removes restricted digit boxes. Its covering guarantee cannot supply unbounded gain; exact residue, excess-order and full-content savings remain separate.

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
