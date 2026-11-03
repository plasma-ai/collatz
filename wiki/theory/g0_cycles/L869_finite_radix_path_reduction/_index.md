---
name: theory/g0_cycles/L869_finite_radix_path_reduction
desc: A finite halving budget eliminates fractional paths in the rational-base word graph; every nonzero closed path has integer values and actual Collatz parity.
tags: []
sources: []
id: L869
statement: |
  Let W consist of nonempty finite words over {0,1,2}, written most
  significant digit first with no leading zero. For w=d_(L-1)...d_0
  put [w]=sum_(i=0)^(L-1) (d_i/2)(3/2)^i. Put an A edge w -> w1,
  and an H edge w -> v whenever v is a word of length at most L
  with [v]=[w]/2. Such v is unique when it exists, and H is computed
  by the three-carry rule in the proof. If [w] is noninteger, put
  s=-nu_2([w]) and R=L-s. Then R is a nonnegative integer, A leaves
  R unchanged, and H lowers R by at least one. For every integer
  M>=0, every path starting at such w with at most M consecutive
  A edges has at most (M+1)R+M edges. Every infinite path with a
  finite bound on consecutive A edges therefore consists entirely
  of integer values and follows the actual shortcut Collatz map.
  Every finite directed cycle in W has integer values and actual
  shortcut parity; conversely the canonical rational-base words of
  every positive shortcut Collatz cycle form such a directed cycle.
status: proved
tier: 0
lean: Collatz.L869.claim
depends_on: []
created: 2026-10-21T12:47:08Z
updated: 2026-10-21T12:47:08Z
---

# theory/g0_cycles/L869_finite_radix_path_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L869_finite_radix_path_reduction/_proof|_proof]]: Exact word evaluation and a denominator-length rank prove the fractional path bound and automatic parity on cycles.

[[theory/g0_cycles/L869_finite_radix_path_reduction/evidence/_index|evidence/]]: Exact rational checks of finite-word evaluation, carry guards, integer encodings and the fractional path rank.

***

**Conventions.** A word represents a positive dyadic rational, not
necessarily an integer. The empty word is used only to represent zero
when defining the integer encoding. The shortcut map is
$T(n)=(3n+1)/2$ on odd integers and $T(n)=n/2$ on even integers.
For a nonzero rational, $\nu_2$ is its usual signed 2-adic valuation.
An edge is allowed by the word rule without a parity test; the theorem
establishes parity for infinite bounded-climb paths and for cycles.

**Significance.** The graph uses a fixed alphabet and a finite carry
rule. Noninteger states do not require an unproved reachability filter:
their bounded-climb paths have an explicit natural-number rank. This
permits the [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/radix_normalization|cycle-specific
construction]] to work on all finite words. Excluding the remaining
integer cycles is still the full open cycle problem.

**Proof and evidence.** The [_proof.md](_proof.md) derives the carry
rule, fractional rank and cycle correspondence. The
[evidence entry point](evidence/main.py) checks exact word arithmetic,
the terminal-carry guard, integer encodings and the fractional rank.
It uses no external assets; the uniform statements are proved in prose.

**Standing.** Proved by Plasma AI at author tier 0, without independent
review. The declaration named in the `lean:` field,
`Collatz.L869.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). The halving arithmetic is the
padded rule underlying the existing
[[theory/spine_potential/L606_halving_realizer_correctness/_index|L606]]
realizer, also author tier 0. It is derived directly here rather than
assumed as a premise. This claim's added content is the fractional-path
bound and the removal of parity and integer-language restrictions for
closed paths and infinite bounded-climb paths.

**Scope.** There is no asserted termination theorem on integer words,
no exclusion of a nontrivial positive cycle, and no transfer of an
outward-path pumping theorem to periodic word rewriting. The trivial
cycle is represented by $2\to21\to2$. Negative cycles and positive
rational cycles with odd denominator greater than one lie outside this
word-value domain. Thus the result does not settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## Roadmap

The stated reduction and fractional bound have no open proof step at
author standing. A strict rank on the remaining integer paths, or an
argument excluding their cycles above value two, remains open.
