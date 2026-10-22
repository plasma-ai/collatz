---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence
desc: |
  Exact finite checks of natural score envelopes, literal signed
  blocks, same-value reciprocal panels, mixed-run core transport,
  the exact integer boundary correction, consecutive pd jumps,
  pointed rank recurrences, literal reciprocal resets, joint three-run
  values, coupled bridge truncations, complete content, and local
  threshold costs, with arbitrary nested forcing and finite ternary phases.
tags: []
sources: []
created: 2026-10-21T09:15:18Z
updated: 2026-10-21T09:15:18Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/main.py|main.py]]: ...

***

This evidence belongs to the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|literal-unit signed-norm investigation]].
It is author evidence, with no independent verification tier.

From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/main.py
~~~

The standard library and the repository tools package are the only
dependencies. The run writes no files, needs below 2 GiB, and normally
takes about two minutes. Default and quick modes have
identical coverage. Every failed obligation exits nonzero, including
under optimization.

The exact input file assets/blocks.json records:

- Six pairs of rank and expected odd core for the family \(D=25r\),
  at \(r=2,3,4,5,8,12\). The seed and every sampled state are
  reconstructed from the modular definition. The checker compares
  the original integer matrix determinant with the separate
  kernel construction, checks row and column gcds, exact binary
  and ternary content, the same residue threshold, and the
  infinite-tail pd inequality.
- Four fixed natural one-run panels, from seeds \(31,127,511,4095\),
  with their signed inverse vectors and determinants.
- The twenty first-return profiles \(1\leq g\leq4\),
  \(1\leq L\leq5\), with retained geometric truncations and
  signed deltas. Actual natural prefixes realize each profile.
- The score domain \(1\leq n\leq63\), through time 96.
  Each future maximum is certified by the exact natural
  score bound past a computed horizon; no arbitrary lookahead
  defines pd. The checked inequalities concern the score drop,
  its support on pd times, and the count bound.
- Sharp examples at odd-run depths \(5,43,101\). Seed 31's
  termination after 67 shortcut steps proves its selected pd
  status. The other two use the written infinite-tail bound,
  without a termination assumption.

The four-index signed block check uses a member of the same
natural long-block family. It verifies both its nonzero transfer
matrix and its zero action on the particular produced prefix
\((1,-3)\), distinguishing the two norm questions.

The exact input file assets/mixed_runs.json records seventeen panel
cases with their positive natural seeds and construction parameters.
Some cases use different ranks on the same seed:

- Eight pairs of consecutive runs. Three are members of the
  isolated-zero pd family at ranks \(2,4,6\); the other five
  cover every scalar phase for separating zero lengths two
  and three. The checker verifies the signed core formula,
  the pre-return cost, the exact first-row gcd in the isolated
  case, all row and subsequent column contents, and the final
  primitive value one.
- Five nonconsecutive bridges. Their zero/one run lengths are
  \(1,1,1\); \(1,1,2,2,1\); eighty-one runs of length one;
  \(1,8,1\); and \(1,10,1\), beginning and ending with zero.
  Retained polynomial coefficients include the first reciprocal,
  the entire forcing polynomial and the produced new block.
  The correction is computed both as an evaluated convolution
  tail and as a finite integer sum of literal units. The last
  bridge has correction \(16\,3^{31}v\); omitting it changes
  the actual determinant's negative sign to a positive sign.
  Both complete and incomplete convolutions are covered,
  including an incomplete convolution whose boundary still vanishes.
- Four first-overlap panels, with family parameter
  \(k=1,2,3,6\) and ranks \(4,8,12,24\).
  They test the first active three-run transfer, both actual
  core substitutions, exact binary and ternary content, and
  the lower estimate against the original panel threshold.

Each retained seed is recomputed from the specified positive
finite-profile congruence. Its entire prescribed prefix and
three-times-one-count zero padding are checked against literal
shortcut iteration. The endpoint bound certifies all later scores
below the first padded zero; finite comparisons then decide pd
for the selected positions against the entire future. This uses
the author-tier-0 finite-profile completion argument. It does
not assume termination or assert H1 for any control.

The exact input file assets/pd_jumps.json adds fifteen natural
completion seeds, with their explicit finite profiles:

- Eight two-run profiles use initial depths \(A=6,12,24,48\)
  and bridges of one or two zeros. Every rank
  \(1\leq q\leq E-A-(g-1)\) is checked, for 120 panels in total.
  The two chosen pd points are consecutive across their gap.
  The checks retain the real core contraction, exact first-row
  content and primitive value one for a single zero; two zeros
  check the sign change, primitive rows and columns, exact binary
  valuation, the common later primitive value, and the transported
  residue threshold.
- Four general bridges use zero/one run lengths \((20)\),
  \((1,10,1)\), \((1,5,1,4,1)\), and \((25,4,3)\), starting
  with zero. Later blocks have \(q=1,\ldots,10\), hence total
  ranks two through eleven. The retained later reciprocals use
  coefficients past their first return. Original matrices are
  compared with the fixed-horizon convolution, the exact rank
  recurrence, and its stronger integer congruence. Respectively
  ten, five, seven and ten ranks have nonzero boundary corrections;
  these corrections are included, not discarded.
- Three finite chains have \((D,m)=(20,2),(20,5),(25,8)\).
  Every pd position in each of their \(m\) nonfinal runs is checked,
  along with the next pd point, the score phase and the contracting
  gap. Exact run-start cores still grow after the optimistic
  binary rank allowance. No infinite natural realization is
  inferred from increasing the finite chain length.

The exact input file assets/return_phases.json retains three further
natural completion seeds as binary strings, avoiding interpreter limits
on decimal integer conversion:

- Two three-run profiles have \(b=1,2\), depths
  \((300b,450b,675b)\), and literal bridges
  \((011)^{4b-1}0\), \((011)^{6b-1}0\).
  Every coefficient and reciprocal phase is checked through the old
  pd-prefix lengths \(35,69\), and the later ranks \(36,72\).
  Both first reset coefficients are retained and compared with actual
  trajectory coefficients. All selected pd states have a whole-future
  certificate. Ten two-block and seven canonical pointed panels check
  the original signed values, exact phases, ternary clearings, binary
  valuations, complete original row/column contents and transported
  residues. The rank pairs are exactly
  \((4,4),(12,18),(13,19),(16,22),(25,36),(35,36)\) for
  \(b=1\), and \((24,36),(25,37),(28,40),(69,72)\) for
  \(b=2\). The pointed ranks are respectively \(4,18,19,36\)
  and \(36,37,72\).
- One four-run completion has depths \(600,900,1350,2025\).
  Its two consecutive triples check a two-block panel and a canonical
  pointed panel each, on the same natural orbit. Six joint three-run
  panels then use ranks
  \((4,4,4),(24,36,54),(25,36,55),(25,37,55),(28,40,58),
  (69,72,108)\). These include both signs, all three first reset
  boundaries and later truncation phases. The checks compare the
  actual matrix with the full three-core formula and all three
  transported terms, including both endpoints and the exact total
  ternary clearing. Binary contents and all row/column gcds are
  removed before the same value is compared with its transported
  threshold.

These larger original matrices are evaluated by direct column
differences, independently of the reciprocal formulas. For a depth
gap \(\delta=d_j-d_{j-1}\), replace original column \(j\) by
\(2^\delta M_j-3^\delta M_{j-1}\). Below row \(j\) the
entries vanish; the diagonal is \(2^{\delta-1}\). Both facts
are checked on every actual matrix. Back substitution on rows and
columns after the first computes its Schur complement. The product
of the column factors divided by the triangular diagonal product
is exactly \(2^{r-1}\), giving the original determinant.
The eight-row and twelve-row boundary cases also agree with
independent fraction-free Bareiss elimination. This exact triangular
method avoids a larger determinant search.

The exact input file assets/coupled_panels.json retains nine natural
completion seeds as binary strings, covering fourteen original panels:

- Six small controls test the full polynomial forcing. Three have
  depths \((20,28,F)\), \(F=57,58,60\), and rank four in each
  block, with incomplete first and later convolutions. Two have
  depths \((40,62,F)\), \(F=106,109\), and the nonconstant first
  reciprocal \(1-3X^3\). One has depths \((200,320,520)\)
  and ranks \((8,2,2)\); its coupling starts before the last
  block and requires the accumulated constant forcing. Every
  third forcing vector is retained. The inverse vector from the
  separate original kernel agrees in every coordinate.
- The completion with depths \((500,800,1282)\) and bridges
  one and four zeros has pd-prefix counts \(21,33,1282\).
  Its panels at ranks \((20,32,52)\) and \((21,32,52)\)
  test first coupling at the prescribed long-block ranks and
  the next available old rank. Their full primitive values are
  equal and exceed \(3^{500}\). Another completion adds five
  zeros before the ordinary padding; at ranks \((20,2,2)\)
  it realizes the full odd column content five. Every extra
  zero and the unchanged infinite-future bound are checked.
- The completion with depths \((100,160,260)\) and single-zero
  bridges tests ranks \((p,4,4)\), \(p=1,2,3,4,5\).
  Complete primitive phases are one, the large negative value,
  and the common large positive value. Both sign crossings,
  every full content factor, and each transported lower residue
  are checked on the original matrices.

All fourteen matrices are evaluated by direct column differences.
The eleven cases of at most fourteen rows also use Bareiss
elimination and the separate integer kernel. These checks support
the finite formulas, not an inference from the sampled minima.
The fixed-anchor complete-convolution restriction is a written
inequality argument, with no finite search standing in for it.

The exact input file assets/nested_panels.json retains three natural
completion seeds as binary strings:

- One five-run profile has depths \((20,28,60,90,135)\), with
  literal bridges \(0110110\), thirty zeros, \(0110\), and three
  zeros. The block ranks are \((4,4,4,4,5)\) and \((1,1,1,1,1)\).
  Every forcing polynomial is retained. The general construction keeps
  all earlier blocks and their incomplete coefficient intervals. The
  produced vector agrees with the separate literal kernel, and its
  final determinant agrees with Bareiss. Every block endpoint is also
  checked against its original leading matrix by column differences.
- Two four-run profiles, with \(b=1,2\), have depths
  \((100b,150b,225b,350b)\) and single-zero bridges. Their ranks
  are the canonical \((4b,6b,9b,14b)\). The checker reconstructs
  all literal branches and whole-future pd certificates, the inverse
  pulse at indices \(19b,19b+1\), two exact zero-force blocks,
  the original endpoint values, and every row, column and binary
  content. The first three full primitive values are one. The fourth
  has exact binary content \(342b+2\), no odd content, and a
  primitive value larger than \(3^{100b}\). The 33-row case also
  compares the separate kernel and Bareiss determinant.

All four constructions check every individual integer rank update,
the weighted ternary divisor of each nonzero block polynomial, the
necessary endpoint inequality, and the finite zero-force budget.
Every finite interval's available ternary precision is checked against
the same actual integers. Primitive thresholds and the block telescope
restore both endpoint contents. These finite checks do not prove an
infinite density law; the nested-telescoping page gives its argument.

The original matrices are generated from the shortcut trajectory,
not defined by the determinant formula they test. The reciprocal
and kernel constructions are then compared with those matrices.
These finite checks support implementation fidelity. The universal
selection, cost and threshold-classification statements rest on
the proofs in the mathematical pages. No finite coverage is used
to assert H1, natural H1 exclusion, or a uniform same-value norm.
