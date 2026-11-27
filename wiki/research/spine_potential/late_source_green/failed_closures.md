---
name: research/spine_potential/late_source_green/failed_closures
desc: "Exact failure points and repairs for local potentials, fixed clocks, lift charges, and residue means."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# research/spine_potential/late_source_green/failed_closures

***

All failures below are scoped to the stated deduction. The
[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|non-strict depth-16 comparison is refuted]],
while the original fixed-source Green norm and the
[[research/spine_potential/late_source_green/maximum_envelope|maximum-envelope norm]]
remain unresolved.

The original local profile fails at x_J=(3^J-1)/2: its even predecessor
contribution divided by v(x_J), raised to the fourth power, is
2^(4J-6)(1+3^(-J))^5. At J=3, x=13, this equals
1101463552/14348907>1. The complete even resolvent w_E=sum_j E_s^j v
does solve w_E-E_s w_E=v in l1, but its remaining condition O_s w_E<=v
fails at x=(3^(J+1)-1)/4 for odd J>=3. The single O_s E_s term gives
2^(4(J-1))(3/4)^6(1+3^(-J))^5; at x=20 it is 1075648/19683>1.
This moves a spike; it does not invalidate arbitrary nonlocal potentials.

For the size renewal, R(11)=13 with k=3,o=2, and
Lambda(11)v(11)>v(13). Both sources are in the same dyadic band. Thus
u(x)=phi(floor(log_2 x))v(x), phi(3)>0, cannot satisfy u>=v+Pu.
More generally the actual family

```text
m_J=3*2^(J-1)-1, y_J=(3^J-1)/2, R(m_J)=y_J,
Lambda(m_J)v(m_J)/v(y_J)
 = [2/3^(3/2)](3/2)^(3J/2)(1+3^(-J))^(5/4)
```

has an unbounded one-block ratio. In contrast the all-odd renewal family
m=2^(j+1)-1 to 2*3^j-1 has ratio (3^(3/2)/2^(5/2))^j<1. The initial
valuation price matters; replacing it with a unit atom changes the test.
The x=20 family lies in a size-renewal image gap, so a failed ordinary
clock profile need not be a failed renewal profile at the same endpoint.

[[theory/spine_potential/L8940_finite_green_polynomial_failures/_index|Exact finite row certificates]]
rule out the listed finite Green polynomials, including the full operator
at depth 16. That listed failure is in the known cycle, while L8936's
separate single-source witness is exterior. Resolving the core matrix
alone therefore does not repair the comparison. An adaptive
reset at the first renewal with L_h(m)<1/2 would contract its induced l1
operator, if h existed for every source. That existence is equivalent to
L529 under L6001: it implies coefficient stopping; conversely no divergent
positive orbit means eventual periodicity and hence L_n(m)->0. The reset
rule by itself proves no existence theorem. The first reset depths for
27,31,63728127 are 11,10,15; the last enters the core at renewal 27.

Every fixed-depth row comparison also imposes an individual excursion
bound. If D^N v_E<=C v_E and m stays exterior for N renewals, write
y=R^N(m), O for its total odd count and T for its ordinary time. One
nonnegative row term already gives

```text
3^O a(m)^4 (y+1)^5 <= C^4 2^T a(y)^4 (m+1)^5.
```

Multiplying L8933's carry bounds and using
(y+1)/(m+1)>=(3/4)y/m gives

```text
(y/m)^(3/2) <= C*(7/6)^(N/4)*(4/3)^(5/4)*a(y)/a(m).
```

In particular y<=c_(N,C)*m^kappa with
kappa=1/[1-(2/3)log_3(2)], since a(y)<=(y+1)^log_3(2).
These are necessary bounds for the stated row comparison, not universal
excursion theorems. The exact sources in L8936 violate the required
single-term inequality at C=1. Increasing a depth or a comparison
constant without bounding the same actual excursions leaves a gap.

[[theory/spine_potential/L8941_same_time_lift_charge_failure/_index|The full same-time lift price tends to zero]]
relative to a fixed original source, despite matching its coefficient.
Thus even the infinite progression of binary lifts cannot supply a uniform
bounded positive payment. A repair needs different cross-time structure;
merely adding lifts or replacing their futures does not supply it.

Size windows alone also fail. The deliberately non-Collatz map
Rbar(x)=ceil(3^k x/2^k), k=floor(log_2 x), satisfies the same positive
carry and size windows, but 3,5,12,41,312,7997 already exceeds 3^3 and
then grows indefinitely. At 5 it assigns two odd steps, although the
actual inputs are 5 and 8. The discarded input is parity compatibility;
this is not a native Collatz counterexample.

[[theory/spine_potential/L8938_fixed_clock_valuation_barrier/_index|Every fixed ordinary or accelerated odd clock]]
has an unbounded row ratio for this unchanged v, even allowing an arbitrary
finite comparison constant. Raising a fixed blocking depth cannot repair
that failure. The size-dependent clock is outside the theorem's hypotheses.

Complete-residue exchange beyond the first renewal remains unproved here.
The first source band has a complete binary parity distribution; its image
weighted by the actual first coefficient is not a new uniform period. A
conditional estimate on these evolved, valuation-weighted measures is the
missing input. Replacing every guarded inverse odd jump by a fresh density
1/3 would contradict the moving one-block spike above.

A zero-sum conservation rule alone is also insufficient. At horizon t>=2,
let N=2^t, c=(3/2)^(1/4), a0=2^(-1/4), and phi=(a0+c)/2. Nonnegative
artificial residue weights can have w_t(1)=1, w_t(0)=a0^t, and all other
weights equal to [(2phi)^t-1-a0^t]/(N-2) for t>=2. At t=1 take the two weights a0 and c. They have the same
total (2phi)^t
but preserve a fixed exceptional residue. These are not Collatz weights.
Consequently conservation does not establish a uniform diagonal error
bound. A proposed stronger error estimate remains open. In crude bounds
that replace a(m) by (m+1)^(log_3 2), the required late-wedge exponent is
theta>(1/2+log_2 phi)/(5/4-log_3 2), about 0.745766, for an assumed
unweighted error of size 2^((1/2+log_2 phi)t) restricted to
m>=2^(theta*t). This only sums that hypothetical error term; the bulk
term, growing band offsets, and the error estimate itself remain unproved.
Finite values at a bounded list of horizons cannot refute an asymptotic
bound with an unspecified constant.
None of these artificial models substitutes for an actual integer orbit.
