---
name: theory/g2_divergence/L4779_repeated_word_original_power/_proof
title: "Paid period heights in the two-logarithm bound"
desc: "Invariant reverse centres keep the same original power through repeated words; the published valuation bound charges preceding time and each new period."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# Paid period heights in the two-logarithm bound

***

For a word v write (T,O,E) for its affine data:

```text
2^T f_v(z)=3^O z+E,
T=sum(d+1), O=sum d,
E(vd)=3^d E(v)+2^(T(v)+d).
```

Let the next repeated piece be u^n, with data (t,o,E_u), and put
Q=3^o-2^t>0. The reverse affine map

```text
H_d(x)=(2^(d+1)x+2^d)/3^d
```

preserves I=[8/11,4] for d=2,3 and is a contraction. Its composition
H_u has fixed point q_u=E_u/Q in I. Also
H_v(x)=E/3^O+(2^T/3^O)x. Define

```text
alpha=1-(22/7)H_v(q_u).
```

Then -81/7<=alpha<=-9/7. Its reduced numerator and denominator are
odd: before reduction the denominator is 7Q3^O, while the numerator
is that odd number minus 22(QE+2^T E_u).
For rational height H_alpha=max(|numerator|,denominator),

```text
H_alpha<=81Q3^O,
h(alpha)=log H_alpha<T+t+5.                         (1)
```

Indeed Q<3^o, O<=3T/4, o<=3t/4, log 3<4/3 and 4 log 3<5.
This is the charge for a period of growing length.

## The fixed ordinary source and its precision

Let y=f_v(Z_N) be the actual anchor and F_u(y)=Qy+E_u. Direct
substitution gives

```text
3^N-alpha=22*2^T F_u(y)/(7Q3^O).                    (2)
F_u(f_u^n(y))=(3^o/2^t)^n F_u(y).
alpha_(v u^n,u)=alpha_(v,u).
```

The original N is unchanged in all three identities. At the terminal
anchor of the piece, both y_end and E_u are divisible by four.
Consequently

```text
v_2(3^N-alpha)>=T+nt+3.                            (3)
```

All anchors are positive ordinary integers and F_u(y)>0, so the form
does not vanish. If 3 and alpha were multiplicatively dependent,
unique factorization in the rationals and alpha<0 would force
alpha=-3^j for an integer j. But v_2(3^N+3^j) is one or two, also
for j<0 after clearing its odd denominator. This contradicts (3).
Thus the multiplicative independence needed below is proved.

## Published estimate and recurrence

The external premise is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud-Laurent Theorem 3 with its recorded normalization and read status]].
For multiplicatively independent rational two-adic units a_1,a_2,
positive b_1,b_2 and log A_i>=max(h(a_i),log 2), its specialization is

```text
v_2(a_1^b_1-a_2^b_2)
 <=48/(log 2)^4
   *max(log b'+log log 2+0.4,10 log 2,10)^2
   *log A_1 log A_2,
b'=b_1/log A_2+b_2/log A_1.                         (4)
```

The field parameters are D=f=g=1. Negative rational units are
allowed. The library records a check of the primary statement and
valuation setting; neither that published proof nor an independent
verification of this application is asserted here.

Set a_1=3, a_2=alpha, b_1=N, b_2=1, log A_1=log 3 and
log A_2=T+t+5. Equation (1) and the independence proof verify all
hypotheses. Now b'<N+1. Every entry of the maximum in (4) is below
S=log(N+1)+10. The elementary bounds log 2>2/3 and log 3<10/9 give
48 log 3/(log 2)^4<300. Hence

```text
v_2(3^N-alpha)<=300(T+t+5)S^2.
```

With T'=T+nt, (3) yields
T'+t+5<=300(T+t+5)S^2+t+2<=301(T+t+5)S^2, since
t+2< (T+t+5)S^2. With B=301S^2,

```text
T'<=BT+(B-1)(t+5).                                 (5)
```

Iterating (5) from T_0=0 proves the weighted bound. Replacing
every t_i+5 by C and summing the geometric progression gives
T+C<=CB^R.

## Codes with finitely many lag defects

Split a binary code of m letters into complete blocks of ell
letters and a terminal incomplete block. The number of changes
between consecutive complete blocks is at most D_ell: each change
contains a position at which the bit differs from the bit ell
places earlier, and these intervals are disjoint. There are thus
at most D_ell+1 runs of identical complete blocks.

Each block represents a depth word of time 7ell. Apply (5) to
these runs and add the terminal time, at most 7(ell-1). This proves
the stated bound, including m<ell by the terminal estimate.
For fixed ell and D_ell<=D, it is O((log N)^(2D+2))=o(N).

There is no language cover by bounded defects. For m>=ell the
number of binary codes with exactly D lag defects is

```text
2^ell * binomial(m-ell,D).
```

The first ell bits and the positions of the XOR changes determine
all remaining bits bijectively. Fixed ell and bounded D cover only
polynomially many codes. This does not identify which of them occur
at a given original power.

## Exact fixtures, controls and limits

With period length at most three depth letters, an exact minimum-piece
factorization of the accepted words gives:

| N | Accepted word | Pieces | Largest period time |
| ---: | --- | ---: | ---: |
| 122420 | 3232 | 1 | 7 |
| 5334230 | 2232232 | 2 | 10 |
| 1215047510 | 2223322223222 | 5 | 10 |

For the middle source one factorization is 2 followed by (232)^2.
The second target is -43515/8141, and
v_2(3^5334230+43515/8141)=26, exactly the lower bound in (3).
The checker uses modular powers with enough precision and replays
every literal departure; it never substitutes a new least exponent.

For both retained ordinary nonpowers the same identity has U-alpha
on the left. Applying (4) with a_1=U,b_1=1 must charge h(U).
Setting log A_1=log 3 using an invented exponent is invalid. Their
source bit lengths are 4788 and 194032.

For 3x-1 the positive depth-two cycle at z=4 has the native centre
form F_2(4)=4-4=0, invalidating the positivity and nonvanishing
step. The literal 5x+1 prefix 332223 from 14743768 to
214550063188 has a different multiplier and source family. No
ternary constants are imported to it; a restricted repeated-word
bound would in any event not exclude arbitrary quinary switching.

For T>=lambda*N, the bound only requires
R>=log((lambda*N+C)/C)/log B. It does not prevent that many pieces.
The source N, period lengths, growing complexity, and general-H2
extraction all remain visible.
