---
name: research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles
desc: "Complete simultaneous-prefix and whole-pair tests preserve full source modes and expose the separate rank and admission constraints."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles

***

## Simultaneous legality and interval factors

For prefix heights h_0=h_K=0, literal legality is
e_i+h_(i+1)-h_i>=1 simultaneously. Requiring each changed prefix to be
legal on the unchanged source is a smaller family. For example, at b=59,

```text
e=(1,2,1,1,1,4), x=(185,307,245,397,625,967),
v=(1,1,1,2,1,4), y=(149,253,409,643,497,775).
```

Lower prefixes 2 and 3 together. Lowering prefix 3 alone creates a zero
letter, yet the joint target is literal, integral and strictly smaller
in original rank. Its difference is -4Y^2(Y+2). This example has
D=295 and E=5, but its unique quotient R_v/R_e modulo Y^6-2^10 has
coefficient denominator 800, sharing five with D. It demonstrates the
coverage defect and actual admission, not a full coefficient certificate.

For a whole run of r ones starting at p, the jointly lowered prefixes
give

```text
Delta R=-2^(S_p-1)Y^(K-p-r)H_r(Y),
H_r(Y)=(Y^r-2^r)/(Y-2).
```

The [[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|run-shift theorem]]
proves legality, the full actual-integrality condition and the rank
inequalities for this operation. The factor is Y+2 when r=2.

## Full period-30 certificate

Concatenate 11 2^t for t=(2,3,4,5,6), then rotate forward three places:

```text
e=(2,1,1,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,2),
K=30, A=50, D=920008774747975,
b=36800350989919, E=D/b=25, M=474609512712287.
```

[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|The complete source criterion]]
says that for P=R_f of the virtual word, the unique quotient F=R/P
modulo Y^30-2^50 has coefficients and F(-2)/5 integral at all primes
of D exactly when R(8)=0 modulo 25 and R'(3)=0 modulo 5. The latter
condition retains the prime dividing the period. This criterion is
consumed at its author-recorded scope.

Exhaust all distinct supports of size two or three in positions 1..29,
with each changed height equal to -1 or +1, then test simultaneous
legality. The complete counts are:

| Support size | Jointly legal | Separately legal | Full-safe | Strict rank | Strict with a letter above two |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 681 | 671 | 8 | 6 | 5 |
| 3 | 7684 | 7312 | 51 | 18 | 17 |

All full-safe profiles in these two domains happen to be separately
legal. This says nothing about larger support.

The five pair starts are 1,6,12,19,27. Independently move each pair left,
right, or leave it fixed. A left move lowers its two prefix heights;
a right move raises the second-one and following prefix heights.
All 3^5=243 profiles are literal binary words. Their differences have
the form (Y+2)Q. Since the source already passes both conditions,

```text
Delta R(8)=10Q(8) modulo 25,
Delta R'(3)=Q(3) modulo 5,
Q(8)=Q(3) modulo 5.
```

Thus the full certificate reduces exactly to Q(3)=0 modulo five in
this family and at this source. There are 49 full-safe profiles and
12 strict rank decreases. Reconstructing all 49 complete coefficient
vectors verifies every source mode and the exceptional evaluation;
the scalar congruence is not substituted for those checks.

An explicit left move at pair starts 1 and 27 has

```text
Delta R=-2Y(Y+2)(Y^26+2^44),
rank=(30,437515872995423).
```

Its filter has 13 negative coefficients, common denominator
362970989667645652992 prime to D, and
F(-2)/5=-266272919/5496635392. Its target one-set is not a union of
translates of the virtual zero set. The complete forcing and actual
cofactor are replayed, and the full witness is retained in the
evidence assets.

## A rank certificate from source peaks

For left-only profiles, the source peaks after the five pairs are

```text
(401108666905055,474609512712287,440483727386207,
 344342132805215,251956845560063).
```

Exactly the last two are below (3M+2b)/4=1497429240116699/4. Their
charges modulo 25 are 20 and 5. Selecting both is admitted and has
strictly lower maximum by L2674 before the target states are inspected.
Its primitive rank is (30,427253048641631), its common full-certificate
denominator is 362970989667645652992, and
F(-2)/5=-70407975/5496635392. It has 13 negative coefficients.

At the second source, tails (2,2,2,2,2,5,5), use

```text
K=34, A=54, D=1337216809815415,
b=267443361963083, E=5, M=121339368002827339.
```

Five of its seven terminal pair peaks satisfy L2674's bound. Every
pair charge is zero modulo E. All 31 nonempty subsets of the eligible
pairs have full coefficient/evaluation certificates and strict original
rank decrease. Selecting just the last run in the evidence anchor gives
maximum 114027051122701387. The checker reconstructs every coefficient
for all 31 profiles, not just that witness.

## Complete rank and admission controls

All rows below enumerate every left-only whole-run profile of the
specified source. Counts are profiles, not distinct cycles. Rational
strictness means maximum decrease; integral strictness uses nonfixed
original primitive rank.

| Source | Profiles | Rational strict | Integral | Integral strict | Eligible nonempty | Eligible admitted strict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| K=30 source above | 32 | 7 | 6 | 2 | 3 | 1 |
| K=34 source above | 128 | 62 | 128 | 62 | 31 | 31 |
| mechanical (17,27), b=5077565 | 128 | 0 | 128 | 0 | 0 | 0 |
| L2675 source | 8 | 1 | 8 | 1 | 1 | 1 |
| b=14303, (17,27) | 64 | 20 | 1 | 0 | 1 | 0 |
| 3x-1 through 5 | 2 | 0 | 2 | 0 | 0 | 0 |
| 3x-1 through 17 | 4 | 2 | 1 | 0 | 1 | 0 |
| 5x+1 through 13 | 2 | 1 | 1 | 0 | 1 | 0 |
| 5x+1 through 17 | 2 | 1 | 1 | 0 | 1 | 0 |

The b=14303 source is the
[[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|globally least source certified by the denominator-window argument]].
Its one eligible run has charge 240 modulo 355. The mechanical word is
e_i=floor(27(i+1)/17)-floor(27i/17), cyclically anchored at a two.
Even its exact rank region contains no strict profile in this family.

The mechanical words at (17,27),(29,46),(41,65),(306,485), cleared to
their minimal positive odd forcing, all have no eligible terminal
one-run peak. The last has minimum/b>72000. These exact controls refute
an inference from positivity and those normalized height bounds alone;
they prove no universal bound or asymptotic assertion.

For 3x-1 the tested kernel has b/D>0 and the relevant runs increase;
negation supplies the negative 3x+1 controls. For multiplier five the
analogous threshold is (5M+2b)/4 and the charge factor is
(5^r-2^r)/3. Both five-map eligible shifts fail modulus three, with
residues one and two, even though three divides their period. Coprime
counts are retained.

Independently exhausting the full fixed-count cells gives exactly two
rooted integral words for the minus cycle through 5 and seven for the
one through 17, all rotations. The five-map (3,7) cell has six rooted
words, its two cycles through 13 and 17. The full filter (Y+8)/10 maps
(13,33,83) to (17,43,27), including the complete forcing and cofactor;
its denominator is a unit modulo D=3. This is a valid control descent,
not a universal exclusion of five-map cycles.

The [[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|replay contract]]
specifies all exact domains and inputs. Ordinary supply and arbitrary
source-shape coverage remain open in the
[[research/g0_cycles/trace_integrality/joint_run_shifts/_index|end-to-end sketch]].
