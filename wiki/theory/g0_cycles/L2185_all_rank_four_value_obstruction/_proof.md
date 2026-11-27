---
name: theory/g0_cycles/L2185_all_rank_four_value_obstruction/_proof
desc: >-
  Complete integer-key and smooth-modulus coverage for the retained
  all-rank obstruction, with signed small-arity and six-value checks.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2185_all_rank_four_value_obstruction/_proof

***

## Exact input and reconstruction

The exponent list is the JSON array at
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`.
It has K=15601 and E=24727. Set D=2^E-3^K. To reconstruct its first
numerator, start B=S=0 and for each exponent e replace

    B <- 3B+2^S,       S <- S+e.

Set N_0=B and successively compute N_(i+1)=(3N_i+D)/2^e_i.
The executable verifies D>0, every exact division and cyclic closure,
all numerators odd and prime to three, min N_i=N_0>D, and K distinct
states. Hence the word is primitive. The reduced denominator
q=D/gcd(D,N_0) has 24712 bits. These are exact integer checks.

Since D is prime to six, for every nonzero integer X,
core(X/D)=core(X)/D. Write smooth(X)=2^v_2(X)3^v_3(X).
A detector is exactly core(X)<D. The following partition covers every
X=N_i+N_j-N_k-N_l, with repeated indices allowed.

## Balanced four-value coverage

Fix T=2^50. If smooth(X)<=T, a detector satisfies |X|<DT. Put
h_i=floor(N_i/(DT)). A normalized pair sum lies in
[h_i+h_j,h_i+h_j+2), so two such sums less than one apart have integer
keys at most two apart. The real leg sorts every pair key h_i+h_j and
checks every pair of pairs with that key separation, except the two
explicitly covered omissions below. Its array bounds are checked before
any possible unsigned overflow. No floating arithmetic is used.

1. If a comparison shares an index, it reduces to N_i-N_j. A separate
   exact pair check covers both |N_i-N_j|<DT and the large-smooth-part
   case below. Whole blocks with a common index can therefore be omitted.
2. Pairs whose two entries are below DT are omitted from the large sort.
   Their pair sum is below 2DT. Any partner pair within DT then has
   both entries below 3DT. The low screen on all 113 entries below 8DT
   covers every such comparison, including omitted-omitted ones.

The low screen sorts exact pair numerators. In each residue class
modulo M=2^s3^t it checks adjacent distinct sums. If a detector's smooth
part Q is at most the real pair-sum span R, the modulus Q is inspected.
If Q>R, multiplying its factors one at a time produces a divisor M
with R<M<=3R. A pair with that residue and separation at most R is a
detector; adjacent distinct sums in its class have no larger separation.
The implementation takes an integer span strictly larger than R and
checks every smooth modulus up to three times that span. Equal sums are
retained as zeros, not as nonzero detections. There are 1008 such levels.

If smooth(X)>T, it is divisible by at least one of the 33 moduli

    M_t=2^s(t) 3^t>T,

where s(t) is the smallest nonnegative suitable exponent; stop at the
first t with s(t)=0. Indeed choose t=v_3(X) if this precedes the stopping
value, and otherwise choose the stopping value. Minimality makes the
required dyadic exponent no larger than v_2(X). For every M_t the
residue leg sorts all pair residues modulo the composite M_t, reconstructs
every colliding group, and checks all pairs in that group with full exact
valuations. There is no candidate cap or valuation cutoff.

The complete replay finds no detector: 109124 non-shared real-key
candidates and 79680 residue-leg comparisons are checked. The real leg,
residue leg and low screen also agree with exhaustive comparison on
16 small instances, comprising word-cycles and arbitrary rational sets;
the real/residue union matches all 106502 detections. These comparisons
validate the implementation against a different enumeration; the coverage
argument above explains why the finite full run is exhaustive.

## Signed arity at most three

Every N_i is odd and prime to three, with N_i>D, so individual values
have core greater than one. Pair differences are covered above. For
positive pair sums, split again at T=2^50. Small smooth part forces a
positive sum below DT, exhaustively tested among the low entries. Large
smooth part is covered by the same 33 minimal moduli, grouping each
numerator against its negative residue. Repeated entries are included.

A signed sum of three odd numerators is odd, so only its 3-valuation
can lower its core. Split at T_3=3^28. For smooth part below T_3,
|N_i+N_j-N_k|<DT_3. The integer floor key of N_k/(DT_3) is then
between h_i+h_j-1 and h_i+h_j+2; every candidate is tested exactly.
Cancellation of a repeated positive and negative index leaves one
already checked value. Positive three-sums below DT_3 are enumerated
directly. For smooth part at least T_3, a single residue test modulo
T_3 covers both signs for the third value and all repetitions. Global
negation covers the remaining sign choices. No detector occurs among
587658 candidate evaluations in these pair-sum/triple legs.

## The arity repair and controls

The exact integer numerator

    X=N_15600+N_25+N_20-N_0-N_11-N_29

satisfies 1352D<10^6 core(X)<1353D. Sorting the actual values places all
six indices among the forty least ranks. The literal rows also give

    32y_0+2y_26+4y_21-2y_1-2y_12-2y_30=3X/D.

This is a six-state detector on the first 44 orbit states, with coefficient
mass 44. It is not a signed tuple of arity six on that prefix.

The evidence checks every required integer control: the trivial cycle,
the 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and 17,
and the offset-59 clearing. Nonzero integer combinations of their shared
integer values have integer core at least one. None is excluded. The
retained obstruction is a rational literal +1 cycle; it is not an
integer counterexample. This completes the claimed computed result.
