---
name: theory/g0_cycles/L2811_basin_mixed_residue_density
desc: "The ordinary basin of one meets every residue class modulo every product of a two-power and a three-power."
tags: []
sources: []
id: L2811
statement: |
  For every a,b>=0 and every residue r modulo 2^a*3^b, there are
  arbitrarily large positive integers x congruent to r modulo 2^a*3^b
  whose shortcut-Collatz orbit reaches 1. Consequently membership in
  one such residue class alone cannot certify avoidance of the basin.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# theory/g0_cycles/L2811_basin_mixed_residue_density

[[theory/g0_cycles/_index|..]]

***

**Standing.** Author-recorded proof, tier 0, with no independent review or
Lean warrant. This concerns every specified residue class, not an assertion
that every positive integer reaches 1. It imposes no bound on the witness.

## Proof

Let w be the length-a shortcut parity prefix specified by r modulo 2^a.
If w has k odd steps, its affine formula is

    T_w(x)=(3^k x+C)/2^a.

Set q=3^(k+b) and choose z modulo q so that

    2^a z-C = 3^k r  (mod q).

This is possible since 2 is a unit modulo q. The numbers z_t=(4^t-1)/3
run through every residue modulo q: 4 generates the subgroup of units
congruent to 1 modulo 3 in modulus 3q. Indeed
v_3(4^(3^h)-1)=h+1, by induction using the binomial theorem, so its order
modulo 3q is q. Choose arbitrarily large t in the appropriate class and set

    x=(2^a z_t-C)/3^k.

This is an integer congruent to r modulo 3^b. Modulo 2^a, division by the
odd number 3^k gives x=-C/3^k, which is the source parity class r. Thus x
has the prescribed mixed residue and follows w to z_t. For sufficiently
large t it is positive. Finally 3z_t+1=4^t, so z_t reaches 1. The witnesses
grow without bound as t grows.

**Scope.** No conclusion is made about arbitrary moduli, ordered infinite
histories, or a predicate conditional on being a nontrivial closed source.
In particular the theorem does not prove that all useful certificates must
depend on the source determinant. The
[[research/g0_cycles/nonaffine_words/integer_codes/controls|finite-residue tests]]
explain the limited role of this result in target selection.

**Verification.** The
[[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|exact evidence]]
constructs witnesses in all 2520 classes for 0<=a<=5,0<=b<=3. The written
argument supplies the unbounded quantifiers.

## Roadmap

The stated residue-density assertion is proved at author standing. Basin
avoidance on a whole closed source remains a different question.
