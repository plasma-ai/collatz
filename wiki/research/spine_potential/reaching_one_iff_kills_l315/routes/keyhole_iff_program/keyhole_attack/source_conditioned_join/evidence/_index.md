---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence
desc: |
  Exact joins and finite certificates for greedy and edit-budget failures,
  phase transport, inverse boundaries, whole-future pd labels, complete
  pd-return and integer-edit trees, source return charges, rational
  retraction and rounding controls. All-time edit cost 23 at seed 27 is
  checked on its complete finite alignment graph. Relative-carry checks
  retain actual quotients, natural pd controls and source-clock budgets.
tags: []
sources: []
created: 2026-10-21T09:11:27Z
updated: 2026-10-21T09:11:27Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence/main.py|main.py]]: ...

***

The author checks support the arguments in the
[source-conditioned joining sketch](../_index.md). They confer no independent
verification tier and establish no natural H1 example or whole-H1 exclusion.
From the repository root, run both commands:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence/main.py
```

The default is the complete check, with no quick or sampled variant. Runtime
is a few seconds. Arithmetic uses integers and exact `Fraction` values;
the only shared dependency is the repository's `Checker` and argument parser.
Required inputs are `assets/witnesses.json`, `assets/boundary_pd.json`,
`assets/pd_returns.json`, `assets/shadowing.json` and
`assets/relative_carry.json`,
resolved relative to the entry point. Runs
write no output files and use no private inputs, external services or Lean.
Every failed obligation exits nonzero, including under optimization.

## Exact coverage

- The literal words and both carry equations for
  `T^39(63)=911=T^41(27)`, with `27<63`, initial source depth six,
  an early parity change, and no displayed source drop below 63. The full
  terminating trajectory proves that 63 is pd against its entire future;
  its eventual two-cycle also shows that it is not H1.
- The retained 53-element set is checked for complete coverage of all
  terminal-success states and for the exact closure property in
  [the greedy argument](../inverse_policy.md). Exclusion of 911 then proves
  the controller's failure at every depth by induction. Removing its
  successful state 1 is a negative control and must fail. There is no inverse
  depth cutoff in this certificate.
- Eight explicit members of the
  [phase counterfamily](../phase_transport.md): every `r` from 1 through 4
  and initial source depths 2 and 7. The checker independently follows the
  actual source, both predecessor paths and the candidate word; verifies the
  original bound, exact valuations, and loss of the next odd guard; and checks
  the precise parameter domain. The all-precision conclusion is the prose
  construction, not these eight examples.
- Finite-horizon transport for `r=0,...,4`, every binary word of length at
  most six with one-count at most `r`, and every lower endpoint `1,...,12`,
  with upper endpoint larger by `3^r`. These are 3780 inputs and 930
  integral word pairs. Both actual paths and their exact positive difference
  are checked on the integral pairs. The nonintegral pairs test the claimed
  equivalence of integrality.
- Exact inverse closures along all 40 source states from 63 through time 39,
  including nesting, retention of 63, and recovery of 27 at 911 under source
  maximum 3644. The separate 19875/16543 control verifies the literal join,
  peak 477008, and the complete small inverse closures under early source
  maxima 29813 and 44720.
- The [boundary identities](../boundary_balance.md) on every source seed
  `1,...,48` and every time `0,...,8`: 432 cuts, of which 343 have no
  return to the root and 89 contain its cycle. The checker includes the
  reciprocal and depth balances, the summable correction bound, and every
  change of boundary vertices when the source advances. The cycle at
  `x=1,H=8` is a negative control for omitting the no-return hypothesis.
- The deep-pd boundary family at depths `22,24,40,64`, including both
  complete closures and the strict boundary-mass increase. The exact
  inequality `32^20>27^21` and the initial odd-run depths check the
  inputs to the written whole-future pd reduction; no eventual Collatz
  convergence is assumed for these seeds.
- The exact first-run control `T^8(4863)=T^30(4263)=124658`, with
  both paths at or below that endpoint, their literal words and carry, and the
  complete 209-vertex closure with minimum 4263. It rejects an extension
  of the one-step boundary failure to all initial odd runs of multiples
  of three; no H1 property is asserted.
- The [pd-ancestor controls](../pd_ancestors.md) at
  `T^31(63)=319`, using the entire known future to 1. The inverse
  closure below `653312` receives the exact future-score labels from this
  pd root. The word with gap 11 gives seed `435541`, depth one and
  score three. The shorter, equally integral gap 5 gives `6805` and
  score six, detecting the omitted pd-threshold hypothesis.
- The reset grid has roots `x=5,9,...,997`, odd inverse counts
  `r=0,...,7` with `3^r | x+1`, and gaps `g=1,...,15` with
  `2g>=3r-2`. There are 1837 integral candidates; all their actual
  words, carries and strict height comparisons are checked. Precisely 27
  decrease, all with `r=g=1`. The arithmetic classification does not
  require or assert that every root on this grid is pd; the pd conclusion
  is conditional on that premise. Actual full-future pd is checked on
  the separately named controls.
- The missed-join family at `h=8,26,44`, including exact word `110`,
  original descent, depths one and two, and both entire futures to the
  two-cycle. The literal `75 -> 113 -> 170 -> 85` path pins the
  temporary ascent that the monotone reset policy excludes.
- For every reset-grid root, all integral `101` powers through its
  exact ternary budget and the first nonintegral power beyond it are
  checked. This checks the guards, actual words and positive endpoints,
  not an H1 property of those roots.
- Every whole-future pd root in `1,...,511`: 298 roots, 1683 non-root
  path nodes and 720 first returns. The checker follows every legal inverse
  branch until its first pd return, failing if the proved length bound is
  reached without a return. It checks literal words, endpoint carries,
  depth and odd-count bounds, and the exact return charge in `0,...,5`.
  Each label is independently compared both with the entire terminating
  future and with the proved finite attained-score cutoff. The all-even
  return of length nine at 319 detects an erroneously smaller length bound.
- Six materialized ternary phase traps of depths `1,...,6`, all with
  known futures consisting of an initial odd run, a power-of-two tail and
  the two-cycle. Every vertex of each complete first-return tree is above
  its root. Six further exact parameter sets for the
  [arbitrary-return-cap construction](../pd_return_controls.md) retain
  an actual smaller joining word. Their modular exponent conditions,
  minimal contracting odd count and complete residue trees are checked;
  these trees have 55 non-root path nodes in total. The first two smaller
  joins are also materialized and followed literally. The larger roots
  remain exact formulas with compact exponents; they are not expanded.
- Both words, carries and whole-future pd inventories of
  `T^31(63)=319=T^33(27)`. Every segment between consecutive pd positions
  is checked against its complete first-return tree, and the non-pd
  initial segment from 27 is checked as an interior path. The source-clock
  count offset is checked on actual extended paths to every pd endpoint
  of the retained common future. This checks the path composition, not an
  exhaustive expansion through that many returns.
- The terminal-only-pd failure at `31`: every seed `1,...,30` is followed
  to its entire two-cycle tail, exactly 27 reaches 31, and its score is
  nine at depth two. The complete first-return tree includes 27 as an
  interior state and has no pd endpoint below 31.
- The monotone-return failure at 319: the complete trees at
  `319,251,167,111` check every permitted smaller continuation and every
  interior state. Their exact four-anchor closure and lower bound 63
  certify failure at every number of monotone rounds. The actual 27 join
  retains the growing pd anchor 445 and the parity change at index two.
- The [source return cost](../source_return_cost.md) on seeds
  `1,...,128` and times `0,...,64`, all 8320 cuts. Whole-future labels
  verify the charge bound, exact telescope and integer form of the pd
  density inequality. Every tested odd pd state whose successor is
  non-pd has its entire remaining odd-run gap checked; this is the local
  input to the conditional H1 defect estimate. The cycle `1,2,1` checks
  why the exact minimum-return count requires nonperiodicity. These
  convergent controls do not test an observed H1 asymptotic.
- The [rational retraction](../ternary_retraction.md) on every reduced
  positive `a/3^q` with `1<=a<=64`, `0<=q<=4`: 236 states. Every
  path is followed to its first natural state; the exact rank loss, number
  of odd steps, positivity and edge retraction are checked. Four literal
  rational words include `13/27 -> 11/9 -> 7/3 -> 4` and the smaller
  rational predecessor `125/3 -> 63`.
- Every inverse word of length at most six at endpoints `1,...,16`:
  2032 words, of which 1922 remain positive throughout. Each positive
  branch checks actual numerator parity, exact rational successor and
  denominator rank. Every nonintegral state is checked against its integer
  attachment. Paths which cease to be positive are outside the proposed
  supplier's domain. The arbitrary-excursion conclusion is the prose
  invariant, not a bounded-word extrapolation.
- The rounding family at depths `5,11,17,23,29,35`. Actual parity
  words, the rounded seed's complete power-of-two future, the alternative
  `110` join, strict original bounds, and finite attained-score labels
  check the all-parameter argument's inputs. The finite-word edit costs
  follow from these literal words and the written one-count bound.
- The [exact integer match law](../integer_edits.md) on all 2016
  pairs `1<=v<u<=64`. The first forced mismatch and the decrement of
  binary valuation are checked. Literal edit alignments at 31/27,
  63/27 and 19875/16543 also check every signed update used, both actual
  words, the original bound and the first meeting. The 63/27 common-tail
  extension rejects treating the first-meeting horizon as a bound on every
  later joined word.
- Complete edit trees for all `1<=m<n<=12` through two edits: 1550
  path nodes and 134 terminal path nodes. The checker includes every
  match-block length and permitted edit, actual states and the uniform
  first-meeting bound. An independent enumeration through elementary
  single-step moves has exactly the same terminal set.
- The exact all-time minimum edit cost 23 for a smaller join of 27.
  Literal words for seeds `1,...,27` and the two-cycle check the entire
  finite futures, giving 71 source states and 34 candidate states. Every
  one of the 2414 labels is checked for type and sign; every diagonal
  label is zero, and all 7242 directed edge inequalities hold. Every
  original lower seed has initial label at least 23. The retained
  27/1 alignment to the state 2 supplies the matching upper bound.
  Increasing its initial label is a negative control. Infinite-time
  coverage follows from the closed graph and the telescoping proof,
  including all repeated cycle traversals.


- The [relative-carry transition](../relative_carry.md) on all 1024
  ordered pairs of seeds `1,...,32`, through 24 paired steps. Every
  predicted candidate bit, signed count change, actual integer quotient
  and equality terminal is checked. The separate `4,1 -> 2,2` control
  pins an actual meeting with nonzero primitive carry.
- The complete twelve-step nonterminal carry loop, its ordinary and
  plus-one affine formulas, its quotient residue and every state bound.
  The equality equation at every loop state excludes positive natural
  meetings at equal times. Altering one retained carry state must fail.
- All 10240 local inputs with odd source in `1,...,63`, candidate in
  `1,...,64` and initial count difference `-2,...,2`. The checker follows
  the entire actual source odd run, measures its omissions and nonzero
  carry valuations, and checks the local cancellation and score bounds.
  There are 110 inputs where the product bound forces cancellation.
  Whole-future scores on every ordered seed pair `1,...,64` also check
  all 1783 positive score-deficit windows and their exact product cost.
- The [natural loop family](../carry_controls.md) at depths
  `210,211,212,226`, including the literal retained `d=210` seed.
  Both actual words, ternary-unit odd parts, complete loop states,
  original-source height and disjointness of the two displayed path
  sets are checked. Exact integer inequalities check the all-parameter
  whole-future pd reduction and the exclusion of different-time prefix
  meetings. Independent attained-score evaluation also gives source
  score `3d` and candidate score `3d-5` on these four instances.
- The omission family at second depths `2,3,5,8,13`, with initial
  depths `20(E+4)`: actual words, the core endpoint, all carries,
  original height and whole-future initial pd status. A separate family
  at `E=18r+5`, `r=0,1,2,4`, puts `E-1` omissions on an actual
  whole-future pd run beginning at `2^E-1`. Its candidate stays below
  the original source bound and reaches one; its displayed path is
  disjoint from the displayed source path even with different times.
  Nonzero carry valuations are at most one in both families.
- The omission-free valuation family at depths `2,8,16,32`, including
  every exact carry through the initial common odd block and the whole
  source pd label. These controls separate the two local resources.
- A four-period prefix of the complete symbolic paired words, beginning
  at common-run depth thirty, is lifted to an actual positive natural
  source with original candidate one smaller. Every paired state and
  both actual words are checked. The long-run score identities are
  checked at depths `30,31,64,101`, offsets throughout each run, and
  the first eight later run starts for both fixed bridges. Full
  positional H1 is established by the written infinite argument,
  not this prefix; no positive natural decoder is supplied.
- Source-clock transport on odd source seeds `3,...,31` through time
  64 and the retained depth-210 source through time eight, each paired
  with candidates one and one below the source. Every consecutive pd
  interval wholly within that range has its exact charge and local
  product measured, and the candidate score bound is checked at every
  time of the interval. Positive lower bounds ensure this check is
  not confined to vacuous negative estimates. The general terminal
  criterion still rests on its proof and unproved H1-dependent supplier.
  The checked totals are 1050 intervals, 1912 time positions and eleven
  strictly positive lower bounds.
- The complete source future of 23 rejects the artificial endpoint 17
  obtained by halving a plus-one coordinate. Actual words from 23 and
  22 also check their later join at 20, so the negative control is not
  misread as an exclusion of different actual joins.

The literal inputs were obtained by exact trajectory evaluation, finite
closure generation, the displayed parameter constructions, and a finite
shortest-path computation for the edit labels. The checker
validates the inputs' mathematical properties rather than trusting a discovery
log or a file digest. It checks the edit labels' inequalities rather than
rerunning their discovery. The finite invariants and their proved inductions
can certify the stated all-depth or all-time exclusions; a finite trajectory
census without those reductions could not do so.

## Limits and current verification record

The complete branch, positivity, finite-horizon transport, general
counterfamily, monotone-closure, eventual-height-absorption, boundary,
conditional H1 ancestor, and all-parameter reset arguments are author-recorded
in the neighboring pages, as are the finite-return bounds, source-clock
completeness, all-parameter phase traps, exact original-source return costs
and conditional H1 charge-defect estimate. The executable checks cover the
stated finite instances and the invariant certificates. The general rational
retraction, conditional least-H1 consequence, integer edit horizon and
sparse-comparison extraction are also written author arguments. The checks
do not independently
verify those universal proofs. The relative-carry local cancellation,
full-H1 transfer, source-clock terminal criterion, all-parameter natural
controls and complete symbolic H1 construction are also author proofs.
Their finite checks neither supply the missing arithmetic cost bound
nor confer an independent tier. H1 forcing of a strict minimum decrease remains
open, as does every stronger pruning claim the counterfamily does not address.
In particular, the conditional theorem constructing infinitely many
depth-one ancestors of a hypothetical natural H1 source rests on its proof,
not on an observed H1 example or on the finite grids.
