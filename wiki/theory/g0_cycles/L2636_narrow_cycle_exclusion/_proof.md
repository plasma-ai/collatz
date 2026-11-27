---
name: theory/g0_cycles/L2636_narrow_cycle_exclusion/_proof
desc: "A positive ordinary nontrivial cycle has maximum odd state greater than twice its minimum; narrow rational words have coprime mechanical carries. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2636_narrow_cycle_exclusion/_proof

***

Write m=min x_i and M=max x_i. The product of the rational rows is

```text
2^A = product_i (3+1/x_i).
```

Since A<2K, M>1; under M<=2m this gives m>1/2. If some e_i>=3,
then x_(i+1)<=(3M+1)/8<=(6m+1)/8<m, a contradiction. Thus all letters
are 1 or 2, and both occur. Write t=A-K for the number of twos.

The rational points have odd numerator and odd denominator, because D and
every carry are odd. Their next exponent is uniquely determined by the
2-adic valuation of 3x+1. Thus a primitive word has distinct states.
Every letter-one input is at most (2M-1)/3, while every letter-two input
is at least (4m-1)/3. The first bound is at most the second; distinctness
makes the two groups strictly ordered. Their images are oppositely ordered:

```text
max(letter-two images) <= (3M+1)/4
                       <= (6m+1)/4 < (3m+1)/2
                       <= min(letter-one images).
```

Both branches are increasing. Label the K states by increasing numerical
rank 0,...,K-1. The letter-one group occupies the first K-t ranks and
maps to the last K-t; the letter-two group occupies the last t and maps
to the first t. The rank permutation is addition of t modulo K.
The one primitive orbit makes this permutation transitive, so gcd(K,t)=1.
For some intercept r its word is therefore

```text
e_i = 1 + 1_{(r+i*t mod K) >= K-t}.
```

All intercepts are rotations. Choose r=K-t-1 and compare r+1. Exactly
the first two letters change: (1,2) becomes (2,1), with the rest equal.
The carries differ by 2*3^(K-2). Indeed the only affected proper prefix
is the one after the first letter, whose contribution changes from
2*3^(K-2) to 4*3^(K-2).

Rotation transport gives

```text
2^e_i rho_(i+1) = 3 rho_i + D.
```

Any prime dividing D is different from two and three. If such a prime
divides one carry, transport makes it divide every rotated carry, hence
the difference 2*3^(K-2), a contradiction. This proves gcd(D,rho_e)=1,
and gcd(K,A)=gcd(K,t)=1.

For an actual nontrivial ordinary integer cycle all x_i>=3, K>=2 and
3^K<2^A<4^K follow from its literal rows. If it were narrow, the
proved coprimality together with the integer input D|rho_e would give
D=1. But A=K+t>=3, so D is 5 or 7 modulo eight, not one.

This is a rederivation of the finite rank and adjacent-intercept mechanism
used in [[theory/g0_cycles/L368_locked_block_exclusion/_proof|L368's
dyadic-block exclusion]], with an arbitrary ratio-two interval in place
of one dyadic block. The adjacent-intercept step, in which two rotations
that differ by one adjacent swap have carries whose difference has no
prime factor other than two and three, is the mechanism of
[[../library/knight_2026_high_cycles/theorem_5_4|Knight's proof of his
Theorem 5.4 and the remark after his Example 5.5]]. Coprimality at
every rotation is also
[[theory/g0_cycles/L375_c1_kernel/_index|L375 (i) at p=A, q=K, with the
integer exclusion following from L375 (iii)]]. The card's prior-art
paragraph states both comparisons; neither is a dependency. No
circle-map theorem or deep lock computation is used. The argument above
is self-contained.

For positive changed forcing b, divide every state by b to apply the
rational statement. A narrow source in the same density range has D|b;
it need not be impossible. For 3x-1, the narrow word (1,2) has D=-1
and positive states (5,7), so the ordinary positive-forcing endgame does
not apply. Negating them gives a negative 3x+1 cycle. The required 5x+1
cycles through 13 and 17 are wide and are also not excluded.
