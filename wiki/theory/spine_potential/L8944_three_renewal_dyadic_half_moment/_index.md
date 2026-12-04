---
name: theory/spine_potential/L8944_three_renewal_dyadic_half_moment
desc: "A summable complete-source half-moment through three size renewals for the transported binary-prefix price."
tags: []
sources: []
id: L8944
statement: |
  Use u from L8943 and T_3(n)=tau(n)+tau(Rn)+tau(R^2 n) from L8933. For every k>=1, sum_(2^k<=n<2^(k+1))u(n)^2 sum_(0<=t<=T_3(n))lambda_t(n)^(1/2) <= 2000000(k+1)(11/16)^k. Consequently the sum over all positive n of these complete three-renewal prefixes is finite. The final endpoint is included. No uniform bound over arbitrarily many renewals is asserted.
status: proved
tier: 0
depends_on: [L8933, L8943]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/spine_potential/L8944_three_renewal_dyadic_half_moment

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_proof|_proof]]: An exact binary-prefix moment and deterministic later-size bounds pay every time through the third renewal.

***

The [proof](_proof.md) uses the exact dependence of u on the initial
binary run. It averages only the original first complete binary period;
later renewals are bounded deterministically. The
[[research/spine_potential/late_source_green/source_transport|remaining moment-packing problem]]
requires a uniform all-depth bound and is not supplied by this result.

**Dependency roles.**
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933]]
supplies size bounds, positive carry, and the complete initial parity
period. [[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943]]
supplies u and its binary-run price bound.

## Roadmap

The stated three-renewal estimate is proved at author scope. A bound
uniform over the number of renewals, which SQPACK requires, is not
established; the
[[research/spine_potential/late_source_green/source_transport|source-transport sketch]]
keeps that obligation explicit.

- [ ] Dependency roles says L8933 supplies size bounds, positive carry and
  the complete initial parity period. Of these, L8933's statement asserts
  only the size bound of its clause (v), lambda_tau(x)(x)>=(6/7)R(x)/x. The
  proof uses positive carry, and the fact that the first k parity digits run
  through a complete binary period on [2^k,2^(k+1)), with no proof and no
  citation. The parity fact is
  [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2 with Corollary 1.3, the coding of residue classes modulo 2^k by parity vectors]].
  A proof or a citation of each fact, and a Dependency-roles sentence limited
  to clause (v), would close this.

## Verification

Author-recorded, tier 0. The analytic argument retains every source and
all times through T_3. Its finite joint-period identities and rational
constant certificates are replayed by the
[[research/spine_potential/late_source_green/evidence/_index|owner's evidence]].
No independent review, Lean warrant, or proof of a global Green norm is
asserted.
