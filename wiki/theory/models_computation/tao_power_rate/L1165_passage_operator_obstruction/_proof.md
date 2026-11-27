---
name: theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_proof
title: Proof of the growing-passage obstruction
desc: A cyclic record identity yields a central-height Fourier resonance; sparse row supports give an almost-isometric fine signed input.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# Proof of the growing-passage obstruction

***

Write e(t)=exp(2 pi i t), mu=log(4/3)>0 and delta=mu/4.
For a positive word a=(a_1,...,a_m), let A_j=sum_(i<=j)a_i,
A_0=0, and S_j=A_j log 2-j log 3. Expectations below give a word
probability 2^(-A_m). Define

    G_m=(S_m-max_(0<=j<m) S_j)_+,
    L_m=[min(S_m,(mu+delta)m)
         -max(S_0,...,S_(m-1),(mu-delta)m)]_+.

Thus 0<=L_m<=G_m<=(a_m log 2-log 3)_+.

## Cyclic record identity

For arbitrary real increments of positive total T, extend their partial
sums periodically by S_(j+m)=S_j+T, and put

    M_j=max_(j<=r<j+m) S_r,
    g_j=(S_(j+m)-M_j)_+.

Since S_(j+m)>S_j, replacing S_j by S_(j+m) in the window gives
M_(j+1)=max(M_j,S_(j+m)). Thus g_j=M_(j+1)-M_j and

    sum_(j=0)^(m-1) g_j=M_m-M_0=T.                    (1)

This includes ties. Conditional on A_m=2m, all positive compositions
have equal probability, their distribution is cyclically invariant,
and their total size displacement is mu m. Consequently

    E[G_m 1_(A_m=2m)]=mu p_m,
    p_m=P(A_m=2m)=binom(2m-1,m-1)4^(-m).              (2)

## The positive passage kernel

Put q=3^k, Q=3^(k+m), and define

    B_m(a)=sum_(j=1)^m 3^(m-j)2^(A_(j-1)),
    F_m(a)=B_m(a)/2^(A_m),
    T_a(r)=3^m 2^(-A_m)r+F_m(a) mod Q,
    w_m(a)=2^(-A_m-1)L_m(a),
    (K_(k,m)f)(r)=sum_a w_m(a) f(T_a(r)),
    Z_m=sum_a w_m(a)=(1/2)E L_m.                      (3)

Denominators in T_a are interpreted modulo Q. The map T_a is
well-defined and injective from Z/q to Z/Q.
For a positive odd M with this exact valuation word,

    Syr^j(M)=exp(-S_j)M+F_j(a).

For 1<=j<=m, 0<F_j<3^m, and F_0=0. With
I_x=[x exp((mu-delta)m),x exp((mu+delta)m)] and x>2*3^m,
the interval of real M satisfying first passage at m and lying in I_x
has logarithmic length L_m+O(3^m/x), uniformly over words. Indeed
each passage threshold is exp(S_j)(x-F_j), so its logarithm differs
from log x+S_j by O(3^m/x); taking maxima, minima and positive
parts preserves that error.

The exact word specifies one odd class modulo 2^(A_m+1).
Together with M=r modulo q, CRT specifies one progression of spacing
2^(A_m+1)q, and its endpoint is T_a(r) modulo Q.
For a progression of spacing h in an interval [u,v] with u>=x,
the harmonic sum differs from log(v/u)/h by O(1/x).
Multiplying by q gives the contribution w_m(a), an affine-threshold
error O(2^(-A_m)3^m/x), and a counting error O(q/x).

Truncate at A_m<=3m. There are binom(3m,m)<=8^m words, so the
total counting error is O(q8^m/x), and the total threshold error is
O(3^m/x). The omitted kernel weight is exponentially small.
For example E exp(t A_m)=[e^t/(2-e^t)]^m for 0<t<log 2;
Chernoff gives P(A_m>3m)<=exp(-c m), and Cauchy--Schwarz
with L_m<=a_m log 2 bounds the weighted tail.

The omitted integer mass is small uniformly in r too. Whether the
first m valuations finish by total height 3m is determined by M modulo
2^(3m+1). On each odd binary class, the harmonic count conditional
on r has the same O(q/x) error. Summing over at most 8^m such classes
costs O(q8^m/x). Their uniform distribution among odd classes gives
the geometric tail exactly; the total harmonic mass of I_x is O(m).
The extra factor m is absorbed by reducing c.

Consequently, for every |f|<=1 on Z/Q and every r,

    C^x f(r):=q sum_(M in D_x intersect I_x, M=r mod q)
                         f(Syr^m(M) mod Q)/M
       =K_(k,m)f(r)+O(exp(-c m)+q8^m/x),              (4)

where D_x consists of the positive odd starts first passing at m.
All constants are absolute with delta fixed as above.

## Kernel mass

Time reversal gives

    E max_(0<=j<=m) S_j=mu m+E max_(0<=j<=m)(-S_j).

Subtract the version with m-1. On the left the increment is E G_m.
The increment of R_m^-=max_(j<=m)(-S_j) is at most log(3/2)
and is positive only if S_m<0. Chernoff yields
E G_m=mu+O(exp(-c m)).

If clipping loses part of the record interval, either
S_m>(mu+delta)m or S_(m-1)<(mu-delta)m.
Moreover G_m-L_m<=(a_m log 2-log 3)_+.
Chernoff and Cauchy--Schwarz therefore show

    Z_m=mu/2+O(exp(-c m)).                            (5)

## Primitive Fourier response

For f_v(e)=e(v e/Q), normalized Fourier averaging gives

    hat(K f_v)(xi)
      :=q^(-1)sum_(r mod q)(K f_v)(r)e(-xi r/q)
       =sum_(a: v2^(-A_m)=xi mod q)
           2^(-A_m-1)L_m(a)e(vF_m(a)/Q).             (6)

Take xi=1, v=4^m, and k>=5m. The order of 2 modulo 3^k is
P=2*3^(k-1), so resonance is precisely A_m=2m+jP, j>=0.
The j>=1 part is O(exp(Cm-cP)) by the same exponential moment
and the bound L_m<=a_m log 2.

At A_m=2m the phase is exactly e(B_m/Q).
Since F_m< (3/2)^m, one has 0<B_m<=6^m and

    |e(B_m/Q)-1|<=2 pi 2^m/3^k.                      (7)

Also S_m=mu m and L_m=min(G_m,delta m). The lost expectation
on this event is bounded by
E[a_m log 2 * 1_(a_m log 2>delta m)]=O(exp(-c m)).
Equations (2), (6) and (7) give, uniformly for k>=5m,

    hat(K_(k,m)f_(4^m))(1)=(mu/2)p_m+O(exp(-c m)),
    hat((K_(k,m)/Z_m)f_(4^m))(1)
       =p_m+O(exp(-c m)) ~1/(2 sqrt(pi m)).           (8)

Both input frequency 1 modulo q and endpoint frequency 4^m modulo Q
are primitive. This response is not O(exp(-c' m)) for any c'>0.

For x_m=exp(100000m) and n0=floor(log x_m/(10 log 2)),
every 5m<=k<=n0-m has q8^m/x_m exponentially small.
Equation (4) proves the stated formula for the actual integer operator
throughout that range. In particular m=floor(10^(-5)log x_m)
and the range lies inside the finite comparison used by the density
argument. The counterexample is not restricted to fixed m.

More generally, xi=2^K and v=2^(K+2m) have the same leading term
whenever 2^K 2^m/3^k is exponentially small in m.
This concerns passage-test coefficients, not the Syracuse coefficient
at xi.

## Almost disjoint rows

Normalize the limiting kernel by Z_m. Its words with A_m<=3m
keep mass at least 1-C exp(-c m) in every row and have at most
8^m output points. Fix an input r. Restrict s to r modulo 3^m.
For each pair of retained words a,b, T_a(r)=T_b(s) has at most
one solution s modulo q, since T_b is injective. Thus at most
64^m values of s are forbidden. There are
3^(k-m)>=81^m choices in the coarse class. Some s therefore has
retained output support disjoint from that of r. It is distinct
from r; if r is a unit then s is a unit too.

Let d=(delta_r-delta_s)/2. Its l1 norm is one, and its projection
modulo 3^m vanishes. Testing the disjoint supports with +1 and -1
gives

    ||(K_(k,m)/Z_m)^*d||_1>=1-C exp(-c m).            (9)

Only the discarded tails can reduce that norm. Equation (4), uniform
in bounded f, transfers the conclusion to (C^x)^*d along x_m;
(5) supplies the stated unnormalized lower bound mu/2-C exp(-c m).

## Controls and exact scope

For 3x-1, the affine offsets change sign and the small phases in (7)
conjugate. The size walk, cyclic identity and counting argument persist.
For 5x+1 the conditioned total at A_m=2m is m log(4/5)<0.
The positive-total cyclic identity does not give (2) with a positive
drift, and I_x is not the required upper passage window.

Positive integrality is used in (4) through exact valuation cylinders,
CRT, endpoint congruences and harmonic sums. No conclusion constrains
one positive orbit. The arbitrary signed d in (9) is not asserted to
be the actual fine-scale Syracuse discrepancy.
Under a sufficiently small actual input discrepancy the passage pairing
can still be exponentially small. Thus this proof does not establish
a permanent logarithmic loss at every mixing rate and does not refute
the power-density target.
