---
name: theory/g0_cycles/L2996_closed_splice_determinant/_proof
desc: "A repeated-block closing determinant gives a fully charged necessary ordinary divisibility condition."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2996_closed_splice_determinant/_proof

***

There is a stronger exact repair than its particular prime-five test.
For literal affine blocks

    V(x)=(u*x+S)/v, U(x)=(s*x+C)/t,
    D_V=v-u, D_U=t-s,

write the numerator and denominator of V^N followed by U as S_N,D_N, before
reduction. Direct multiplication gives

    D_V*S_N = S*D_N + R*v^N,
    R=C*D_V-D_U*S.                                  (SP)

Here v is a power of two and gcd(D_N,v)=1. An ordinary closed source therefore
requires D_N dividing R. When R!=0 and |D_N|>|R|, it is impossible. The
entire dependence of R on both blocks, their forcing and their lengths is
retained. This is a small fixed-block closing determinant, not the assertion
D_N divides S_N renamed, nor a uniform fixed-polynomial estimate in a moving
word.

For one extra terminal halving U=(s,t,C)=(1,2,0), R=-S. For a mechanical block with 1<A/K<2 and 2^A>3^K, S<(4K/3)*2^A<2^(2A), whereas D_N>2^(AN)>=2^(2A) for N>=2.
Thus (SP) excludes every such N, not merely N=3 mod4. The family that breaks
the pure height-cover upgrade is handled by actual closing arithmetic.
The block V's last endpoint before the extra halving need not be odd; (SP)
is a statement about literal shortcut rows, with no omitted endpoint parity
assumption. The full W_N word supplies the exact odd valuations and closure.

The repair is tested on 36 literal odd-block cases and 186 splice identities
on all 31 native/cleared controls. The exception R=0 is essential: U=V
preserves each native cycle and gives no exclusion. Literal forcing clearing
scales S,C and R by q, and can destroy |D_N|>|R|, as it must. Negative
3x+1, native 3x-1, native 5x+1 and offset 5077565 are preserved.

To verify the identity without any estimate, use
S_N=s*S*(v^N-u^N)/(v-u)+C*v^N and D_N=t*v^N-s*u^N.
Subtracting S*D_N after multiplication by v-u leaves
[C(v-u)-(t-s)S]v^N. Ordinary closure means D_N divides S_N.
For literal native rows u,s are odd and v is a power of two, hence
gcd(D_N,v)=1. Thus D_N divides R, even if gcd(D_N,v-u)>1;
no cancellation of v-u is used. The implication is necessary, not claimed
as sufficient when v-u has common factors with D_N.

For the mechanical numerator, B_i=floor(Ai/K) gives each summand
3^(K-1-i)*2^B_i<2^A/3 because 3^K<2^A and
3^(K-i)<=2^(A(K-i)/K). Thus S<(K/3)2^A, which is stronger than the
displayed (4K/3)2^A bound. Since K>=1 and A>K for positive contraction,
4K/3<2^A. The terminal-halving return has
D_N=2*v^N-u^N>v^N. For N>=2 this is at least 2^(2A)>S=|R|.
This applies to any literal realization of that full exponent word; the
intermediate endpoint before the extra halving is not assumed odd.


## Verification record

Author-recorded proof, tier 0. The executable checks are author checks of the
declared finite instances and algorithms. They confer no independent tier and
no uniform positive-cycle conclusion.
