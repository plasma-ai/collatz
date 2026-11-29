---
name: theory/models_computation/L7952_guarded_mechanical_blocks
desc: |
  L7952: a fixed-width suffix language of one-odd mechanical blocks
  is exactly a sequence of guarded floor or ceiling maps. Its endpoint
  classes are distinct and have an explicit exponential density.
tags: []
sources: []
id: L7952
statement: |
  Fix an odd integer a>=3, c in {-1,1}, and L=log2(a). In inverse
  order take two odd steps, then q blocks of lengths
  e_i=floor(i*L)-floor((i-1)*L), each with exactly one odd step at
  an arbitrary position. Every nonempty inverse prefix has pure
  height K*L-s>0, and every height is less than 3*L-2. At a block
  entrance z, the native block map is (2^e*z-c*d)/a with
  d in D_e={1,2,...,2^(e-1)} (powers of two only). There is at most
  one allowed d at each integer z. For c=1 this is floor(2^e*z/a)
  with remainder in D_e; for c=-1 it is ceil(2^e*z/a) with negative
  remainder in D_e. The product of the e_i position counts is
  exactly the number of distinct positive endpoint classes modulo
  a^(q+2), and every native positive realization for c=1 is a
  literal sub-record path. For a=3 the number of classes is
  2^(floor(q*L)-q), with density 2^(-q-{q*L})/9.
status: proved
tier: 0
lean: Collatz.L7952.claim
depends_on: []
created: 2026-10-27T13:35:37Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L7952_guarded_mechanical_blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7952_guarded_mechanical_blocks/_proof|_proof]]: Exact height, residue, rounding and class-count calculations for
the one-odd mechanical block family.

***

The [proof](_proof.md) keeps the original endpoint throughout each inverse
block. In particular, the apparent choices of odd position are deterministic
guards when the input integer is fixed.

**Standing.** Author-recorded, self-contained algebraic proof. The declaration
named in the `lean:` field, `Collatz.L7952.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays
author-recorded (tier 0). The
[[research/record_depth_duality/evidence/_index|exact research evidence]]
enumerates all classes through 30 blocks for $a=3$ and 12 for $a=5$,
and separately walks each minimizing native path. These finite checks do
not prove a least-endpoint asymptotic.

**Scope and controls.** This is a restricted family within a fixed pure-height
strip, not a representation theorem for all wide-strip words. For the minus
sign, native classes include cycle words; a separate strict-record threshold
is necessary. The class count holds for both signs and for $a=5$.

## Roadmap

The guarded reduction and count are proved. A lower bound on the least
positive literal endpoint of the full composed guarded map remains open;
[[research/record_depth_duality/guarded_blocks|the block-renormalization sketch]]
states that separate obligation and its finite hard instances.
