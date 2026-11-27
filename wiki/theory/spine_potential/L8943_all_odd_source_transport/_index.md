---
name: theory/spine_potential/L8943_all_odd_source_transport
desc: "An exact transport of the valuation-weighted Green sum to a binary-prefix source price, with a finite prefix correction."
tags: []
sources: []
id: L8943
statement: |
  For the positive shortcut map T, with o_t(m) the number of odd inputs among the first t steps from m and lambda_t(m)=3^o_t(m)/2^t, put alpha=5/4, s=1/4, v(m)=2^v_3(m+1)/(m+1)^alpha, G(m)=sum_(t>=0)lambda_t(m)^s, c=sqrt(32/27), z=2^(-alpha), and b0=(3/2)^s. Define u(n)=1_(3 does not divide n+1)*(n+1)^(-alpha)*sum_(r=0)^v_2(n+1)c^r. Then sum_n u(n)G(n)=sum_m v(m)G(m)+Delta as an equality of extended nonnegative quantities, where Delta=(1-3^(-alpha))*zeta(alpha)*zc/((1-zc)(1-zcb0)) is finite and less than 15. Moreover u(n)<13(n+1)^(-9/8). The equality follows from actual all-odd prefixes, retaining each original source's whole future; it asserts no finiteness of either full Green sum.
status: proved
tier: 0
lean: Collatz.L8943.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L8943_all_odd_source_transport

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8943_all_odd_source_transport/_proof|_proof]]: The source-pair bijection, finite shifted-horizon accounting, exact prefix correction, and summable power majorant.

***

The [proof](_proof.md) moves a source with m+1=3^r b to the actual
predecessor n=2^r b-1, whose first r steps are odd and end at m. All
multiplicity and shifted-prefix costs are included. In particular,
finiteness of the original full Green sum is equivalent to finiteness
for u, whose varying multiplicity is an initial binary run. Its support
guard, 3 not dividing n+1, is retained.

**Conventions.** The map and multiplicative coefficients are those of
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|the exact size-renewal kernel]];
none of its results is used. The source transport itself is an
ordinary-time identity, so it does not assume alignment of different
sources' size-renewal boundaries.

## Verification

Author-recorded, tier 0. The proof is analytic; the
[[research/spine_potential/late_source_green/evidence/_index|exact evidence]]
replays source transport, all-odd guards, shifted future coefficients,
and the rational constant certificates. Neither full norm is proved
finite. The declaration named in the `lean:` field,
`Collatz.L8943.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
review is asserted, so the tier stays as recorded.

## Roadmap

No mathematical obligation remains for the stated identity. The
[[research/spine_potential/late_source_green/source_transport|moment packing argument]]
uses this price to expose a different sufficient norm for L529, and keeps
that norm's open moment budget explicit.
