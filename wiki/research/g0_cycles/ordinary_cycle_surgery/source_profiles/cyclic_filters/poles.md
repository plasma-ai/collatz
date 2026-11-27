---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/poles
desc: "A complete finite parameter reduction for binomial unit-pole filters, exact denominator scope, and a symbolic quadratic repair obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/poles

***

## Correct unit-evaluation lemma

Write R = Z[1/2]. Let Y be the twisted shift on K-vectors, with
`(Yv)_i = v_(i+1)` and `(Yv)_(K-1) = 2^A v_0`. Let D = 2^A - 3^K > 0.
For an integer source `3x_i+b=2^e_i x_(i+1)`, put
`B_i=sum_(j<i)e_j`, `W_i=2^B_i`, and `C_i=W_i x_i`. Thus
`(Y-3)C=bW` and C is integral.

Suppose a(Y), q(Y) are in R[Y], q(3) is a unit of R, and
`q(Y)T=a(Y)W`. Suppose, crucially, that **each T_i is a positive power of 2**
and `(YT)_i/T_i=2^f_i`, where every f_i is a positive integer. Then the
literal target states defined by

`C'=(Y-3)^(-1)bT`, `y_i=C'_i/T_i`

are positive odd integers satisfying `3y_i+b=2^f_i y_(i+1)`.

Proof: q(Y)=q(3)+(Y-3)Q(Y), and commuting with the inverse gives

`q(3) C' = a(Y)C - b Q(Y)T`.

Consequently C' belongs to R^K; no invertibility of q(Y), and no coefficient
condition on its inverse, has been used. Since the T_i are units of R, the y_i
are dyadic. Iterating the target recurrence gives
`y_0=b rho_f/D`, where rho_f is its positive integer cofactor and D is odd.
Thus y_0, and then all y_i, are integers. Positivity follows from b,rho_f,D>0
and the recurrence. Reducing the recurrence modulo 2 proves oddness.

Two distinctions matter. Arbitrary positive dyadic entries with power-of-two
ratios are not a sufficient replacement for powers of two: their common odd
numerator cannot be divided out in R. Also C' itself is merely dyadic before
normalization; multiplying a valid T by 1/2 can make C' nonintegral. Normalize
T_0=1 by a dyadic unit to obtain integer T and C'. The literal states y_i are
independent of this normalization. The lemma gives no strict descent.

## Complete parameter domain for the single-pole binomial family

Assume the binary word is mixed. Put r_2=A-K and r_4=2K-A, both positive.
For p in {2,4}, consider

`T = gamma (Y^n-2^k)(Y-p)^(-1) W`,

where k,n are integers and gamma is any nonzero dyadic rational, including
dyadic rationals with odd numerators. The following exclusions actually allow
arbitrary nonzero rational gamma, so they do not depend on its odd part.

Reduce n modulo K: if n=qK+r, then absorb 2^(qA) into gamma and replace k by
`k-qA`. This works for negative n as well, since Y is invertible over R.
For the reduced n=0 no positive literal output exists. For 1<=n<K every
nonrotation positive literal output must occur in the finite range

* p=2: `0 < k-n < r_2`;
* p=4: `0 < 2n-k < r_4`.

These are proved exclusions, not a numerical cutoff.

Proof of the range: write V=(Y-2)^(-1)W and U=-(Y-4)^(-1)W. Both V and U
are positive linear combinations of every shift Y^j W, 0<=j<K. For any such
combination its row quotient `(YZ)_i/Z_i` is a strict weighted average of 2
and 4, since the word is mixed. Thus it lies strictly between 2 and 4 and
cannot be a positive integer power of 2.

Let `Q_(p,n)=sum_(j=0)^(n-1) p^(n-1-j)Y^j`. At pole 2 the raw output F is

`F=Q_(2,n)W+(2^n-2^k)V`.

For k<n this is positive and contains a positive multiple of V, so all its
row quotients lie strictly between 2 and 4. The opposite sign is negative.
For k>n+r_2 use

`-F=2^(n-K)Y^n Q_(2,K-n)W+(2^k-2^(n+r_2))V`,

and obtain the same exclusion. At either endpoint only the displayed
geometric sum remains. A geometric sum with at least two terms has a row
straddling a source 1/2 transition, where its quotient is strictly between 2
and 4. Thus the endpoints are literal only when the sum has one term, giving
W or a dyadic multiple of a shift of W: rotations.

At pole 4 use

`F=Q_(4,n)W+(2^k-2^(2n))U`,

and

`-F=4^(n-K)Y^n Q_(4,K-n)W+(2^(2n-r_4)-2^k)U`.

The same argument excludes k>2n and k<2n-r_4, and treats both endpoints.
For n=0 the nonzero output is a scalar multiple of V or U, which has the
strict quotient obstruction above; k=0 gives zero.

There is a useful sharper restriction at pole 2. If gamma>0, the equation
`(Y-2)T=gamma(Y^n-2^k)W` and positive target exponents imply
`k<=min_i(B_(i+n)-B_i)`. At least one target exponent equals 1 because A<2K,
so equality is necessary. If gamma<0 the necessary equality is instead
`k=max_i(B_(i+n)-B_i)`. Prefixes here use B_(i+K)=B_i+A. No analogous
maximum-target-exponent assumption was used for pole 4; its target may
contain exponents above 2.

Repeated source words do not alter these statements. They are not repeated
roots of the operator polynomial: Y^K-2^A has only simple roots over
characteristic zero. The exceptional all-2 word has A=2K and W is a 4-eigenvector.
Pole 2 then gives only scalar multiples of W. At pole 4 the inverse notation
is undefined, but the equation itself is solvable only when k=2n, and its
solutions lie in the one-dimensional 4-eigenspace, again yielding only the
all-2 target. The all-1 word has D<0 and is outside the positive-source scope.

## Exact odd denominator and its scope

At pole 2, with r=r_2 and E=2^r-1,

`S_2=sum_i 2^(B_i-i)`, `V_0=S_2/(2E)`.

Its effective odd denominator is `M_2=E/gcd(E,S_2)`. The recurrence for V
shows that every coordinate has this same effective odd denominator.

At pole 4 put r=r_4, `d_i=2i-B_i`, and E=2^r-1. Then

`S_4=sum_i 2^(r-d_i)`, `((Y-4)^(-1)W)_0=-S_4/(4E)`.

The effective denominator is `M_4=E/gcd(E,S_4)`. **The weights are reversed**:
using `sum_i 2^d_i` instead is generally wrong. E29 is a concrete difference:
the correct S_4=8797 gives M_4=4095, while the forward-weight expression gives
819.

For a general polynomial a in R[Y], polynomial division gives

`a(Y)(Y-p)^(-1)W = Q_a(Y)W + a(p)(Y-p)^(-1)W`.

Thus this vector is dyadic exactly when its effective odd denominator divides
a(p), with division interpreted after clearing powers of 2. For the unscaled
binomial numerator this is equivalently

* pole 2: `ord_(M_2)(2)` divides `k-n`;
* pole 4: `ord_(M_4)(2)` divides `2n-k`.

For M=1 the condition is vacuous (the script sets its order to 1). The order
always divides r. These are exact criteria for the **raw** binomial output,
and therefore necessary criteria if the allowed scalar is a dyadic unit.
They are not necessary when arbitrary dyadic scalars are allowed: an odd
integer scalar can clear an odd denominator.

The complete scaled test instead starts with the raw vector F. Its coordinates
must have one strict sign. Every ratio F_i/F_0 must be a power of 2; set
T_i=F_i/F_0 and check all cyclic target exponents, including the A-twisted wrap,
are positive. Finally `1/F_0` must be dyadic. This last condition is equivalent
to the reduced numerator of |F_0| being a power of 2. These conditions are
necessary and sufficient for normalization to literal powers of 2 by a
dyadic gamma: allowing a different T_0=2^h cannot change the odd part of the
normalizing scalar.

The unit-evaluation lemma also applies to denominator polynomials having
repeated factors (Y-2)^m or (Y-4)^m. The single-pole order criterion does not
extend unchanged: expansion at the pole involves the first m Taylor
coefficients of the numerator and powers of the inverse. No higher-pole
denominator claim was used or tested here.

## Exact first tests

`evidence/util/poles.py` uses Python fractions and checks the full finite interior
range above, the exact order equivalence at every parameter, cyclic wraps,
and representative boundary controls. The proof, rather than boundary
sampling, excludes all exterior integers. Each literal-ratio candidate is
tested before any scalar or integrality rejection, so the empty result below
is stronger than a dyadic-scalar failure.

| Fixture | K,A | Pole | Interior parameters | Effective denominator | Order | Literal-ratio candidates |
|---|---:|---:|---:|---:|---:|---:|
| E29 | 29,46 | 2 | 448 | 131071 | 17 | 0 |
| E29 | 29,46 | 4 | 308 | 4095 | 12 | 0 |
| E17 | 17,27 | 2 | 144 | 341 | 10 | 0 |
| E17 | 17,27 | 4 | 96 | 127 | 7 | 0 |
| E10 | 10,16 | 2 | 45 | 63 | 6 | 0 |
| E10 | 10,16 | 4 | 27 | 5 | 4 | 0 |
| E20 | 20,32 | 2 | 209 | 4095 | 12 | 0 |
| E20 | 20,32 | 4 | 133 | 85 | 8 | 0 |

All 1410 interior parameters fail raw dyadicity as well, because each order
equals its full run count. The scalar caveat prevents using that fact alone
as the complete constructor obstruction; the separate full literal-ratio
tests supply the conclusion for all allowed scalars.

The source forcing controls `b=D/gcd(D,rho)` are respectively 44110909,
71515, 499, and 161636579. They only ensure that each fixture is an integral
changed-forcing source. No ordinary b=1 source coverage follows from them.
The source recurrence, inverse identities and every declared order test are
replayed by evidence/main.py. There are no interior candidate targets on
which to exercise the conditional integrality assertion; that conclusion
rests on its displayed proof.

## One precise quadratic numerator repair

Let E=2^(A-K)-1 and H=E(Y-2)^(-1)W. Consider the actual trinomial numerator
family

`T = gamma [E(Y^2-2^k)+a(Y-2)](Y-2)^(-1)W`,

with arbitrary integer k, dyadic a and nonzero dyadic gamma. This cancels the
raw pole denominator before adding a free multiple of W. The obstruction
below allows arbitrary real a and arbitrary nonzero rational gamma, hence is
stronger than the stated coefficient domain.

Every fixture contains a cyclic run 111. On its three starting rows, write
`h_i=H_i/W_i`. Since `(Y-2)H=EW`, along consecutive source ones
`h_(i+1)=h_i+E/2`, and `YW_i/W_i=2`. The expansion

`T/gamma = E YW+(2E+a)W+(4-2^k)H`

therefore makes the three values `T_i/W_i` an arithmetic progression. If T is
literal, these values are positive powers of 2. Three positive powers of 2
in arithmetic progression must coincide: if the two endpoints have distinct
exponents, their sum has an odd factor greater than 1 and cannot be twice a
power of 2. The nonzero step E/2 thus forces k=2.

The remaining output is `gamma[E YW+(2E+a)W]`. Its forcing factor T_i/W_i
has one value g_1 when e_i=1 and another g_2 when e_i=2. Both signs agree if
the output is positive, and their ratio is a power of 2. Put
`delta=log_2(g_2/g_1)`. At a source transition 1->2 the target exponent is
`1+delta`; at a transition 2->1 it is `2-delta`. Both transitions occur in a
mixed cyclic word, so positive exponents force delta in {0,1}. Delta=0 would
force E=0, which is excluded. Delta=1 forces a=-2E and gives
`T=gamma E YW`, a rotation up to scale. For the present E>1, normalizing this
particular fixed-leading-coefficient family to powers of 2 would additionally
require gamma to cancel an odd factor E, which no dyadic gamma can do.
In particular the repair has no nonrotation literal target on any fixture.

## Remaining selection problem

The denominator-evaluation lemma is a valid integrality mechanism. The failed
step is making its forcing vector literal and positive. With arbitrary dyadic
scaling, raw odd-denominator failure is not enough: literal ratios must still
be constructed explicitly. The complete fixed-source tests find no such
ratio vector in the stated single-pole family. Higher poles and unrestricted
higher-degree numerators remain outside that obstruction; no existence
assertion for them is supplied.
