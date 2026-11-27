---
name: theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_proof
desc: Three cyclic Fourier recurrences give the zero intervals and polynomial support condition.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_proof

***

Author argument; not independently examined. This classifies zero-order
particular Fourier defects under the hypotheses below. It does not classify
all coefficient-content primes, all higher jets, or finite principal minors.

Let a=3 or 5, p>=5 with p not dividing a, q=a/2 in F_p, and

    m=ord_p(q)>=4, gcd(m,3)=1,
    H=3m, epsilon=(-1)^(m+1), 2^H != epsilon mod p.

The restriction m>=4 avoids overlaps among the three Fourier source sets.
No assertion here is made for 3 dividing m. All formulas hold for d>=1 and
both nonzero offset signs eta, with the moments defined on the [common conventions page](../moments.md).

There is a unique H-periodic particular solution b_j for which w_j=2^j b_j
solves the recurrence. Every full solution is this particular solution plus
an affine-in-X multiple of the homogeneous solution q^{p_j}. Let z_p be
the number of zero Fourier coefficients of b_j over an algebraic closure
of F_p. The following explicit interval formulas determine z_p.

## 1. Three multiplicative orbits and their two interior sources

The three-step recurrence is

    w_j=q^{j+3d}w_{j-3}-eta 2^j U_j,
    U_j=1+(q^d/2)q^{ceil(j/3)}
           +(q^{2d}/4)q^{ceil(j/3)+ceil((j-1)/3)}.

For periodic b_j expand b_j=sum_{s^H=1} c_s s^j. The Fourier sources
U_s are supported on three disjoint sets:

    s=1:        U_s=1,
    s^3=q:      U_s=q^d(q-1)/(6(s-1)),
    s^3=q^2:    U_s=q^{2d}s(q-1)/(12(q-s)).                  (S)

For example, q^{ceil(j/3)} has values (1,q,q) at j=0,1,2 and
Floquet multiplier q at shift 3. Its coefficient at s^3=q is
(1+q/s+q/s^2)/3=(q-1)/(3(s-1)). The other identity follows from
values (1,q,q^2), with multiplier q^2. This proves (S), with no Fourier
normalization left implicit.

Every H-th root is uniquely s=zeta q^k with zeta^3=1 and 0<=k<m.
On each of these three orbits write c_k=c_{zeta q^k}. The recurrence gives

    c_k=C_0 q^{-3k}c_{k-1}-eta U_k,
    C_0=q^{3d+3}/8.

Set

    h_k=C_0^k q^{-3k(k+1)/2},  h_0=1,
    alpha=3^{-1} mod m in {1,...,m-1},
    beta=2alpha mod m in {1,...,m-1},
    u=q^alpha, x=epsilon 2^m, h=h_m=x^{-3}.

Nonresonance says h!=1. The two interior sources occur at k=alpha,beta;
their sum is m+1. More explicitly,

    m=1 mod3: alpha=(2m+1)/3, beta=(m+2)/3,
    m=2 mod3: alpha=(m+1)/3, beta=(2m+2)/3.

Define

    A_zeta=(1+u zeta+u^2 zeta^2)/(3u),
    B_zeta=(1+u zeta^2+u^2 zeta)/(3u).

The normalized source strengths are

    S_A=U_alpha/h_alpha, S_B=U_beta/h_beta,
    (S_A,S_B)=(x^2 A_zeta,x B_zeta)  if m=1 mod3,
    (S_A,S_B)=(x A_zeta,x^2 B_zeta)  if m=2 mod3.           (N)

To check (N), use u^3=q in (S) to obtain
U_alpha=q^d u A_zeta/2 and U_beta=q^{2d}u B_zeta/4.
In U_alpha/h_alpha the power of 2 is 2^{3alpha-1}; write
3alpha-1=ell m with ell=2 or 1, respectively. The remaining q-power
is q^{alpha ell m/2}, which is epsilon^ell: if m is odd its exponent
is an integer multiple of m, and if m is even alpha is odd and
q^{m/2}=-1. The factors involving d are powers of q^m. This gives
x^ell A_zeta. The beta calculation uses 3beta-2=(3-ell)m and
2alpha-beta equal to m or 0, giving x^{3-ell}B_zeta. This also proves
that the zero-count formula is independent of d.

## 2. Exact zero counts on the intervals

Let e=min(alpha,beta), l=max(alpha,beta), and let S_e,S_l denote
the corresponding early and late source strengths. Division by h_k turns
the recurrence between sources into a constant sequence, decreased by
eta S_A or eta S_B at its source.

For zeta=1 there is also the source U_0=1 at the cyclic boundary. Solving
the boundary equation shows that the normalized coefficients on the three
intervals have numerators

    1+h(S_A+S_B), 1+S_e+h S_l, 1+S_A+S_B,                  (I)

up to the same nonzero factor -eta/(1-h). The interval lengths are
e, l-e, m-l, respectively. Thus each zero numerator contributes its
entire indicated length to z_p.

For zeta!=1 there is no boundary source. The two outside intervals, of
combined length m-(l-e), vanish precisely when S_A+S_B=0; the middle
interval, of length l-e, vanishes precisely when S_e+h S_l=0. Apply
this separately to the two primitive cube roots. This gives an exact
formula for z_p, including when the roots lie in F_{p^2}.

For zeta=1 put C=(1+u+u^{-1})/3. Then A_1=B_1=C and the three
conditions in (I) become

    1+L_i C=0,
    L_0=(x+1)/x^2, L_1=x+x^{-1}, L_2=x^2+x.                (I1)

For primitive zeta the outside and inside conditions, across the two
orbits, reduce to

    A_zeta+k B_zeta=0,
    k in {x,x^{-1},x^2,x^{-2}},                            (I2)

with the assignment to intervals determined by (N). Equations (I)-(I2)
are exact zero tests, not merely necessary norm conditions.

## 3. A fixed-degree necessary arithmetic support condition

The orbit-1 quantity C satisfies

    C^2(C-1)=(a-2)^2/(54a).

Indeed, set t=u+u^{-1}=3C-1 and use t^3-3t=q+q^{-1}. If
1+LC=0, it follows that

    P_a(L)=L^3+kappa L+kappa=0,
    kappa=54a/(a-2)^2.

For primitive zeta, direct multiplication gives

    3u(A_zeta+k B_zeta)
      =(u-1)((zeta^2+k zeta)u-(1+k)).

Here u!=1. A zero therefore forces u=(1+k)/(zeta^2+k zeta);
the denominator cannot vanish at a solution. Cube and take the norm
from the two primitive cube roots, using u^3=a/2. The resulting necessary
polynomial condition is

    Q_a(k)=a^2(1-k+k^2)^3
        -2a(1+k)^3(2-3k-3k^2+2k^3)+4(1+k)^6=0.           (Q)

This polynomial is reciprocal, so k and k^{-1} give the same zero
condition. At a=3, kappa=162 and

    Q_3(k)=k^6-21k^5+150k^4+101k^3+150k^2-21k+1.

Define the integer polynomials

    J_0(x)=x^6 P_3((x+1)/x^2)
          =162x^6+162x^5+162x^4+x^3+3x^2+3x+1,
    J_1(x)=x^3 P_3(x+x^{-1})
          =x^6+165x^4+162x^3+165x^2+1,
    J_2(x)=P_3(x^2+x)
          =x^6+3x^5+3x^4+x^3+162x^2+162x+162,
    F(x)=J_0(x)J_1(x)J_2(x)Q_3(x)Q_3(x^2).

Thus deg F=36. For a=3 under this note's hypotheses,

    z_p>0  implies
    p divides gcd(3^m-2^m,F(epsilon 2^m)).                  (SUP)

This is a support theorem for missing particular modes only. Norm-taking
loses the selected cube-root branch, so (SUP) is not a sufficient condition.
It controls neither the valuations of this gcd nor higher-jet degeneracies.
No estimate on this exponential gcd is imported or presumed.

## 4. Coefficient divisibility and primewise combination

The homogeneous solution has at most H Fourier nodes and the particular
solution has exactly H-z_p. Their node sets are disjoint: their H-th powers
are epsilon and 2^H. Their union is Frobenius-stable, so there is a monic
annihilating polynomial in F_p[E] of degree at most K_p=2H-z_p, uniform in X.
Multiplication by extra factors may be used to make its degree K_p.

Lift its coefficients to Z_p. Applying the corresponding monic triangular
row operation to each row with index at least K_p makes each of those
rows divisible coefficientwise by p. Hence

    v_p(content_X W_n) >= max(0,n-6m+z_p).                 (D0)

This proves a lower divisor at every n for every prime in the classified
scope. To combine it with L1465's divisor G_n and the resonant bound, take the maximum of
the warranted exponent at each prime. In particular, the contribution beyond
G_n from (D0) is

    p^{max(0,n-6m+z_p-v_p(G_n))}.

Only m<n/3 can contribute, since z_p<=3m. This is a finite product at
each n. No positive cubic lower rate for its logarithm has been proved.

## 5. Exact checks and a necessary limitation

[The evidence driver](evidence/main.py) compares the interval formulas with the gcd of the
actual Fourier polynomial of the periodic particular solution. It checks
all 154 eligible pairs (a,p) with a=3 or 5 and 5<=p<1000, at d=1,2,3.
It also checks
the necessary J/Q conditions for every observed defect. There are no
failures. At a=3 the defective examples in that range are:

| p | m | defect z_p | responsible interval | necessary polynomial |
|---|---|---|---|---|
| 17 | 16 | 5 | orbit 1, middle | J_1 |
| 211 | 5 | 2 | one primitive orbit, middle | Q_3(x^2) |
| 269 | 67 | 23 | orbit 1, first | J_0 |

At p=211 this yields K_p=28 and the established divisor
211^{max(0,n-28)}. The test also includes multiplier 5, using kappa=30
and Q_5; the restriction y=1 mod3 for actual 5x+1 banks remains separate.
The sign eta scales all particular weights by a nonzero constant and does
not change their zeros.

The p=29, m=7, n=49 example has z_p=0 but still has arithmetic surplus.
[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_proof|The confluent calculation]] locates its defect in the first confluent finite matrix.
Therefore (SUP) is not a support theorem for all surplus primes. Applying
an exponential-gcd estimate to (SUP) alone would leave that missing link
untouched. A uniform theory of the confluent finite minors, including their
prime valuations and their weighted accumulation as n grows, remains open.
