---
name: theory/g1_tower/L13117_resonant_source_sunit_finiteness
desc: A nondegenerate six-term S-unit equation gives bounded-cofactor finiteness and uniform decay of every complete single-block unit-phase norm, including resonance.
tags: []
sources: []
id: L13117
statement: |
  Let eta^2+eta+3=0, eta'=-1-eta, and t_m=eta^(2m)+eta'^(2m).
  For positive integers r,m,y with y>=2(2^r-1), put
  R=3^m(y^2+(2^r-1)^2)+t_m y(2^r-1) and
  Z=R/(2^v2(R)3^v3(R)). For every real B>=1 there are only finitely
  many triples (y,r,m) with Z<=B. Consequently Z tends to infinity
  as y tends to infinity uniformly in all admissible r,m.
  For one divergent ordinary positive shortcut Collatz orbit with
  fixed C=x_0+1, at a complete even block of length r after L odd
  steps and E earlier even steps let a be the full previous deposit
  sum, b=2^(L+E)(2^r-1)/3^L, and D=3^h their joint least denominator.
  For m>=1 let H_m=3^m[(DX+Da)^2+(Db)^2]+t_m Db(DX+Da), and
  J_m=H_m/content(H_m). Then sup_(m>=1)
  (v2(J_m(C))-log2||J_m||_1)/2 tends to minus infinity along the
  complete blocks tending to infinity in time. The arithmetic premise
  is the published S-unit case of Evertse1984 Theorem1; no effective
  onset, whole-H1 supplier or no-divergence conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T08:23:48Z
updated: 2026-10-30T12:19:30Z
---

# theory/g1_tower/L13117_resonant_source_sunit_finiteness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13117_resonant_source_sunit_finiteness/_proof|_proof]]: Complete author proof on the published fixed-length S-unit finiteness premise, with full original content and explicit limits.

***

**Standing and verification record.** Author-recorded, tier0. The
complete [proof](_proof.md) uses the published S-unit case of
[[../library/evertse_1984_sums_of_s_units/theorem_1|Evertse1984 Theorem1 at its recorded read scope]].
No independent whole-statement review, formal verification, effective
onset or solution of L527 is claimed. The external theorem is a premise,
not re-proved here.

**Role.** The result settles the specified norm-constructor link of the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|original-source norm sketch]]. A
constructor counter-bound on hypothetical divergent sources does not
refute a universally H1-restricted supplier by producing an H1 example.
Growing source windows and whole integral image fibers remain distinct.

**How to verify.** Read the proof and source premise, then run from the
repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|finite evidence contract]] states
the exact domains, arithmetic, controls and limitations. The tests
reconstruct full source values and content; the infinite conclusion
rests on the written proof and its explicit published premise.

## Roadmap

The stated local finiteness and complete unit-phase decay are proved at author standing on the published premise. Growing weighted windows and varying-prime phases have separate open source-price questions.
