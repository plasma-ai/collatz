---
name: research/g0_cycles/recursive_denominator_targets/evidence
desc: "Exact replay of full-divisor witnesses, recursive words, native controls and the four-run remainder."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# research/g0_cycles/recursive_denominator_targets/evidence

[[research/g0_cycles/recursive_denominator_targets/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The program uses integer and Fraction arithmetic and the shared tools
package. No external mathematical library or private workspace input is
needed. Failed obligations exit nonzero under python -O. It writes no
evidence inputs or outputs. Allow several minutes and less than 4 GiB
for the full run. `--quick` omits the complete four-run finite reduction
and explicitly reports that it cannot support the four-run theorem.

The complete checked domains are:

- All 206 presentations of the sibling 77-cell fixture at
  integral_return_folding/evidence/assets/binary_targets.json: separate
  K,A, full gcd, every target rotation and original primitive rank.
- Every full presented divisor factorization, repetition multiplier and
  suffix-Phi residue at every prime power of every root D, including
  primes absent from the source gcd.
- All 1260 positive-conductor isolated-one words of lengths 3 through
  13; the gcd-gain witness; all 25 formal nonbinary targets in (5,8).
- Long double-one seeds through n=200; 9330 complete words on
  n=2,...,7 through five generators; 1364 words on {1,4,5,6} through five.
- All 9898 grouped seeds a=0,...,100,n=3,...,100; 5454 grouped
  words on {1,3,4,5} through six; 9330 words containing S_3 on
  {1,2,3} through eight. Positive-D subcounts are 4212 and 29;
  repeated-presentation counts are 99 and 97.
- Fixed-r seeds r=1,...,12,n=1,...,40 and 768 three-generator
  compositions on {1,2,3,5}; all six short-alphabet intertwining
  identities; 30 short prefixes through length four, each followed by
  the least number of S_3 anchors making D positive, in single,
  double and triple presentations.
- The signed-tail algorithm on all 206 inputs: 188 one-pulse targets,
  18 zero-pulse repairs, and the K=34 residual source in three
  presentations. The full words and signed charges are recomputed.
- All rotations of the residual scalar counterexample; the K=1277
  deletion-size source and its recursive repair; all 195 smaller-rank
  same-total targets for the nonbinary rational obstruction.
- Every eligible endpoint K<450000 and successive cell still failing
  the four-run bound; all 429762721 compositions into at most four
  paired runs in the 31 exceptional cells, represented by 8159821
  exact full-conductor residue operations. Any ordinary match fails.
- Native 3x-1 cycles through 1,5,17; 5x+1 through 13,17;
  negative 3x+1 through -1,-5,-17; positive one; excluded word22;
  all fifteen ordinary odd descents from 3 through 31.
- The separate resonant macro language A=12,B=113: all primitive
  macro necklaces through length 14 with D>0 and 11|D. Its 260
  necklaces in six cells and seven gcd classes have exact-gcd
  targets with at most two blocks and smaller primitive rank.
- All sixteen four-state bridge certificates: exact K,A charges, both
  independent exponential coefficients, and every finite small exception;
  4795 compatible complete words with up to three blocks and n=1,...,5,
  including 4353 positive and 4327 positive primitive sources. The mixed
  37-map covers 1463 complete words with up to three blocks and n=3,...,6.
  Positive primitive sources are also tested in double and triple presentations.
- The modular-return construction for each r=1,...,8, with several tail
  lengths and repeated presentations, and the short r=3 core for n=4,...,40.
  Its infinite existence proof is separate from these finite evaluations.
- Six fixed maps on the 206 retained classes, constructed on primitive roots
  and restored to original presentations: 124 classes admit a strict target,
  122 an exact-gcd target. The other 82 are outside those six maps, not
  counterexamples to the original 206-class construction.
- The 21-letter pulse obstruction at all rotations, enumerating literal
  profiles without a residue or weight dynamic program; the complete
  distributed-balanced-core failure at the same source; and its
  complete-block repair with thirty prefix states, exact gcd and original
  primitive rank in single, double and triple presentations.
- All 41580 seed pairs that determine the common rational maps on the eight
  resonant groups of total two-count four. The fifteen survivors are checked
  by direct numerator-set membership as well as literal decoding, and on all
  128 ordered groups of total two-count eight. The five-class admission
  counterexample and the composite-modulus fixed points are also replayed.
- Balanced cores 13,132,1232 on mixed one-run lengths; all 2598 wrong-class
  maps in the declared 25-forcing prefix/suffix compiler; their tested tail
  phases n=16+j,...,35 and every rotation of the 34-letter residual. The
  adaptive compiler checks every h=0,...,7 with slope 22/25 and integral
  translations, yielding exactly 22 edges on 17 states and an empty core
  requiring coverage of every tail residue. None of these finite searches
  establishes completeness for arbitrary prefix/suffix lengths or states.
- All 52 distinct inputs in selector_sources.json at the complete divisor;
  the 1277-letter source remains inside the strong size domain. All 1144
  primitive binary necklaces in cell (17,27) are classified, and all 293
  weak-size sources with cyclic 11 receive exact-gcd strict pulse targets.
  The 13 strong-size sources include eleven with gcd one and two with gcd five.
  Every selected target is checked in double and triple presentations, with
  complete original gcd and primitive rank. All 206 chosen representatives
  and their 38 repeated presentations are tested at the quotient transport;
  none of these chosen words satisfies the weak bound. This says nothing
  about every other word in the same denominator classes.
- The native 3x+5 orbits through 1,3,5 supply the elementary balanced-cycle
  classification used by the tail theorem. The 3x+7 and 3x+25 balanced
  cycles check its scope. The two fixed-count open paths through 2037 and
  2039 verify the narrowly stated monotonicity counterexample.
- All binary presentations in cell(29,46) with numerator divisible
  by39409 or44110909, using the complete split numerator formula.
  There are1276 presentations and44 primitive necklaces for the first
  divisor, all with exact gcd39409, and none for the second. All17
  weak-size sources have retained exact-gcd zero-pulse targets at their
  minimum rotations; one source satisfies strong size. Every target
  is checked at all rotations and double/triple presentations.
  The1277-letter strong-size source has a zero-pulse target obtained
  by changing its third and fourth exponents22 to13; both full gcds
  are one and its original primitive rank falls from(747,747) to(747,746).

The exact assets are `fullgcd.json` (tail targets), `divisor_transport.json`
(complete prime-power chains), `signed_tails.json` (206 profiles),
`residual_tails.json` (three larger presentations), `residual.json`
(the scalar-obstruction source), `bounded_word.json` (the deletion-size
source), `run_bound_cells.json` (finite exceptional cells), and
`selector_sources.json` (the explicit 52-word finite input set, the test
cell, and the named residual words). The file `size_cell_29.json` holds
the seventeen target certificates and the specified complete-source
witness in the29-letter cell; its source domain is regenerated. Each is
recomputed or checked against its defining obligations; cached success
is never evidence. The input fixture is read by its path in the tree,
not by a hash or revision.

The unbounded identities are proved on the claim pages by composition,
not by finite samples. The infinite four-run reduction consumes L2921's
logarithm bound at its author standing. Neither that analytic premise
nor independent whole-proof review is supplied by this replay. The
ordinary signed-tail selector, size-conditioned rational selector and
nonbinary ordinary supplier remain open. The finite compiler maps, cell
targets and intermediate states are recomputed during the run; no cached
output file is read. The new quotient, dictionary and obstruction checks
run in both full and quick modes.
