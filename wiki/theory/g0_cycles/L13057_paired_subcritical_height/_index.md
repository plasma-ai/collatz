---
name: theory/g0_cycles/L13057_paired_subcritical_height
desc: "Irrational rotation bounds cycle height in every paired band below 8/3; exact integer checks exclude ratio 5333/2000."
tags: []
sources: []
id: L13057
statement: |
  Let a nonbase positive ordinary 3x+1 cycle have cyclic odd-exponent
  word in (22|122|1122)*, minimum m, and maximum M. Then
  M/m > 5333/2000. More generally, for every rational 1<=R<8/3 there
  is a computable H(R) such that M/m<=R implies m<=H(R).
  An explicit bound is H=(21N+23Gamma-24)/(24-9RGamma), where
  N>=2, Gamma bounds the largest multiplicative circular gap of
  the N+1 numbers (9/16)^j modulo multiplication by 3/2, and
  9RGamma<24.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T06:00:00Z
updated: 2026-10-30T06:08:37Z
---

# theory/g0_cycles/L13057_paired_subcritical_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13057_paired_subcritical_height/_proof|_proof]]: An exact rotation-gap cover pays the affine forcing, bounds subcritical cycle height, and reduces the stated band to an integer minimum check.

[[theory/g0_cycles/L13057_paired_subcritical_height/evidence/_index|evidence/]]: Exact rational rotation gaps and complete integer-minimum exclusion for the paired ratio-5333/2000 band.

***

**Standing.** Author-recorded proof with exact computational evidence,
tier 0. Neither the reduction nor its implementation has independent
verification. The conclusion is a band restriction, not an exclusion of
every paired positive cycle.

The [_proof.md](_proof.md) makes the rotation cover and its height bound
explicit. For $R=5333/2000$, it gives $m<548000000$. A cycle minimum
must be $199\pmod{1152}$; the [local evidence](evidence/_index.md)
checks every such positive candidate below the bound. Each actual integer
trajectory leaves the paired grammar or falls below its proposed minimum.
The check has no unverified stopping-time or cycle-length cutoff.

The theorem uses neither a logarithmic-form estimate nor an external
period floor. Its height argument also applies to rational affine cycles;
the final finite check uses ordinary integers essentially. A retained
positive rational cycle lies inside the excluded band and supplies a
control against dropping that requirement.

[[theory/g0_cycles/L13056_paired_band_dwell/_index|L13056 gives a sharp
forty-row dwell bound at ratio 5/2 and growing finite windows at 8/3]].
The [[research/g0_cycles/paired_input_cylinders/_index|paired input-cylinder
argument uses this height bound to extend the excluded cycle band]], while
its unrestricted integer-price and minimum-rooted suppliers remain open.

## Roadmap

The positive denominator in the displayed height bound is unavailable at
$R\ge8/3$. Covering cycles with wider oscillation requires a further
return argument; the whole paired branch remains unresolved.
