---
name: theory/g0_cycles/L9051_short_long_compatible_descent/_proof
desc: "Literal edge certificates, cancellation of odd-length changes, and the original primitive rank."
tags: []
sources: []
created: 2026-10-28T09:15:13Z
updated: 2026-10-28T09:15:13Z
---

# theory/g0_cycles/L9051_short_long_compatible_descent/_proof

***

Write f_e(x)=(3x+1)/2^e and apply words from left to right. Thus
T_U(x)=(3^K x+N(U))/2^A, where K=|U|, A=sum U and appending e
updates N to 3N+2^A. Put Delta(U)=2^A-3^K. Digit strings below
denote lists of single-digit positive exponents, not decimal integers.

Set p=4338091 and b_s(x)=1+(p/3^s)(x-1). The following table
specifies eleven finite edges. Each row has

    |X|=r+h+s-s',       sum X=r+2h,
    N(X)-Delta(X)=2p 3^(h-s') (3^r-2^r).

These integer equalities certify both affine coefficients of

    T_X composed with b_s = b_s' composed with f_2^h composed with f_1^r.

| r | s | s' | h | X |
| --- | --- | --- | --- | --- |
| 1 | 13 | 13 | 15 | 1212232213411114 |
| 2 | 13 | 13 | 15 | 11351111222312114 |
| 3 | 13 | 13 | 13 | 1111235111231123 |
| 21 | 13 | 13 | 53 | 11121211231274112411121311111111114111122121121112311212111113111422431154 |
| 2 | 12 | 13 | 15 | 1631111222312114 |
| 3 | 12 | 12 | 12 | 121123321312131 |
| 4 | 12 | 14 | 14 | 1222215221123141 |
| 4 | 13 | 14 | 14 | 11142113141123141 |
| 5 | 13 | 12 | 12 | 111222111211513211 |
| 1 | 14 | 13 | 15 | 11111122333411114 |
| 2 | 14 | 13 | 15 | 131131111142312114 |

Every row is nonbinary. Since b_s' commutes with f_2, the edge
extends to every n>=h by appending 2^(n-h) to X. Its exponent sum
still equals that of the source block; its odd length changes by s-s'.

## The infinite edge

Let

    W=1112121123124,
    V=44112411121311111111114111122121121112311212111113111422431154.

Their data (K,A,N) are

    W: (13,22,2887555),
    V: (62,106,81511053356965409635955016525091).

Put a(x)=(p/4194304)(x+1)-1. Direct substitution gives

    T_W composed with b_13 = a,
    T_V composed with a = b_13 composed with f_2^53 composed with f_1^22.

The map a fixes -1 and commutes with f_1. Therefore for every r>=22,

    X_r=W 1^(r-22) V

satisfies the table's edge identity with s=s'=13 and h=53.
It has length r+53 and exponent sum r+106. W and V together have
29 letters above one, saving 24 compared with a source tail of length
53. The four finite self-edges at state 13 save respectively 6,7,6,25
letters above one. This proves the common-map sublanguage in the statement,
for arbitrary order and independent run lengths.

## Closing the full source

Consider a closed state path s_0,...,s_m=s_0 on m source blocks.
The changes s_j-s_(j+1) in odd length telescope to zero, and every
block preserves its exponent sum. Hence the total K,A and Delta agree.
Composing the edge identities gives

    T_t composed with b_s = b_s composed with T_w,
    3^s N(t)=p N(w)+(3^s-p)Delta,       s=s_0.

Since Delta is odd and coprime to three, with g=gcd(N(w),Delta)
this implies

    gcd(N(t),Delta)=g gcd(p,Delta/g).

In particular one complete ordinary source, Delta|N(w), gives
Delta|N(t). This is not an inference from separate congruences. Rotation
past e obeys 2^e N(next)=3N(current)+Delta, so full-gcd admission holds
at every target rotation. All target rotation numerators are positive
odd integers. With Delta>0 the resulting orbit is positive, integral,
and has exactly the prescribed valuations.

## Primitive rank and repeated presentations

Construct on the primitive source turn. Each image contains a letter
above two. For any positive word, the number of letters above one is
its excess A-K minus sum_(e>=3)(e-2). The binary source has b=A-K,
whereas the same-cell target has b<A-K. A primitive target therefore
lowers the second rank coordinate. If its primitive root repeats q>1
times, the first coordinate becomes (A-K)/q<A-K. Since the source
has ones, A<2K; the target cannot be a repetition of the trivial word 2.

No repetition of the source is used to close an otherwise open state
path. In this graph an accepted cyclic word with any r=1, r=2, or
r>=21 has a reset to state 13 at that symbol. Determinism of the
edges then forces its state assignment to respect the primitive source
period. If no such symbol occurs, a closed path can only use r=3:
r=4 enters 14 and cannot leave without a reset, and r=5 enters 12
and cannot return to 13 without a reset. Constant state 12 or 13 then
works already on the primitive source. Thus accepted repeated
presentations reduce without an extra cycle of states. Repeating the
constructed primitive target multiplies both numerators and Delta by
(2^(qA)-3^(qK))/(2^A-3^K), preserving the original full-gcd formula.

## Controls and exact remaining gap

The identities use multiplier three and the unit constant term. The
native 3x-1 cycles through one and five have short runs outside the
strict language, and its cycle through seventeen is nonbinary. Their
negative 3x+1 counterparts remain controls; the rank conclusion uses
positive Delta. The native 5x+1 cycles through thirteen and seventeen
are nonbinary, and substituting five into the displayed core equalities
fails. Positive one and its presentation 22 have no one-run and A=2K.

For the fixed state b_13, r=4 fails at an exact count: the virtual
starting point b_13(f_1^(-4)(1)) first reaches one along
11142113141123141, of length 17 and sum 32. Same-length source
counts would require n=13 and sum 30. Appending twos does not remove
the two-division discrepancy. The graph repairs it by changing state
13 -> 14 and odd length by -1; a following r=1 or r=2 restores both.
This fails to cover an arbitrary placement of r=4, or all other missing
short runs. No unrestricted binary or nonbinary supplier follows.
