---
name: theory/g1_tower/L11127_alternating_prefix_circuit/_proof
desc: An actual alternating-prefix quadratic character circuit forces its full even return length and an exact ordinary-source equation.
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# theory/g1_tower/L11127_alternating_prefix_circuit/_proof

The initial word gives T^(2k)(n)=1+(3/4)^k(n-1). Since3 and4 are
coprime, integer realization is equivalent to

    n=1+4^k r, r>=0, y_0=2+4^k r, y_h=2+3^k r.

The following complete odd run and pure even return give

    y_(h')=[3^d y_h+2^d(2^e-1)]/2^(d+e).

The time exponents of the proposed relation agree. Its spatial equality
is equivalent to

    L_e:=3^(e-k)+2*3^(e-2k)(4^k-3^k)/y_0-1
       =(2/3)^d(2^e-1)/y_h.

If r>=1 and e<k, then (4^k-3^k)/y_0<1 makes
L_e<1/3+2*3^(-k-1)-1<0, impossible. If e>k, then
L_e>=(2/3)3^(e-k). Since y_h>3^k, the ratio of the right side to
this lower bound is less than (3/2)(2/3)^(d+e)<=2/3, also impossible.
Thus e=k. If r=0, the actual source is the native two-cycle1,2, so
d=e=1; the character relation then forces d+e-2k=0 and k=1.

For e=k, put H=4^k, A=3^k, D=H-A. Clearing the equality gives

    2D3^d y_h=2^d A y_0(2^k-1),
    y_h=(A y_0+2D)/H.

Solving yields the claimed rational expression. Since D and y_h are
prime to3, taking the 3-adic valuation gives the stated formula for d.
Finally n-1=4^k r at a fixed n>1 bounds k as claimed.

The finite evidence checks the exact positive roots for k<=128,
1<=d<=4k, retaining divisibility and the actual following word. Positivity
implies (3/2)^d<2^(k+1), so larger d cannot be relevant in those k.
Only (1,1,1,1) and (2,3,2,97) occur in this finite range. A separate exact
quadratic-discriminant test for k<=32, 1<=d,e<=2k yields the same two
sources. These searches do not classify larger k; the proof, not the
finite search, forces e=k. The k=2 case is already covered more broadly by
[[theory/g1_tower/L3759_quadratic_pd_circuits/_index|L3759]].

Moving the base to a later head t changes the equation to
eta_(t+h') eta_t=w^(d+e-2k) eta_(t+h)^2. Any use of it in a multiplier
must retain the original old-prefix weight. No such recurring integer
family or cumulative signed payment is supplied here. The proof uses the
native affine fixed point of the word10; it does not exclude signed or
quinary cycles, which keep their complete periodic multipliers.
