---
name: theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction
desc: "Arbitrary natural crossings among identical S3 permutation blocks cannot support a finite upper reset."
tags: []
sources: []
id: L1218
statement: |
  Let M_0,M_1 be finite natural block upper triangular matrices with r>=1
  blocks of size 3. Every diagonal block is P_0 for (01), respectively
  P_1 for (012); off-diagonal blocks and row/column markers alpha,beta
  are arbitrary nonnegative integers. Define D_g as r copies of the
  permutation g, N_e=M_e D_e^(-1)-I and Z_(g,e)=D_g N_e D_g^(-1).
  Put d=max{|v|: alpha Z_(v_1)...Z_(v_|v|) D_h beta>0 for some
  h in S3 and v over S3 x {0,1}}, taking d=0 if no such term exists.
  If d>=1, Y(w)=alpha M_w beta has no finite-range totally ordered U
  making (U(n),Y(bin(n))) lexicographically weak on every shortcut T
  step in Omega_H, for any H. The same holds for Y multiplied by either
  fixed unit mask n=1 modulo 3 or n=2 modulo 3. If d=0, Y depends only
  on the terminal S3 product and is finite-valued. Here Omega_H consists
  of n>=H with 3 not dividing n and T^i(n) not 7 modulo 8 for 0<=i<=4.
  [digits: most significant first; matrix entries: nonnegative integers]
status: proved
tier: 0
depends_on: ["L1215", "L1216"]
created: 2026-10-24T22:18:40Z
updated: 2026-10-25T00:07:23Z
---

# theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_proof|_proof]]: Arbitrary natural crossings among identical S3 permutation blocks cannot support a finite upper reset. Complete argument at author standing.

[[theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/masked_polynomials|masked_polynomials]]: The S3 progression law also excludes group-dependent nonnegative polynomials in scattered counts.

***

The [proof](_proof.md) gives the complete argument. The companion
[masked polynomial comparison](masked_polynomials.md) proves the
corresponding finite-upper obstruction for six terminal-group-dependent
nonnegative polynomials in scattered counts, with at least one positive
weighted degree. It uses the actual progression law, not independent masks.


**Dependency roles.** [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies the guarded rational family and prefix-discrepancy comparison]]. [[theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_index|L1216 supplies the actual terminal group law and random group contraction]].

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is
asserted. This concerns the stated value class on guarded finite integer
segments; it proves neither termination nor a counterexample to Conjecture 4.13.

## How to verify

Read the argument and its explicit hypotheses. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The evidence page specifies the exact finite coverage and runtime. The
universal conclusion rests on the mathematical proof, not on sampled chains.

## Roadmap

The stated class is settled at author standing.
[[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222]]
gives a conditional comparison for different permutation actions,
[[theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison/_index|L1224]]
handles the specified adjacent-11 reset extensions, and
[[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226]]
covers bounded killed interiors with permutation markers and an entrywise
bracket. The [[research/models_computation/guarded_mod8_termination/configuration_frontier|configuration frontier]]
states the remaining actual-support, boundary, wall-supply and upper-rank gaps.
