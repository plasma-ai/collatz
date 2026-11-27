---
name: theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing
desc: "Uniform sublinear discrepancy for the S3 digit action against every integer congruence."
tags: []
sources: []
id: L1216
statement: |
  Let g(w) be the ordered permutation product with digit 0 acting by
  S=(01) and digit 1 by R=(012) on {0,1,2}. There is an absolute C
  such that for every nonempty finite interval I of nonnegative integers,
  M>=1, residue r modulo M and h in S3, the absolute difference between
  the number of n in I with n=r modulo M and g(bin(n))=h and one sixth
  of the number with n=r modulo M is at most C |I|^alpha,
  alpha=(2+log_2(3))/4<1. Binary representations may be canonical
  (bin(0)=0) or padded to any fixed width sufficient for I. The same
  bound holds after adjoining fixed prefix and suffix group products.
status: proved
tier: 0
lean: Collatz.L1216.claim
depends_on: []
created: 2026-10-24T22:18:40Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_proof|_proof]]: Uniform sublinear discrepancy for the S3 digit action against every integer congruence. Complete argument at author standing.

***

The [proof](_proof.md) gives the complete argument.


## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is
asserted. This is a uniform discrepancy theorem for one specified digit
action; it does not assert such mixing for an arbitrary S3 action.

The declaration named in the `lean:` field, `Collatz.L1216.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded.

## How to verify

Read the argument and its explicit hypotheses. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The evidence page specifies the exact finite coverage and runtime. The
universal conclusion rests on the mathematical proof, not on sampled chains.

## Roadmap

The stated class is settled at author standing.
The [[theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_index|identical-block comparison]]
does not classify different diagonal actions or killed/transient contributions.
The [[research/models_computation/guarded_mod8_termination/configuration_frontier|configuration frontier]]
states the remaining accepted-support and unbounded-upper gaps.
