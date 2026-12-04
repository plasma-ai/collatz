---
name: theory/g0_cycles/L7919_own_denominator_signed_rectification
desc: "A primitive changing-height D-full source need not supply a literal negative-multiplier half target at its own denominator."
tags: []
sources: []
id: L7919
statement: |
  Let t be odd, 3^t<2^a<4^t, and let w be a primitive positive
  integer 2t-word of total 2a with nonconstant absolute half-height.
  Put D=2^a-3^t, M=2^a+3^t, rho(w)=sum_j 3^(2t-1-j)2^E_j,
  where E_j is the exponent prefix before j. If D divides rho(w),
  put gM=gcd(M,rho(w)) and d=M/gM. Then some positive integer
  t-word v of total a satisfies gM dividing rho_minus(v), where
  rho_minus(v)=sum_j (-3)^(t-1-j)2^F_j. Equivalently, there is a
  periodic ordinary odd, possibly signed, literal -3y+d target
  represented by v.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:59:46Z
---

# theory/g0_cycles/L7919_own_denominator_signed_rectification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7919_own_denominator_signed_rectification/_refutation|_refutation]]: A primitive changing-height D-full source need not supply a literal negative-multiplier half target at its own denominator.

***

The [refutation](_refutation.md) uses forcing 49, start 25 and
(t,a)=(11,19). The full source is primitive and changing-height, but no
signed literal -3y+49 target has the required half period and total.

**Standing.** Author-recorded refutation, tier 0. This is a changed-forcing
statement. It does not refute L7902's ordinary positive unit supplier.

**How to verify.** Read the eight-start certificate and run [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]].

## Roadmap

The stated transfer is false. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/denominator_controls|larger ordinary-sum control]] also retains an
actual signed negative-multiplier half target, so failure of this transfer
must not be conflated with failure of positive unit target existence.
