---
name: theory/models_computation/L5671_positive_word_local_potential_obstructions/_proof
desc: "Four exact obstructions to local carry potentials with positive whole-word initial constraints."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/models_computation/L5671_positive_word_local_potential_obstructions/_proof

## Exact systems

A block consists of states \((e,k)\), with \(-2\le k<2^e\). The maps
\(I,g,F\) are those in the statement; on a length \(L+1\) row, \(F\)
applies to each consecutive pair, giving a length \(L\) block. A function
\(h\), or each \(h_s\), is identically zero on zero-carry blocks.
The other values of \(h\) and \(f\) are arbitrary real variables.

In an overlap system start with all length \(L\) initial blocks and repeatedly
adjoin \(F(R)\) whenever both length \(L\) ends of \(R\) are present.
Use all such rows at the resulting least fixed point. The alphabet is finite
and the carry bounds are invariant, so this construction terminates.

In an actual-row system, use all cyclic length \(L+1\) windows from the
synchronized row at each time \(0\le t\le31\), for every primitive positive
word in the stated alphabet of length at most eight. Positivity means the
original conductor \(2^A-3^K\) is positive, not a reduced denominator.
The complete rational rotations and carries are computed by their explicit
geometric sums and ternary residues. Each used transition has a retained
word, time, and site witness.

For each nonterminal primitive positive initial word in the stated range,
require
\[
\sum_{i=0}^{K-1}h(I(w)_{i:i+L})\ge1.
\]
In the clocked system replace \(h\) by \(h_{T(w)}\), retain only words
with \(T(w)\le9\), and impose the stated transition inequality at every
\(1\le s\le9\) on every row in the binary overlap closure. Thus the scale
is exact in each initial constraint, but transition rows need not belong to
that same word at that scale. The clock does not restore joint realizability.

## Finite contradictions

The files in [assets](evidence/assets/_index.md) list each used initial word
or transition row, its clock when present, and a nonnegative rational weight.
The checker regenerates the overlap closure or reconstructs each actual-row
witness, checks every initial word's conductor and primitivity, and verifies
its clock from the full numerators. It then sums every coefficient exactly.

| System | Transition inequalities | Initial inequalities | Total |
| --- | ---: | ---: | ---: |
| Binary overlap, length 2 | 147 | 2 | 149 |
| Ternary-alphabet actual rows, length 2 | 582 | 5 | 587 |
| Binary actual rows, length 3 | 938 | 2 | 940 |
| Binary overlap, length 2, clocks 0 through 9 | 674 | 7 | 681 |

In each case all variable coefficients vanish and the right side is exactly
one. A solution would therefore satisfy \(0\ge1\), a contradiction. No
floating-point solver verdict is a premise of this proof.

The first certificate's initial words are \((1,1,2,2,2)\) and
\((1,2,1,2,1,2,2,2)\), with weights \(16900808/17621261\) and
\(720453/17621261\). The binary actual-row certificate starts from
\((1,2,2)\) and \((1,1,2,2,2)\). All rotations of these binary words
exceed one. For \(e\le2\), the maps \((3x+1)/2^e\) strictly increase
any \(0<x<1\), and preserve both \([1,\infty)\) and \((1,\infty)\).
A positive cyclic list therefore cannot contain a coordinate below one.
If it contains one, an exponent one eventually takes it above one, from which
it cannot return. Both displayed words contain an exponent one. The separate
ternary-alphabet certificate uses \((3)\), whose
coordinate is below one, so it is not a certificate for an initial domain
restricted to coordinates above one.

## Scope

Whole-word initial positivity removes the conductor-blind initial constraints
in [[theory/models_computation/L5531_local_carry_potential_obstruction/_index|the five earlier local systems used here for comparison]].
The actual-row systems further remove transition windows absent from the
specified census. However, the linear inequalities can still combine windows
from different words and times. Their exact contradictions do not assert a
jointly reachable global trajectory. They exclude these four suppliers only,
not every radius, every height-dependent potential, or every whole-row
arithmetic invariant. The proof is self-contained; L5531 is comparison context.
