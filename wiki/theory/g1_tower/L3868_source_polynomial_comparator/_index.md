---
name: theory/g1_tower/L3868_source_polynomial_comparator
desc: A complete finite prefix yields a fully priced integer polynomial with an exact least-contribution nonvanishing test.
tags: []
sources: []
id: L3868
statement: |
  Let q>=3 be odd, sigma in {+1,-1}, u,v positive odd integers,
  h,P,K nonnegative integers, and F rational, with
  q^h*u+sigma*F=E=2^K*q^(h-P)*v. Fix d>=1 and rational p_0,...,p_d.
  Put R=sum_j p_j F^j, T_l=(-sigma)^l sum_(j>=l) binom(j,l)p_j F^(j-l),
  and b_j=p_j*(-sigma*q^h)^j. Then sum_j b_j*u^j=R+sum_(l=1..d)T_l E^l.
  Let D clear every b_j denominator, assume some b_j is nonzero, let
  G=gcd_j(D*b_j), a_j=D*b_j/G, and M=max_j |a_j|. Omitting zero
  contributions, suppose the set of values v2(R) and l*K+v2(T_l)
  is nonempty and has minimum W. Then L(u)=sum a_j*u^j is an ordinary
  integer of valuation at least V=W+v2(D)-v2(G) when nonzero.
  A unique least contribution forces L(u) nonzero with v2(L(u))=V
  for every odd endpoint v satisfying the same identity. Whenever L(u)
  is nonzero, 2^V<=|L(u)|<=M*(u+1)^d. All evaluated denominators
  and the full coefficient gcd are included in this price.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3868_source_polynomial_comparator

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3868_source_polynomial_comparator/_proof|_proof]]: Binomial expansion retains all endpoint powers, and the same nonzero integer satisfies both valuation and ordinary-height bounds.

***

**Standing.** Author-recorded proof, tier 0. The binomial identity and
valuation separation are proved in [_proof.md](_proof.md). The proposition
is a comparator, with no assertion that useful polynomials exist cofinally.

Its bank-size gain is (V-log2 M)/d. A large valuation without paying the
degree, all denominators and the complete common factor does not supply a
descent bound. One positive integer u is retained throughout the prefix.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/main.py --section nonlinear`.
It recomputes the declared dense quadratic and cubic shapes, their full
endpoint corrections, and both control charts. It also compares the
degree-one specialization with the held linear comparator.

## Roadmap

The finite comparator is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/finite_tests|declared nonlinear first tests]]
do not improve their linear baselines. A structured family with proved
nonvanishing and unbounded gain per degree remains open.
