---
name: theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions/_proof
desc: "Complete argument and scope for L9190."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions/_proof

***

Write a word as w(x)=(a*x+b)/q, where a=3^ell, q=2^A, and set
M_w(x)=(a-q)x+b. During an actual w^r run,

    M_w(w^r(x))=a^r M_w(x)/q^r.

If v has d'=a'-q' and d=a-q, changing center at endpoint z gives

    d*M_v(z)=d'*M_w(z)-Delta,
    Delta=d'*b-d*b'.

These identities concern one actual source and its full guarded path.

## Determinant-only incremental funding

Use U=(2,1), V=(1,2), so U(x)=(9x+7)/8, V(x)=(9x+5)/8,
M_U=x+7, M_V=x+5 and Delta=2. For m>=0 put

    h=6m+4, r=2m+1, n=(2^(h+3)-47)/9,
    z=U(n)=2^h-5, t=V^r(z)=2*9^r-5.

Since h+3=1 modulo 6, n is a positive integer. Its U valuations are
exactly 2,1. At each of the first r V-block starts, the remaining power
in x+5 is at least four, so the V valuations are exactly 1,2. At t,
v2(t+5)=1 and the next valuation is 3. The U run also cannot continue
at z, where v2(z+7)=1. These are maximal stated runs, not independently
realizable words.

The initial fuel v2(n+7)=4 and log2|Delta|=1 are fixed, whereas the
new V fuel is h. Moreover

    t/n ~ (81/64)^(m+1),
    sum_(states before t)1/x <= 4*(2+2r)/(3n) -> 0.

For the second bound, every state is at least 3n/4: U first divides
the source by approximately 4/3, and each V block expands, with its
intermediate odd point larger than its start. Thus for any fixed finite
constants K_0,...,K_3 the inequality

    log2(t/n)<=K_0+K_1*initial_fuel
               +K_2*sum_switch log2|Delta|+K_3*sum_before_t 1/x

fails on this family. The sources vary; no arbitrary C(n) is refuted.

## Three-coordinate linear escrow

For nonzero M put f=v2(M), g=v3(M), u=|M|/(2^f*3^g). During a
valuation-1 run, M=x+1 changes to 3M/2, so the change of V is
-alpha+beta*log2(3). Strict loss requires alpha>beta*log2(3).

Take h=6m+2, m>=1, y=(2^(h+1)+1)/3 and z=S(y)=2^h+1.
The actual next valuations are 1,2. At the same endpoint z,

    M_1=z+1: (f,g,u)=(1,1,(2^(h-1)+1)/3),
    M_2=1-z: (f,g,u)=(h,0,1).

The determinant is -2. Dividing the switch increment by h and letting
h grow shows that bounded upward cost requires alpha<=gamma.

Next take odd r>=1, y=1+2^(2r+1), z=S^r(y)=1+2*3^r. The actual
word is 2^r followed by 1, with the 2 run maximal. At z,

    M_2=1-z: (f,g,u)=(1,r,1),
    M_1=z+1: (f,g,u)=(3,0,(1+3^r)/4).

The determinant is 2. Dividing by r*log2(3) forces gamma<=beta.
Thus alpha<=gamma<=beta contradicts alpha>beta*log2(3), including
beta=0. These are necessary requirements of the declared linear escrow;
source-dependent coefficients and nonlinear accounts lie outside them.

## Paying at the next full contracting run

For h=8m+3 put

    y=(2^(h+2)-5)/3, z=S(y)=2^h-1,
    t=S^(h-1)(z)=2*3^(h-1)-1, e=S(t)=(3^h-1)/2.

The exact word is (2,1^(h-1),2). The old fuel at y is 3, the new
valuation-1 fuel at z is h, and its run lasts h-1 steps. At t the
valuation-2 fuel is 4, since v2(3^(h-1)-1)=3. After one step the next
valuation is v2(3e+1)=1+v2(h+1)=3, so the contracting run is maximal.
Yet e/y is asymptotic to (3/8)*(3/2)^h and tends to infinity. All states
are at least 3y/4 and their reciprocal sum before e is at most
4(h+1)/(3y), tending to zero. This refutes the two-run payment, not
eventual descent of the displayed sources.

## Further exact failed scalar repairs

Removing powers of 3 from the cofactor does not bound its switch cost.
At the endpoint t=2*9^r-5 of the U V^r family,

    M_V(t)=2*9^r,
    M_(3)(t)=26-10*9^r, v3(M_(3)(t))=0, Delta=-26.

Thus log2(|M|/3^v3(M)) jumps by log2(|26-10*9^r|/2), unbounded
with fixed determinant. Following the center with the entire affine
prefix instead gives Q_k*x_k-B_k=3^k*y, whose 3-free part is the
source invariant y/3^v3(y). It is already one at y=3^j while x=y is
unbounded. That invariant alone is not coercive; other retained state
variables are not ruled out.

All counterfamilies are genuine positive integer paths with complete
valuation guards. They do not exchange fixed sources inside an argument.
Their finite computational samples support the formulas; the displayed
algebra proves the unbounded parameter families. None of these failures
proves or refutes a divergent three-map or five-map orbit.
