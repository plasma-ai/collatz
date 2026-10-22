---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence
title: Exact first-pair wall evidence
desc: |
  Deterministic integer digit and Toeplitz-wall checks for D=5,13,7153;
  boundary-aware ANL frame checks over Q and F_2; and witnessed rejection
  of the explicitly aligned finite patch coding at every declared radius.
  Includes a reduced quick mode and exact collision inputs.
tags: []
sources: []
created: 2026-10-19T00:00:00Z
updated: 2026-10-19T12:21:57Z
---

# Exact first-pair wall evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence/main.py|main.py]]: ...

***

This is the single implementation for the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|first informative coding test and its post-mortem]].
The entry point is [main.py](main.py). It uses only standard-library
mathematical code and the shared `tools.Checker` and `evidence_parser`.
Failure exits are live under `python -O`. The successful outcome is a
witnessed rejection of the declared coding, with all instrument checks
passing; success does not assert that a coding exists.

## Execution and inputs

Run from the repository root in its prepared environment:

```sh
NW=wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/evidence
uv run --no-sync python "$NW/main.py"
uv run --no-sync python "$NW/main.py" --quick
```

The default took about one minute on a single CPU thread; the reduced mode
took under two seconds. A 128-column determinant batch through row 42 was
profiled before the full computation. There is no internal time limit.
The default and reduced runs, an optimized-interpreter full run, and two
deliberate corruption checks were executed: changing the expected plus
row-8 value from 41 to 42 fails the fixed control; adding 1 to the computed
plus target entry at (3,70) fails Theorem 3.1 at (3,69). Each produced exit 1
under `python -O`, while the unaltered runs exited 0. These are author
checks, not independent review.

The exact control inputs are [assets/controls.json](assets/controls.json).
They fix the six anchors and the row-0 and row-8 collision values, which
are recomputed, not accepted as cached answers. The other input is
`wiki/theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/windowed_table.csv`.
The checker reads its six relevant rows, checks the exponent pairs,
conductors, preceding conductors, \(\beta=0\), offset-zero and recorded
return conventions, and reconstructs the canonical bases. It does not run
or import the historical table generator.

`util/walls.py` implements the digits, determinants and independent small
controls; `util/frames.py` checks finite field frames; `util/coding.py`
checks functionality. Standard output contains JSON records for parameters,
anchors, alignment, wall statistics, fixed witnesses, each field census,
each coding test and the conclusion, interleaved with named checks. No
output file is needed by a later run. Required inputs resolve relative to
the entry point, with no private path or cached receipt.

| Parameter | Default | `--quick` |
|---|---|---|
| Target rows, inclusive | \(0..32\), 33 rows | \(0..8\), 9 rows |
| Target columns, half-open | \([64,2112)\), 2048 columns | \([64,96)\), 32 columns |
| Ring precisions | \(q=8,16,32\) | \(q=8\) |
| Square radii | \(1..8\) | \(1,2,8\) |
| Source patch rows, inclusive | \([-8,40]\) | \([-8,16]\) |
| Source patch columns, half-open | \([75,2139)\) | \([75,123)\) |
| Common wall rows, inclusive | \([-8,42]\) | \([-8,18]\) |
| Common wall columns, half-open | \([54,2141)\) | \([54,125)\) |
| Determinant digit halo, half-open | \([12,2183)\) | \([36,143)\) |
| Streamed digit indices, half-open | \([0,2183)\), all moduli | \([0,143)\) for 5,13; \([0,1705)\) for 7153 |
| Sign cases per alphabet/radius | \(+\), \(-\), joint without label | Same |
| Pure parity test | Separate \(\mathbb F_2\) alphabet | Same |
| Total coding tests | 96 | 18 |

Negative wall rows are constants: row \(-1\) is 1 and every row below
it is 0. Negative digit columns, if requested by the periodic accessor,
use the extension justified by the checked base return; the stated halos
need no negative digit. Return at 4, 12 and 1705 is checked for both signs;
minimal period is not asserted. The quick mode omits rows 9 through 32,
most columns, radii 3 through 7, and precisions 16 and 32. It retains the
full recorded return checks and the radius-8 row-8 controls.

## Direct determinants and finite symbols

Every nonnegative wall entry is ANL's Toeplitz determinant of size \(m+1\).
Bareiss elimination swaps rows on a zero pivot, returns zero on a singular
remaining column, and checks the remainder in every exact division.
Matrices are keyed by their actual \(2m+1\) digit diagonals. Identical
periodic matrices are computed once, including across signs when their
data really coincide. The exact value is reused for \(\mathbb Q\),
\(\mathbb F_2\), and every \(\mathcal A_q\); no field frame formula
is used in wall construction.

The safe shortcut \(m\geq P\Rightarrow S_{m,n}=0\) follows because
columns 0 and \(P\) of the matrix are identical. For the two small
periods it is checked directly at rows \(P,P+1\) in every column class,
for both signs. No target row reaches the target period 1705. Direct
small checks include all 170 binary Toeplitz segments through row 3,
compared with rational elimination and permutation expansion, with the
Hankel reversal sign retained. Signed matrices also exercise row swaps,
late pivots, singular columns and the empty determinant. Each wall has
27 additional rational-elimination controls: rows 0 through 8 at columns
64, 65 and 76.

For each integer the wall retains its value, its finite valuation when
nonzero, and exact-zero information. The finite coding alphabet is
\((x\bmod2^q,\min(v_2(x),q),[x=0])\), with valuation slot \(q\)
for zero. Its definition and size bound are on the result page. Pure
\(\mathbb F_2\) uses parity only. A specific control distinguishes
0 from the nonzero multiples \(2^q\) and \(-2^{q+1}\), despite their
identical residue and capped valuation.

Patch keys contain the ordered symbols, with no coordinate or sign label.
Period-residue lookup is only an implementation cache: exact patch tuples
are interned, both computed source walls are checked for period-12
repetition on their entire declared support, and each reported first
collision is rechecked at its actual two coordinates. Repeated-input and
ambiguous-class counts are distinct. Conflicting later observations mean
outputs unequal to the first output registered for that patch. All-zero
exact source patches are counted separately, as are centers at or above
the proved period-zero bound; the computed all-zero row lists are printed.

## Figure 1 coordinates and hypotheses

The indexing is read against ANL arXiv v2, printed page 10, Figure 1.
For a completed zero square with top-left \((t,l)\) and side \(z\),
put \((a,b)=(t-1,l-1)\) and \(\delta=z+1\). For
\(0\leq k\leq\delta\):

| Edge | Coordinate | Edge | Coordinate |
|---|---|---|---|
| \(A_k\) | \((a,b+k)\) | \(E_k\) | \((a-1,b+k)\) |
| \(B_k\) | \((a+k,b)\) | \(F_k\) | \((a+k,b-1)\) |
| \(C_k\) | \((a+\delta-k,b+\delta)\) | \(G_k\) | \((a+\delta-k,b+\delta+1)\) |
| \(D_k\) | \((a+\delta,b+\delta-k)\) | \(H_k\) | \((a+\delta+1,b+\delta-k)\) |

The first four edges are nonzero. Their ratios, with these orientations,
are \(P=A_1/A_0\), \(Q=B_1/B_0\), \(R=C_1/C_0\),
\(S=D_1/D_0\). Exact rational division is used over \(\mathbb Q\);
over \(\mathbb F_2\) the only nonzero denominator is 1. No real-valued
approximation is used.

The zero-component census is independent in each field. It considers
four-neighbor components only in nonnegative rows. Row 0 has the known
nonzero row \(-1\) above it. A component meeting either horizontal
boundary or the last computed row is classified as cut; it is not called
a completed finite window, even when its observed part looks square.
Components reaching the proved periodic zero tail are identified separately.
For every remaining component, the test checks a full square and an
entirely nonzero inner frame, including corners. Outer identities require
all four outer edges, including their endpoints. The declared rectangular
boundary is never glued cyclically during this census.

Theorem 3.1 is checked at all cross centers in rows \(-1..41\) and
columns \([55,2140)\) in the default, with the negative row counted
separately: 87,570 nonnegative centers and 2,085 row-\(-1\) centers
per wall and field. Theorem 3.3 checks all geometric ratios and
\(PS/(QR)=(-1)^z\). Corollary 3.4 checks
\(A_kD_k/(B_kC_k)=(-1)^{zk}\) for every \(k\), and Theorem 3.5
checks the four outer terms at every \(k\) on complete outer frames.

Corollary 3.6 is checked separately against the direct determinants. Its
negative rows, row \(-1\), and digit row are counted first. Positive
entries within completed zero windows use the zero branch. Outside those
windows, a nonzero \(S_{m-2,n}\) gives the Desnanot–Jacobi quotient.
Otherwise, \(S_{m-1,n}=0\) selects the bottom inner-frame quotient;
\(S_{m-1,n}\ne0\) selects the outer quotient. The actual window
coordinates determine \(k\). A cut zero component, a missing cross
neighbor or a missing completed frame is excluded explicitly. These branch
counts partition all 87,654 positive-row positions per wall and field.
This is a check on completed data, not a proof of the converse infinite
wall-builder theorem.

## Default coverage

Here `windows` counts completed zero squares, `cut` counts boundary
components, and `outer` counts windows whose entire outer frame is present.
The last three columns are the positive-row quotient branches of
Corollary 3.6. The output also gives side-length histograms, zero-cell
counts, boundary examples, base/zero branches, each exclusion and the first
applicable location for every checked formula.

| \(D\), sign | Field | Windows | Cut | Outer | DJ quotient | Bottom quotient | Outer quotient |
|---|---|---:|---:|---:|---:|---:|---:|
| 5, + | \(\mathbb Q\) | 521 | 2 | 520 | 2084 | 1042 | 0 |
| 5, + | \(\mathbb F_2\) | 521 | 2 | 520 | 2084 | 1042 | 0 |
| 5, - | \(\mathbb Q\) | 521 | 2 | 521 | 2086 | 1042 | 0 |
| 5, - | \(\mathbb F_2\) | 521 | 2 | 521 | 2086 | 1042 | 0 |
| 13, + | \(\mathbb Q\) | 1043 | 1 | 1042 | 8335 | 870 | 1390 |
| 13, + | \(\mathbb F_2\) | 1563 | 3 | 1561 | 4862 | 2086 | 695 |
| 13, - | \(\mathbb Q\) | 1041 | 3 | 1040 | 8343 | 865 | 1386 |
| 13, - | \(\mathbb F_2\) | 1563 | 4 | 1562 | 4866 | 2081 | 694 |
| 7153, + | \(\mathbb Q\) | 1536 | 3 | 1535 | 78486 | 1571 | 2112 |
| 7153, + | \(\mathbb F_2\) | 7446 | 362 | 7235 | 26068 | 10849 | 7078 |
| 7153, - | \(\mathbb Q\) | 1483 | 3 | 1482 | 78389 | 1618 | 2129 |
| 7153, - | \(\mathbb F_2\) | 7382 | 342 | 7177 | 25910 | 10649 | 6988 |

The outer quotient of Corollary 3.6 is absent, hence untested, at \(D=5\)
over both fields. Its Theorem 3.5 identities do have complete outer frames
and are checked. All three quotient branches occur at both larger moduli
over both fields. No synthetic source sequence is used to fill a missing
branch. A side-one zero square does not supply a bottom-quotient location
with two zero predecessors.

## Reduction modulo powers of two

The ring reductions check the cleared polynomial identities of Theorem 3.1,
Corollary 3.4 and Theorem 3.5 at their declared supports. For Theorem 3.5
the four literal fractions are cleared using their integer denominators;
there is no inverse of an even residue. These checks alone determine no
quotient at a nonunit.

For every tested \(q\), the output separately counts the literal
division denominators in the rational checks as all units, a nonzero
nonunit residue, a nonzero integer reducing to zero, or an exact zero.
It counts the ratio origins, the extra denominators in \(PS/(QR)\),
the inner and outer frame identities and each Corollary 3.6 quotient separately.
Exact zero denominators cannot occur at the eligible complete rational
frames; zero pivots for the DJ branch are routed or excluded by the branch
census. Denominator tests concern these literal formulas, not every
possible cancellation or alternative rule.

For example, of the 78,486 eligible rational DJ quotients at \(D=7153\),
sign +, the \(q=8\) classification gives 42,624 unit pivots, 35,503
nonzero nonunit residues and 359 nonzero integers reducing to zero.
The corresponding sign - numbers are 42,200, 35,787 and 402. None of the
nonunit cases is licensed as a ring division by this output. The
\(\mathbb F_2\) census is separate, rather than a reduction
of the rational zero-window list.

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/first_pair|result account]]
states the exact coding kill, source qualifications and next test. This
instrument tests no exhaustive class of carry-sensitive replacements for
ANL Corollary 3.6 or Robertson Lemma 7.1.2, and establishes neither
NW-CARRY-FRAME nor NW-TO-WCM.
