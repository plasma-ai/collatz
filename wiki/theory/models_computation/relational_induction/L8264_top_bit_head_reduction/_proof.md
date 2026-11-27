---
name: theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_proof
desc: "A shared native arithmetic progression and nonnegative carry give the exact top-bit reduction."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_proof

***

Write O(x)=(3x+1)/2 and E(x)=x/2, used only when their input is odd
and even respectively. Extend T to negative ordinary integers by the
same parity rule. It preserves strict negativity: an odd x<=-1 gives
O(x)<=-1, and an even x<=-2 gives E(x)<=-1.

## Shared prefix

Initially h-2^b,h,n is an arithmetic progression with difference 2^b.
After i<b steps its claimed difference is even. All three inputs then
have the same parity and undergo the same affine map, with multiplier
3/2 or 1/2. Induction gives the exact difference

    3^k_i 2^(b-i),  0<=i<=b.

At i=b let y=T^b(h) and k=k_b. The progression is y-3^k,y,y+3^k.
Its first member is negative and its second is a positive integer, so

    0<y<3^k,   T^b(n)=y+3^k.

The difference is now odd; the two positive paths have opposite next
parities. No common later letters are asserted.

## Price and ancestry

Suppose h>1 and its first descent is at s<=b. The common word has
affine data (3^k_s,C_s,2^s), with C_s>=0. Thus

    (3^k_s h+C_s)/2^s < h

forces 3^k_s<2^s. By the shared-prefix formula,

    T^s(n)=T^s(h)+3^k_s 2^(b-s)<h+2^b=n.

Consequently n in H implies no head descent through b. As
b(h)<b, this also puts h in H when h>1. If h has a finite first-arrival
certificate of length t to {1,2}, then sigma(h)<=t and

    b<sigma(h)<=t,    n<2^(b+1)<=2^t.

For a fixed certified odd head h>1, its possible H-children therefore
have the finite necessary exponent range b(h)<b<sigma(h). This is not
a converse, nor an unconditional assertion of finite branching for
uncertified heads.

If sigma(n) is finite, n in H is equivalent to b<sigma(n), hence to
n<2^sigma(n). If sigma(n) is undefined, H is still defined by its
finite prefix test. Nothing treats that case as a finite descent cylinder.

For h=1, n=3 reaches 2 by OOEE. For b>=2, n=2^b+1 has native OE and

    T^2(n)=(3n+1)/4<n.

These prove all head-one clauses. Only n=3 among them belongs to H.

## Strong induction

Let S_n be [1,n) union Orb(h), with [1,n) restricted to positive
integers. Suppose every odd n>1 eventually enters S_n. Induct on the
ordinary positive integer n. The base n=1 is on the canonical cycle;
every even n>1 halves below n. For odd n>1, a point below n converges
by induction, and every point of Orb(h) converges because h<n does.
Entry into S_n therefore implies convergence of n. Conversely, universal
convergence supplies the point 1<n for every n>1. This proves the
semantic equivalence; no algorithmic bound is obtained.

## Unbounded calibration

All Mersenne sources n=2^L-1, L>=2, belong to H. Their first L odd
steps have values 3^i 2^(L-i)-1. For even L>=2 the actual original head
h=2^(L-1)-1 meets the source by

    n --O^L EE--> (3^L-1)/4,
    h --O^(L-1) EO--> (3^L-1)/4.

Indeed 3^L-1 is divisible by four, and
3^(L-1)-1 is 2 modulo four, giving the head's E then O guards.
For L=2*3^(j-1), the elementary factorization of 4^q-1 gives
v3(n)=1+v3(L/2)=j. This closes a hard mixed binary/ternary approach
by an unbounded native clause. It is a specialization of
[[theory/models_computation/relational_induction/L8231_guarded_run_merger/_index|the native run-merger mechanism]],
not a finite-word coverage theorem.

## Controls and scope

The shared-prefix argument also has analogues for the control maps;
it cannot prove convergence on its own. The head-descent argument uses
the nonnegative carry: its displayed proof applies to 5x+1, but not to
3x-1. The head-one OE clause fails its native guard at n=5 in both
controls, whose source and head have disjoint cycles. Thus those calls
remain unresolved, as they must. A rational or 2-adic head does not
supply the ordinary smaller-integer induction premise used here.
