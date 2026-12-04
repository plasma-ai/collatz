---
name: research/models_computation/ordered_phase_cover/evidence
desc: Exact replay of complete words, native controls, nonzero filters, common-integer covers and correlated binary and ternary residue windows.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T14:25:53Z
---

# research/models_computation/ordered_phase_cover/evidence

[[research/models_computation/ordered_phase_cover/_index|..]]

[[research/models_computation/ordered_phase_cover/evidence/joint_certificates.py|joint_certificates.py]]: ...

[[research/models_computation/ordered_phase_cover/evidence/main.py|main.py]]: ...

[[research/models_computation/ordered_phase_cover/evidence/native_windows.py|native_windows.py]]: ...

[[research/models_computation/ordered_phase_cover/evidence/shell_envelope.py|shell_envelope.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

The default checks every finite assertion used by the associated claim proofs:
all 32737 positive binary profiles of lengths 2--16; all 87916 positive
coprime compositions of r<A<2r through length ten; 149 primitive noncoprime
words through length seven; the exact one-interval tail constants and all 33
exceptional finite words; the complete native controls; the declared subset
and integer-propagation cells; both mandatory wide words and explicit kernel
filters; all 4,728,720 triples of the correlation word; and the exhaustive
valuation-pruned adjacent-gap and length-two interval tests on the long word.
It also checks the finite signed-subset test and the explicit zero-compression
counterexample; all 647 two-run and 16 period-two exceptional words; the
39 positive cumulative candidates, both mandatory positive filters, exact
eight- and ten-time duals, seven Green filters, a bounded constant repair,
the mixed-Green one-pulse counterexample, and the linear-norm tail constants.
The nonzero-lift checks add all 1958 declared band image cases, exact
Hermite forms on the named windows, 42 retained nonzero filters, nested
endpoint valuations, the critical coefficient-cost examples, and every
entry of the tested signed spatial equations. They also enumerate all
131072 subsets of the 17-phase profile with window, cardinality and
compression kept jointly, and the first 18 columns of each 306-phase
profile for both marginal counts.
The same checks remain active under `python -O`.

`--quick` is a smoke run: it omits the long word and exhaustive triple loop,
reduces composition and noncoprime ranges, and reduces the signed-subset sample.
It does not establish the full inherited finite statements. The sparse,
periodic and retained-filter checks run completely in either mode. The
image census is reduced to 294 cases, the joint cube to 8192 subsets,
and the mixed-prime subset enumerations to at most 12 rungs; the
18-column marginal enumerations are omitted. Neither
invocation proves uniform filter existence or an ordinary descent consumer.
The claim checks take tens of seconds to a few minutes; the
certified common-integer checks described below lengthen the full run. Its exhaustive
word and interval checks dominate the work. Arithmetic is exact integer and rational
arithmetic. The exact Hermite forms use the repository's declared
`python-flint` dependency; other checks use Python and the shared
repository Checker. No discovery solver is run.

## Inputs and independent reconstruction

`assets/wide_word.json` and `assets/prime_word.json` retain the two 306-letter
proper-denominator profiles, with full gcds one and 929. Their words are the
sole mathematical input; all native phases, conductor, ranks and differences
are reconstructed. `assets/correlation_word.json` is the 306-letter universal
triple-separator counterexample. `assets/interval_word.json` is the
15601-letter short-interval counterexample. All words use the original unit
injection; no rational phase is rounded to an integer.

`assets/kernel_filters.json` contains the source rotations, cancelled windows,
96 integer coefficients and signed compressed integers for the two successful
filters. The checker recomputes their full polynomial products, native
numerators and congruences. It needs neither a lattice search nor trust in a
cached success report. The discovery procedure is described in the research
sketch; verification uses only integer and rational arithmetic.

`util/core.py` supplies the arithmetic primitives. Its valuation window uses
the least collision-free modulus, with a brute-force and deep-residue check.
`util/digits.py` enforces a single odd integer vector in both temporal
directions. No dependency on temporary files or external search output
is present. The driver uses the shared Checker protocol and exits nonzero on
any failed obligation.

## Filter inputs and checks

`assets/positive_filters.json` contains the complete words and integer
antiderivatives for 39 positive candidates, their specified windows and
expected strict-certificate outcomes, and both mandatory positive filters.
These were discovered by rational linear programming with exact
reconstruction, bounded integer search, or integer lattice reduction.
`util/filters.py` recomputes the complete source, ordered gaps, convolution,
window, original-D implication and exact size result. A retained outcome
flag is checked against fresh arithmetic, never used as a premise.

`assets/green_filters.json` retains seven complete Green-filter inputs,
the eight- and ten-time duals, the seven-time positive witness, the bounded
constant correction and the positive one-pulse forcing with mixed Green
sign. The long words are referenced by asset name and exact rotation;
other complete words are included. Every D and C_i is regenerated.
The checker verifies TP=DU, TQ, the positive numerator, complete
cancelled windows, exact compression and native controls. All 17 shifts
of the seven-time positive witness are checked. Neither approximate
optimization, a discovery transcript nor cached success is required.

The same helper generates every finite two-run and period-two exception
from its stated domain, including all C_i, and checks the explicit tail
constants. Required counts detect omitted cells or endpoint choices.
No finite test is claimed to establish the uniform intersection of the
Green sign cone, cancellation kernel and linear norm ball.

## Nonzero lifts, images and exact fibers

`assets/endpoint_filters.json` retains seven complete source profiles,
42 integer filters and the selected disjoint mixed-prime pairs. A source
is either a complete exponent word or the stated minimum rotation of a
retained long word. Window lengths, suffix cancellations and endpoint
values are mathematical inputs, not solver logs. The checker regenerates
all C_i, the full D, exact dyadic clearings, every column congruence,
coefficient norms, balanced and restricted-signed membership, and every
strict size and valuation certificate. Both mandatory original gcds,
one and 929, are checked without replacing D by a factor.

`util/lifts.py` computes integer image lattices by exact Hermite normal
form and checks the triangular normalization modulo two. The finite
mod-three balanced endpoint tests supplement the unbalanced image theorem;
they do not prove a universal balanced version. The generic cost examples
and the failure of one-layer sign separation at wider heights are checked
on their full matrices. Valuation counts use exact dyadic entries, and
the invalid fixed-four truncation is explicitly distinguished from them.
The mathematical definitions and retained tables are in the
[[research/models_computation/ordered_phase_cover/nonzero_lifts|nonzero-lift construction]].

Neither a cached Hermite form nor a discovery reduction is trusted.
The checker recomputes every image and tests each retained filter directly.
These checks establish the declared finite observations, not a uniform
coefficient bound, nonzero restricted collision or ordinary unit descent.

## Source-bound qualification

The finite arithmetic does not reprove Rhin's analytic result. The infinite
single-interval, sparse, periodic, positive-gap, forced-zero and linear-norm
bounds, including the nonzero and short-collision consumers, consume the
qualified published measure L328. Their proofs disclose
its claims-checked, proof-not-verified
source standing. The explicit tail constants are recomputed here.


## Common-integer and complete-level covers

The full driver also runs `util/integer_checks.py`, which owns these domains:

- All 9950 declared binary signatures and their positive-edge counts;
  complete native valuation controls and pair tests on both 306-letter words;
  144 exact rational interval-visit checks and the repeated-terminal scope
  counterexample. Wider language cutoffs printed by `band_language.py`
  use numerical logarithms only for exploration, never as exclusion premises.
- Ordinary cylinder trees for minima [3,10^10] and
  [328190936991,802957416616], both empty without a depth truncation;
  native maps through minimum 1001, the declared wider-ratio intervals,
  and exact long confined prefixes of lengths 16,64,256.
- Full-conductor common residue tests, their 19/5 shallow counterexample,
  both complete long words and all native controls. Finite subset tests
  exhaust the cells through (29,46) and sample 512 choices each at
  (41,65),(306,485) with a fixed seed; these samples are not universal claims.
- The exact common-level interval/congruence/digit covers, compared with
  66070 band words and 8373 native words in 216 perturbation families;
  every depth-four assignment at (306,485), and every depth-eight assignment
  at (15601,24727), checking the same integer at both ends. Both full
  long-word perturbation families are excluded, not sampled.
- Materialized/streamed agreement on seven cells and three end policies;
  the complete streamed (15601,24727) and (190537,301994) band covers,
  with 1023 and 28241 states, no capped leaves and no ordinary completions.
- Certified 256-bit logarithms and floor sums covering every r<=2^37,
  5715 candidates, 964 coarse survivors and 46 automaton residuals,
  all discharged by newly executed integer cylinders. Certified 120000-bit
  logarithms and the common continued-fraction prefix cover all 17613 upper
  convergents through zero-based index 35227. No cached scan is read.

All exact helpers resolve assets relative to this evidence folder. The two
complete long words in `assets/` are reused; no success JSON is an input.
`band_audit.py` fails if an enclosure, endpoint, residual height, coverage
count, or finite certificate does not meet its declared obligation.
The whole retained run generally takes several minutes; the high-precision
logarithms and continued fractions and the complete streamed polynomial are
the additional substantial work. Only exploratory displays use the declared
mpmath dependency; all finite exclusion decisions use integers and rationals.

For these added checks, `--quick` replaces 120000-bit CF coverage by 2048 bits
and omits the two large streamed covers. It still covers r<=2^37 and the
associated integer height intervals, but does not warrant q_35227 or the
large common-level state counts. The older reduced domains described above
also remain reduced. No mode proves uniform cover emptiness, a cheap signed
nonzero quotient, arbitrary-height exclusion, or a smaller ordinary cycle.

## Correlated native residue windows

The full driver includes all seven groups from `util/native_checks.py`.
They also run separately:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/native_windows.py
```

This exact evidence covers the finite assertions of
[[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]],
[[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021]],
[[theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_index|L11022]]
and [[theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_index|L11023]],
and the numerical overlap in the conditional consumer of the open
[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|L11024]].
The domains are:

- Literal native forward/backward decoding and exact mechanical-response
  comparisons; stopping-subset bijections at M=4,8,12,16 with dense counts
  4,64,1024,9949. The comparison enumerates all common-level profiles at
  (3,5),(5,8), and the declared four profiles at (41,65).
- Six fixed forward minimum-window tests through (190537,301994),
  including the eight survivors at M=64 and empty window at M=72.
- Full-numerator two-end joins at (41,65),(306,485),(15601,24727),
  (190537,301994), and the complete one-level families of both long words.
- Five phase joins through (190537,301994), with the same rank, level
  and integer at both ends. Independent literal decoding agrees on the
  two smallest cells. The two incompatible independent realizers at
  (17,27) are retained explicitly.
- Exact reflected coefficients and all translated CRT windows for the
  three cells through (15601,24727), rational reciprocal-weight
  countermodels, altered-anchor countermodels, and all 512 profiles of
  the (17,27) paired decoder against its 16 possible odd minima.
- The original (13,21) endpoint survivor, the failed direct real-set
  invariances, exact circular collision counts and negative Dirichlet
  kernel, and the elementary finite-cutoff inequalities.
- Complete native control cycles, the rational phases 19/5 and 5/7,
  and every C_i and original conductor gcd of both 306-phase witnesses.
  Each long rational phase is compared to its same-phase CRT integer
  lift in the stated real window; no phase is rounded.

`util/residue_cubes.py` constructs the forward cubes;
`util/end_numerator.py` streams full numerators and endpoint joins;
`util/end_phases.py` joins the native phase cubes; the remaining `end_`
helpers check the exact decoder and countermodels. Assets are read from
this evidence folder, not from temporary research output. Large subset
lists use integer arrays only with checked moduli that prevent overflow.
No floating comparison decides an exact count or exclusion. The default
additional work takes a few minutes, dominated by the largest phase
join and subset sorts.

For this entry point, `--quick` omits the two largest endpoint/phase
cells, most forward-window cells and the largest translated-window
example. It does not warrant the omitted counts. The same obligations
remain enabled under `python -O`. `--exploratory` additionally prints
floating absolute-Fourier and finite strip diagnostics; those displays
are explicitly excluded from theorem evidence. Neither invocation
proves the uniform joint-count bound, an all-height consumer or ordinary
unit-cycle descent. The mathematical scope and failures are retained in
the [[research/models_computation/ordered_phase_cover/residue_windows|native-window account]].

## Norms, returns, positive majorants and support spacing

The full driver also runs `util/joint_checks.py`. Its affected checks
can be run independently, including with optimization enabled:

```sh
uv run --no-sync python -O wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

The entry point uses the shared Checker and declares seven groups:

- Complete native return compositions, induction-set equality at
  (17,27),(41,65),(306,485), and both full 306-phase words, all native
  controls, terminal 1 and rational 19/5,5/7. Original gcds stay 1
  and 929 on the long words; all their phases are kept rational.
- The exact two-adic norm valuation with its boundary increment and
  conservative Parseval consequence on all 53 positive coprime words over
  {1,2,3} of lengths 2--4, including the boundary counterexample.
- Every band subset in the 36 coprime positive cells with
  2<=r<=18, r<A<2r and A-r-1<=12: 35042 exact resultants. The
  specific-root comparison covers all 58 pairs (cell,p|D) with
  r>=5,A-r<=12, and detects strict relaxation in 15.
- The literal three-interval norm escape at (306,485). The checker
  rebuilds its complete word, D and every C_i from its endpoints,
  then computes the exact integer resultant and size comparison.
- The base-216 separate-residue countermodel, k=6 with all moduli
  2^M,3^n for M,n=1,...,18.
- Exact rational positive shell certificates for every common class
  in the four cells (17,27),(41,65),(306,485),(15601,24727).
- Both signed one-bit displacements across every class of those
  four cells; full selected-class translated CRT windows at the
  three larger cells; every retained pair's support denominators,
  full-modulus congruences and spacing inequalities; parity and
  Sidon extraction countermodels at E=12 and N=64.

`assets/norm_escape.json` retains the literal interval endpoints,
complete word, D, all C_i and exact resultant. Its endpoints came
from a numerical search, but its replay needs no search or floating
input. `assets/native_clusters.json` retains exact selected classes,
CRT points and bit masks. The full check regenerates those complete
products and their maxima; the assets never substitute for the
calculation. The largest has 8388608 entries. The checker verifies
that integer-array operations cannot overflow before performing them.
The existing long-word assets are reused rather than copied.

Arithmetic decisions use integers and fractions; SymPy computes
integer resultants and NumPy sorts bounded unsigned integer arrays.
Printed decimal approximations of shell bounds are display only.
The full run takes seconds to a few minutes and writes no required
output. Inputs resolve relative to the evidence directory. No
temporary files, private paths or cached success reports are needed.

`--quick` restricts the band census to r<=12 and A-r-1<=7 and omits
the (15601,24727) full kernel, one-bit and translated-window scans.
It still rechecks the exact support inequalities on all retained
pairs, and the norm escape in full. It does not warrant omitted
finite counts. Neither mode proves a uniform anchored count, an
arbitrary-height or noncoprime exclusion, or strict ordinary descent.
The [[research/models_computation/ordered_phase_cover/joint_majorants|mathematical account]]
states these limits and the live multi-bit input.

## Shell envelopes and nonmonotone certificates

The full driver also runs `util/shell_envelope.py`. Its six groups
can be reproduced independently, with optimization enabled:

```sh
uv run --no-sync python -O wiki/research/models_computation/ordered_phase_cover/evidence/shell_envelope.py
```

The declared domains are:

- Complete native controls and both 306-phase proper-denominator words,
  retaining every cyclic numerator, the full conductor and gcds 1,929;
  exact return-induction cube comparisons reuse the native coefficients.
- The four specified negative-conductor cells and a 256-bit rational
  logarithm enclosure certifying the continued-fraction prefix, including
  the two consecutive upper convergents used by L11031.
- All 1275 permitted local odd edges with odd 3<=h<=101, 35700
  common-class configurations for the stated five depth pairs in
  coprime positive cells with 3<=r<=50 and r<A<7r/4, 370 positive
  shell-weight checks, and the exact constants in L11030's implication.
- The nine larger-level path recurrences at K=1,2,3 and N=16,32,64,
  with positive native edges, including the exact count 100629.
- The complete common-class join at (94,149), its four tags for the
  single integer 6011, and its actual unit successors and empty common
  minimum interval.
- Every common class and shell in the 16 cells listed in the
  [[research/models_computation/ordered_phase_cover/shell_envelopes|shell-envelope account]],
  from (5,8) through (190537,301994). This checks the H8 inequality
  on that finite domain, U<r in each cell, the exact rational brackets
  refuting upper-convergent monotonicity, and the maximum tested H8 ratio.

All decisions use integer or rational arithmetic. Decimal approximations
are display only. The program reconstructs the full native cubes and
shell counts; no cached output, scratch files or private paths are inputs.
The default takes a few minutes and writes no required output.

For this entry point, `--quick` omits the three largest shell cells
(15601,24727),(79335,125743),(190537,301994). It therefore does not
warrant L11031 or the asserted maximum ratio over all 16 cells. Both
modes retain the complete native controls, algebra checks, common-height
test and larger-level recurrence tests. The uniform H8 estimate remains
open. The checks do not prove an arbitrary-height or noncoprime exclusion,
an ordinary descent, or the full cycle conjecture.
