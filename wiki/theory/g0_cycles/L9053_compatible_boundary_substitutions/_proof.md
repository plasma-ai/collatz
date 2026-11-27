---
name: theory/g0_cycles/L9053_compatible_boundary_substitutions/_proof
desc: "Explicit neutral and strict cores, telescoping count charges and the original primitive rank."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9053_compatible_boundary_substitutions/_proof

***

For a positive word Z, let k=|Z|, a=sum(Z),
N(Z)=sum_j 3^(k-1-j)2^(sum_(i<j)Z_i), D(Z)=2^a-3^k,
and T_Z(x)=(3^k x+N(Z))/2^a. Concatenation has
T_(UV)=T_V composed with T_U. A string in a table denotes its
individual positive exponent letters.

## Six compatible one-run lengths

Put b(x)=1+(121/81)(x-1). The cores are

| r | X_r |
| --- | --- |
| 1 | 12141 |
| 2 | 113131 |
| 3 | 1111511 |
| 4 | 11131311 |
| 5 | 111214111 |
| 6 | 1112222111 |

Each has length r+4, exponent sum r+8 and

    N(X_r)-D(X_r)=242(3^r-2^r).

These finite integer equalities prove both coefficients of
T_(X_r) b=b T_(1^r 2^4). Since b commutes with f_2(x)=(3x+1)/4,
appending n-4 twos proves the block identity for every n>=4.
Composition around a complete source gives

    81 N(t)=121 N(w)-40 D.

The first five cores are nonbinary. The sixth is a binary rotation
of 1^6 2^4 and has the same block charge as its source. It may occur
anywhere; it does not erase a strict saving supplied by another core.
An all-length-six source is not asserted to descend by this substitution.

The same fixed map fails at r=7 for an exact count reason. Starting at
b(f_1^(-7)(1)), its forced first return to one is1112853121114,
with K=13,A=31. Matching the source length would require n=6
and A=19, a deficit of twelve divisions. Every continuation from one
appends twos, preserving this deficit. This is a failure of this fixed
map, not a failure of other maps on length-seven or mixed sources.

## Two compatible boundary states

Put p=614269 and b_i(x)=1+(2^i p/3^12)(x-1), i in {0,1}.
For each row, the source block has r ones and at least h twos.
Its target is X followed by n-h twos, and its state changes i to j.

| r | i | j | h | X |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 17 | 152123111212111234 |
| 1 | 1 | 1 | 17 | 432123111212111234 |
| 2 | 0 | 0 | 14 | 1114122151131114 |
| 2 | 1 | 0 | 14 | 3122122151131114 |
| 3 | 0 | 1 | 16 | 1141313112111121234 |
| 3 | 1 | 1 | 16 | 3221313112111121234 |
| 4 | 0 | 0 | 14 | 112313112211241114 |
| 7 | 0 | 0 | 14 | 112111312141112213114 |
| 11 | 0 | 0 | 12 | 11211111112121222131151 |
| 13 | 0 | 0 | 14 | 112111111113113122112213114 |

The finite certificates are

    |X|=r+h,   sum(X)=r+2h+i-j,
    T_X b_i=b_j T_(1^r 2^h).

Both affine coefficients are checked by the displayed numerator formula.
There is also an edge i=j=0, h=14, for every r>=14, with

    W=112111111112,
    V=2113122112213114,
    X=W 1^(r-14) V.

For a(x)=(p/2^14)(x+1)-1, direct coefficients give
T_W b_0=a and T_V a=b_0 T_(1^14 2^14).
The map a commutes with f_1, proving the unbounded edge.
Every b_i commutes with f_2, proving every tail extension.

An edge changes the exponent sum by i-j and keeps the length.
The changes telescope on a closed path, so the complete K,A agree.
Composition gives the stated full numerator identity at the initial state.
Every core is nonbinary. The destination is determined by r alone:
r=1,3 end at one, and all other permitted r end at zero.
Consequently a closed parse of a repeated source also closes on its
primitive block period. One never repeats a source merely to close the
state path; apply the construction on its root and then repeat its target.

## Complete gcd, ordinary input and rank

In either construction write q N(t)=a N(w)+(q-a)D, where q is a
power of three. Since D is coprime to six, reduction modulo D gives

    gcd(N(t),D)=G gcd(p,D/G).

This is not unconditional rational exact-gcd preservation. If the
entire source is ordinary, G=D and the target is ordinary. Its
numerator is positive because it is a positive word, and D>0.
At every rotation, 2^e N_next=3N+D transfers divisibility by D;
each quotient is a positive odd integer. Thus the literal exponents
are the exact valuations of one closed positive integer orbit.
For a source containing a one, A<2K; the target therefore cannot
be a presentation of the positive unit cycle, whose exponent word is2.

On a binary source b=A-K. On a same-count positive target,
sum(e-1)=A-K, and a letter at least three makes the count of letters
above one strictly smaller. On a primitive source, either the target
is primitive and its block count falls, or its shorter root lowers
A-K. This proves strict primitive-rank descent on precisely the
strict languages specified. The maps alone exclude no source without
the complete ordinary divisor and the globally least-rank argument.

The positive unit-three map supplies the anchors -1 and1 and the
coefficient identities. The latter fail when the multiplier is replaced
by five. Native 3x-1 cycles through1,5,17, their negative 3x+1
reflections, 5x+1 through13,17, and the positive unit cycle are
retained by the evidence. The all-two boundary22 is not a source
in either language.
