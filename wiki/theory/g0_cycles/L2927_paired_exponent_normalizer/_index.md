---
name: theory/g0_cycles/L2927_paired_exponent_normalizer
desc: "An exact paired-exponent fold lowers block count, with its ordinary denominator and even-even seven residual explicit."
tags: []
sources: []
id: L2927
statement: |
  Fix k>=2, b=2k-1 and q=2^k+3. Suppose a nontrivial primitive
  positive ordinary 3x+1 odd cycle has a cyclic decomposition into
  R_(s,r)=(1^s,k,b^r,k), with s,r>=0. Replace each such block by
  V_(s,r)=(1^(s+1),b^(r+1)). At corresponding boundaries the full
  closed target is H(x)=((q-1)x-1)/q. Its presented odd length K
  and total exponent A equal the source's, and its block count falls
  by the number of source macros. It is positive and nontrivial.
  Its reduced denominator divides gcd(q,2^A-3^K). Thus it is an
  ordinary smaller-block cycle whenever gcd(q,2^A-3^K)=1, or when
  q divides (q-1)x-1 at one boundary. Multiplying every target
  phase by q always gives a positive ordinary 3x+q cycle. For k=2,
  a globally least-block countercycle in this grammar must have
  7|(2^A-3^K), hence K and A even, and its transported 3x+7 cycle
  has gcd one. No ordinary selector for this residual is supplied.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:11:36Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2927_paired_exponent_normalizer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2927_paired_exponent_normalizer/_proof|_proof]]: Literal conjugacy, ordinary denominator intersection, block rank, and the seven residual.

[[theory/g0_cycles/L2927_paired_exponent_normalizer/evidence/_index|evidence/]]: Exact identities, closed rational transports, ordinary controls and cyclic carry repairs.

***

**Standing.** Author-recorded, tier 0. This is a constructive subclass
of the [[research/g0_cycles/affine_reconstruction/_index|integer block supplier]],
with the normalizer divisibility kept in its statement. The target can
leave the source grammar, so the result does not exclude every cycle
in that grammar. No maximum descent or strictly weaker keystone is claimed.

At k=2 this sends every block (1^s,2,3^r,2) to
(1^(s+1),3^(r+1)), extending the paired-two mixed-return repair.
[[theory/g0_cycles/L2928_least_excess_paired_admission/_index|The least-excess/block argument admits this residual to the nonconstant-height ordinary half-coordinate domain]].
Its actual half target is still unproved.

The algebra has a native multiplier-a version with normalizer 2^k+a.
For 5x+1, k=3 sends the actual cycle with word (1,3,3), starting
at 17, to the actual cycle (1,1,5), starting at 13. This control
demonstrates why a subclass descent is not an exclusion of its source class.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|remaining carry argument]]
retains the uniform failure of bounded residue-only offsets, a working
height-dependent local repair, and exact two- and three-rotation tests.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2927_paired_exponent_normalizer/evidence/main.py`.

## Roadmap

The stated fold and denominator implication have no open obligation.
For the normalizer-sharing residual, a target selected from the full
ordinary source must preserve every prime power of its conductor.
The three-rotation repair on a retained rational source supplies a
test instance, not a uniform source-conditioned selector. Words outside
the displayed grammar remain uncovered by this fold.
