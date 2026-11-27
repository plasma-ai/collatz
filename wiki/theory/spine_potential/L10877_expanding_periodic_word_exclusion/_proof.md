---
name: theory/spine_potential/L10877_expanding_periodic_word_exclusion/_proof
desc: "Author argument for L10877 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10877_expanding_periodic_word_exclusion/_proof

***

Put D=P-Q>0. Iterating the affine map gives

```text
D T^(n length(U))(z)=[P^n(Dz+C)-C Q^n]/Q^n.
```

The left side is an integer. Since gcd(P,Q)=1, Q^n divides Dz+C.
The latter is a fixed positive integer, so Q^n<=Dz+C. This prevents
arbitrarily many repeats. Apply the same argument from the positive
integer at the start of an ultimately periodic tail.

The six block data, in input order, are

```text
word          P       Q       C
1101110       243     128     287
1110110       243     128     251
110           9       8       5
101           9       8       7
11110111000   2187    2048    2363
11110110100   2187    2048    2491
```

Each full multiplier is between one and two; every within-block
homogeneous prefix is at least 3/4. Thus an infinite aligned realization
would stay above 3z/4 from any aligned original z and grow at aligned
endpoints. It is divergent and would be excluded by any supplier proving
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]. The argument here excludes only fixed periodic schedules. It does
not impose repetition on arbitrary nonperiodic switches or prove [[theory/spine_potential/L10884_aligned_language_small_representative/_index|L10884]].

**Verification record.** Complete author proof, tier 0. Exact actual-parity
and divisibility checks cover all periods of one through four blocks of
each pair, repeated one through four times: 360 cases, up to 176 bits.
