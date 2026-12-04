---
name: theory/models_computation/L8423_source_carry_maximum_return/_proof
desc: "Two actual incoming source blocks pay a denominator of 729 for a complete maximum-descending return with chart (721x-296)/729."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/models_computation/L8423_source_carry_maximum_return/_proof

Use T(x)=x/2 on even integers and (3x+1)/2 on odd integers.
A word records the branch before each shortcut step. Its affine map is
(A*x+C)/D, where D=2^p and A=3^k for length p and odd count k.
Reading a one replaces (A,C) by (3A,3C+D); either letter doubles D.

For a positive ordinary closed source, multiplying its step ratios gives
2^p=product over odd rows x of (3+1/x). If it is nonterminal, all its
odd rows exceed one, hence 2^p<4^k and 2k-p>0. Every construction below
preserves total p and k, including repeated source traversals. It also
preserves the literal offset +1. Once the complete physical output closes,
its positive carry and 2^p>3^k make its fixed point positive. The preserved
strict excess excludes every repetition of the terminal two-cycle. Equal
total type need not mean equal primitive period.

## Carry selection and the complete cyclic guard

Take the native negative phase -37 and source blocks

    N=11011100011,     P=011100011.

Their affine triples (A,C,D), with map (A*x+C)/D, are

    N: (2187,5143,2048),    P: (243,982,512).

The first candidate F=(134x-37)/135 replaces P by 101100011 and N
by N. Its denominator contains five. If there are n native blocks and
m return blocks, the complete determinant is

    2^(11n+9m) - 3^(7n+5m).

It is divisible by five exactly when n+m is even. The cyclic coprimality
argument therefore pays the prime-five guard for an odd block count but
does not pay it in general. No even-block ordinary counterexample is
asserted; that part of the proposed guard proof is simply missing.

The source carry at the negative reference is

    B_P = C_P + (A_P-D_P)*(-37) = 10935 = 5*3^7.

Selecting a different literal output word with carry 862 cancels the five:

    U=011010101,             (A_U,C_U,D_U)=(243,862,512),
    F(x)=(721x-296)/729 = -37+(721/729)*(x+37).

The exact identities T_N F=F T_N and T_U F=F T_P follow from these
triples. The slope content 721=7*103 is fixed throughout the assembly.
This choice used the source-block carry and generated output words, not
an assumed smaller positive cycle.

Every cyclic N/P source pays 729 on its own rows. Write z=x+37. For
each source block,

    z_next=(A*z+B)/D,
    B_N=0,  B_P=15*729.

Each A is divisible by 3^5 and each D is a power of two. Across the
actual two preceding blocks, the coefficient is divisible by 3^10 and
every additive term by 729. Hence every boundary has x=-37 mod 729,
including the cyclic first boundary. Combining this with its source word
gives the complete physical guards

    N: 1492955 mod 1492992;
    P: 101294 mod 373248.

At either representative the specified output word is physical; a full
modulus increases F(x) by 721*2^length. Equivalently, integrality of F
at both endpoints and the affine word identity force the unique output
parity residue. No independent source lift is introduced.

For N, every output row is 721/729 times its source row plus 8/729
times the corresponding negative native phase. It is strictly smaller.
For P, its ordinary input t is even and at least two. Put y=F(t)>0.
The output word is 011 followed by three copies of 01. After 011 the
output is z=(9y+10)/8>2. Each following 01 replaces z by (3z+2)/4,
decreasing it toward two, and its intervening division is smaller still.
Thus this z is the largest output row. The actual source row after its
first four letters 0111 is (27t+38)/16, and

    (27t+38)/16 - (9F(t)+10)/8
      = (6705t+18450)/11664 > 0.

All output rows are below the source maximum. The complete identities
close the output, and the excess is 3n+m>0, excluding terminal output.
Thus a least-maximum nonterminal unit source cannot have this cyclic
decomposition. Arbitrary-source decomposition remains open.
## Controls and standing

This is an author-recorded conditional proof, tier 0. No independent
verification or universal source-selection theorem is asserted. The
construction needs a complete cyclic decomposition, not isolated residue
representatives. Rational calibrations use their original reduced
denominators; clearing them changes the offset and proves no unit integrality.
At offset -1 the native negative template becomes a positive fixed
template, so the strict unit height argument does not exclude its cycles
through 5 and 17. At multiplier five the native chart commutation fails;
the cycles through 13 and 17 remain. Terminal repeats have excess zero.
The rational cycles 19/5 and 5/7 remain controls.
