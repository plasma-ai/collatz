---
name: theory/spine_potential/L8946_subcritical_maximum_consumer/_proof
desc: "A subcritical polynomial bound on the transported maximum implies no divergence by a distinct-integer carry argument. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8946_subcritical_maximum_consumer/_proof

***

Assume K(y)<=A(y+1)^beta with 0<=beta<5/24, and suppose the orbit
x_t=T^t(m) never repeats. Its exact carry factor is

```text
x_t=m lambda_t(m) E_t,
E_t=product_(j<t, x_j odd)(1+1/(3x_j)).                 (1)
```

Its r odd values are distinct positive odd integers. In increasing order
they are at least 1,3,...,2r-1. For x>1,

```text
(1+1/(3x))^6 < (x+1)/(x-1),
(3x)^6(x+1)-(3x+1)^6(x-1)
 =243x^5+675x^4+405x^3+117x^2+17x+1>0.                (2)
```

Bound the first odd factor by 4/3. The factors from the other sorted
odd values telescope, giving E_t^6<=(4/3)^6 r<=6(t+1). If r=0,
E_t=1 gives the same last bound. This argument uses distinct integers;
it does not apply to a dense sequence of real or 2-adic states.

The fixed original price is paid at every horizon. Write m+1=3^r b
with 3 not dividing b, and put n=2^r b-1>=1. At time j<r the value
plus one from n is 3^j 2^(r-j) b, so the first r steps are odd,
T^r(n)=m and lambda_r(n)=(3/2)^r. Since n+1=2^r b, 3 does not divide
n+1 and r<=v_2(n+1), so L8943's price u(n) contains the term
(n+1)^(-5/4)c^r, where c=sqrt(32/27). Hence

```text
u(n)lambda_r(n)^(1/4) >= (2^r b)^(-5/4)c^r(3/2)^(r/4)
                       = 2^r(m+1)^(-5/4) = v(m).
```

As lambda_(r+t)(n)=lambda_r(n)lambda_t(m) and T^(r+t)(n)=x_t, the
definition of K gives
v(m)lambda_t(m)^(1/4)<=u(n)lambda_(r+t)(n)^(1/4)<=K(x_t).
Consequently lambda_t<=D*x_t^(4beta), with
D=2^(4beta)(A/v(m))^4. Substitution into (1) yields

```text
x_t <= [6^(1/6)mD]^(1/(1-4beta))
           (t+1)^(1/[6(1-4beta)]).                     (3)
```

The time exponent is less than one. Applying (3) to all t<=H places
H+1 distinct positive integers in an interval of length O((H+1)^a),
a<1, impossible for sufficiently large H. Every orbit therefore repeats,
and determinism makes it eventually periodic. This proves the conditional
L529 implication without a reciprocal-sum premise. At beta=0, the same
count gives (H+1)^5<=6m^6(A/v(m))^24 for every distinct prefix.

## A paid initial interval

Put d=log_2 3<8/5. For x>=2, all states through tau(x) are below
3x^d: each step multiplies x+1 by at most 3/2 and tau(x)<=log_2 x.
The case x=1 is direct. Iterating this bound, including every intermediate
state and the last endpoint, gives for t<=T_7(n)

```text
y=T^t(n)<3^(1+d+...+d^6)n^(d^7)<3^44 n^((8/5)^7).
```

Positive carry and L8943's majorant u(n)<13(n+1)^(-9/8) bound the
normalized stream by 13*n^(-11/8)*y^(1/20). Now

```text
11/8-(1/20)(8/5)^7=102571/3125000>0,
13*3^(11/5)<156, since 3^11<12^5.
```

These prove the seven-renewal claim, including n=1. They do not iterate
as an operator norm. For x_k=2^(k+1)-1, the first k=tau(x_k) steps are
odd and end at 2*3^k-1. On the weight h(x)=(x+1)^beta the normalized
gain is (3/2)^((1/4-beta)k), unbounded for beta<1/4. Actual decaying
source prices pay this family; fresh prices cannot replace them later.

Native minus fails the required growth bound because its 5,7,10 cycle
has coefficient 9/8. The elementary implication is not alone a
native-five exclusion: no suitable maximum bound is proved there.
All complete future and cycle contributions remain in K.
