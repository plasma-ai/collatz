---
name: research/g0_cycles/trace_integrality/cofactor_slices/evidence
desc: "Replay full cofactor rows, coupled repairs, paired-run smoothing and exact isolation certificates with all signed source modes."
tags: []
sources: []
created: 2026-10-28T01:11:11Z
updated: 2026-10-28T06:26:19Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/evidence

[[research/g0_cycles/trace_integrality/cofactor_slices/_index|..]]

[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

The default runs all eighteen mathematical helpers sequentially, typically in
about twelve seconds; allow two minutes and four GiB. Python, SymPy, NetworkX
and the repository tools are the declared dependencies; no Lean, external source
file or private scratch input is used.
All arithmetic is integer or rational. The shared Checker and explicit
failure guards remain active under Python -O. The entry point regenerates
all intermediate outputs before they are consumed. Generated JSON stays
in ignored output/; cached success is not evidence.

The asset `assets/inputs.json` specifies thirteen actual integer source
words, their multiplier and forcing, and the selected saturation primes.
The first twelve are the retained small product/normalization inputs from
the sibling source_selection owner. The thirteenth is the positive odd-gcd
source e=(1,1,1,1,2,3,1,2,3), b=2617. It is distinct from the separate
mass-one denominator-2617 source. The helpers read the sibling retained
near-source asset to check input provenance, and reuse its full-basis,
literal-decoding and state-formula helpers. These paths resolve relative
to the files in an ordinary clone. No outcome is imported as an input.

The coverage is explicit:

* `util/cancellation.py` recomputes one-step and iterated stacked forcing
  and cofactor kernels. Fixed prime sequences have no valuation cutoff.
  The singular b=-85 repair includes seven as well as 29. It constructs
  thirteen lower targets, including period-prime-square and singular cases.
* `util/transport.py` recomputes every signed mass row, trace of actual
  source states, literal closure, original rank and primitive shift-orbit
  identity for those outputs. Eight regular-source multipliers require a
  denominator sharing a factor with admission. It also checks the
  determinant-seven cross-density returns and original rank on repetition.
* `util/support.py` checks precisely the two fixed singular (8,12) cells.
  Polynomial common-factor and full-matrix support decisions agree on all
  their integral lower targets. It is not a larger cycle census.
* `util/planes.py` retains raw source directions, safe kernel directions
  and every stage's reduced basis, up to signed dyadic rescaling. It
  exhausts each independent pair by exact mixed-power branches or the
  complete literal exponent range. All fourteen distinct outputs pass
  the actual cofactor test; rational scalar coefficients are allowed.
* `util/anchors.py` checks 1,764 adverse rational coefficient pairs, the
  shared-prime CRT example at modulus 135, and all 256 source-anchored
  unmixed planes in those directions. The order/interval rule agrees
  with all 585 literal heights. Every plane output is replayed through
  the original signed certificate.
* `util/partitions.py` checks all 2,305 source support subsets, retaining
  2,067 with full rational source support. It verifies equality of the
  scalar residual and complete cofactor denominators, proper-period
  heights and rank inequalities against all 2,850 literal heights.
  Its twenty-four outputs pass the complete signed certificate; fourteen
  lie outside the plane output set, giving twenty-eight pairs in the union.
  Source-relative height counts identify the exact overlap.
* `util/cut_amplitudes.py` checks all 298,475 density cells with
  2<=K<=1200 and 3^K<2^A<4^K, enumerates every positive word in the five
  surviving cells and verifies both exact tail inequalities for L2661.
  It also checks 899 literal cuts, 80 full admissions, all recombination
  and block identities, and the sign and primitive-rank counterexamples.
* `util/binary_amplitudes.py` compares every binary forcing subset with
  every possible integer starting amplitude on the retained sources and
  the ordinary fixed source. Two and three schedule repetitions and the
  actual ordinary 5-to-1 rounding failure are checked. The uniform
  no-new-return theorem is the separate monotonicity proof for b=+/-1.
* `util/cofactor_envelopes.py` constructs all 3,888 declared order
  envelopes, checking odd-content cancellation, literal powers, integer
  states and original rank. Its fixed-phase adaptive graph checks 1,223
  initial values and 82 displayed returns including dyadic copies.
* `util/cofactor_projection.py` regenerates 6,313 arithmetic traces and
  their period-free return graphs, with 2,711 candidate odd states counted
  by source. It constructs 2,593 distinct cofactor candidates, 1,056 with
  positive-letter valuation profiles and 211 distinct such profiles. It
  checks idempotence and every defect row, then all 2,026 nonzero legal
  one-phase repairs, including phase zero. There are seventeen descending
  source-target pairs, all decided by full determinant admission and rank.
* `util/projection_witnesses.py` checks the positive-unit majorization law
  on 30 valid cofactors, with 19 strict cases; the explicit rational
  fixed-point obstruction at ordinary operator parameters; the actual
  ordinary minimum-envelope failure; and the two-stage five-map splice.
  It reconstructs the b=2617 target of maximum 21209 from its signed
  envelope and checks all 81 phase alignments, each requiring at least
  three prefix levels. Its fixed witness data is written explicitly in
  the helper and on the owning mathematical pages.
* `util/projection_transport.py` independently of the generator builds
  the direct phase mass matrix for every one of the seventeen repairs.
  All full rational source-support tests, signed mass and source-state
  rows, literal returns and original-rank comparisons pass. Proper-period
  averaging retains and checks every separate shift orbit. This is an
  author replay, not independent mathematical verification.
* `util/coupled_profiles.py` checks all K=2,...,1200 for the one-height
  determinant bound and the exact tail certificates, four specified
  rational density controls, and 320 complete signed relation-lattice
  cells through K=40. The capped list in `util/short_relations.py` is
  compared only for its empty/nonempty decision. The helper reconstructs
  the 2,593 arithmetic cofactors and 1,056 legal ones, adds three
  adjacent-row profiles for 214 profiles counted by source, and checks
  3,769 one-height cases and 9,605 legal nonzero two-height cases. Every
  candidate receives exact full-residual, literal-row and original-rank
  tests. All forty-nine descending pairs have complete signed replay;
  four source matrices are singular and six targets reduce primitive
  period. Twenty-nine pairs occur in no one-height repair in this family.
  The ordinary-operator cone witness (7,22,68) has no admitted repair.
* `util/relaxed_geometry.py` reconstructs the minus-17 source perturbation
  by 395/256. It verifies the full dyadic cofactor, all signed rows,
  maximum 8051/128<91 and the failure of a literal positive power word.
* `util/two_level_extrapolation.py` checks all legal two-level parameters
  on the thirteen fixed sources, the ordinary fixed cycle and the
  specified rational denominator-59 source. The latter has four
  parameterized exterior images; all raise original rank. Every reflected
  word is also tested for an interior two-level repair; none has one.
  The general rank obstruction is the separate written argument.
* `util/integer_quotients.py` reconstructs all 138 prescribed source
  quotients by powers m^r below their minima, with floor, nearest and
  ceiling offsets. It checks the preceding-row residue and forcing
  identities, eleven legal vectors and nine profiles, then all of their
  coupled repairs. Seven signed descents coincide with outputs of the
  preceding coupled-profile generator. That file is generated earlier
  in the same entry-point run, never used as a cached premise.
* `util/local_quotients.py` constructs every binary local quotient graph
  at r=1,2,3,4 and each of the three offsets. All recurrent components
  are retained, including the paired-one r=2 ceiling component and its
  signed coefficients. It checks the fixed denominator-1631 local
  nonrotation whose maximum increases. These graphs cover all periods
  at the stated local precision, but do not establish actual integer
  source admission.
* `util/paired_runs.py` uses exactly seven fixed 2-run lists:
  (3), (4), (2,4), (2,5), (3,4), (8), (2,3,3,4,4). Their minimal
  positive odd forcing and every state are recomputed. It checks the
  full forcing/cofactor multiplier, the complete residual equivalence,
  actual-state fifth, primitive period and strict 17/20 centered maximum
  bound. Every integral smoothing receives a full signed certificate.
  At E=5 and E=25 it checks respectively 70 and 1,306 legal coupled
  cases, obtaining two and eighteen descending words. Only the best
  word in each test receives signed replay; all others have literal
  integer and rank checks. The full coefficient vectors are regenerated
  in output/paired_runs.json. Both tested carry changes fail to preserve
  D/5. Every whole-block subset is tested on those same fixtures, with
  only the empty selection admitted. Finally it checks the sparse binary
  isolation bound through K=1200, the complete six and 126 positive-word
  exceptional cells, all thirty legal adjacent residual cases and both
  exact infinite-tail certificates.

The six controls with no lower same-density output are the maximum-43
five-map source, the maximum-91 minus source and its negative ordinary
mirror, the maximum-seven minus source and its negative ordinary mirror,
and the maximum-three five-map source. This construction does not exclude
their genuine changed-density returns.

The algebraic image, power-pair, residual-order, amplitude, projection,
paired-run and rank arguments are written in the owning pages. L2661,
L2664 and L2665 use their written reductions and L328's qualified
published input; the program verifies only their stated finite reductions
and exact tail certificates. L2663's full conditional result is a written
source-algebra and state argument, not an inference from seven fixtures.
Other finite computations validate the specified instances and classes;
they do not establish ordinary-source coverage, independent verification
or L526. Negative ordinary sources keep their sign, and changed forcing
is never substituted for a positive ordinary integer source.
