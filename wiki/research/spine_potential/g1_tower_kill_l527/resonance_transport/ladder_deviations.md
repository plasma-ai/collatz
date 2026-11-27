---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ladder_deviations
desc: |
  Exact integer forms for linear depth ladders, their single-defect
  precision threshold, and the charged failure of an explicit dense
  correction. General varying-depth forms remain open.
tags: []
sources: []
created: 2026-10-26T18:11:00Z
updated: 2026-10-26T18:20:42Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ladder_deviations

This author derivation tests a possible repair of the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/arithmetic_budget|growing-term
arithmetic budget]]. It recovers a special case already covered by the
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|ramp
research]], without importing that page's unpublished premises or claiming
novelty. The useful additional test is the exact loss from deviations.
It gives no exclusion of general H1 tapes.

## The form at the actual orbit argument

On the gap-one face, put s_l=sum_(i=1..l) d_i. Iterating the reset
identity in Z_2 gives

```
3^d_0 M_0=-F,
F=sum_(l>=0) 2^l*(2/3)^s_l.
```

For d_i=d_0+c*i, with d_0,c positive integers, let

```
q=(3/2)^c,        z=2*(2/3)^(d_0+c),
T_q(z)=sum_(l>=0) z^l*q^(-l*(l-1)/2).
```

Then F=T_q(z). The value z is not 1. The finite polynomial construction
in
[[../library/zudilin_2005_tschakaloff_irrationality/displays_3_10|Zudilin's
displays (3), (8), (9)]] motivates the following formulas; their needed
2-adic algebra is derived directly here. No transposed analytic theorem
is assumed.

For n>=1,m>=0 define

```
R_n(T)=product_(j=1..n)(1-q^j*T)=sum_(k=0..n) C_k*T^k,
w_k=C_k*q^(k*(k-1)/2+k*m)*z^(-k),
B'=sum_(k=0..n) w_k,
A'=sum_(k=0..n) w_k*sum_(l=0..k+m) z^l*q^(-l*(l-1)/2).
```

Set q1=3^c, q2=2^c, z1=2^(d_0+c+1), z2=3^(d_0+c), and

```
L=z1^n*z2^m*q1^(m*(m-1)/2)*q2^(n*n+n*m),
A=L*A',          B=L*B'.
```

These are integers. In each monomial of C_k, the q exponent lies
between k*(k+1)/2 and k*(2*n-k+1)/2. Thus every q exponent in A'
lies between -m*(m-1)/2 and n*n+n*m; every z exponent lies between
-n and m. These are exactly the denominators cleared by L.

Write zeta=d_0+c+1. The k-th term of B' has valuation
-k*(c*(n+m)+zeta), since the highest q monomial of C_k is unique.
The unique minimum occurs at k=n. Clearing denominators makes B odd.
Expanding the finite sums and putting l=t+k+m gives

```
B*F-A = L*sum_(t=n+1..infinity)
           R_n(q^(-t))*z^(t+m)*q^(-(t+m)*(t+m-1)/2).             (1)
```

The terms t=1,...,n vanish because R_n(q^(-t))=0. For t>n the
factor R_n(q^(-t)) is a 2-adic unit. The remaining term valuations
increase strictly, so (1) is nonzero with exact valuation

```
P=zeta*(2*n+m+1)
    +c*(n*n+n*m+(n+m)*(n+m+1)/2).                              (2)
```

The real height also has an explicit bound. Use
|C_k|<=2^n*q^(k*(2*n-k+1)/2), the k=n envelope for the weights,
and T_q(z)<=1/(1-z)<=9, since 0<z<=8/9. With alpha=log2 3,

```
log2 max(|A|,|B|)
 <= c*alpha*(n*n+n*m+m*(m-1)/2)
     +(d_0+c)*alpha*(n+m)+n+log2(n+1)+4.                       (3)
```

Taking m=floor(3*n/5), the quadratic difference of (2) and (3) is
c*(144-89*alpha)*n^2/50. It is positive by the exact inequality
3^89<2^144. If F=-3^d_0 M_0 for one fixed integer M_0, then
-3^d_0 B*M_0-A is a nonzero integer of valuation P and, for large n,
absolute value less than 2^P. This is impossible. Rebasing gives the
same exclusion for an eventually exact linear ladder.

The fixed original integer matters: its height contributes a constant
to this comparison as n grows. A separately chosen integer realizing
each longer finite word has no such constant bound.

## One defect has an exact threshold

Increase only d_J by one, retaining the original values at other
positions. For c=1 this is still a nondecreasing bounded-increment word.
Then

```
F_def-F=(2/3-1)*sum_(l>=J) 2^l*(2/3)^s_l,
V_J=v2(F_def-F)=J+s_J.
```

Since B is odd, if V_J differs from P,

```
v2(B*F_def-A)=min(P,V_J).                                     (4)
```

At equality further cancellation must be checked; (4) makes no
claim there. With d_0=3,c=1,n=16,m=9 one has P=935. Defects at
J=16,32,40 give valuations 200,656,935, respectively. Thus an early
defect destroys the original precision claim. Insensitivity to arbitrary
bounded increments is false.

A finite integer prefix agreeing with the exact ladder beyond precision
P inherits valuation P for the integer form. It is excluded only if

```
|A|+3^d_0*M_0*|B| < 2^P.                                    (5)
```

The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence/_index|research
checker]] constructs actual positive integer realizers of 20,40,80
gap-one resets at d_0=3 and 20, checks every reset and its odd endpoint,
and retains their bank cost in (5). None is excluded. A constant-depth
control with d=2 has valuation 3 under the tested c=1 form, not the
linear ladder's predicted P.

## A dense rational correction spends its gain

For a concrete nonstationary test, take
d_i=d_0+i+(popcount(i) mod 2). At J=3*n, let e_J be the cumulative
excess depth and f=(2/3)^e_J. If t_l and t'_l are the exact ladder
and perturbed series terms, put

```
C_J=sum_(l<J)(t'_l-f*t_l),
A_new=f*A+B*C_J.
```

Let D be the actual reduced denominator of A_new. The integer pair
(D*A_new,D*B) charges that denominator. For d_0=3 and
n=8,16,24,32 the corrected form has valuation P+e_J, but its height
already exceeds 2^(P+e_J) before any bank cost. The exact witnesses are
reconstructed by the checker:

| n | J | bit length of D | Height exceeds 2^(P+e_J) |
| ---: | ---: | ---: | --- |
| 8 | 24 | 451 | yes |
| 16 | 48 | 1856 | yes |
| 24 | 72 | 3980 | yes |
| 32 | 96 | 7055 | yes |

This rules out the saving claimed for this explicit correction on these
first tests. It does not prove a barrier to every nonstationary form.
A useful replacement would need to compress the correction before
clearing its denominator, or construct a varying-depth form with a
different height bound. No such construction is established here. The
active transport sketch instead retains short signed packet alternatives;
the ladder calculation remains a comparison with a precisely measured
defect cost.
