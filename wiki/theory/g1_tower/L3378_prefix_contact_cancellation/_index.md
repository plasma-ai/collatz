---
name: theory/g1_tower/L3378_prefix_contact_cancellation
desc: "A complete early-deposit contact kernel has an explicit odd divisor and a uniformly short odd-saturated lift, whose primitive form is an old prefix constraint."
tags: []
sources: []
id: L3378
statement: |
  Let a be an odd positive integer at least 3, eta=+1 or -1,
  e,g>=1, n>=e+2, A=2^e-1, B=2^e, z=-2(2^g-1),
  and K=1+(A/B)z^(n-1). For the source
  f=eta(Aq+Bq^n-Bzq^(n+1)) modulo q^(2n), consider all
  integral pairs deg P,deg C<=n with Pf-C=0 modulo q^(2n),
  and their images a^n(P(2/a),C(2/a)). The complete integer
  kernel has basis T0=sum_(j<n)z^j q^j and
  T1=A sum_(1<=j<n)z^(j-1)q^j-Bq^n, with C=[Tf]_(<=n).
  K is odd and nonzero. The image determinant has absolute value
  4^n B^2 |K|, so its complete odd-saturation index is |K|.
  The lift P=(2A T0-a T1)/K has image 2^n B(a,2eta A).
  For a=3 its weighted coefficient one-norm, with weights
  2^j 3^(n-j), is at most 51 B 2^n. The full integer-numerator
  endpoint gcd is |K|2^(n+e)gcd(a,A). Its primitive direction
  (a/d,2eta A/d), d=gcd(a,A), has exact dyadic value valuation
  n+e on every word with this complete prefix. It is the constraint
  already imposed by the initial odd step, e evens and n-1 odds;
  it is not a cofinal arithmetic supplier for an actual H1 orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:37:10Z
---

# theory/g1_tower/L3378_prefix_contact_cancellation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3378_prefix_contact_cancellation/_proof|_proof]]: Complete kernel, Hankel determinants, odd cancellation and primitive precision for an early-deposit source packet.

[[theory/g1_tower/L3378_prefix_contact_cancellation/evidence/_index|evidence/]]: Exact author checks of the complete packet kernel, odd index, explicit lift and weighted cost in three controls.

***

Author-recorded, tier 0. The [proof](_proof.md) determines the
complete kernel and odd divisor at every stated order. The
[executable evidence](evidence/_index.md) checks finite instances
independently of the displayed basis, including both control maps.
Neither is an independent review or an H1 exclusion.

## Roadmap

An early source deposit creates an odd contact divisor that cancels
the large geometric lift cost. The final primitive image also exposes
the exact limitation: the cheap form records an earlier prefix.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/_index|The full-source sketch uses this cancellation to formulate the remaining bound over complete normal-cut episodes]].
[[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379 uses the same family to separate the prime guard from the actual-bank root test]].
[[theory/g1_tower/L3352_bounded_source_area_family/_index|L3352's empty-prefix area obstruction has a different complete odd divisor]].
