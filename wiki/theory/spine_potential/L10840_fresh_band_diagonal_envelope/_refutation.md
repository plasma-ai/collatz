---
name: theory/spine_potential/L10840_fresh_band_diagonal_envelope/_refutation
desc: "The source 2047 forces one destination-band envelope to cost more than 100 times its entire original band."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10840_fresh_band_diagonal_envelope/_refutation

***

**Verification.** Author-recorded exact finite certificate. Only the
specified nonexpanding fresh-profile closure is refuted; arbitrary
profiles, source-aware comparisons and full diagonal summability are not.

For m=2047 in B_10, the first window has length 10 and ten odd steps,
ending at 118097. The second has length 16 and eleven odd steps,
ending at y=319234 in B_18. Thus their combined coefficient is
lambda=3^21/2^26. Any proposed envelope has

```text
q_18 >= w(2047)(3^21/2^26)^(7/20)/w(319234).
```

Since w(z)>= (z+1)^(-7/4), each destination band has
V_H>=2^(-3H/4-7/4). Let F be the product of the right side above
and this lower bound for H=18. As v3(2048)=v3(319235)=0,

```text
F^20=3^147 * 319235^35 / 2^872.
```

Integer twentieth-root enclosures with Q=2^80 give

```text
F >= 1248896474073489678686409/Q,
V_10 <= 12035368344323641088197/Q.
```

The second enclosure sums every original source in B_10, not just
2047. Exact integer comparison gives F>100 V_10. Consequently
sum_H q_H V_H>=q_18 V_18>100 V_10, contradicting the proposed
nonexpanding total mass bound.

The [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained certificate]]
checks the actual windows and every root enclosure without floating
arithmetic. The failure comes from spreading one sparse transported
atom over a complete fresh destination band. The
[[theory/spine_potential/L10838_uniform_two_window_defect_budget/_index|actual aggregate source-charge statement]]
does not make this replacement and remains open.
