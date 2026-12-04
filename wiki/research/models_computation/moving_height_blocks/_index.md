---
name: research/models_computation/moving_height_blocks
title: "Pointwise descent through moving-height blocks"
desc: "Sixteen literal valuation-height blocks survive targeted rational-shadow and predecessor tests; thirteen blocks fail at an exact positive integer."
tags: []
sources: []
created: 2026-10-27T19:15:56Z
updated: 2026-10-27T19:15:56Z
---

# Pointwise descent through moving-height blocks

[[research/models_computation/_index|..]]

[[research/models_computation/moving_height_blocks/evidence/_index|evidence/]]: Exact finite moving-height block calibrations, native controls, and rational-shadow panels.

***

The proposed sufficient statement is: every positive odd \(x>1\) reaches
1 or a block boundary below \(x\) within sixteen moving-height blocks.
The finite tests below do not refute it. They supply no proof of the
pointwise statement. The deciding predicate checks **every** boundary
through sixteen against the same source, rather than only the final one.

The
[[theory/models_computation/L8370_thirteen_block_descent/_index|exact fourteenth-boundary witness]]
rules out replacing sixteen by thirteen. No counterexample to Collatz is
claimed. All results here are author-recorded.

## Definition and conditional consumer

For an odd positive integer, write
\[
S(n)=\frac{3n+1}{2^{a(n)}},\qquad a(n)=v_2(3n+1).
\]
At a block start \(y>1\), set \(k=\lfloor\log_2 y\rfloor\), and
iterate the literal map until the accumulated valuation first exceeds
\(k\). Stop immediately at 1 if it is encountered. Denote the endpoint
by \(B(y)\), with \(B(1)=1\). Every block is finite: each edge adds at
least one valuation, so at most \(k+1\) odd edges are needed unless 1
is reached earlier.

The two statements are distinct:

- \(D_{16}\): for every odd \(x>1\), some \(1\le j\le16\)
  satisfies \(B^j(x)<x\).
- \(E_{16}\): for every odd \(x>1\), \(B^{16}(x)<x\), with 1
  absorbing as above.

The stronger endpoint statement implies the earlier-boundary statement.
An earlier descent is not a proof of the final comparison: the orbit may
rise again after that descent. Both comparisons are checked separately
where the tests below report both.

Assuming \(D_{16}\), strong induction on positive odd integers proves
termination. The selected endpoint is a smaller positive odd integer on
the original source's actual orbit. It reaches 1 by induction, so the
original source does too. Removing initial powers of two handles even
starts. Neither a universal bound of sixteen nor a converse from Collatz
is proved here.

This consumer uses actual ordinary descent. For comparison, define the
original-source budget
\(K_1=a(x)+\lfloor\log_2(S(x)^{16})\rfloor\). At
\(2081751768559\), sixteen blocks consume valuation 788, whereas
\(K_1=665\). The endpoint is outside that budget. No fresh independent
bits of the original integer are asserted when a block changes height.

## Literal calibrations

Every listed input is followed exactly, with no rounding of logarithms:
\(\lfloor\log_2n\rfloor\) is computed by integer bit length.

| Original source | First boundary below the source |
| ---: | ---: |
| 1723519 | 7 |
| 1224961663 | 8 |
| 2081751768559 | 12 |
| 6852539645233079741799 | 3 |
| 7219136416377236271195 | 3 |
| \(2^{3000}-1\) | 4 |
| 4934522710657 | 14 |

All seven also have their absorbing sixteenth endpoint below the original
source. The last source is obtained by applying the valid predecessor
\(z\mapsto(4z-1)/3\) three times to 2081751768559. Its first
thirteen block endpoints do not descend; this is a direct obstruction to
the thirteen-block bound, rather than a record of a large excursion alone.
Its first odd edge, however, already reaches 3700892032993 below the
source. The obstruction is specifically to observing descent only at
the prescribed block boundaries.

## Positive lifts of expanding rational shadows

For a word \(w=(a_1,\ldots,a_\ell)\) with \(a_i\ge1\), put
\(A_i=\sum_{h\le i}a_h\), \(A_0=0\), and \(s=A_\ell\).
For the map \((dn+c)/2^{v_2(dn+c)}\), define
\[
C_w=c\sum_{i=0}^{\ell-1}d^{\ell-1-i}2^{A_i},\qquad
z=\frac{C_w}{2^s-d^\ell}=\frac pq
\]
in reduced form, \(q>0\). The denominator is odd. The rational cycle
has exactly the prescribed valuations: cyclically shifting the carry
sum makes the numerator after each division odd, and the composition
returns to \(z\).

For \(R\) repetitions let \(V=Rs\), \(M=V+1\), and set
\[
x=[p q^{-1}]_{2^M}+t2^M,\qquad t\ge0.
\]
Here the residue is in \([0,2^M)\); it is odd, so \(x>0\).
These are ordinary positive integers. Their first \(R\ell\) edges
have exactly the word \(w^R\). Indeed the difference from the rational
cycle after \(i\) edges is \(d^i(x-z)/2^{A_i}\), whose remaining
2-adic precision forces the next exact valuation. The evidence also
computes every one of these integer edges directly. After that prefix,
it follows the integer's actual continuation; it never substitutes a
continued formal word.

The first family takes all 85 distinct rotations of the words
\[
(1),\ (1,1,2),\ (1,2),\ (1,1,1,2),\ (1,1,1,1,2),
\]
\[
(1,1,2,1,2),\ (1,1,1,2,2),\ (1,1,1,1,3),
\ (1,1,1,1,1,1,3),\ (1^{15},2),\ (1^{31},2).
\]
It uses \(R\in\{1,2,4,8,16,32\}\) and
\(t\in\{0,1,3\}\). All words have \(3^\ell>2^s\).
For \(3n+1\), this gives 1530 parameter cases and 1495 distinct
sources, of at most 1059 bits. The maximum prescribed valuation is 1056.
The largest first-descent index is 8; both \(D_{16}\)'s predicate and
the fixed-endpoint predicate hold on every case. At most one completed
moving-height block lies wholly inside a prescribed prefix.

The second family extracts each prefix of length
\(16,24,\ldots,512\) from the literal \(3n+1\) orbits of the first
five sources in the table and 4934522710657, retaining it precisely when
\(3^\ell>2^s\). There are 191 such seed-prefix occurrences. It lifts
\(R\in\{1,2,3,4,8\}\) repetitions with \(t\in\{0,1\}\).
The 1910 parameter cases contain 1738 distinct positive sources of at
most 5466 bits, with prescribed valuation at most 5464. The largest
first-descent index is 14, attained by the retained literal witness.
All sixteenth endpoints also descend. At most twelve completed blocks
are contained in a prescribed prefix. Counts of parameter cases do not
assert independence of samples or disjoint future orbits.

## Why increasing the prescribed period does not decide the question

For an expanding word with \(c=1\), the center has \(p<0\). If
\(2^M\ge2|p|\), any positive lift above satisfies
\[
qx+|p|\in2^M\mathbb Z_{>0},\qquad
x\ge\frac{2^M-|p|}{q}\ge\frac{2^V}{q}.
\]
Let \(k=\lfloor\log_2x\rfloor\). Suppose \(J\) completed blocks
all remain at least \(x\), and the prescribed word covers them all.
Each such block consumes at least \(k+1\) valuations, hence
\[
J(k+1)\le V\le\log_2x+\log_2q<k+1+\log_2q.
\]
Consequently
\[
q>2^{(J-1)(k+1)}.
\]
In particular, a fixed small-denominator expanding shadow cannot by
repetition alone prescribe sixteen non-descending blocks of arbitrarily
large positive lifts. This is a limitation of the forcing construction,
not a descent theorem: the actual continuation beyond its prescribed
bits is exactly what is unbounded by this argument.

The second family tests the natural response of allowing long periods
from actual adverse words, hence large denominators and compressed least
residues. Its finite survival does not establish a uniform exclusion of
such residues.

## Control maps and surviving pointwise gap

The identical integer block construction gives these exact native
controls:

| Map | Source | Successive block endpoints |
| --- | ---: | --- |
| \(3n-1\) | 5 | 5 at every boundary |
| \(3n-1\) | 17 | 41, 17, alternating |
| \(5n+1\) | 13 | 13 at every boundary |
| \(5n+1\) | 27 | 27 at every boundary |

None reaches 1 or a boundary below its source. The periodic lift family
is also run under each control map with the same words and parameters.
Among its nontrivial sources, 21 of 1524 \(3n-1\) parameter cases and
1506 of 1529 \(5n+1\) cases have no descent through sixteen blocks.
For the literal-prefix family, all 1910 \(3n-1\) cases descend, while
190 of 191 \(5n+1\) cases, using \(R=1,t=0\), do not. No infinite
divergence is inferred from these finite \(5n+1\) failures.

The negative-center bound uses the positive additive term; the
\(3n-1\) control can instead have a positive rational center that is
itself an integer cycle. But the bound applies unchanged to the expanding
\(5n+1\) shadows and does not stop their actual finite failures.
A native proof therefore needs more than that bound, carry positivity,
or the changing block clock.

For the original positive \(3n+1\) orbit let \(t_j,A_j\) be the
cumulative edge count and valuation at boundary \(j\), with the absolute
carry
\[
C_0=0,\qquad C_{t+1}=3C_t+2^{A_t},\qquad
2^{A_t}n_t=3^t x+C_t.
\]
The exact missing step is to force, for every positive odd \(x>1\),
either termination at 1 or at least one of
\[
(3^{t_j}-2^{A_j})x+C_{t_j}<0,\qquad 1\le j\le16,
\]
at the actual recursively chosen boundaries. No supplied estimate proves
it. Formally expanding words and a family of separately lifted sources
do not do so either. The first-test result leaves this pointwise gap open;
it is not evidence that a uniform bound must exist.

## Executable scope

From the repository root, run
`uv run --no-sync python wiki/research/models_computation/moving_height_blocks/evidence/main.py`.
The full check regenerates both shadow panels for all three maps and
checks the exact first-descent histograms. For \(3n+1\) it separately
tests every fixed sixteenth endpoint, distinct-source counts, and the
prescribed-bit coverage. The reduced `--quick` check covers the seven
literal examples, four native controls and three individual shadow lifts.
Both modes recompute the individual examples by repeated division and
the affine carry as well as by low-bit valuation extraction.

Two additional directed discovery searches are reproducible with the
local `evidence/produce.py`. The predecessor seeds are the first five
sources in the table and 27; the dyadic perturbation seeds are the first
five sources and 4934522710657. Their only retained new
boundary witness is L8370; they are not complete censuses of any interval.
The predecessor search tested 94910 distinct new starts and reached
first-descent index 14. The perturbation search tested 128596 distinct new
starts and reached index 11. These observations do not replace the
pointwise estimate or certify the whole universe of either construction.
