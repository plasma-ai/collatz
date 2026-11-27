---
name: theory/g0_cycles/L2686_endpoint_interval_middle_completion/_refutation
desc: "An ordinary forcing-5063 source has an endpoint-compatible full-numerator seed inside the exact middle range but with no legal middle word."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2686_endpoint_interval_middle_completion/_refutation

***

Take forcing f=5063 and the ordinary positive source word

```text
e=(1,1,1,1,1,5,1,1,1,3,1,1,2,4).
```

Its totals are (2t,2a)=(14,24), D=2^12-3^7=1909. Reconstructing every
source phase from its closed-word numerator gives ordinary positive odd
integers with the prescribed exponents; the word is primitive. The
normalized data are

```text
alpha=(1,1,2,1,1,3,3), H=(1,1,1,1,1,1,2),
c=(729,486,324,432,288,192,512),
S_0=26291, U_0=-1743, (P_0,Q_0)=(12274,14017).
```

Choose m=2,n=5, left=(0,0,0), right=(1,2), q_7=q_0=0 and R_0=13969.
The prefix ordinary dyadic conditions, suffix inverse ternary conditions,
and f|D*R_0 combine to

```text
R_0 == 793 (mod 4392),
96197/32 < R_0 < 1626931/64.
```

The modulus includes the conductor factor f/gcd(f,D)=61. The seed obeys
this congruence, every strict known-phase bound, and differs from both
source endpoints. Its full required numerator is

```text
D*R_0/f=5267.
```

The known endpoint contribution is 3971. The complete legal middle list is

| (q_3,q_4) | Missing numerator |
|---|---:|
| (0,0) | 720 |
| (0,1) | 1008 |
| (1,1) | 1440 |

The required missing contribution 5267-3971=1296 lies strictly between
720 and 1440, but is absent. There is no legal completion. The shared
checker reconstructs the ordinary source, both endpoint cylinders and
intervals, and the entire middle list, rather than reading a cached failure.

The exact binary extraction also exhibits the obstruction. Divide by the
common factor 3^(t-n)*2^A_(m+1)=144. The required normalized numerator
is 9, whose valuation forces q_3=0. Subtract 3 and divide by 2 to leave
3 at the final vertex. That residual is not a power of two.

The failed inference is discrete attainability within a range, even after
retaining the full numerator and the actual endpoint intervals. This is a
changed-forcing auxiliary counterexample. It does not refute the ordinary
unit half-target implication.
