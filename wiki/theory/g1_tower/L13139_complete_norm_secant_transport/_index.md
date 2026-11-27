---
name: theory/g1_tower/L13139_complete_norm_secant_transport
title: "Complete norm-secant transport and the fixed-contact source floor"
desc: "Full affine norm differences have an exact content price; odd-index completion recovers the ordinary source congruence floor at common contact."
tags: []
sources: []
id: L13139
statement: |
  Fix C>=2, B>=0 and a finite family alpha_i in O[1/3],
  O=Z[eta], eta^2+eta+3=0, with v2(C+alpha_i)>=B. Let D=3^H
  clear every alpha_i, p_i=D(C+alpha_i)/2^B in O, and
  H_i(X)=Norm(DX+D alpha_i). Put T_i=D Tr(p_i-p_0),
  N_i=Norm(p_i)-Norm(p_0), and let K be their ENTIRE integer span.
  For every (T,N) in K the corresponding raw affine combination is
  2^B[T(X-C)+2^B N]. Its entire content, when nonzero, is
  2^B gcd(|T|,|2^B N|). If T*N!=0 its primitive gain satisfies
  2^g=2^(B+v2(N))*oddpart(gcd(T,2^B N))/(|T|+|2^B N-CT|).
  N=0,T!=0 gives the forbidden source root X-C; T=0,N!=0 gives
  a constant. If K has rank two and odd determinant, the odd saturation
  of the full raw image is exactly2^B M_B(C), where
  M_B(C)={(b,a) in Z^2:aC+b=0 mod2^B}. The largest positive-form
  gain certified by ONLY the common raw contact2B, after ENTIRE
  content reduction, is B-log2 h_B(C), where h_B is the least a+b>0
  over a,b>=0 in M_B(C). For2^B>=C^2,
  h_B(C)=floor(2^B/C)+(2^B mod C), so that gain tends to log2 C.
  When C is a power of two dividing2^B the same formula is exact
  without the large-level hypothesis. Actual excess source precision
  and rank-one or even-index completions are not covered by the
  fixed-contact optimum assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:19:30Z
---

# Complete norm-secant transport and the fixed-contact source floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13139_complete_norm_secant_transport/_proof|_proof]]: Complete author argument with original source, full content and explicit scope limits.

***

**Standing and verification record.** Author-recorded, tier 0. The
complete [proof](_proof.md) and retained exact tests support the stated
scope. No independent whole-statement review, formal verification or
solution of L527 is claimed.

**Role.** The theorem distinguishes full coefficient content and root exclusion from nominal contact. Its odd-index optimum is an ordinary congruence floor, not a cofinal H1 height estimate.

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
