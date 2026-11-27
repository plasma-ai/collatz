---
name: theory/models_computation/L11858_paid_native_filter_certificate/_proof
desc: "A finite native filtered repetition gives an exact source bound with one explicitly retained affine root exception; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11858_paid_native_filter_certificate/_proof

***

**Standing.** Author-recorded.

Write r=9/8. A finite native path is a sequence of positive integers
with 8g_(n+1)=9g_n+e_n and e_n in {0,1}. For an integer polynomial
c(x)=sum_(j=0)^d c_j x^j, define

    u_i=(1/9) sum_(j<=min(i,d)) c_j(8/9)^(i-j),
    U_c=sum_(i<d)|u_i|+9|u_d|,
    A_n=sum_j c_j g_(n+j), s_n=sum_j c_j e_(n+j).

The norm U_c is the sum of the absolute coefficients of the filtered
binary tail; its geometric tail gives the displayed finite formula.

The filtered recurrence is 8A_(n+1)=9A_n+s_n. Subtracting its two
copies over equal length-m words gives

    8^m(A_(v+m)-A_(u+m))=9^m(A_v-A_u).

Both endpoint differences are integers and 8 and 9 are coprime, so
8^m divides A_v-A_u. Extend the finite digit word by zeros and define
z_n=sum_(i>=0)e_(n+i)8^i/9^(i+1). Then 0<=z_0<1 and, at every
retained state, g_n+z_n=(g+z_0)r^n. Consequently

    A_n=(g+z_0)c(r)r^n-C_n,
    C_n=sum_j c_j z_(n+j), |C_n|<=U_c.

This gives the upper bound on the entrance difference used below.

On one finite native prefix, choose c,u,v,m with c(r)!=0 and an equality
of filtered words of length m, retaining states through v+m+d. Write

    b_0=0, b_(n+1)=(9b_n+e_n)/8,
    g_n=r^n g+b_n,
    L=c(r)(r^v-r^u),
    E=sum_j c_j(b_(v+j)-b_(u+j)),
    g_*=-E/L.

The exact integer entrance difference is Lg+E. There is just one possible
zero-difference source g_*; it is not discarded. If g!=g_* then

    8^m<=|A_v-A_u|
         < |L|(g+1)+2U_c,
    g > (8^m-2U_c)/|L| - 1 =: F(c,u,v,m).

The bound holds for finite prefixes too: extend the binary code by zeros
for the real tail calculation. All already realized native states and
integer endpoints remain unchanged. If g_* is not a positive integer
in the original prefix cylinder, the exceptional branch is absent. If
it is, its actual orbit must be retained and followed; termination of
that one source discharges that branch, not any other source.

This is a proved finite certificate with explicit scale |L|, tail norm
U_c, initial root g and exact root exception. It allows c to vary and
does not use an unpriced eventual-monotonicity threshold. For an infinite
candidate source, unbounded F over certificates whose root is not g
would be a contradiction.


## Why the root remains

The root branch cannot be omitted, even when c(r)>0. An exact example is

    g=56; states 56,63,71,80,90; full native word 0110;
    c(x)=(x-1)^2=1-2x+x^2.

Its filtered states are 1,1,1 and its filtered digits -1,-1. With
u=0,v=1,m=1, every endpoint is present, and

    c(r)=1/64, U_c=20/81,
    L=1/512, E=-7/64, g_*=-E/L=56,
    F=(8-2U_c)/|L|-1=311215/81 > 56.

The entrance difference is zero. The unchanged source terminates because
90 mod8=2. A floor larger than g is harmless in its retained root branch.

The immediate descent also fails: the positive filtered constant 1 has
forcing -1, outside {0,1}; negating it gives the permitted but negative
fixed state -1; shifting it to zero loses positive growth. A sign-blind
descent would erase the native minus control.
