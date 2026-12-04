---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence
title: "Exact evidence for positive core transport"
desc: "Exact checks of core reduction, countable head families, record-charged occupation vectors, inverse search scopes and literal control cycles."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-28T04:35:47Z
---

# Exact evidence for positive core transport

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|arithmetic/]]: Exact original-source decoding, repeated blocks, increasing-run Pade forms, balanced-pair bounds and counterexamples to generic extensions.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|codes/]]: Integer and rational checks of return seeds, structured-code forms, unchanged-source windows, failed Padé margins and positive integer approximation certificates.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|continuations/]]: Exact positive-form lattices, repetition bounds, coupled-form witnesses and literal original-companion merger costs.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/_index|excursions/]]: Clone-contained exact checks for exponent precision, sparse bursts, paired return cones, original records and changing-center counterexamples.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exits/]]: Exact word guards, source-progressive merger certificates, cycle-head enumeration and positive sparse boundary reconstruction.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/growth_cones/_index|growth_cones/]]: Exact exploratory inputs for native admission, binary contact cones and repeated-window certificates.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|inverse/]]: Runnable whole-class inverse searches, literal merger inputs, excursion payment checks, separate forward oracles and original-source controls.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|kernel_lifts/]]: Exact defect indices, endpoint determinants, unchanged integer sources, primitive projection obstructions and aligned dyadic saturation.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py|main.py]]: ...

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/_index|phases/]]: Exact progression lifts, full-source counterexamples, tail payment certificates and fixed-dimensional form products.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|prefixes/]]: Recomputed cycle-head guards, all mixed-prime prefix realizations, finite inverse closure and original-source boundary controls.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/_index|renewals/]]: Exact source reconstruction, finite prefix certificates, primitive grouped products, renewal decoding and original-rank guard complements.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|selection/]]: Exact source, difference-form, equal-slope and positive-cone evidence.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/_index|window_propagation/]]: Replayable native source witnesses, primitive carry costs, rank controls and full gluing content.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|window_quotients/]]: Rerunnable integer lattices, source replay, quotient distances, deflation and source-specific zero controls.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|windows/]]: Exact relative bases, carries, residues, source replays and arithmetic counterexamples.

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The default run is the complete finite check. It uses the standard
library, exact integers and Fraction arithmetic, and tools.Checker.
All inputs are explicit in the retained code; no cached result, network,
solver or private file is read. Failed checks and exhausted search caps
produce a nonzero exit, including under Python optimization. Expected
runtime is about a minute or less. No result files are written.

The entry point checks these mathematical scopes:

- Incoming parametrization at all 83 targets h<=6,u<=41, for
  1<=ell<60: 7320 admissible incoming edges, with uniqueness and
  agreement against direct transitions from j<=12,v<400.
- Both source merger cases for 2<=j<=100,v<=1000: 8217 and 8267
  cases in the two parent residue classes. The full geometric-tail
  expression is checked at h<=12,u<=300. These target tests do not
  replace the analytic summation over all tails in L5150.
- All collisions for the 669-source panel j<=10,v<=201: the exact
  reduction has 301 core states in eight generations. Both the source
  coboundary and its occupation vectors are checked for N=1,...,50.
  The 301 initial core edges also satisfy the injection formula.
- Every induced trajectory from the 583 core sources of rank at most
  2^22, with 1122 distinct transitions and 76 zero-lag transitions.
  The maximum induced length is 25. Each transition's lag is compared
  with separately iterated literal Q hitting times. Cycles or exhausted
  caps would fail; they are not relabeled as unresolved successes.
- Four representatives of each of the three nested sparse layers,
  up to exponent 49157, including their time lags and primitive units.
- The full 6593-state rank panel beta<=2^26 with every prefix through
  length 80. Shortest paths to any smaller-rank source are recovered
  from every forward-prefix pair. The minimum 44 at (23,1) and its
  endpoint (4,695) are pinned as a mathematical witness, not a digest.
- Full radius-D undirected balls for both least mixed-prime CRT
  representatives, D=1,...,18. No capped search is counted as a proof
  of the ball assertion. The endpoint inverse trees use r=3,...,15
  and v in {1,5,7,11,13,17} when the endpoint is odd, through the
  r+1 length bound supplied by L5153's proof.
- The seven-odd-letter 27-to-121 path, preabsorption hitting times,
  and a postabsorption meeting; 150 unequal-time affine mergers and
  every n=13 mod 18 below 20000; every free negative-shadow word
  through length 16.
- The first two sparse bursts for odd r<401 and fixed third-layer
  centers for odd r<3000 with v_2(r+1)<=8. Binary center lifts use
  80 bits. Prefix and moving-center counterexamples, exact center
  recurrences for 200 letters from seven positive 3x+1 starts and
  four control representatives, and the four literal control cycles
  are checked. Bitlength identities are checked for n<4096.

These are author checks. The infinite-source reduction, its clock,
the all-parameter sparse progressions, and the delay theorems rest on
their retained mathematical proofs. The head-family legs additionally check:

- L5155's 117 prescribed tails r=2,...,10 and s=0,...,12,
  complete incoming reconstruction, correction vectors, and consecutive
  chains of every length 1,...,20. The full 22-letter witness is pinned
  by its successive integers and replayed at r=19 and r=3188665.
  The latter uses a large integer but only the short literal head.
- The ungated artificial four-cycle and its record-gated repair,
  plus exact rational physical occupation vectors at 150 horizons
  on six source labels.
- Seventy variable OOE blocks, at k in {1,2,3,8,16,32,64} and
  output tails zero through nine. Their incoming lists include explicit
  unequal-time multiplicities m in {1,2,4,8,16,32}. A second panel
  tests 300 occupation horizons on thirteen labels.
- L5156's 84 coupled tails d=1,...,12 and s=d,...,d+6, including
  the literal word, both smaller representatives, incoming reconstruction
  and exact correction. Twenty exponent classes are lifted modularly;
  six are materialized and replayed, with exponents 5,13,253,2377,1783
  and 208009. The s=0 complementary family is checked through d=30.
- L5157's combined grammar at 400 horizons on ten labels, including
  initial and later resets and three labels at one physical state.
  Unabsorbed paths at the final horizon are allowed: the check concerns
  the full vector identity, not eventual termination of this panel.
- Complete inverse-head cylinder catalogues through length twenty in the
  H and F root modes: 766 and 1430 minimal cylinders. Each has a literal
  positive representative. The common excluded exponent 354295 is checked
  modularly at ternary depth twelve; no density conclusion is inferred.
- All inverse words through length 48 at H and F for the eight exponents
  r=1+2*3^(d-1), d=1,...,8. The only smaller-source witness in these
  windows is the r=19 shifted head in mode F. Six complete odd-height
  searches at r=55,163,487 use height ceiling 256H in those two modes.
  A reached node cap fails the check rather than certifying absence.
- L5158's complete padding split b=0,2,...,12 for r=3,5,7,11 and
  v=1,5; 3948 distinct integer shadow paths through word length twelve;
  and the boundary y=2695, word 11101000, complement 107/3.

All inputs are formulas or explicit witnesses in the code, not saved success
output. No finite trajectory panel or successful evidence run proves the
open sublinear core energy bound or coverage beyond the stated search bounds.
