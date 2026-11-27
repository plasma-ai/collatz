---
name: theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_proof
desc: "A rational log certificate and one finite parity residue give an explicit symbolic counterexample to the cubic coefficient eight."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T00:00:00Z
---

# theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_proof

***

This proves
[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_index|L1411]]
at author standing. Put rho=log(2)/log(3) and choose the following exact
integers (each displayed decimal is one integer):

~~~text
L = 20816638400272738047368492381060294533896172097625924359292341264797752249989287849839400689106668686909215
A = 13133836536070216578107364133782187951468730053797860331128520665822294009505732797871598129236098353038886
~~~

Write delta=L log(2)-A log(3). The exact certificates are

~~~text
1/100 < L*delta < 11/1000,       A/L > 63/100.          (1)
~~~

## A short exact certificate for the exponents

For 0<z<1 let

~~~text
S_n(z)=2 sum_(j=0)^(n-1) z^(2j+1)/(2j+1),
E_n(z)=2 z^(2n+1)/((2n+1)(1-z^2)).
~~~

Integrating the geometric series for 2/(1-z^2), or bounding its positive
tail term by term, gives

~~~text
S_n(z)<log((1+z)/(1-z))<S_n(z)+E_n(z).                 (2)
~~~

Take n=512, z=1/3 for log 2 and z=1/2 for log 3. Subtract the
appropriate rational endpoints after multiplying by L and A. The
[evidence](evidence/main.py) checks (1) using only integer and rational
arithmetic. It also checks A/L>63/100, L>10^100 and the elementary
logarithm bounds used below. No floating-point comparison is a premise.

## One positive finite first descent

Since 0<L*rho-A<1/L, use
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|L1409's
word construction]]. Its cumulative odd counts are A_j=ceil(rho*j) for
0<=j<L and A_L=A. It starts 110, ends 10, and every proper
nonempty prefix has 3^A_j>2^j. Put D=2^L and P=3^A. The final map is

~~~text
T^L(m)=(P*m+B)/D,           0<B/P<=L/3.               (3)
~~~

The word has one residue r in [0,D). Its first-descent threshold is

~~~text
B/(D-P) <= L/(3*(exp(delta)-1))
          < L/(3*delta) < (100/3)*L^2 < D.            (4)
~~~

The final inequality holds for every integer L>=32: it holds at 32,
and (L+1)^2<2L^2 preserves it. The lower bound in (1) proves the
preceding inequality.

Choose m=r+jD with j in {1,...,6}. A choice modulo two makes
y=(P*m+B)/D even; avoiding one class modulo three makes m+1
nonzero modulo three. These conditions are compatible, so some such j
works. Thus D<=m<7D, every proper prefix exceeds m, and (4) gives
y<m. In particular the actual first descent is L, rather than merely
a prescribed contracting multiplier. The initial word 110 fixes
v_2(m+1)=2, while its final word 10 and the chosen even landing give
(v_2(y+1),v_3(y+1))=(0,0). The mod-three choice gives v_3(m+1)=0.

This prescription defines one finite integer m. Its size makes direct
enumeration unnecessary, not its existence conditional.

## The cubic payment is too small

By positivity of B, 0<log(m/y)<delta. Also

~~~text
log m < L log 2+log 7 < (347/500)*L.                  (5)
~~~

For (5) it is enough that log 2<6932/10000,
log 7<3 log 2<21/10 and L>=10000. For s>=s'>=0,
s^3-s'^3<=3s^2(s-s'). Hence (1) and (5) imply

~~~text
8*((log m)^3-(log y)^3)
  < 24*(347/500)^2*(11/1000)*L
  = (3973497/31250000)*L.
~~~

In contrast c_L(m)=A-L/2>(13/100)L. Their difference exceeds

~~~text
(89003/31250000)*L > L/400.
~~~

This proves the stated counterexample.

## What a general cubic coefficient would require

The counterexample fixes coefficient eight and zero allowance. It does
not exclude every coefficient or an arbitrary allowance. More generally,
the near-return construction at any lower approximant gives
m<(L/3+7)2^L and log(m/y)<delta. If lambda>=0 and a fixed real C paid
every such finite descent by lambda*(log x)^3, it would be necessary that

~~~text
(rho-1/2)*L-delta/log 3-C
  <= 3*lambda*(L log 2+log(L/3+7))^2*delta.            (6)
~~~

Thus along arbitrarily large such approximants it would be necessary
that

~~~text
liminf L*delta >= (rho-1/2)/(3*lambda*(log 2)^2)
~~~

when lambda>0. If that lower limit were zero, every fixed cubic
coefficient and allowance would fail. This proof does not establish
whether the lower limit is zero. Raising the coefficient is therefore
not a proved uniform repair. The arithmetic profile linked on the card
instead includes the actual small multiplier gaps in its definition.
