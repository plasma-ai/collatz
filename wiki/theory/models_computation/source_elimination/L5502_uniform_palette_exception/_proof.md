---
name: theory/models_computation/source_elimination/L5502_uniform_palette_exception/_proof
desc: "An invariant interval for formal constants and a binary block construction prove the restricted palette obstruction."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L5502_uniform_palette_exception/_proof

***

E and O denote the affine maps x/2 and (3x+1)/2. Their formal
composition is defined without a parity hypothesis. A native word additionally
requires each letter to agree with the actual argument's 2-adic parity.
Throughout, a constant term is evaluated at the formal variable Z=0;
it is a rational number ordered in the reals, not a 2-adic inequality.

## The interval obstruction

Both E and O preserve the real interval [-1,infinity). Thus the
constant term of any word applied to aZ-1 is at least -1, independently
of a, the word length, or whether that companion word is native.

Starting instead at -7, the three displayed source prefixes have
constant endpoints

    EOOO(-7)=-151/16,
    OOO(-7)=-85/4,
    OEEOOOO(-7)=-275/32.

All intermediate constants are below -1 and these endpoints are at most
-7. The two three-letter blocks act by

    OEO(b)=(9b+7)/8,
    OOE(b)=(9b+5)/8.

Each preserves b<=-7. Inside OEO, the constants after the first two
letters are at most -10 and -5. Inside OOE they are at most -10 and
-29/2. Hence every prefix of every constructed word has constant
strictly below -1. Equality with an affine companion word having initial
constant -1 is impossible, since equal affine functions have equal
constant terms. This proof includes all c in P_c=3^c Z-1 and all clocks
simultaneously. It does not use a finite search bound.

## Realization and dimension

For each length k, the native parity words of length k are in bijection
with residues x modulo 2^k. To see this inductively, take a compatible
class x=x0+2^k t. Its k-step image is b+3^q t, with q the prefix's odd
count. Since 3^q is odd, t=0 or 1 selects the next parity uniquely.
Consequently two 2-adic starts have the same first k parity letters if
and only if they agree modulo 2^k. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Nested classes give every infinite
parity sequence, and this correspondence preserves the 2-adic metric.

The first required source residues are compatible with odd Z:

- For s=0, the source is even, as the EOOO prefix requires.
- For s=1, 2Z-7 is 3 modulo 4, so its first two letters are OO.
- For s=2, 4Z-7 is 5 modulo 8, so its first three letters are OEE.

The remaining prefix bits are free. Thereafter every block can be OEO
or OOE independently. This constructs a nonempty compact set of odd Z.
If the prefix has length p, its N-block cylinders have source length
p+3N and Z length p+3N-s. There are exactly 2^N disjoint such
cylinders, each of diameter 2^(-(p+3N-s)). For any exponent d>1/3,
their total d-th power diameter tends to zero, giving the upper bound.

Give the two choices of each block probability 1/2. A cylinder that fixes
k source bits fixes at least floor((k-p)/3) entire blocks, and thus has
probability at most 2^(-floor((k-p)/3)). After the fixed change of scale
from x to Z, this is at most a constant times its diameter to power 1/3.
For any cylinder cover of the constructed set, summing this inequality
shows that the sum of the 1/3 powers of the diameters is bounded below
by a positive constant. Arbitrary sufficiently small covers may be
replaced by 2-adic cylinders of the same diameter. This proves the
lower bound, and hence dimension exactly 1/3.

## Scope

An affine identity on a nonempty residue cylinder is an identity of its
two rational coefficients. It cannot hold at a point of this set with
the stated source prefix, by the constant-term separation. Two different
affine maps can nevertheless take the same value at a single Z; no
absence of such literal coincidences is asserted.

The set is an infinite adic construction. Each of its finite cylinders
has positive integer representatives. Neither that fact nor its positive
dimension implies that its infinite intersection contains a positive
integer. No conclusion about a nonterminating positive Collatz orbit or
original-source residual mass follows.
