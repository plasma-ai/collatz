---
name: theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_proof
desc: "Proof of L8233, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_proof

***

Set V=OOOOEOOOEEE. Direct affine composition gives

    OOE(x)=(9x+5)/8,
    V(x)=(2187x+2363)/2048.

The latter is a native word whenever x=-17 mod2048. The source guard
makes n an integer, n=3 mod8, and OOE(n)=3*2^(11r)w-17.
After i copies of V the value is

    3^(7i+1) 2^(11(r-i)) w-17.

This verifies every native circuit and the final value z.

Transport an incoming path from z backwards, with k<=K odd inverses,
E doublings and l=k+E total steps. Its state has the form

    h=Cw-p,       C=2^l 3^(K-k).

Initially p=17. Before each permitted odd inverse k<K, C is
divisible by 3, so native integrality of (2h-1)/3 forces p=1 mod3.
Thus p follows exactly the native inverse tree of the signed map S
used in
[[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_index|L8232's phase inequality]],
and E>=ceil(4k/7). This justifies the only external claim dependency.

Put A=2^(11r+3)/3, so n=Aw-47/3. Write k=7q+s with
0<=s<=6. Since k<=7r+1, q<=r, and

    C >= 3*2^(11r) (2187/2048)^(r-q) * 2^(s+ceil(4s/7))/3^s
      >= (9/8)A.

The seven final factors are
1,4/3,16/9,32/27,128/81,256/243,1024/729.

It remains necessary to price p, which need not be small. Let B be
the positive carry of the length-l forward word from h to z.
Placing its k odd letters as late as possible in the carry sum gives

    0<=B<=2^(l-k)(3^k-2^k).

As p=(17*2^l+B)/3^k,

    p/C <= [16+(3/2)^k]/3^K
         <= 16/3^K+1/2^K = delta_K < 1/9,

where K>=8. The ordinary positive integer w satisfies w>=1, so

    h>=C(w-delta_K)>=(9/8)A(w-delta_K)>Aw>n.

This proves the claimed whole-value inequality without bounding E.
The argument stops before a further odd inverse can divide a coefficient
no longer divisible by 3; beyond k=K the integer-anchor implication
need not hold.
