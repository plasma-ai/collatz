---
name: theory/g0_cycles/L2583_centre_denominator_mask
desc: >-
  L2583: clearing branch-centre denominators masks exactly the gcd of
  the cycle denominator with their least common multiple.
tags: []
sources: []
id: L2583
statement: >-
  Let y_i=n_i/q be a positive literal-unit rational Collatz cycle
  in common reduced form, with exponents e_i>=1, K states,
  S_i=sum_(j<i)e_j, E=S_K and D=2^E-3^K. Put
  kappa_e=1/(2^e-3), C=lcm_i abs(2^e_i-3), and
  Q=sum_(i=0..K-1)3^(K-i)*2^S_i*C*(kappa_(e_(i-1))-kappa_(e_i)),
  with cyclic exponent indices. Then Q is an integer,
  Q=(D/q)*(C*n_0-q*C*kappa_(e_(K-1))), and
  gcd(D,Q)=(D/q)*gcd(q,C). In particular D divides Q if and only
  if q divides C, which need not imply q=1.
status: proved
tier: 0
depends_on: [L2186]
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2583_centre_denominator_mask

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2583_centre_denominator_mask/_proof|_proof]]: Summation by parts with the exact end term and common-denominator gcd.

***

**Dependency role.**
[[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]]
supplies q dividing D and gcd(n_0,q)=1.

The [proof](_proof.md) keeps the endpoint term in summation by parts
and then computes the gcd exactly.

**Verification record.** Complete author-recorded derivation, tier 0;
no independent review or formalization.

The positive integer 3x+5 cycle (19,31,49), read as a rational unit
cycle after division by five, has exponents (1,1,3), D=q=C=5 and
Q=90. It is a direct counterexample to using D|Q as an unqualified
test for q=1. For labels only 1 and 2, C=1, so that qualification
does restore the equivalence. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|exact
checker]] also retains the seventeen-state offset-five and offset-59
comparisons.

## Roadmap

The denominator accounting is proved. Restoring D|N_0 for the original
cycle numerator recovers integrality but supplies no exclusion theorem.
