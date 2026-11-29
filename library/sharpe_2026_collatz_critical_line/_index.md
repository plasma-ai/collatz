---
name: sharpe_2026_collatz_critical_line
title: "Sharpe (2026): Collatz at the Critical Line (repository; two itinerary exclusions)"
desc: |
  An unrefereed public repository with Lean formalizations. Two of its
  papers exclude infinite parity itineraries for the shortcut map: the
  fixed point of the substitution 1 -> 110, 0 -> 011, by one Padé pair
  of the word's series at 8/9 carried along a functional equation of
  Mahler type; and the mechanical word of slope 1/sqrt 2, by a
  congruence between two orbit points on a periodic stretch. Prior work
  for the Padé mechanism of L13486. Papers read; claims checked, proofs
  not verified, nothing built.
tags: []
sources: []
license: MIT
created: 2026-11-29T09:40:00Z
updated: 2026-11-29T09:40:00Z
---

# Sharpe (2026): Collatz at the Critical Line (repository; two itinerary exclusions)

[[_index|..]]

***

## Source and access

M. Sharpe, *Collatz at the Critical Line*, a public code repository at
https://github.com/msharpe248/collatz, with papers under `paper/` and
Lean files under `lean/Collatz/`. It is unrefereed. The version read is
the default branch at commit `ec8174b567d5cab4960024782210b5f5db02bd3a`,
dated 2026-09-06, read on 2026-11-29. Two of its papers are digested
here:

- *Rung One of the Word-Complexity Ladder: a Machine-Verified Exclusion
  of an Automatic Collatz Itinerary by Mahler's Method in Degree One*,
  dated August 28, 2026: the file `paper/rung1.tex`, whose one commit is
  dated 2026-08-29, with the Lean file `lean/Collatz/Rung1.lean`.
- *An Unconditional Sturmian Exclusion for the Collatz Map at Slope
  1/sqrt 2*, dated September 4, 2026: the file `paper/silver.tex`, whose
  one commit is dated 2026-09-05, with the Lean file
  `lean/Collatz/SturmianSilver.lean`.

Each paper's title footnote says that its mathematics, formalization and
text were produced with the help of a language model, and that the
Collatz conjecture remains open. The first paper states what it takes
to be new: as a statement about this map, the first exclusion of a
class of aperiodic itineraries; and as a formalization, the first
machine-checked argument by Mahler's method. It says that its number
theory is not new: irrationality of values of Mahler functions at
p-adically small points is classical.

The repository's README names the MIT license (read 2026-11-29). No file
of this source is held: the card cites the version named above.

## Digest and reading status

Both papers use the shortcut map `T(n) = n/2` for even n and
`T(n) = (3n+1)/2` for odd n, and call the sequence of parities of
`n, T(n), T^2(n), ...` the itinerary of n.

**The automatic itinerary (first paper).** Let w be the fixed point of
the substitution `1 -> 110`, `0 -> 011`, and `F(z) = sum_i w_i z^i`.

- Theorem 1.1: for all natural numbers n and s, the itinerary of n is
  not the shift of w by s.
- Theorem 1.2: the 2-adic value of F at `8/9` is irrational.

The two blocks `110` and `011` have the same length and the same number
of ones. So the 2-adic value of an orbit that follows blocks chosen by a
word is an affine function of that word's own series at `8/9 = 2^3/3^2`
(the paper's "link" proposition). The proof then has four parts. A
functional equation, `F(z) = (z + z^2)/(1 - z^3) + (1 - z^2) F(z^3)`,
carries a hypothetical rational value up the tower of points
`(8/9)^(3^k)` and bounds its height. One Padé pair of degree 4,
`p_0 = 1 + z^3 - z^4` and `p_1 = -1 + z - z^2 + z^3`, has
`p_0 + p_1 F` of exact order 9 with leading coefficient `-1`. Because
that coefficient is odd and the itinerary is known beyond the order of
contact, the cleared integer has an exact 2-adic valuation, so it is not
zero. A nonzero integer is at least the power of 2 that divides it, and
this contradicts the height bound. The argument treats one infinite
word. It uses one approximant, no second approximant, no cross
determinant and no bound of Hadamard type.

**The mechanical word of slope 1/sqrt 2 (second paper).** Its theorem:
for `alpha = sqrt(2)/2`, every natural number N and every real `rho`,
the itinerary of N differs somewhere from the mechanical word
`floor((t+1) alpha + rho) - floor(t alpha + rho)`; a corollary gives the
same for tails. The proof uses no series. Where the first M parities of
n have a period l and `T^l(n)` differs from n, the two points n and
`T^l(n)` share `M - l` parities, so they are congruent modulo
`2^(M - l)`, which bounds `2^M` in terms of n and l. Solutions of the
Pell equation `q^2 - 2 p^2 = 1` supply long periodic stretches of the
word, and a growth bound for the orbit closes the argument.

**Read status: claims checked; proofs not verified.** Read on
2026-11-29, in the files of the version named above: `paper/rung1.tex`
and `paper/silver.tex` in full, the README, and the statements of the
main theorems in the two Lean files. Theorems 1.1 and 1.2, the link
proposition, the two lemmas on the Padé pair and on the exact 2-adic
size, and the closing theorem of the first paper, and the theorem and
corollary of the second, were compared with the source text clause by
clause. The proofs were read and are not recorded as verified. The Lean
files were not built or run, so the papers' statement that the theorems
are machine-checked is not confirmed here. The first paper's claimed
extension to a whole class of automatic words and its conditional
corollary on Sturmian words were not checked. The other papers and files
of the repository were not read.

## Relation to the corpus

No claim of the corpus consumes a statement of this source. It is cited
as prior work:

- [[../wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 shares the first paper's mechanism]]:
  a diagonal Padé convergent of the choice word's series, evaluated at a
  2-adically small rational `2^x/3^y`, cleared to an integer, with a
  2-adic gain set against an archimedean height. L13486 treats finite
  windows of an arbitrary word of two blocks of unequal length, obtains
  nonvanishing from two consecutive convergents whose cross determinant
  is a monomial, and bounds heights by Hadamard's inequality and the
  spread of the word; none of these is in the source.
- [[../wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487's bound on the orbit that a low-degree shadow forces]]
  plays the role that the second paper's congruence on a periodic
  stretch plays there: an integrality bound at 2 for a word with
  rational structure. The source has no series and no convergents in
  that argument.
- [[../wiki/research/models_computation/guarded_mod8_termination/pade_degenerate_windows/_index|The page on Padé-degenerate windows]]
  concerns the same point `8/9` for the two blocks of L1206. The first
  paper excludes one automatic word of the blocks `110` and `011`; it
  does not treat L1206's blocks or an arbitrary aperiodic word.
