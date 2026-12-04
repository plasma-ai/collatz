---
name: theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport/_proof
desc: "Actual quotient donors transported through the binary drain."
tags: []
sources: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:40:53Z
---

# theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport/_proof

***

## The actual donor and its rational center

Use the positive integer family and terminal entrance of
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]]:

    A=121033243190+125524238436*j,  N=3(A-2)/2, M=N+36,
    P0=2^M/3^23, c=-452462283127/94143178827,
    n=P0+c, R=n+1, T^M(n)=3^A-10, 2^(N-1)<R<2^N.

Fix this ordinary j before taking any remainder. For integers k>=1,u>=0,v,
set r=2^u*n mod3^k in [0,3^k), and

    m=(2^u*n-r)/3^k+v,
    z=(2^u*c-r)/3^k+v.

Assume m>0. These identities give the exact positive integer
m=2^(M+u)/3^(k+23)+z. The rational center has odd denominator.
Define its native step by numerator parity after reduction; the odd step
is (3z+1)/2 and the even step z/2. Its numerator is prime to 3 until
its denominator has cleared, so each odd step removes one power of 3.

After s letters with b_s odd ones the formal homogeneous term is

    H_s=2^(M+u-s)*3^(b_s-k-23).

For every s<M+u its 2-adic valuation is positive. Since H_s+z_s is
the actual integer iterate, its parity is the parity of z_s. Induction
therefore proves that the entire native rational prefix, through the
binary drain at clock M+u, is the actual positive donor's prefix.
This argument selects no future bits and uses no approximation.

Suppose the center enters a checked integer cycle at clock s0<=M+u,
with b0 odd steps. Write its successive values as z_0,...,z_(ell-1),
let o be the cycle's odd count, and write M+u-s0=ell*l+r0,
0<=r0<ell. If p(r0) counts the odd values among its first r0 positions,
then its exact final odd count and value are

    b=b0+l*o+p(r0),  z_r0.

Thus, for B=b-k-23>=0,

    T^(M+u)(m)=3^B+z_r0.                         (1)

The hypothesis is a finite native cycle entrance. Nothing here says
that an arbitrary rational center reaches a listed cycle.

## The three-cycle defect and the full price

For the cycle -5,-7,-10 put sigma(-5)=1,sigma(-7)=2,sigma(-10)=3.
The quantity 3b-2s-sigma(z_s) is unchanged around this cycle. Set

    E=3b0-2s0-sigma(z_s0)-(3k-2u)=3d+r, 0<=r<3.

At the drain, 3A-2N=6 gives

    E=3*(b-k-23-A)+3-sigma(z_final).

Therefore (1) is 3^(A+d)-c_r with c_0=10,c_1=7,c_2=5.
A zero defect is not required for transport; nonzero defects keep an
actual later germ with its correct exponent and constant.

Let q=v2(m), y=m/2^q, a=v3(y+1), and Q=(y+1)*(2/3)^a. Then Q is
even and prime to 3. The canonical head h=Q-1 reaches y in a actual
odd letters, whereas m reaches y in q actual even letters. Consequently

    T^s(m)=T^(s-q+a)(h),  s>=q.

If 0<m<n, then h<=y<=m<n and hence Q<R. The complete affine price is

    Q = [2^(u+a)/(2^q*3^(k+a))]*R
        +2^a*((v+2^q)*3^k-2^u-r)/(2^q*3^(k+a)).       (2)

A meeting of the source terminal at relative clock t and the transported
donor at relative clock t' has full clocks M+t and M+u+t'-q+a,
provided M+u+t'>=q. Neither the original rank nor either normalization
clock is reset.

## Actual denominator carries

For a change (k,u)->(k+1,u+h), write the two actual remainders as r,r'.
Then a_c=(r'-2^h*r)/3^k is an integer. With offsets v,v',

    m'=(2^h*m-a_c-2^h*v+3v')/3,
    z'=(2^h*z-a_c-2^h*v+3v')/3.                   (3)

This is direct subtraction of the two quotient identities. On
u_k=floor(log2(3^k)), h is 1 or 2 and -(2^h-1)<=a_c<=2, by the
ranges of r and r'. It is an actual carry relation, not monotonicity
of cycle defects. In particular it need not stay in one cycle basin.

## Exact tests and limits

The two ordinary parameters retained with L10032 are

    j32=12286552825538396756702553797112599499716,
    j1024=315862229302457373469187831606755149613019353029628868.

For j32, m=n/3-71 has E=-13, terminal 3^(A-5)-5, q=a=1 and
Q=(R-208)/9. Native replay gives a literal meeting at relative 262,
with full source and head clocks both M+262. For j1024, m=n/3-88 has
E=-16, terminal 3^(A-6)-5, q=0,a=1 and Q=(2R-524)/9. Its meeting is
at relative 206, with full clocks M+206 and M+207. The evidence
checks these and 22 other exact witnesses, including all signed carries.
These examples do not supersede their already known payment at 121.

The finite panels, other-cycle exponent tests and an actual zero-cycle
donor are described in the connected research page. The native transport
identity is established; choosing a transported germ that merges for every
ordinary original, or forcing original-rank descent, remains open.
The same local compression can be used in maps with positive cycles:
there is no generic global payment implication hidden in (1)-(3).
