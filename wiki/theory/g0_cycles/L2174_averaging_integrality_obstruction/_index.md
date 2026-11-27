---
name: theory/g0_cycles/L2174_averaging_integrality_obstruction
desc: >-
  L2174: uncorrected affine averaging preserves the mean exponent, while balanced zero corrections can shorten a cycle without preserving integer states.
tags: []
sources: []
id: L2174
statement: >-
  For a positive exponent word of length K and total E, let F
  u_i=2^(e_i)u_(i+1). Suppose mass-one weights satisfy w_(t+1)=2^(-f_t)F w_t
  for all t>=0, where the positive integers f_t are periodic with period l
  and total H. Then lE=KH,
  so K/gcd(K,E) divides l. Adding balanced zero relations can evade this
  restriction: the offset-59 integer cycle P=(217,355,281,451,353,559),
  e=(1,2,1,2,1,3), admits the nonnegative corrected averaging weights
  displayed in the proof with period-three word (1,2,2) and centers
  (1357,2183,1711)/5. These centers are the unique center for that short
  affine word and are nonintegral.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:44:25Z
---

# theory/g0_cycles/L2174_averaging_integrality_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2174_averaging_integrality_obstruction/_proof|_proof]]: Complete author-recorded argument with its hypotheses and limitations.

[[theory/g0_cycles/L2174_averaging_integrality_obstruction/evidence/_index|evidence/]]: Exact rational checks of the corrected averaging witness and all six candidate short words.

***

The [proof](_proof.md) separates an exact transport restriction from
the additional integrality required of a smaller ordinary integer cycle.
It gives literal nonnegative weights and balanced zero corrections, so
the obstruction is not a failure to find a convex averaging scheme.

**Standing and scope.** This is an author-recorded theorem and finite
witness, tier 0. It refutes automatic integer preservation by affine
averaging. It neither refutes an integer-preserving compression theorem
specialized to positive unit forcing nor supplies such a theorem.
The source is an actual positive integer cycle with offset 59; dividing
it by 59 makes a rational unit-offset source, whose compressed center is
(23,37,29)/5. Ordinary integrality and literal forcing one must both
be retained in any exclusion of the target's cycles.

**Evidence.** Run `uv run --no-sync python wiki/theory/g0_cycles/L2174_averaging_integrality_obstruction/evidence/main.py`.
Exact rational elimination checks period-three weight solutions for all
six candidate length-three words with exponent total five, and checks every displayed corrected weight,
multiplier moment, balanced zero and affine row. It is a finite
construction check, not a uniform compression algorithm.

## Roadmap

The stated restriction and witness are proved at author standing. The
[[research/g0_cycles/shared_integer_values/arithmetic_selection|shared-value
argument]] still needs integer moment fibers and balanced corrections
that close a genuinely smaller integer cycle. Convex feasibility alone
does not supply that input.
