---
name: theory/g0_cycles/L8660_cyclic_prefix_envelopes
desc: >-
  L8660: Exact cyclic prefix domains admit a greatest integer subsolution
  whose loss at each phase is divisible by twice that prefix denominator.
tags: []
sources: []
id: L8660
statement: >-
  Let e be a cyclic positive integer word of length K, E=sum e_i,
  D=2^E-3^K>0, and y its unique positive rational solution of
  3y_i+1=2^e_i y_(i+1). Fix integers b>=1 and L>=1. Put
  Q_(i,b)=2^(sum_(j<b)e_(i+j)) and
  N_(i,b)=sum_(j<b)3^(b-1-j)2^(sum_(h<j)e_(i+h)). The integer
  vectors z with z_i>=L, 2^e_i z_(i+1)<=3z_i+1, and
  3^b z_i+N_(i,b)=Q_(i,b) modulo 2Q_(i,b) form either an empty
  set or a finite set closed under coordinatewise maximum, with a
  greatest member obtained by decreasing projected propagation from
  floor(y). Each such vector has nonnegative losses
  r_i=3z_i+1-2^e_i z_(i+1) divisible by 2Q_(i,b). If
  2Q_(i,b)>3y_i+1 for every i, every such vector equals y; thus
  the set is empty or consists of the integral source y alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# theory/g0_cycles/L8660_cyclic_prefix_envelopes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8660_cyclic_prefix_envelopes/_proof|_proof]]: Cyclic substitution, coordinatewise maxima and overlapping congruence domains prove the greatest-envelope and loss-divisibility assertions.

***

The full [proof](_proof.md) uses the same cyclic successor matching
in the inequalities and all overlapping prefix domains. It needs no
assumption that the source y is integral. This is precisely why the
construction cannot itself exclude the integral alternative.

**Standing.** Author-recorded, tier 0. No independent examination is
claimed. The loss quantum is a constraint on a relaxed integer object,
not a nonzero strict arithmetic certificate.

## How to verify

Read the max-closure and overlapping-prefix sections of the
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|construction]].
Run its
[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|exact evidence entry point]]
for the finite examples, critical source and forcing controls. The
general conclusion is the written proof, not extrapolation from those
tests.

## Roadmap

There is no gap in the construction as stated. The open target step
is to force emptiness on every nontrivial positive integer unit source,
or to use the constraints to supply an actual smaller literal return.
The countermodel in
[[theory/g0_cycles/L8661_depth_four_nonliteral_closure/_index|L8661]]
shows that a greatest depth-four envelope may have nonzero closing loss.
