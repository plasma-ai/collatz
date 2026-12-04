---
name: theory/models_computation/source_elimination/L10037_positive_center_donor/_proof
desc: "A cheaper canonical head above the raw original and its exact positive terminal."
tags: []
sources: []
created: "2026-10-29T17:30:00Z"
updated: "2026-10-29T17:30:00Z"
---

# theory/models_computation/source_elimination/L10037_positive_center_donor/_proof

***

Use T(x)=(3x+1)/2 for odd integers and x/2 for even integers, extended
to odd-denominator rationals by numerator parity. For positive x with
odd part y, rho(x)=(y+1)*(2/3)^v3(y+1).

Use the L5511 family and write n=2^M/3^23+c, where
c=-452462283127/94143178827. The increment of N with j is2*3^23.
Since the order of2 modulo3^24 divides2*3^23, and the base numerator
2^(N0+36)+17*2^30-5*3^23 vanishes modulo3^24, every n is0 modulo3.
The evidence checks that single seed residue and the period identity.
Thus m=n+2 is odd, positive, and a=v3(m+1)>=1. Its canonical price is

    Q=(m+1)*(2/3)^a=(R+2)*(2/3)^a<=2*(R+2)/3<R,

since R>4. Q is even and3-free. Write m+1=3^a*w with w even and3-free. The head Q-1 takes a native
O letters to m: at step i<a its shifted value is2^(a-i)*3^i*w,
which is even, so the iterate is odd. At step a it is m+1.

The rational center c+2, iterated by numerator parity, reaches2 at111
with72 O letters, then1 at112 and the cycle2,1 thereafter. This is a
finite exact computation, fully replayed in the evidence. At every
clock t<M its homogeneous summand2^(M-t)*3^(b_t-23) is2-adically
even. The positive integral donor and the rational center therefore
have the same native letters up to the drain, regardless of the
center's remaining odd denominator. M is even, so its center is1
and its odd count is b_M=M/2+16. Consequently

    T^M(m)=3^(b_M-23)+1=3^(M/2-7)+1.

The canonical head uses M+a steps. No price has been recalculated
against a later original. Also B=N/2+11. From3^4<2^7, for N>=170,
3^B<2^(N-2), whence3^B+1<2^(N-1)<R.

For the two-clock exclusion, put x0=3^A-10 and z0=3^B+1. Write

    2^t*x_t=3^(A+o_t)+C_t,
    2^s*z_s=3^(B+b_s)+D_s.

Native affine recurrence gives |C_t|<=11*3^t and |D_s|<=2*3^s.
For t,s<=H, A>B+H. Equality x_t=z_s would give

    2^s*3^(A+o_t)-2^t*3^(B+b_s)=2^t*D_s-2^s*C_t.

The nonzero left side has3-adic valuation B+b_s>=B. The right side
has magnitude at most13*6^H. But B>=2H+3 implies3^B>13*6^H.
A nonzero multiple of3^B cannot have that size. This proves the
exclusion with both independent relative clocks retained.

The rational-center calculation is a transport calculation for one
positive integer at a time, not an assertion that all rational centers
converge. The result supplies an affordable donor, not source payment.
Under smaller-head induction its terminal already terminates; that
does not force the source to meet it. Other donors and longer clocks
remain available. The control maps' positive cycles do not contradict
this specific3x+1 entrance, and no global control-map inference is made.
