---
name: theory/models_computation/L10955_binary_positive_product_obstruction/_proof
title: "Positive ends on a literal expanding path"
desc: "Periodic growth, bounded semigroups and simultaneous end-word steering give the binary positive-product obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:18:28Z
---

# Positive ends on a literal expanding path

***

Let S(n)=oddpart(3n+1). Let P be the all-unit payer inequality
f(n)>=f(S(n))+1 for odd n>1 with 3 not dividing n. Read canonical binary
words LSB first. Suppose that, for n>1,

    f(n)=c+F(n),   F(n)=a M_(word(n)) b,

where c>=0 is fixed, a,b and the matrices are natural, and one nonempty
word s has M_s strictly positive entrywise. Set f(1)=0. Such an f cannot
satisfy P. This statement concerns the whole displayed matrix core F;
having a positive subblock inside an arbitrary larger representation is not
the same hypothesis.

First, F is positive on every odd unit n whose low bits are 11: then S(n)>1,
and P cancels c to give F(n)>=F(S(n))+1>=1. Hence every M_w is nonzero,
by embedding w above low 11 and choosing the high tail to make a unit.
Also a M_11 is nonzero. For any canonical high tail t (in particular 1 or
11), one of the two words 11.0.t and 11.1.t represents a unit: their
integers differ by 4, which is nonzero modulo 3. Its positive readout
implies M_t b is nonzero.

Use the unguarded matrices M_d to define gamma as in the periodic-rate
lemma of L10954. The literal lift
and rational-period proof still apply: every comparison is between values
greater than one, so c cancels, and all matrix products have nonzero norms.
For any fixed word w, bracket w^m by low prefix 11.s and high suffix s.t.
These give a strictly positive row and column around M_w^m. Choose t to be
1 or 11. Their integer values differ by a nonzero residue mod 3 at their
common starting position, so at least one of the two families is a unit on
an infinite arithmetic progression of m. On that progression its F-growth
is log rho(M_w)/|w|, since both ends are strictly positive. The
periodic-rate lemma gives

    rho(M_w) <= exp(gamma*|w|)                         for every w.

Put lambda=exp(gamma). Since every entry of M_s is at least one,
(M_w M_s)_(ii)>=(M_w)_(ij) for every i,j. A diagonal entry of a
nonnegative matrix is at most its spectral radius. The preceding bound
on rho(M_w M_s) therefore gives ||M_w||<=C*lambda^|w|. Thus the
normalized whole semigroup is bounded. The one-component contraction
argument of L10954, proof section 5 shows that a strict
spectral inequality for even one word would make the typical normalized
growth negative. Therefore rho(M_w)=lambda^|w| for every w. If the dimension
is at least two, rho(M_s)>=d>1, so lambda>1. In dimension one, lambda=1
would make both digit weights one and F constant, which cannot pay an odd
edge. The only potentially paying case consequently has lambda>1.

Now force the two positive separators on a literal expanding path. Fix
low word p=11.s, of length k and value P, and canonical high word t=s.1,
of length h and value H. Choose B=2^(k+h+2). For every integer j>=1 there
is an even theta in [B,4B) for which

    y=3^(j+1)*theta-1

has low k-bit word p and high h-bit word t. Indeed the low condition fixes
theta modulo 2^k. Choose ell so that

    B <= (H*2^ell+1)/3^(j+1) < 2B.

The interval of theta giving that high word has width
2^ell/3^(j+1)>(B-1)/H>2^k and lies in [B,4B). It therefore contains a
representative of the required low residue. Since P is odd, that residue
makes theta even. All conditions concern this same theta.

Starting at n=3*2^j*theta-1 gives j literal valuation-one odd steps to y:

    n_i=3^(i+1)*2^(j-i)*theta-1,   0<=i<=j.

Every vertex is a positive odd unit. The bounded theta interval gives
bit_length(n)=j+O(1) and bit_length(y)=j*log_2(3)+O(1). The source has
F(n)<=C' lambda^bit_length(n). The target separators bracket its entire
middle word by strictly positive end vectors, so

    F(y)>=c' ||M_middle||>=c' rho(M_middle)
         >=c'' lambda^bit_length(y).

For lambda>1 the latter exceeds the former for all sufficiently large j,
contradicting P on this actual path. This proves the stated binary subcase.
No AP mean, normality of powers of 3, or infinite trajectory was used.


## First tests and limits

The shared exact checker verifies the two prescribed end words and every
literal valuation-one step on 618 paths, for separator words
0,1,01,10,001,1011 and j=1 through 100, then 300,1000,10000. It verifies
the fixed bounded interval for theta; it does not replace the proof for
arbitrary j.

The sparse pair

    M_0=[[1,1],[0,2]],  M_1=[[2,0],[1,1]]

has row sums two, so every word has spectral radius 2^length, and
M_0 M_1 has rows (3,1) and (2,2), so it is positive. With seed row (1,0), first-coordinate
output and added constant one, the readouts on the ordinary edge 7 ->11
are 9 ->13. Thus the constant-radius condition alone is insufficient.
The theorem excludes its entire whole-core positive-product class.

A positive diagonal block in a larger reducible representation is not a
positive product of the whole displayed core. The theorem does not ensure
positive end vectors around the leading part of an arbitrary sparse reader.
The separate [[theory/models_computation/L10956_zero_exponent_natural_payers/_index|support-collision obstruction]]
handles positive exponential rate without this whole-core positivity
hypothesis. The polynomial leading-mass question remains open in the
correlated-readout sketch. The halted constant c cancels only
when both ends are greater than one; every comparison used here has that
property. No unhalted cycle at 1 is used.

Integrality enters when one even theta simultaneously fixes the low and high
word conditions and determines the whole positive path. The proof uses
3n+1 and the growth factor 3/2 on valuation-one paths. It constructs no
full rank for a control map: the complete native 3x-1 and 5x+1 cycles still
obstruct such a rank by telescoping, as checked with L10952.
