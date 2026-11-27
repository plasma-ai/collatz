---
name: theory/g0_cycles/L2786_one_arc_transfer_conductor_bound
desc: "A numerator-aware one-arc transfer still obeys a full-conductor size obstruction."
tags: []
sources: []
id: L2786
statement: |
  Let w be a positive exponent word for an integer odd cycle of 3x+d,
  with odd d, counts (K,A), D=2^A-3^K, and ell=|D|/gcd(|D|,d).
  Rotate so a proposed transfer increases e_0 by t>=1 and decreases
  e_b by t, with 1<=b<K and e_b>=t+1. Set S_j=sum_(i<j)e_i and
  B=sum_(j=1)^b 3^(K-1-j)2^S_j.
  The target is integral exactly when ell/gcd(ell,B) divides 2^t-1.
  Every admitted transfer satisfies ell^2 < 2^(A-K+t)*3^K.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2786_one_arc_transfer_conductor_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2786_one_arc_transfer_conductor_bound/_proof|_proof]]: Two complementary arc numerators yield the exact transfer criterion and its size bound.

***

Cancellation already present in the arc numerator matters, so testing
the order modulo all of ell is too restrictive. The larger exact class
nevertheless satisfies the stated size bound. The
[[research/g0_cycles/nonaffine_words/closure_failures|closure analysis]]
explains its conditional large-period consequence and why it does not
cover multiple intervals or general height profiles.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/evidence/_index|exact evidence]]
checks the rational-source transfer chain and the full divisibility rows.

## Roadmap

The stated operation is characterized at author standing. A broader
ordinary integer selector remains open.
