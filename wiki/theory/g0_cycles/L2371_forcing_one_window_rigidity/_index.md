---
name: theory/g0_cycles/L2371_forcing_one_window_rigidity
desc: "Forcing-one mirrored-window divisibility and equal-clock signed norm bounds, with their fixed-word limits."
tags: []
sources: []
id: L2371
statement: |
  Use the conventions below. A nontrivial replacement of two mirrored
  normal windows of common length m and total E in a constant-height
  forcing-one literal word, with the full complement fixed and both complete
  words ordinary, has DM/G dividing its nonzero unsigned increment and
  E > t+1-2H log_3(2), where G=gcd(D,2^H+1)gcd(M,2^H-1).
  For a fixed-context single interval retaining length, total and sign
  parity, ordinariness before and after implies q_D|Delta P and q_M|Delta J.
  For two equal-clock blocks with X=2^b,Y=3^n, opposite retained parities,
  and q|X^2+Y^2, preservation of the signed conductor implies
  q|Delta J_1^2+Delta J_2^2. If these increments are not both zero,
  their squared norm is at least 4q. Nontrivial flag changes at fixed
  exponents ensure this nonzero condition; simultaneous exponent and flag
  changes need not.
status: proved
tier: 0
depends_on: [L2368]
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:27:13Z
---

# theory/g0_cycles/L2371_forcing_one_window_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2371_forcing_one_window_rigidity/_proof|_proof]]: Exact argument and scope for L2371.

***

## Conventions and scope

For a positive word w=(a_0,...,a_(t-1)), let P(w)=sum_j 3^(t-1-j)2^A_j,
where A_j is the preceding exponent sum. Define J by J_0=0 and
J_(j+1)=eps_j(3J_j-2^A_j), with eps_j=-1 on a reversal. An admissible
constant-height word has H>=1, an odd number of reversals, and a_j>H
at each reversal. Its literal two-row word has exponents a_j on normal
columns and a_j+H,a_j-H at reversals, with orientation exchanged there.
Its length is 2t and total 2a; D=2^a-3^t>0, M=2^a+3^t.

A mirrored normal window occurs at positions j and j+t of the literal
word, choosing a cyclic origin with 0<=j<j+m<=t; neither window
contains a reversal. Both are changed to the same
positive word of the same length and total. All remaining literal
exponents are retained. The single-interval residuals are
q_D=D/gcd(D,2^H+1), q_M=M/gcd(M,2^H-1). In the two-block assertion,
each entire block retains its length n, total b and sign parity.

These are necessary conditions on the declared operations. They do not
exhaust global replacements, prohibit a lower-period replacement with a
larger maximum, or exclude primitive-sum descent.

**Dependency roles.** [[theory/g0_cycles/L2368_contextual_numerator_rigidity/_index|L2368 supplies complete context laws, the exact unsigned width and fixed-exponent signed injectivity]].


**Standing.** Author-recorded, tier 0. No independent verification or exclusion
of E_min is asserted.

**How to verify.** Read the argument in `_proof.md` and run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/_index|The evidence contract distinguishes exact constructions from bounded searches]].

## Roadmap

The stated result has no remaining mathematical obligation. A source-conditioned
forcing-one construction remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/_index|the complete-word continuation]].
