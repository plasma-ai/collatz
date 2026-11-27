---
name: research/g0_cycles/integral_return_folding/global_folds
desc: "Whole-word target recognition, a complete single-transposition fold on U,V backgrounds, and a rational obstruction to height-only descent."
tags: []
sources: []
created: 2026-10-27T13:56:00Z
updated: 2026-10-27T15:17:26Z
---

# research/g0_cycles/integral_return_folding/global_folds

Write N(w), D(w)=2^A-3^K and f_w as in
[[theory/g0_cycles/L2441_standard_pair_literal_descent/_index|the
standard-pair literal fold]]. An admissible affine map has coefficients
in Z[1/6]. The arguments here are author-recorded, not independently
reviewed. They support the [whole-source sketch](_index.md); none
supplies all-source coverage or proves L526.

## Exact whole-word recognition

For H(x)=ux+v and a positive word w with D(w) nonzero, H maps its
rational cycle point to that of a positive word t with the same
presented K,A exactly when

    u N(w)+v D(w)=N(t).                              (1)

The target is unique. To recognize its numerator M, repeatedly take
v2(M-3^(k-1)) as the next exponent and replace M by
(M-3^(k-1))/2^a, for k=K,...,2. All differences and exponents must be
positive. At k=1 the remaining numerator must be one, and the unused
exponent sum must be positive; it supplies the last exponent.

Equation (1) is precisely the constant coefficient of H f_w=f_t H;
the slopes already agree. For an ordinary source the conductor
argument of L2441 makes the entire target ordinary. No requirement
that H close separately at every preselected intermediate boundary
is necessary. Thus the [finite phase-pool failures](selection.md)
retain their specified scope; they do not refute a whole-word fold
chosen using the complete source.

Let g=gcd(N(w),D(w)). There exist admissible u,v satisfying (1) if
and only if g divides N(t). Necessity uses gcd(g,6)=1; sufficiency
is Bezout's identity over the integers. If a positive slope is desired,
adding a suitable multiple of D(w)/g to u and subtracting the same
multiple of N(w)/g from v makes it positive. This criterion is a test,
not an ordinary-source construction: when the source is ordinary,
g=D(w) and the target condition is itself ordinary closure.

## Limits of a common looping state

For two source blocks W,V and same-total targets T,S, write
delta(W,V)=N(W)D(V)-N(V)D(W). If one map H(x)=ux+v intertwines
both pairs, direct substitution into (1) gives

    delta(T,S)=u delta(W,V).

For nonzero u in Z[1/6] and nonzero determinants, the part of the
integer source determinant prime to six divides the corresponding
target part. This single-state operation cannot reduce that index to
one. The assertion does not cover arbitrary residue-dependent folds.

If D(W)<0<D(V) and the source determinant is positive, positive
literal targets give

    u=(N(T)D(V)+N(S)|D(W)|)/delta(W,V).

The positive target numerators of each fixed length and sum form a
finite set. Their minima and maxima therefore give positive finite
bounds u_min<=u<=u_max for every state required to loop on both
source blocks. A bridge with source totals k,a and target totals k',a'
changes the slope by the factor 3^(k'-k)2^(a-a'). Consequently every
partial product of bridge factors between such looping states is
between u_min/u_max and u_max/u_min. This controls accumulated charge
only while both loops are required at every intermediate state.
Global recognition (1) and source-dependent states lie outside that
restriction; it is not an obstruction to all literal folds.

## Every single transposition on a U,V background

Put U=(1,2,1,2,2), V=(1,2,1,2,1,2,2). Suppose one primitive ordinary
source turn is obtained from a nonempty cyclic word over U,V by one
swap of two adjacent unequal letters, including a swap across the
cyclic junction. It has an admissible literal target of the same
presented K,A and strictly fewer exits. Therefore it cannot be a
least-exit countercycle.

Here is a finite construction with a coverage argument for arbitrary
background length. Simultaneously remove the common first letter
of U,V and append it, or remove the common last letter and prepend
it. There are eleven resulting conjugate pairs, with boundary shifts
from -6 through 4. Each elementary step is a common rotation of every
cyclic word over the pair, even when adjacent blocks have different
lengths. Their determinants are units away from two and three.

With at least two blocks, let B be the block containing the first
swapped letter and C the following block. There are four ordered
choices (B,C), and twenty unequal adjacent positions altogether,
counting the final position of B. The retained exact data at
`evidence/assets/single_transposition_rows.json` gives one row for each
of these twenty cases. A row specifies a common boundary shift, a
contiguous interval of complete conjugated blocks containing both
swapped letters, an admissible map H, and its positive literal target.
The checker verifies all of the following from the words and coefficients:

- Every common conjugation is legal, and the chosen interval has the
  displayed background factor before the swap.
- H intertwines both conjugate background blocks with positive target
  words of unchanged separate length and exponent sum.
- H intertwines the entire mutated interval with its displayed target,
  which has strictly fewer exits.

The two background blocks are binary, so no positive target with the
same separate totals can have more exits: a positive word always has
at most A-K exponents above one. Outside the chosen interval, all
source letters still form the same conjugate background blocks. Apply
H to those blocks and the displayed special row to the interval.
Composition around one source turn gives a complete literal target
and a strict total exit saving. L2441's conductor argument proves
ordinary integrality, and A<2K excludes the trivial target.

For example, the U,U case with its first pair swapped has special row

    (2,1,1,2,2,1,2,1,2,2) -> (1,1,1,5,1,2,1,2,1,1),
    H(x)=2x-3.

The other nineteen rows are equally explicit. Their exhaustive coverage
is checked against the four ordered block pairs and every unequal
position, rather than against sampled cycles.

For a single U block, each unequal cyclic swap has numerator coprime
to D(U)=13. Bezout therefore gives a map to (1,1,1,1,4), with one
exit. A single V block has negative conductor and cannot be a positive
source. This closes the short presentations without repeating a source
turn to manufacture a rank saving.

This theorem permits arbitrary background length and spread, but only
one transposition. Several separated defects can require different
maps; no common-map or phase-compatibility supplier is inferred.

## Limits of the general one-defect proposal

The stronger statement that the same standard pair or its immediate
parent always supplies a descending map after one transposition is
false, even when all conjugates and all source rotations are allowed.
Take P=(1,2), Q=(1,2,2), the standard pair (P,Q), and its parent (P,(2)).
Swap positions two and three, numbered from zero, in P^3 Q^3. The word is

    (1,2,2,1,1,2,1,2,2,1,2,2,1,2,2),
    K=15, A=24, gcd(N,D)=1.

Enumerating all positive target words of the separate block totals
for every rotation of these two pairs and the root pair gives 43
admissible maps. None descends this word at any cyclic phase. This is
a complete finite-pool failure, not absence of every admissible map;
gcd(N,D)=1 supplies a map of some size by (1).

There is an ordinary repair outside that pool.
[[theory/g0_cycles/L2442_one_defect_two_run_exclusion/_index|The
terminal-modulus exclusion]] rules out every cyclic source
P^i (2,1) P^(r-i-1) Q^s, with arbitrary r,s>=1 and 0<=i<r.
It combines the literal terminal Q congruence with a proved comparison
to the same source's minimum. The
[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_index|complete
inverse-run extension]] excludes at most sixty-four interspersed Q runs
with the same single defect and unrestricted run lengths. Unboundedly
many runs and many defects still need another construction.

## Arbitrarily high rational minima do not supply descent

An absolute minimum-height filter cannot replace ordinary integrality.
There are primitive positive rational words with two exits, arbitrarily
large minimum, and no admissible one-exit target of the same K,A.

Choose K=3 modulo eleven and A=2 modulo eleven with
Lambda=A log2-K log3 positive and tending to zero. Such pairs exist
with K tending to infinity: set K=11n+3 and use the density of the
irrational rotation n log_2(3) to choose A in its specified residue
class just above K log_2(3). Put b=A-K-9 and take

    w=(10,1^(K-2),b+1).                             (2)

For sufficiently large pairs b>9, so the two exceptional letters
differ and the cyclic word is primitive. Its denominator Delta and
numerator N obey

    Delta=2^A-3^K,
    N=3^K-2^(K+9)+2(2^9-1)3^(K-1).

Modulo 23, two and three both have order eleven, and 3=2^8.
The prescribed residues give Delta=0 and N=0 modulo 23. However
the numerator of (1^(K-1),A-K+1) is
3^K-2^K=19 modulo 23. Its rotations also have nonzero numerator
modulo 23, since rotation multiplies a numerator modulo Delta by a
unit made of two and three. Thus gcd(N,Delta) does not divide any
one-exit numerator. Criterion (1) rejects every admissible one-exit
fold with these same totals.

To see that the minimum diverges, the two blocks in (2) have maps
R_j(x+1)-2^(-q_j), where
R_1=3/1024, q_1=9, R_2=exp(-Lambda)/R_1 and q_2=b.
Solving the two boundary equations divides positive expressions,
with positive limiting numerators, by 1-exp(-Lambda). Both boundary
values tend to infinity. The intervening exponent-one run increases,
so these two values include the minimum. This is an unbounded-height
counterfamily, not just one small rational cycle.

An exact finite witness is

    K=79335, A=125743, w=(10,1^79333,46400).

Its two post-exit boundary values exceed 65537; their minimum is
between 273138 and 273139. Exact integer comparisons and the
modulo-23 obstruction are reconstructed by the checker. This source
also satisfies the all-cycle minimum upper bound and the lower
spread restriction as real inequalities. It remains nonintegral.
The long run of ones fails a necessary ordinary landing condition:
its initial value plus one is smaller than 2^79334, whereas an ordinary
landing with exactly 79333 subsequent exponent-one steps must have
that positive power of two dividing its value plus one.

The counterfamily rejects a height-only descending supplier. It does
not reject L2442's common-source integer congruence, the simultaneous
inverse cells, or a supplier using all ordinary landing quotients.
The exact source-specific coupling of those data remains open.

## Replay and standing

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/global_folds.py
```

The checker reconstructs the twenty source cases and all incident rows,
the complete 43-map failure, the large rational witness and comparison
cycles. The density argument and unbounded construction are mathematical
proofs in this page. These results do not constrain the H19 nesting,
the normalized alias, or arbitrary finite unclosed ordinary continuations.
