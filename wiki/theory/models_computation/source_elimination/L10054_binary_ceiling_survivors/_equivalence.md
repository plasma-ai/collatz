---
name: theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_equivalence
desc: Exact native maps, the after-first-block integer lattice, both directions of the stopped-ceiling correspondence and its limitations.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_equivalence

Compose the shortcut affine letters, with 1=O and 0=E. Reduction of
the final numerator modulo 128 gives the unique native source residues:

| word | seven-step map | source modulo 128 | image modulo 243 |
| --- | --- | ---: | ---: |
| 1101110 | (243x+287)/128 | 91 | 175 |
| 1110110 | (243x+251)/128 | 39 | 76 |

The residues are exact: integrality at the end forces integrality and
the indicated parity at every intermediate letter. Equivalently they
can be checked by the 128 possible input residues. Substituting
x=91+128k or 39+128k gives images 175+243k and 76+243k.

Both images are 4 modulo 9. Both possible next source residues are
3 modulo 4. Therefore, at every boundary after the first block of an
infinite positive survivor, the actual source is

\[
x=36v+31,\qquad v\in\mathbb Z_{\ge0}.
\]

The original source before block one need not lie on this lattice.
Substitution gives

\[
F_1(36v+31)=36\frac{243v+107}{128}+31,
\]

\[
F_2(36v+31)=36\frac{243v+106}{128}+31.
\]

At a continuing boundary the next coordinate must be integral. The
respective congruences are v=87 modulo 128 and v=18 modulo 128.
Their numerators add a residue in {1,...,127}, so in either case the
next coordinate equals ceil(243v/128). Neither congruence permits v=0.
An infinite positive native tail consequently gives a positive integer
survivor for this stopped ceiling map.

Conversely, let a positive integer v have an infinite ceiling orbit
remaining in {87,18} modulo 128. The corresponding x=36v+31 has
residue 91 or 39 modulo 128, respectively. Hence all seven letters
of the corresponding block are native. The two displayed identities
give the next positive integer on the same lattice. Repeating this
argument constructs an actual infinite positive shortcut trajectory
whose word belongs to the two-block language. This proves both
directions of the equivalence without choosing future bits freely.

Each ceiling step strictly increases positive v. Likewise both block
maps strictly increase every positive x, so Collatz termination implies
GE_bin exclusion. The converse is unproved. The substitution u=v+1
gives the equivalent branches 128u'=243u-8 and 243u-9, at residues
88 and 19 modulo 128.

## Relation to a published problem

Dubickas and Mossinghoff, *Lower bounds for Z-numbers*, Math. Comp.
78 (2009), 1837–1851, Section 1, pp. 1837–1838, equation (1.1),
define the stopped map x -> ceil(px/q) permitted on a proper residue
set S modulo q. Denote its universal positive-integer termination
assertion by DM(p,q,S). The correspondence just proved is

\[
\mathrm{GE}_{\rm bin}\ \Longleftrightarrow\ \mathrm{DM}(243,128,\{18,87\}).
\]

The general approximate-multiplication conjecture posed in that source
implies this particular case. Solving this case does not establish the
general conjecture. This relationship consumes the definition, not an
unexamined exclusion theorem. The
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|source card]]
identifies the published edition and its scope.

No implication from this fixed residue case to Mahler's Z-number
problem or the twin-prime conjecture is proved
here. In particular, no residue-set transfer from {18,87} to {0,69}
is supplied: at p/q=243/128 those latter residues give rounding
remainders 0 and 1, whereas the former give 106 and 107. The source's
Proposition 3.1 is not consumed to assert such a transfer.

## What periodic and finite arguments settle

A repeated block word with k seven-letter blocks has affine slope
3^(5k)/2^(7k)>1 and positive additive constant. Its rational fixed
point is negative with odd denominator. If a positive integer followed
that repeated word forever, its 2-adic difference from the fixed point
would be divisible by 2^(7kh) for every h. This follows from integrality
of every repeated affine iterate. The difference would therefore be
zero, which contradicts positivity. This excludes eventually periodic
block words too, by entering their positive periodic tail. The sign of
the real fixed point alone would not justify the native exclusion.

There is no common factor 115 in every periodic survivor denominator.
The block sequence 112 has the native rational fixed point
-5997259/2450351, whose reduced denominator is not divisible by 5.
The exact 21-letter cycle is replayed in the evidence. Rational examples
diagnose the quotient and are not positive integer counterexamples.

Let m_k be the least positive integer whose first k blocks are allowed.
Every finite code has a native positive residue lift, so m_k exists.
The allowed sets are nested and m_k is nondecreasing. GE_bin is
equivalent to m_k tending to infinity: a bounded nondecreasing integer
sequence stabilizes at an integer belonging to every allowed set.
A finite table of these minima gives no proof of that limit.

For a hypothetical positive ceiling survivor v_i, put beta=243/128
and a_i=128v_(i+1)-243v_i in {106,107}. The convergent real value

\[
\xi=v_0+\sum_{i\ge0}\frac{a_i128^i}{243^{i+1}}
\]

satisfies xi*beta^k=v_k+r_k with
106/115<=r_k<=107/115. The interval has width 1/115>1/243.
This exact band is a necessary condition, not an exclusion; the band
alone permits digit differences 105 and 108 as well. The stopped-map
residue requirement must remain attached.

The block's odd-run returns O^r E, r=2 or 3, also resist a simple
rank decrease. Their odd endpoints have 3-free increment, and the
canonical rank evolves as

\[
R'=\frac{3^rR+2^r}{2^{r+1}}>R.
\]

Thus forward rank descent on these returns does not settle a positive
survivor after its rank has exceeded the original price. Aperiodic
ordinary-integer exclusion remains the full open target.
