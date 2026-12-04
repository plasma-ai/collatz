---
name: theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent/_proof
desc: "Shallow cheaper meetings with unbounded own-descent delay."
tags: []
sources: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:40:53Z
---

# theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent/_proof

***

For an integer x>0 let T(x)=(3x+1)/2 when x is odd and x/2 when it is even.
A canonical head is an odd positive integer x with 3 not dividing x+1.

For k>=0 put

    n=287+512k,  m=273+486k=(243n+147)/256.

The first nine native letters of n, with 1 denoting odd, are 111110100.
Direct composition, or the nine affine values below, gives

    n,
    431+768k, 647+1152k, 971+1728k, 1457+2592k,
    2186+3888k, 1093+1944k, 1640+2916k, 820+1458k,
    410+729k.

Every displayed value after n exceeds n. The donor m is odd, divisible
by 3, and strictly smaller than n. Hence it is a canonical head, and

    T^9(n)=410+729k=T(m).

Also n+1=32*(9+16k), so v2(n+1)=5 for every k. Fix q>=1. Since 729
is odd, choose k in the unique residue class

    k=(2^q-411)*729^(-1) mod2^(q+1).

Then v2(T^9(n)+1)=q. By adding zero, one or two multiples of 2^(q+1)
one can ensure 3 does not divide n+1: the three choices exhaust the
residues of k modulo 3. Thus the original too is canonical.

If an odd positive x has v2(x+1)=q, its next q native letters are odd:
for 0<=i<=q, T^i(x)+1=3^i*(x+1)/2^i. Each of these q steps increases
x. Starting at T^9(n)>n proves T^t(n)>n for every 1<=t<=9+q.
This constructs ordinary positive sources, one for each q. It is not
an infinite continuation of a chosen finite word.

The exact checks retain q=4,16,64,128. A smaller concrete comparison
has n=381727,m=362343 and T^9(n)=T(m)=543515, while its first own
descent is at clock 173, value 323434.

A cheaper meeting transfers termination under induction on the original
price. Its certificate time need not be the original's first descent time.
This result neither proves a uniform meeting bound in terms of v2(n+1)
nor decides the separate family-wide supplier. The coefficients and native
word use 3x+1 specifically; no global payment for either control map follows.
