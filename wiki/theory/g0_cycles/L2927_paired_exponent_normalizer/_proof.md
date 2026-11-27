---
name: theory/g0_cycles/L2927_paired_exponent_normalizer/_proof
desc: "Literal conjugacy, ordinary denominator intersection, block rank, and the seven residual."
tags: []
sources: []
created: 2026-10-27T09:11:36Z
updated: 2026-10-27T09:11:36Z
---

# theory/g0_cycles/L2927_paired_exponent_normalizer/_proof

Write f_e(x)=(a*x+1)/2^e, where a>2 is odd. The proof first gives
the native multiplier-a identity; its claim uses a=3. Fix k>=2,
t=2^k, b=2k-1 and q=t+a, and set

    H(x)=((t+2)x-1)/q,
    R(x)=2x/t+(2/t-1)/q,
    g_e=H f_e H^(-1).

All compositions below act from right to left. Direct substitution gives

    H f_1 = f_1 H,
    g_k = R f_1,
    g_b R = R f_b,
    g_k R = f_b.                                      (1)

For example g_k(x)=(a*x+(a+2)/q)/t, which proves the
second and fourth equalities. The third follows because the constant
numerator of both g_b and R f_b R^(-1) is
(t+a+2-t^2/2)/q. Hence, for every r>=0,

    H F_(k,b^r,k) H^(-1)
      =g_k g_b^r g_k
      =g_k R f_b^r f_1
      =f_b^(r+1) f_1.

The first identity in (1) permits any s initial ones. Thus

    F_(1^(s+1),b^(r+1)) H = H F_(1^s,k,b^r,k).          (2)

Both words have length s+r+2 and total s+(2k-1)(r+1)+1.
This is an identity of actual positive-exponent words, without a target
existence or target-integrality assumption.

## Closing one ordinary source

Return to a=3, so q=t+3 and H(x)=((q-1)x-1)/q.
For a word w with length K and total A write

    F_w(x)=(3^K*x+rho_w)/2^A,
    Delta=2^A-3^K.

A positive closed source has Delta>0. Concatenating (2) around its
actual cyclic decomposition gives one closed literal target with the
same K,A and boundary values H(x). Every source boundary is an
ordinary positive integer; hence H(x)>0 and its denominator divides q.
Every target phase, by rotation of the target word, has denominator
dividing Delta. Consequently a boundary denominator divides gcd(q,Delta).

Since Delta is odd, each interior target phase has the same reduced
denominator as a boundary: the row 3z+1=2^e z' preserves an odd
denominator coprime to three in both directions. Equivalently, forward
dyadic transport intersects the rotated odd denominator. Therefore
gcd(q,Delta)=1 makes every target phase an ordinary odd integer, with
exactly the displayed valuation. The same conclusion holds if a boundary
is integral by q|((q-1)x-1).

There is also an unconditional ordinary changed-forcing target. Put
N=qz. At boundaries N=(q-1)x-1 is an ordinary positive odd integer.
The full target rows are

    3N_i+q=2^(e_i)N_(i+1).

Interior values are integral by forward dyadic transport and the odd
rotated denominator, and they are odd. Thus this is one complete
positive ordinary 3x+q cycle. Scaling it back by q is precisely the
normalizer divisibility left in the unit-forcing claim.

## Rank and nontriviality

Each source macro has r+2 exponents above one; its target has r+1.
With n macros, the presented block count falls by n>0. Passage to a
primitive target period can only lower it further. Every target macro
contains a one, whereas the positive ordinary 3x+1 fixed point one has
only exponent two. An ordinary target here is therefore nontrivial.

Choose a globally least primitive block count among hypothetical
nontrivial positive cycles. Whenever the denominator condition holds,
the target contradicts that choice. This uses one block rank throughout.
It does not require that the target remains in the source grammar, nor
does it give a maximum comparison or exclude every source in that grammar.

## The k=2 residual and its exact changed-forcing meaning

For k=2, q=7 and b=3. Let S=sum s, J=sum(r+1), and let n be the
number of macros. Then

    K=S+J+n,       A=S+3J+n,       A-K=2J.

Modulo seven, 2=3^2 and 3 has order six. Thus

    7|Delta  iff  2A-K=0 modulo six.

This forces K even, and A-K even then forces A even. A least-block
countercycle in this grammar must lie in that even-even residual;
this gives no coverage theorem for the residual itself.

In the ordinary 3x+7 target, the gcd of all phases divides seven,
by 3N_i+7=2^e N_(i+1). If that gcd is seven, division by seven
gives the smaller-block ordinary target already excluded by minimality.
The remaining changed-forcing target consequently has gcd one.

This target class has an exact reverse construction. In any positive
ordinary 3x+7 cycle with exponents only 1 and 3, all phases satisfy
N=5 modulo six. Set x=(N+1)/6. An exponent one forces x odd and gives
x'=(3x+1)/2=T(x). An exponent three forces x=2 modulo eight and gives
x'=(3x+2)/8=T^3(x). Hence these steps trace one positive ordinary
shortcut Collatz cycle. There is at least one exponent one and one
exponent three: pure ones expand, while a pure-three fixed point is
7/5 and is not ordinary.

Decompose the target into maximal runs (1^(s+1),3^(r+1)). Its odd
subsequence under the reverse construction has word
(1^s,2,3^r,2). In particular a run of consecutive threes is allowed;
it creates the interior threes in the source. The target cycle 5,11
maps to the trivial shortcut cycle. Any other such target cycle maps
to a nontrivial cycle in the displayed source grammar. Thus excluding
the gcd-one changed-forcing residual is not an independent premise
obtained merely by changing its forcing constant.

## Controls

The native formula is H_a(x)=((2^k+2)x-1)/(2^k+a), as proved in (1).
For a=5,k=3, the genuine word (1,3,3) has phases 17,43,27.
It maps to (1,1,5), with phases 13,33,83, under (10x-1)/13.
Both are positive ordinary cycles. The target leaves the source grammar,
so neither cycle is excluded by the theorem's least-block consequence.

For 3x-1 the same affine algebra changes the constant in H to +1/q;
its positive cycles through five and seventeen do not lie in the stated
paired grammar. Negative 3x+1 cycles fail the positive-source hypothesis.
The evidence reconstructs these controls with their own forcing and
multiplier. No unit-forcing conclusion is inferred from a changed-forcing
or rational target.
