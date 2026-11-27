---
name: theory/g0_cycles/L2596_balanced_cut_value_module
desc: 'L2596: balanced cut values form a shifted-gcd module whose least nonzero smooth core can differ from the unrestricted minimum.'
tags: []
sources: []
id: L2596
statement: >-
  Let e_0,...,e_(K-1) be positive integers, with at least one exponent
  one and at least one larger exponent, and D=2^(sum e_i)-3^K>0.
  Let y_i=n_i/D be the unique cyclic solution of
  2^e_i*y_(i+1)=3*y_i+1, using its positive odd raw numerators.
  Put g=gcd(n_0,D), q=D/g, z_i=n_i/g,
  b=gcd_i(z_i-z_0), and delta=gcd_i(e_i-1).
  The values of integer coefficient forms with coefficient sum zero
  are exactly (b/q)Z. If C strips all factors two and three from
  the absolute value of a nonzero integer, their least nonzero
  rational core is C(b)/q. Moreover b=gcd_i(z_i+q), gcd(b,q)=1,
  b divides 2*(2^delta-1), and v_2(b)=1.
  In particular delta in {1,2} gives C(b)=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:39:33Z
---

# theory/g0_cycles/L2596_balanced_cut_value_module

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2596_balanced_cut_value_module/_proof|_proof]]: Primitive numerator reduction, the balanced value module, and its shifted-gcd and exponent-gcd identities.

***

The [proof](_proof.md) distinguishes a balanced rank cut from an
unrestricted integer combination. The word (1,1,1,4) gives balanced
minimum 7/47 and unrestricted minimum 1/47. This refutes equality of
the two minima, without refuting existence of a subunit balanced cut.

**Verification record.** Complete author-recorded proof, tier 0.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/_index|exact
checker]] reconstructs the counterexample and tests the gcd identities
on a deterministic finite census. No independent review is claimed.

## Roadmap

The module and exponent-gcd bound are proved. For general delta,
whether every nonintegral positive source above one satisfies C(b)<q
is open here. Even such a result would leave the integer case q=1.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|weighted
cut sketch]] keeps that strictness gap explicit.
