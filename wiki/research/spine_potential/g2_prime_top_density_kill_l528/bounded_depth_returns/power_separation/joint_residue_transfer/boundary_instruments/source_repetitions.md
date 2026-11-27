---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/source_repetitions
title: "Fixed-source repetition bounds with moving coefficients charged"
desc: "The published finiteness theorem gives uniform eventual repetition bounds after verifying size and nonintegrality, with every period and coefficient cost visible."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Fixed-source repetition bounds with moving coefficients charged

***

**Standing.** Author-derived specializations of a published finiteness
theorem. The source proof is not reconstructed here, and its exceptions
are ineffective. These are repetition restrictions, not arbitrary-switch
or unrestricted-H2 exclusions. The invariant interval and affine bank
notation are those used in
[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_index|L4755's repeated-future construction]].

## Exact powers with arbitrary prefix and repeated future

Use the notation (all logarithms below are base two unless indicated otherwise)

```text
k=3a+2, Z_a=7(3^k-1)/22,
data(v)=(T0,O0,E0), data(u)=(t,o,E), Q=3^o-2^t,
H=Q*(22E0-7*3^O0)+22*2^T0*E, K=k+O0,
N=v2(7Q*3^K+H).
```

L4755's inverse interval gives

```text
9Q*3^O0 <= H <= 81Q*3^O0,
N >= T0+m*t+1
```

when the same ordinary future begins v u^m. H is positive and odd.
The size branch |delta*q*u|<=1 is absent, for the following reason. If y0 is the actual endpoint of v,

```text
S=7Q*3^K+H=22*2^T0*(Q*y0+E).
```

Thus 11 divides the positive odd part S/2^N and 2^N<=S/11. Put
A=7Q*3^K. Since every admissible a>=6 has k>=20,

```text
H/A <= 81/(7*3^k),
A/2^N >= 11/(1+81/(7*3^k)) > 1.             (1)
```

This proves the missing size hypothesis using ordinary integrality. Also
N>=1 and Q odd make 7Q*3^K/2^N a noninteger rational, hence not
pseudo-Pisot. Its nearest-integer distance is positive and at most H/2^N;
equality is unnecessary.

Apply the published Corvaja--Zannier Main Theorem with fixed Gamma=<2,3>,
delta=7, q=Q and u_source=3^K/2^N, of degree one. Outside finitely many
pairs (Q,u_source),

```text
N <= log2 H+(1+epsilon)*log2 Q
     +epsilon*log2 max(3^K,2^N).              (B)
```

An exceptional u_source uniquely fixes K,N. Since k<=K, only finitely
many a are affected even when v,u,m vary. B is therefore uniform in the
prefix and period for all sufficiently large a, with an ineffective threshold.
It does not locate the exceptions.

A useful explicit consequence is the following. For 0<epsilon<1, split into N<=K*log2(3) and its
opposite; do not add both height terms. In the second case move epsilon*N
left and use T0+1<=1.6K. With L=log2(3), both cases give

```text
(1-epsilon)*m*t
 <= (3.17+1.6*epsilon)*o+(L*O0-T0)
    +1.6*epsilon*K+5.4.                      (B')
```

For epsilon>=1 this consequence is vacuous. For the empty prefix the direct consequence, including its epsilon term, is

```text
(1-epsilon)*m
 <= 2.3775+1.2*epsilon+(1.6*epsilon*k+5.4)/t.
```

Replacing its first two terms by 2.4 requires a restriction on epsilon.
The period-uniform exclusion t<1.17a, for small epsilon and sufficiently
large a, remains valid. With unrounded coefficients, any slope below
4/(1+(3/2)*log2(3)) is sufficient in the limit. This is a repetition-class
result, not arbitrary-switch separation.

The source is the published
[[../library/corvaja_zannier_2004_powers_algebraic_number/main_theorem|Corvaja--Zannier Main Theorem, with its fixed-group and fixed-delta hypotheses]]. The theorem is published; its proof has
not been rederived or independently verified here. No Bugeaud-preprint
premise or ENS near-S-unit generality is used.

**Raw single-cut scope.** Put c_w=E_w/3^O and Lambda=3^O/2^T. Extend
the finite word by any infinite real inverse itinerary. Its value is in
[8/11,4], so

```text
c_w >= 8/11-4/Lambda,
D_w=22E_w-7*3^O >= 9*3^O-88*2^T.
```

Each block gives Lambda>=(9/8)^(T/3). The exact comparison
9^22>104*8^21 shows that T>=63 implies D_w>2^(T+4). A CZ-shaped bound
paying log2|D_w| at that raw cut already exceeds its forced T+1 or T+3
precision. Short cuts are eventually absorbed by epsilon*k. Also 3 does
not divide E_w, so the finite truncation -E_w/3^O has reduced denominator
3^O.

These statements concern those raw targets. They do not prove vacuity for
all simultaneous reductions or all rational targets attached to nonperiodic
itineraries. Claiming that bounded-height 2-adic targets can only be
periodic would assume a rationality assertion closely related to the target.

The corrected tests use accepted words 3232, 2232232 and
32222322232322333333222222 at the three fixed power parameters. All 389
actual repetition decompositions pass the bank, valuation and odd-cofactor
checks. Finite tests do not certify the ineffective asymptotic inequality.

## Arbitrary periodic pasts and moving C with fixed delta

The source does not permit a varying delta=C/Q_p. Put the changing
coefficient in its integer multiplier slot instead.
Let p be any nonempty past, with data (t_p,o_p,E_p) and Q_p=3^o_p-2^t_p.
Fix one positive ordinary endpoint and its actual future:

```text
Y=(C*3^(n*o_p)-E_p)/Q_p > 0, C,n positive integers,
future(Y) begins v u^m,
data(v)=(T0,O0,E0), data(u)=(t,o,E), Q=3^o-2^t,
e=n*o_p+O0,
H=Q*(Q_p*E0-E_p*3^O0)+Q_p*2^T0*E,
N=v2(CQ*3^e+H), s=v2(C).
```

The periodic affine identity and inverse interval give

```text
T0+m*t <= N,
CQ*3^e+H=Q_p*2^T0*(Q*y0+E)>0,
|H|<4Q_p*Q*3^O0.                             (2)
```

Exhaustive cases:

* H=0: N=s exactly.
* H!=0 and N<=s+3: a small-precision bound already holds.
* H!=0 and N>s+3: set nu=N-s, q0=(C/2^s)*Q and h=H/2^s. The latter
  is integral, since unequal valuations would otherwise force N<=s.

In the third case q0 is odd, nu>=4 and q0*3^e+h is divisible by 2^nu.
With A=CQ*3^e,

```text
|H|/A<4Q_p/(C*3^(n*o_p))<4/C<=4,
2^N<=A+H<5A,
8q0*3^e/2^nu=8A/2^N>8/5>1.
```

Use **delta=8 fixed**, Gamma=<2,3>, q=q0, u_source=3^e/2^nu. The value
is a noninteger rational and has positive nearest-integer distance at most
8|h|/2^nu. Outside the finite source exceptions,

```text
N <= 3+log2|H|+(1+epsilon)*log2 q0
     +epsilon*max(e*log2(3),N-s).             (PP)
```

An exceptional pair fixes e,nu. Since n*o_p<=e, there is an ineffective
bound on n*o_p beyond which PP holds uniformly in p,C,v,u,m. No bound on
C or period length is silently fixed. Retain the two other cases in the
statement.

Since nu<e*L+log2 q0+log2(5), the full cost in the third case is

```text
m*t < (L*O0-T0)+(2+2epsilon)*L*o+log2 Q_p
      +(1+2epsilon)*log2(C/2^s)
      +epsilon*L*e+5+epsilon*log2(5).         (PP-cost)
```

The original coefficient and denominator remain charged. At n=1 these
can have leading-order height. Arbitrary switching is not excluded.

All six literal comparison boundaries were reconstructed from their literal pasts:

| past | n | C | t_p/o_p | guard (s_boundary,d,kappa,delta,e_boundary) | accepted future |
| --- | ---: | ---: | --- | --- | --- |
| 23 | 58 | 68 | 7/5 | (0,3,0,0,3) | empty |
| 23 | 59 | 76 | 7/5 | (0,3,0,0,3) | empty |
| 223 | 151 | 268 | 10/7 | (0,3,1,1,3) | 33 |
| 223 | 149 | 352 | 10/7 | (0,3,1,1,2) | 23 |
| 233 | 33 | 2512 | 11/8 | (0,3,0,1,2) | empty |
| 233 | 37 | 2044 | 11/8 | (0,3,0,1,3) | empty |

The 300 bank tests comprise nine zero banks, 149 small-precision cases and
142 verified source-hypothesis cases. Six are actual repeated subfutures;
the other targets test the exhaustive algebraic alternatives, not a claim
that those targets occur. Four fixtures have no accepted future block, so
no fictitious multi-cut future certificate is credited to them.

**Scope.** The fixed-delta construction succeeds as a uniform
repetition instrument and pays moving C,p explicitly. Pursuing it alone
as an unrestricted boundary proof leaves the switching gap unchanged.
No unrestricted boundary exclusion follows.

## Controls and verification

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|exact evidence]] checks all 389 actual
repetition decompositions of the three fixed powers, the 300 periodic
source-hypothesis cases and the raw-bank comparison. It does not verify
the published theorem or locate its exceptional pairs. The positive odd
cofactor 11 in the exact-power size proof and the base-three source group
are used literally. Real convergence alone is insufficient: the signed
cycle can give zero distance, and the quinary control is not a base-three
power specialization. Both are replayed with their own signed/base data.
