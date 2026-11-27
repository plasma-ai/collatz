---
name: theory/models_computation/source_elimination/L5496_changed_companion_exits/_proof
desc: "Exact changed-companion prefixes, two unbounded merger languages, actual exponent guards and a uniform early-rank bound."
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:20:00Z
---

# theory/models_computation/source_elimination/L5496_changed_companion_exits/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5496_changed_companion_exits/_index|L5496]]. No independent verification or whole-target conclusion is asserted.

Keep the actual L5493 original, its n,R,B,A, and its unchanged atom 4/R^2.
Write Y=3^A. On A=187 mod256, source S=Y-7 and old companion kappa_0=Y-1
follow the words

    W = EEOEEOEEO,       V = EOEEOOEOO

to Z=(27Y+199)/512 and P=9Z-1. Their clocks from n and m_A are B+64
and 10. Let

    q = floor((v2(5Z-1)-1)/3),
    z = 1/5 + (3/8)^q (Z-1/5).

The source word OEE and old companion word EEO repeat q times; all source
endpoints are odd. At z the remaining valuation v2(5z-1) is 1,2, or 3.
Stop whenever the original rank has paid; otherwise retain this same
original at every subsequent interface.

Choose instead the initial companion

    m_+ = m_(A+4) = 2*3^(A+3)-1,
    rho(m_+) = 2^(A+4) < 2^B < rho(p) < R.

The inequality uses B>21, true on the entire original progression. This
can be selected directly from the old terminal p. It is not asserted to
decrease the rank of m_A. After the first O of m_+, its value is
kappa_4=81Y-1. The following prefixes reach K=c_q z+b_q:

| q | Word from kappa_4 | c_q | b_q |
| --- | --- | --- | --- |
| 0 | EOEEEEE | 36 | -14 |
| 1 | EOEEEEEEOO | 108 | -28 |
| 2 | EOEEEEEEOOEEE | 36 | -8 |
| q>=3 | EOEEEEEEOOEEEEEO (OEE)^(q-3) | 36 | -7 |

Each word has length 3q+7. Thus z and K have original clocks B+64+3q
and 3q+8 from n,m_+. The four base affine identities follow by direct
composition. Their words are native on the corresponding source return
guards: v2(5Z-1)>=3q+1 fixes Y modulo 2^(3q+10), enough for the prefix.
The q=0 base uses the retained A=187 mod256 entry guard.

For q>=3 the universal induction is particularly simple. If the next
source return is native with odd z'=(3z+1)/8, then

    36z-7 --O--> 54z-10 --E--> 27z-5 --E--> (27z-5)/2
              = 36z'-7.

For odd z all displayed companion letters are native. This proves the
unbounded q case from the q=3 base. It is not extrapolation of a census.

### The complete fractional exit is repaired to an odd protected checkpoint

Suppose v2(5z-1)=2. The source has native OE to the odd
U=(3z+1)/4. Continuing the changed companion gives:

| q | Extra word from K | New odd companion value |
| --- | --- | --- |
| 0 | E | 24U-13 |
| 1 | EEEE | 9U-4 |
| 2 | EE | 12U-5 |
| q>=3 | OEE | 18U-7 |

Every value is >=U for every positive odd U. Substitution z=(4U-1)/3
gives the initial forms 48U-26, 144U-64, 48U-20, and 48U-19;
the displayed divisions and odd step prove both the formulas and all
native parities. The source clock is B+66+3q. The new companion clocks
are 9,15,16, or 3q+11, respectively.

The old exit had companion (3U-1)/2^r, r=v2(3U-1), and could lose
domination. The new table holds for EVERY such r; it removes that
denominator from this interface. It does not discard r from the original
history, prove permanent domination, or close the successor states.

### A counterexample to permanent domination after this repair

For q>=3, advance the new companion 18U-7 by one O, obtaining
27U-10 at the same normalized clock as U. On U=-1 mod1024, nine further
letters are

    source OOOOOOOOO,
    companion OOEOOOEEE.

Their odd endpoints are

    source    (19683U+19171)/512,
    companion (6561U-2143)/512.

The source is larger for every positive U. The local witness U=66559
gives 2558789 versus 852913. Its actual ternary guard U=1 mod3 also
holds. Any fixed q>=3 has actual original lifts of this binary guard,
and sufficiently large lifts retain all original ranks above R through
this finite prefix, by the rank argument below. Thus the failure is not
merely a rational or negative-source example.

This refutes a permanent same-clock domination invariant. It does not
exclude a later protected checkpoint or another companion. The old
companion provides the following concrete repair on part of this very
long-odd-run guard.

### All denominator valuations compress to three simultaneous values

For q>=3 retain BOTH companions. Write the actual old denominator as

    3U-1=2^r C,       r>=1,       C positive odd.

The original valuation-two exit also gives U=1 mod3, hence
C=2^(1-r) mod9. The same original supplies these conditions; C is not
chosen independently or assigned a new mass. The changed companion at
this interface is

    18U-7 = 3*2^(r+1)*C-1.

It has r+1 native odd letters, reaching 3^(r+2)C-1. The old companion
9z-1 has r+2 native even letters, reaching C. Meanwhile the source from
U follows exactly r letters:

| r | Source word from U | Source endpoint |
| --- | --- | --- |
| 2d+1, d>=0 | O (OE)^d | 3^d C+1 |
| 2d, d>=1 | O (OE)^(d-1) O | 3^d C+2 |

Indeed its first O gives 1+2^(r-1)C. An OE block reduces the binary
exponent by two and multiplies the coefficient by three; the final
letter or pair in the table gives the displayed endpoint. Every letter
is native, including the r=1 and r=2 boundaries.

All three endpoints have the SAME normalized clock. Their original
source clock is B+66+3q+r; both original companions have clock
12+3q+r from m_A and m_(A+4). The source is strictly between C and
3^(r+2)C-1. Odd r gives an even source endpoint; it must not be
silently normalized without also advancing its actual clock.

This is a complete symbolic successor of the troublesome denominator
tail, not a proof that a value between two terminating orbits terminates.
That implication is not assumed. Under H(R), both flanking values
terminate because their ORIGINAL companions are eligible. The next
constructive question is whether this exact three-value family has
mergers or returns preserving those original clocks and threshold.
Its first test passes for every r symbolically and for the 227 native
instances in `evidence/util/fractional_three_values.py`. The r=2 long-odd-run terminal
below is one already successful branch of that same state.

## Same-companion terminal through the fractional exit

Retain the old exponent-A companion, and assume the valuation-two exit.
Suppose

    U+1=2^h w,       h>=3,       w odd,
    w = 5*3^h mod8.

Then r=v2(3U-1)=2, so the old P=9z-1 follows EEEE to

    C=(3U-1)/4.

The source has h native odd letters, reaching 3^h w-1. Meanwhile
C+1=3*2^(h-2)w, so C has h-2 native odd letters, reaching
3^(h-1)w-1. The latter is 2 mod4 under the stated guard. The source
then follows EE and the companion follows EO to the same odd integer

    (3^h w-1)/4.

The complete words from S=Y-7 and kappa_0=Y-1 are

    W (OEE)^q OE O^h EE,
    V (EEO)^q EEEE O^(h-2) EO.

Both have length L=13+3q+h. Original clocks from n and m_A are
B+68+3q+h and 14+3q+h. This works for every q>=0 and h>=3 on its
stated guard. The original labels, clocks and unchanged rank threshold
are retained throughout. It is a terminal sublanguage of a previously
unclosed fractional exit, not a claim that every exit terminates.

The complementary endpoint residues are still unresolved. In particular
an even end value with the wrong residue cannot be declared absorbed.
The condition w mod8 includes the odd endpoint required by the early-rank
argument. Positivity makes h finite for each actual U.

## A second two-parameter early merger, using the changed companion

Take q>=3 and the valuation-one exit. Put U=(3z+1)/2, odd. Source O
and changed-companion OEE reach U and 9U-7, at equal normalized clocks
from S and kappa_4. The identity

    U --OE--> U'=(3U+1)/4,
    9U-7 --EO--> 9U'-7

is native with odd endpoints whenever U=1 mod8. More generally a maximal
block with odd endpoints is governed by v2(U-1), with its endpoint
qualification retained. Fix the following terminal subguard:

    U-1=4^k*3^(-k)*(V1-1),       V1=67 mod1024,       k>=0.

Equivalently v2(U-1)=2k+1 and after k OE returns the source is V1.
All k intermediate endpoints are odd. The source value strictly decreases
on these returns because U>1.

At V1, the source and companion words

    OOEEEOOEE,       EEOEEEEEO

meet at the odd value (81V1+205)/512. The complete normalized words are

    W (OEE)^q O (OE)^k OOEEEOOEE,
    [EOEEEEEEOOEEEEEO (OEE)^(q-3)] OEE (EO)^k EEOEEEEEO.

Both have length L=3q+2k+19. Original clocks from n and m_+ are
B+74+3q+2k and 20+3q+2k.

For q=3,k=0, one exact driver guard is

    Y=251390267 mod2^29,
    A=22652859 mod134217728,
    j=20229503 mod33554432

in the actual original progression. The new normalized identity first
appears by clock 28; the exponent-A companion has no affine identity
with the source at any clock through 28 on this cylinder. This is an
early changed-meeting certificate, not just a positive coincidence after
ordinary rank payment. Other clocks or isolated equalities with the old
companion are not excluded.

## Actual original guards and early rank: universal scope

The above guards concern the SAME original Y=3^A, not a sequence of
surrogate sources. For fixed q,h or q,k, source word maps have odd
numerator coefficient over a power-of-two denominator. Prescribing
U+1=2^h w with the stated w mod8, or prescribing V1=67 mod1024,
therefore determines one driver residue modulo 2^(L+1). Substitution
backward gives Y=11 mod16 and the actual A=187 mod256 entry, with
v2(5Z-1)=3q+2 or 3q+1, respectively. Every intermediate guard is native.

The elementary power-of-three lift gives the unique A class modulo
2^(L-1) in the A=3 mod4 coset. The original progression

    A=3431988929960215+12353467925678940*j

has step of exact two-adic valuation 2, so it meets each such class in
infinitely many nonnegative j. The checker constructs the corresponding
j congruence using a modular inverse; it never substitutes a small local
A for an actual original. The rank guard on m_A or m_(A+4) is against
the original R and holds on these lifts.

For a uniform early-merger assertion, retain the explicit sufficient
height guard

    B >= 72*(L+1).

Here L is the complete source suffix length from S, as defined separately
for the two languages. This condition is attained by infinitely many
actual originals for every fixed parameter pair. Inputs below it are not
silently discarded: there are finitely many B for each fixed pair, and
they remain unresolved unless checked separately. The changed-companion
adapter and the literal merger identities themselves do not need this
extra height guard.

Proof of early rank. At a length-t prefix from S, write its value as

    (3^o Y+c)/2^t.

Whenever that value is odd, c+2^t is nonzero. The odd checkpoints before
the end of W have constants -3,15,237 after adding their denominators;
at the end of W the constant is 711. Afterwards c is positive and
remains positive under every letter. Also |c+2^t|<=8*3^t, whence
v3(c+2^t)<=t+1. The height guard ensures A>t+1 and Y>14*3^L.
Consequently the actual ternary valuation is that of c+2^t and

    rho(prefix) >= Y / 6^(L+1).

The original formula gives

    R < 2^(B+55)/3^32,
    Y/R > (3^35/2^55)*(9/8)^(B/3) > 2^(B/18),

using 3^35>2^55 and (9/8)^6>2. With B>=72(L+1), this exceeds
16^(L+1), so every such rank is strictly greater than R. Every even
prefix shares its rank with a subsequent odd prefix within the retained
word, since the final meeting is odd. L5493 already supplies nonpayment
through S. Thus both complete merger languages are early on this explicit
guard. This argument also validates the sufficiently large actual lifts
of the finite domination counterexample above, using its length in place
of L.

## Original mass and controls

Every reassignment retains the same original atom 4/R^2. A merger to an
eligible companion is not itself absorption; only literal absorption
contributes signed terminal flux. The complete 3x-1 cycles through5 and17
and5x+1 cycles through13 and17 retain positive mass. At the original
packet entry n=3 mod4, both control maps have an even first image,
whereas this plus-three construction requires OO. No formal identity is
used without its native parity and ternary guards.
