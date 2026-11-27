---
name: research/models_computation/source_sensitive_nonvanishing/reset_compression
title: "Grouped reset height and the paired-series gap"
desc: "All reset endpoint and coefficient costs survive logarithmic grouping; the uniform source estimate and an arithmetic control of the paired series remain open."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Grouped reset height and the paired-series gap

***

The full reset identity and grouping are retained in
[[theory/models_computation/L10912_grouped_reset_prices/_index|L10912]].
For d_i=6+i+Thue(i) and one unchanged M, the whole odd3-free M_i is
charged along with all i expanded unit terms. Oddness at a terminal
endpoint requires its exact reset valuation or the next integral reset;
plain divisibility at that endpoint alone is insufficient.
The retained40-row source satisfies this condition at every endpoint.

In bins of width ceil(log2(i+1)), the complete coefficient height obeys
H_i<2*3^((k-1)(i+6)), with O(i log i) bits. The separate frozen estimate
is [[theory/models_computation/L10914_compressed_reset_source_height/_index|RCSU-log]]:

```text
Mmax_i <= C(M)16^n H_i^2 ((M)_* M_i)^(3/2).
```

An explicitly priced finite C(M), unchanged across prefixes, would
contradict the positive quadratic deficit on a hypothetical infinite
Thue reset tape. The simpler uncompressed RSU-half estimate with cost
64^i has the same conditional consequence. Neither estimate is proved.
GE's collinear switch staircase has different exponent geometry, so no
transfer from its estimate is assumed.

## Exact paired identity

With Q=4/9,z=2^16/3^14, let
F_N(Q,z)=sum_(j<N)Q^(j^2)z^j and
G_N(Q,z)=sum_(j<N)(-1)^Thue(j)Q^(j^2)z^j.
The complete normalized reset sum is

```text
E_(2N)/3^S_(2N)
 =(5F_N(Q,z)+G_N(Q,z))/(6*3^6)
 +(2^9/3^14)F_N(Q,Qz).
```

The odd-index summand is independent of Thue(j), but the weighted series
G persists. Its binary decomposition is the exact formal identity

```text
G(Q,z)=G(Q^4,z^2)-Qz G(Q^4,Q^4 z^2).
```

Writing states as G(Q,Q^c z), descent maps c to c/2 and1+c/2. Starting
at0, there are2^k distinct states in[0,2) after depth k, not a fixed
finite family. In a formal rational-linear common-base treatment in independent variables
Q,z (with a common root of Q adjoined for the finitely many rational
state parameters), clearing rational-function coefficients gives finitely many polynomial shifts
z^b. The coefficient of z^N in a shifted state has Q-exponent
N^2+(c-2b)N+O(1). Distinct c modulo2 give distinct linear slopes.
For sufficiently large N their exponents are disjoint, so a nontrivial
formal identity cannot cancel them. This rules out that fixed
rational-linear closure; it does not rule out numerical special-value
relations, nonlinear systems, or a priced infinite-dimensional method.

Theorem statements in Amou--Katsurada, *Irrationality results for values
of generalized Tschakaloff series II*, Journal of Number Theory104
(2004),132--155, [the published source](https://doi.org/10.1016/S0022-314X(03)00143-4),
use an integer base and
Archimedean approximation estimates. The corresponding base for the
ordinary component here would be81/16. Encoding at integer base81
instead moves factors16^n into u_n, violating the stated sublinear
coefficient-growth hypothesis and its bounded-coefficient limiting case.
A p-adic adaptation with these new prices remains a missing input;
no theorem is imported to conclude rationality or irrationality here.

The default evidence reconstructs one original M at precisionT40=1120,
with S40=1040, all40 full endpoints, all20 paired identities, and the
first8 state descents. The whole M40 has1648 bits. The reduced normalized
denominator is3^1040 with1649 bits. Normalization has not created free
integral endpoints. C(M)=1 passes both finite reset estimates, which
is calibration rather than one infinite tape.

## Consumer limits and next input

The next arithmetic requirement is a fully priced estimate for this
changing family of exponent systems, or a p-adic numerical method that
controls its growing state family. The paired identity alone does not
supply either. Even success on this tape leaves arbitrary H1 tapes,
cofinal selection, mixed phase, fixed-original stabilization and the
existing paid L527 consumer. The three native block exclusions and the
universal useful-form supplier for C remain separate.
