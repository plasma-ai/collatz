---
name: theory/models_computation/source_elimination/L10038_compact_return_rank_growth/_proof
desc: "Exact growing compact returns, finite original witnesses, and a nonexact periodic bound."
tags: []
sources: []
created: "2026-10-29T17:30:00Z"
updated: "2026-10-29T17:30:00Z"
---

# theory/models_computation/source_elimination/L10038_compact_return_rank_growth/_proof

***

Use T(x)=(3x+1)/2 for odd integers and x/2 for even integers, extended
to odd-denominator rationals by numerator parity. For positive x with
odd part y, rho(x)=(y+1)*(2/3)^v3(y+1).

For a relative pair u*z=v*x+c use u=3^max(-e,0), v=3^max(e,0).
Given source parity p, donor parity is q=p xor(c mod2). The update
before canceling common powers of3 is

    U=u*3^p, V=v*3^q,
    C=(3^(p+q)*c+U*q-V*p)/2.

The compact relation z=3x+2 is (e,c)=(1,2). Its source prefix EEE OOO
has states

    (1,2),(1,1),(2,2),(2,1),(1,-1),(0,-1),(-1,-2).

Any further O fixes(-1,-2). The suffix E O EEEE then gives

    (-1,-1),(-2,-2),(-2,-1),(-1,1),(0,1),(1,2).

This proves the claimed pair of words for every h>=3. There is no
state(0,0), and all states have |e|,|c|<=2. Setting z=x at any
listed state either is impossible or gives a nonpositive value or1/2;
thus no positive integral literal meeting occurs either. Direct composition gives

    F_h(x)=a_h*(x+8)-1/64,
    a_h=3^(h+1)/2^(h+9).

If v2(x)=3 and v3(x/8+1)=0 then rho(x)=x/8+1. If the endpoint
is odd, the expression

    F_h(x)+1=[3^(h+1)*(x+8)+63*2^(h+3)]/2^(h+9)

has3-adic valuation exactly2. Canonical normalization gives

    rho(F_h(x))=(3^(h-1)/2^(h+4))*rho(x)+7/16.

If v2(F_h(x))=3, then
F_h(x)/8+1=a_h*(x/8+1)+511/512 is a3-adic unit. It equals the
canonical rank, proving the second formula. For h>=13, a_h>1.
Thus a compact return can strictly increase rank, including when its
endpoint has exactly the pending E run needed for the next return.

The exact ordinary inputs are in the linked evidence's inputs.json.
They share the64-letter source prefix of j326211293769454532, where
o=41,C=-9110606816232261355 and the power donor d13 obeys z=3x+2.
The fixed ordinary example j407027734197695025861572 has W_13 from64
to86, with odd endpoint and rank law

    rho(x_86)=(531441/131072)*rho(x_64)+7/16.

The donor price2^(A+13)<R was fixed at the original. Its full clocks
are A+77,A+99; source clocks are N+100,N+122. Two other retained
ordinary originals realize twelve W_13 returns through328, and twelve
W_(13+epsilon_i) returns through334 where epsilon_i is the parity of
the binary digit sum of i. Each return increases rank by the second
formula. The actual endpoint suffixEEE O proves q=3. Every witness
is one prescribed positive integer for its entire finite test.

At a horizon H any possible formal power merger has d=o_t-b_t in
[-e_H,o_H]. Every such offset is affordable for these inputs because
1<=A+d<N-1. The evidence checks the whole interval, not only d13,
and finds no formal power merger through those endpoints. This is a
finite check; no other entrance or unequal-clock literal meeting is
excluded. Any function of the relative pair state has equal values at
both ends, so it cannot offset the positive rank change of these returns
in a universally nonincreasing state-only charge.

For the repeated-block bound let h>=13. The return map has fixed point

    r_h=-(8*a_h-1/64)/(a_h-1)<-8.

Its denominator is odd. Solving the fixed-point equation modulo2^(h+9)
gives the unique inverse-word residue for W_h, so this is a native
rational periodic point. At the specified source cut pull it back to

    Y_h=(2^64*r_h-C_64)/3^41<-1.

The bound follows from |C_64|<2^64 and3^41<2^66. This is a rational
2-adic unit. In particular3^A-Y_h is nonzero for
every positive original. An unreduced height estimate gives

    h(Y_h)<=68*log2+(h+1)*log3.

Indeed the denominator of r_h before cancellation is
3^(h+1)-2^(h+9), its numerator has magnitude below8*3^(h+1),
and |C_64|<2^64. Both numerator and denominator of Y_h have magnitude
below2^68*3^(h+1).

Apply [[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu (1999), Theorem 1]]
over Q(zeta_3), with p=2 inert, d=2,e_p=1,f_p=2,q=3,u=1,
kappa=2,theta=2,n=2,omega_3(2)<=1, alphas(3,Y_h), exponents(A,-1),
and B=A. These meet conditions(1.2),(1.9); Xi=3^A/Y_h-1 is nonzero.
The constant in(1.10), with e Euler's number, is

    C<=(29/9)*(128e)^2*81*16*(4+log6)/(2log2)^3<1.1e9=K0.

The rational prime valuation is v2. Since h(Y_h)>=log2,

    v2(3^A-Y_h)<K0*log3*h(Y_h)*log A.

Sharing the specified entrance and m copies implies
64+m*(h+9)<=v2(3^A-Y_h). Finally
[68log2+(h+1)log3]/(h+9)<3 for h>=13, proving the stated bound.
The external theorem is an explicit published premise, not re-proved here.

For the fixed-h13 witness the exact cycle center and pullback are

    r_13=-5456888/84095,
    Y_13=-33298553298228571893360761/1022398876779392427520095.

The evidence computes v2(3^A-Y_13)=333 and replays the first mismatch:
the actual source takes E and the periodic source takes O. It then
continues that same original. At403 its affine numerator equals that
of the d37 donor, with source/donor O counts235/198. This is the first
formal power-bank merger. The original head clocks are N+439 and
A+440, and2^(A+37)<R. The whole-bank first payment may be earlier.

The twelve varying blocks likewise have no formal power merger through
512, at finite scope only. Grouping identical blocks bounds their
repetitions; it does not bound the number or price of actual changes
between blocks. A cumulative original-price selector remains open.

For the3x-1 control, x->-x transports the relation to z=3x-2 and
the return map to a_h*(x-8)+1/64. Fixed-point signs change. Positive
cycles in the controls can make a cycle-centered logarithmic form zero.
Neither this nonexact residence bound nor a finite positive example
supplies generic global payment for either control map.
