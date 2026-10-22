---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair
title: First informative number-wall coding test
desc: |
  Exact first-pair diagnostic rejects the specified position-free patch
  coding from D=13 to D=7153 for both anchors, over F_2 and three finite
  valuation alphabets. Periodic source collisions explain the failure;
  independent substitution state, carry rules and the minimum bridge stay open.
tags: []
sources: []
created: 2026-10-19T00:00:00Z
updated: 2026-10-19T00:00:00Z
---

# First informative number-wall coding test

***

The specified direct coding fails on the first informative pair
\((8,5)\), \(D=13\), to \((19,12)\), \(D=7153\). Exact source patches
repeat at columns 83 and 95, while their proposed target entries at columns
64 and 76 differ. This rejects every tested radius \(1\leq R\leq8\), for
each sign separately and for a common function with no sign label, both over
pure \(\mathbb F_2\) and over the finite alphabets below. The broader
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/_index|number-wall certificate lead]]
remains open.

**Standing.** Author-recorded exact finite evidence, at tier-0 standing;
no independent review. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence/_index|single implementation and its frame coverage]]
recompute the digits, determinants, control patches and all reported coding
tests. A successful exit means that the specified rejection and instrument
checks hold. It is no proof of a windowed-minimum bound.

## Objects and the tested identification

The anchors use the three-exponent coordinate \(\beta=0\) of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's finite anchored table]],
not numerator zero. Its preceding-conductor convention starts at \((3,2)\),
whose conductor is 1. Thus
\(b_D(\sigma)=[\sigma D_{\rm previous}^{-1}]_D\), with representatives in
\([0,D)\), gives:

| Rung | \(D\) | \(D_{\rm previous}\) | \(b_+\) | \(b_-\) | Checked return \(P\) |
|---|---:|---:|---:|---:|---:|
| \((5,3)\) | 5 | 1 | 1 | 4 | 4 |
| \((8,5)\) | 13 | 5 | 8 | 5 | 12 |
| \((19,12)\) | 7153 | 13 | 2201 | 4952 | 1705 |

The rational input is exactly \(-b_D(\sigma)/D\). Its least-significant-first
digits are streamed by

\[
\theta_n=b_n\bmod2,\qquad b_{n+1}=(b_n+D\theta_n)/2.
\]

Every streamed prefix satisfies
\(D\sum_{i<N}\theta_i2^i+b_0=2^N b_N\). Return of the state at each
listed \(P\) is checked before using periodic extension to all integer
columns. This is a return check, not a claim to have proved minimal period.
The table's original scan uses forward doubling; the digit recurrence here
uses inverse doubling. Its larger blank period fields assert no detected
return within the scan, not infinite periods.

The wall follows ANL definition (3.1):

\[
S_{m,n}=\det(\theta_{n+j-i})_{0\leq i,j\leq m},\quad
S_{-1,n}=1,\quad S_{m,n}=0\quad(m<-1).
\]

These are signed Toeplitz determinants of size \(m+1\). Row reversal
relates them to Hankel determinants by the factor
\((-1)^{m(m+1)/2}\); preserving only their zeros would lose information
used by this test. Exact integers, their finite \(v_2\) when nonzero,
and their exact-zero status are retained before any reduction.

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|closed-form ladder shift]]
is a within-modulus coordinate identity. For
\(v=(8,5)\), \(r=(5,3)\), \(u=(11,7)\), one has \(u+r=2v\),
\(\epsilon=-1\), \(\eta=1\), and the turn formula gives
\(\sigma'=-\sigma\), \(\beta'=\beta+3\), phase \(-19\). At
\(\beta=0\),

\[
g=b_{13}(-\sigma)3^3 2^{-19}\pmod {13}
=\begin{cases}4&\sigma=+1,\\9&\sigma=-1.\end{cases}
\]

Here \(3^3=1\pmod {13}\). Inverse doubling gives
\(\theta^g_n=\theta^{b_{13}(-\sigma)}_{n+19}\), with the **positive**
19 in the digit index. The harness checks both the original transport
formula and this digit identity. Neither identifies walls at different
moduli.

The separately proposed cross-modulus coding is

\[
\bigl(S^{13,-\sigma}_{m+i,n+19+j}\bigr)_{-R\leq i,j\leq R}
\longmapsto S^{7153,\sigma}_{m,n}.
\]

The tested affine map from source to target is
\((m,\ell)\mapsto(m,\ell-19)\). The patch contains only its ordered
entry symbols; absolute position, row number, sign and a substitution-state
label are not input symbols. Separate-sign tests allow a different function
for each fixed sign. The joint test asks for one function without a sign
label. One pair cannot test rung independence.

## Finite parameters and verdict

The default core is \(R_0=32\), meaning rows 0 through 32, with 2048
target columns \(n\in[64,2112)\). It tests every \(R=1,\ldots,8\)
and \(q=8,16,32\). Pure \(\mathbb F_2\), the parity symbol alone,
is a separate test. The ring tests use

\[
\mathcal A_q=\left\{
\bigl(x\bmod2^q,\min(v_2(x),q),[x=0]\bigr):x\in\mathbb Z
\right\},
\]

where the valuation slot for zero is defined to be \(q\). This has at
most \(2^{q+1}(q+1)\) symbols. The exact-zero flag is additional
information: 0 and \(2^q\) have the same residue and capped valuation,
but different flags. An unbounded integer is never a patch alphabet.

The common computed rectangle is rows \([-8,42]\), columns
\([54,2141)\). It contains the full source-patch support, rows
\([-8,40]\), columns \([75,2139)\), and extra space for inspecting
frames. Its determinant digit halo is \([12,2183)\); digits are streamed
from 0 through 2182. The evidence index states the reduced mode and all
boundary exclusions.

Each fixed-sign test has 67,584 observations; each joint test has 135,168.
All 96 tests reject functionality. The following numbers of distinct
patches hold for either sign and for their unlabeled union. Every one of
these input classes has more than one observed output in the default scan.

| Radius \(R\) | Pure \(\mathbb F_2\) inputs | \(\mathcal A_q\) inputs, each \(q=8,16,32\) |
|---:|---:|---:|
| 1 | 51 | 82 |
| 2 | 97 | 98 |
| 3 | 110 | 110 |
| 4 | 122 | 122 |
| 5 | 134 | 134 |
| 6 | 146 | 146 |
| 7 | 158 | 158 |
| 8 | 170 | 170 |

Repeated-input counts are the observation count minus the displayed distinct
count. The implementation also prints conflicting later observations,
counted against the first output attached to that input, and the number of
ambiguous input classes. For example, at radius 8 there are 67,414 repeats
per sign and 134,998 jointly, and the conflicting-observation counts are:

| Alphabet | Target \(+\) | Target \(-\) | Joint |
|---|---:|---:|---:|
| Pure \(\mathbb F_2\) | 33,940 | 33,818 | 67,701 |
| \(\mathcal A_8\) | 63,404 | 63,310 | 127,077 |
| \(\mathcal A_{16}\) | 63,576 | 63,477 | 127,460 |
| \(\mathcal A_{32}\) | 63,576 | 63,477 | 127,460 |

Periodicity makes these dependent observations, not statistical samples.
Period \(P\) forces every row \(m\geq P\) to vanish, since two matrix
columns coincide. Thus \(D=5\) is only a degeneracy control, and the
\(D=13\) source has at most twelve potentially informative rows. Direct
computation finds still earlier zero rows: rows 3 through 42 for both
\(D=5\) signs and rows 7 through 42 for both \(D=13\) signs are
identically zero on the declared rectangle. The output separates all-zero
source patches and centers above the period bound; those observations are
not affirmative evidence for a substitution. The witnesses below give the
rejection without relying on an inference from those aggregate counts.

## Exact collisions

For both signs, source patches centered at columns 83 and 95 agree as exact
integer arrays at every tested radius, because the checked source stream
has period 12. The aligned target columns are 64 and 76.

| Target sign | Source base | \(g\) | Target base | Row 0 outputs | Row 8 outputs |
|---|---:|---:|---:|---|---|
| \(+\) | 5 | 4 | 2201 | \(0,1\) | \(41,15\) |
| \(-\) | 8 | 9 | 4952 | \(1,0\) | \(30,8\) |

Row 0 rejects even pure parity coding. Its radius-8 patch uses the declared
negative rows. Row 8 supplies an entirely nonnegative source patch: at
radius 8 its rows are 0 through 16, and its column intervals are
\([75,92)\) and \([87,104)\). The exact common patches are printed by
the harness. The row-8 outputs differ modulo each tested \(2^q\).
Their valuations are \((0,0)\) for the plus pair and \((1,3)\) for the
minus pair. Both row-8 pairs have equal parity, so **these row-8 witnesses
are ring witnesses, not \(\mathbb F_2\) witnesses**.

## What the frame checks establish

The same directly computed walls pass the eligible finite checks of ANL
Theorem 3.1, the completed-window shape of Theorem 3.2, Theorem 3.3,
Corollary 3.4, Theorem 3.5 and all applicable branches of Corollary 3.6.
The census is performed independently over \(\mathbb Q\) and
\(\mathbb F_2\), since an even nonzero integer is a field zero only in
the latter. Boundary-cut regions and the periodic zero tails are excluded
from the completed finite windows. All three positive-row quotient branches
occur at \(D=13\) and \(D=7153\); the outer quotient branch does not
occur at \(D=5\). The evidence index gives the counts and exclusions.

This checks finite identities, not ANL's converse theorem on an infinite
array. Nonzero denominators are inverted only in fields. The reductions
modulo \(2^q\) check polynomial identities and report where the literal
field divisions would encounter nonunits, including nonzero integers whose
residue is zero. They construct no replacement division rule and certify no
preservation of lost valuations.

The source statements and Figure 1 indexing were read in
[[../library/adiceam_nesharim_lunnon_2021_t_adic_littlewood/_index|ANL arXiv v2,
section 3.1, printed pages 9–11]]. Its frame proofs are referred elsewhere;
the source remains claims checked, proofs unverified. Likewise
[[../library/robertson_2023_number_walls_pt_adic_littlewood/_index|Robertson arXiv v3,
Lemma 7.1.2, printed page 30]]
explains the field-division issue, not a rule over a carry-sensitive ring.
Its printed equation (7.1.1) omits the cofactor sign \((-1)^i\) in the
coefficient of the new top-right digit. Already at \(i=1\), the determinant
is \(s_r^2-s_{r-1}s_{r+1}\). The zero/nonzero and field-bijectivity
statements of the lemma are unaffected by that sign; the harness uses the
determinant definition directly and does not import the printed signed
expansion. No source standing is changed. The lead's "only located
instance" assessment is a survey judgment, not a theorem of either source.

## Post-mortem and next discriminating test

The attempted necessary link was a position-free local function of the
specified source-wall patch, under the declared affine alignment. It fails
by identical input and unequal output, even with separate functions for the
two signs. More of the same patch data cannot distinguish these columns:
period 12 repeats the whole exact source wall horizontally, while the
target separates the aligned points. Enlarging a lookup table or radius
therefore does not repair this identification.

A future attempt must specify independently supplied substitution state or
a coordinate construction that distinguishes this pair. Its first test is
to compute that proposed input at the two control columns and check whether
it separates them, before scanning another rung. This is a requirement on a
successor, not a surviving construction: none is supplied here. Absolute
position colors, another affine map, and extra state not determined by the
wall patch are different claims. Their usefulness and rung uniformity remain
open. The result is not the negation of unrestricted NW-RUNG-SUB.

NW-CARRY-FRAME is independent: no class of possible local replacements for
ANL or Robertson field divisions is exhausted by this diagnostic. NW-TO-WCM
also remains open; linear-complexity or Padé information has not been turned
into a lower bound for a prescribed anchored coset minimum. The
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|useful-window family fence]]
still requires a non-finitary, divergence-only family. The table's
\(\beta=0\), doubling, \([0,200000)\), chain-head, per-prime,
chain-deduped conventions describe that pinned finite table, not the smaller
digit-wall experiment. Only L568's zero-run and twin dictionaries are held
unconditional inputs here; its inventory theorem is unproved. L419 is
refuted and is no premise. No conclusion here establishes L528, G2', or the
separate \(m=92\) bridge; L683 is unconsumed.
