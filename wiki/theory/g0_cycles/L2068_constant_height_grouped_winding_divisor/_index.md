---
name: theory/g0_cycles/L2068_constant_height_grouped_winding_divisor
desc: "An ordinary integer return with two grouped winding counts has a simultaneous divisor bound and an effective finite reduction."
tags: []
sources: []
id: L2068
statement: |
  At a fixed integer difference vertex u, put B=2^H, c=B-1 and
  Z=cY+u. Suppose a nonempty normal closed word C and a nonempty
  actual closed return Q0 at u act as
  C(Z)=pZ/q and Q0(Z)=(rZ+J)/s, where p=3^ell, q=2^b,
  r=3^f, s=2^g, all four exponents are positive integers,
  p>q, s>r and J is a positive integer. For m,n>=1 set
  D=q^m s^n-p^m r^n and T_n=(s^n-r^n)/(s-r).
  Every positive ordinary integer source for C^m Q0^n has D>0,
  Z=J q^m T_n/D, D | J T_n, D | J(p^m-q^m), and
  D/gcd(D,J) | gcd(T_n,p^m-q^m).
  With the effective logarithm bound L328, only finitely many pairs
  (m,n) can satisfy these necessary conditions, with an effective bound
  depending on the fixed words. The L328 published-source qualification
  is retained. For the explicitly specified H=1, forcing-31 words at
  u=95, all m>=0,n>=1 are excluded. This is a non-unit control and
  supplies no unit-forcing height coverage or arbitrary-order exclusion.
status: proved
tier: 0
depends_on: [L2063, L328]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2068_constant_height_grouped_winding_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_proof|_proof]]: Proof of L2068: eliminate the contracting geometric sum, then compare the resulting exponential upper bound with L328.

***

The [proof](_proof.md) bounds two independently unbounded counts, while
keeping the remaining word fixed. It extends
[[theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_index|the single-winding divisor]]
to this specified family.

[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063 supplies the positive ordinary coordinate]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective two-log lower bound]].
Its normalization has independent review; Rhin's published source proof
is consumed as published and is not verified in the corpus.

**Verification.** Author-recorded, tier 0. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|exact evidence]]
checks the affine words, integer cutoff, finite remainder and controls.
No independent review or formal verification of this claim is asserted.

## Roadmap

The stated family theorem is proved with the named dependency qualification.
The [[research/g0_cycles/global_large_reversal_returns/winding_order/_index|complete-return sketch]]
retains the open arbitrary-order and unit-source gaps.
