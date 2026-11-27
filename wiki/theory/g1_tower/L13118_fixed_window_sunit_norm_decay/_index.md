---
name: theory/g1_tower/L13118_fixed_window_sunit_norm_decay
desc: For a fixed number of bounded S-unit weighted deposits with vanishing real mass, every nonrational full primitive quadratic norm has gain tending uniformly to minus infinity.
tags: []
sources: []
id: L13118
statement: |
  Fix a positive integer C, a positive integer K, a real W>0, and
  a conjugation-stable finite set S_0 of places of Q(eta), eta^2+eta+3=0,
  containing the infinite places and all places above2 and3. For each
  n let a_n>=0 be a rational S_0-integer, let 1<=k_n<=K, and let
  b_(n,j)=2^T_(n,j)(2^r_(n,j)-1)/3^L_(n,j)>0 with nonnegative integer
  T_(n,j),L_(n,j) and positive integer r_(n,j). Suppose B_n=sum_j b_(n,j)
  tends to zero. Choose nonzero S_0-unit weights omega_(n,j) with
  both conjugate complex absolute values at most W, and suppose
  alpha_n=a_n+sum_j b_(n,j)omega_(n,j) is nonrational. Let D_n be
  the least positive integer clearing both coordinates of alpha_n
  in the integral basis1,eta, put H_n=Norm(D_n X+D_n alpha_n),
  and divide its full coefficient content to obtain J_n. Then
  (v2(J_n(C))-log2||J_n||_1)/2 tends to minus infinity, uniformly
  over all such choices as B_n tends to zero. This includes any fixed
  number of complete literal Collatz deposits satisfying the same
  vanishing real-mass hypothesis. Rational affine-square images and
  unbounded k_n are outside the conclusion. The published premise is
  Evertse1984 Theorem1; no uniform constant as K grows is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T08:23:48Z
updated: 2026-10-30T12:19:30Z
---

# theory/g1_tower/L13118_fixed_window_sunit_norm_decay

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13118_fixed_window_sunit_norm_decay/_proof|_proof]]: Complete author proof on the published fixed-length S-unit finiteness premise, with full original content and explicit limits.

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

The fixed-K theorem is proved at author standing on the published premise. Its growing-K continuation needs a new quantitative source-price argument; rational images remain a separate affine selection problem.
