---
name: theory/g0_cycles/L2665_one_height_isolation/_proof
desc: "Exact small counts and a qualified logarithmic tail bound the determinant; positive letters bound each one-height interval."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2665_one_height_isolation/_proof

***

For 2<=K<=1200, the retained `coupled_profiles.py` helper checks
D>2^(A-K) at A=bit_length(3^K), the least positive density. The
expression 2^A(1-2^-K)-3^K increases with A, so this finite check
covers every larger A. No claim says an ordinary source must use
the least such A.

For K>=1201,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
delta=A log 2-K log 3>log(2)/(360*K^(133/10)), using the reduced
denominator of A/K or its larger bound K. From
1-exp(-t)>t/(1+t) at this lower comparison value and 2/3<log 2<1,

```text
D/2^A > 1/(720*K^(133/10)).
```

The retained exact tenth-power certificates at K=1201 are

```text
2^(10K)>720^10*K^133,
2^10*K^133>(K+1)^133.
```

Since (1+1/K)^133 decreases, induction proves
2^-K<1/(720*K^(133/10)) for the entire tail. Multiplying the strict
bounds gives D>2^(A-K). This argument consumes the qualified published
input in L328; the evidence checks the reduction and integer
certificates, not Rhin's proof.

Now let v be a positive word, h its cyclic prefixes and
c_i=3^(K-1-i)*2^h_i. Changing height i by z changes the carry R to
R+c_i(2^z-1). The two adjacent positive-letter conditions are

```text
1-v_(i-1) <= z <= v_i-1.
```

Their integer interval has width v_(i-1)+v_i-2<=A-K: the other K-2
letters contribute at least K-2. Because 2 and 3 are units modulo E,
two distinct admitted heights z,z' would force E|2^abs(z-z')-1.
The positive integer on the right is at most 2^(A-K)-1<E, a
contradiction. If the source profile is already admitted, z=0 is
the unique admitted height in every such interval. K=1 has only
common scaling and is excluded from the statement.

The general E-based assertion is checked only where its numerical
hypothesis holds on changed-forcing and five-map calibration data.
Their small residuals do not contradict the ordinary D-bound. The
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence owner]]
specifies all fixed inputs and the optimization-safe checks.
