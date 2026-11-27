---
name: theory/g1_tower/L3608_toll_record_dictionary/_proof
desc: Positive affine composition, exact endpoint parity, and the source-height bound for structural visibility.
tags: []
sources: []
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# theory/g1_tower/L3608_toll_record_dictionary/_proof

***

In y=x+1 coordinates an odd step sends y to 3y/2 and an even step
sends y to (y+1)/2. Induction on T gives

```text
2^T*y_(e+T)=3^a*B+sum_(even tau<T)2^tau*3^(a-a_tau).
```

The first step is even. Its contribution 3^a is odd and positive;
every other contribution is even. Thus the sum D is positive odd,
epsilon=D/3^a>=1, and, on writing y_(e+T)=2^d*m,

```text
3^a*(B+epsilon)=2^K*m,
D/2^K=epsilon*m/(B+epsilon).                          (1)
```

Put r=D modulo 2^K, so 1<=r<2^K, and t=bit_length(r). The lowest
K bits of n=3^a*B-1 are 2^K-1-r. Bit t-1 is zero, and all bits
t through K-1 are one. Thus the top segment has length K-t.
Nothing in this assertion says that bit K is zero.

To require the endpoint, put c=D modulo 2^(K+1). Since m is odd,

```text
c=(2^K-3^a*B) modulo 2^(K+1),
v2(3^a*B+c)=K.                                        (2)
```

The residue c is nonzero odd. If c<2^K, the quotient in (2) is odd
and the low block of n has a zero at bit K. The segment just computed
is therefore a maximal run when nonempty. If c>2^K, bit K of n is
one, so no maximal run ends at K-1. These cases give
ell=(K-bit_length(c))_+.

Equivalently write D=q*2^K+r. For even q the designated record has
length K-bit_length(r); for odd q its length is zero, even when the
segment below K is nonempty. In normalized form the exact record tests
the residue of epsilon*m/(B+epsilon) modulo two, not modulo one.
For integer v>=1 its length is at least v exactly when

```text
(D/2^K modulo 2)<2^(-v).                              (3)
```

If D<2^K there is no reduction and (1) shows
m<(B+epsilon)/epsilon<=B+1. As m and B are integers, m<=B.
Moreover bit_length(D)>log2 D, hence

```text
ell=K-bit_length(D)
   <log2((B+epsilon)/(epsilon*m))<=log2(B+1).           (4)
```

This bounds every such unreduced structural record from the fixed bank.
It does not bound all other records or the residues after reduction.

For a small actual endpoint counterexample, start at x_e=36 and take
T=8, when the orbit reaches 13. Then B=37, a=4, d=1, m=7, K=9
and D=7*512-81*37=587. Reduction modulo 512 gives r=75 and the
segment length 9-7=2. Reduction modulo 1024 keeps c=587 and gives
ell=0. Indeed 81*37-1=2996 has bit 9 equal to one. The target is
an actual odd-run anchor; no formal word or rational seed is involved.

The identities use one positive integer at each evaluation. Positive
even tolls supply epsilon>=1 and (4). Negative tolls in the 3x-1
chart do not give those inequalities. The digit algebra itself can be
reused for other odd multipliers only with their actual state conditions;
it does not furnish the favorable H1 mass coefficient for multiplier five.
No finite cyclic root is excluded.
