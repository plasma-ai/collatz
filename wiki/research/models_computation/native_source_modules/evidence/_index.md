---
name: research/models_computation/native_source_modules/evidence
title: "Exact native module and price evidence"
desc: "Exact native modules, signed Schur updates, saturated endpoint rows, certified odd-coset minima and fully priced degree projections."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-30T03:49:09Z
---

# Exact native module and price evidence

[[research/models_computation/native_source_modules/_index|..]]

[[research/models_computation/native_source_modules/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/models_computation/native_source_modules/evidence/main.py`.
The same command with `python -O` retains every check. The default checks
the full domain; there is no quick mode. Allow ten minutes with the
repository's Python and python-flint dependencies. It needs no network,
external files, private input or optional solver.

The optional `--part source_kernel_price` reads the two public input files
`wiki/theory/models_computation/L11248_primitive_bm_height_bound/evidence/assets/counterexample.json`
and `native_words.json` beside it. These supply the 119-sign kernel rows
and their unchanged 193-sign original source. The replay reconstructs
all native endpoints, exact ranks and saturation, the complete original
affine matrix, all denominators and contents, the determinant price lower,
the least-image integer coset minimum and a full rational dual for the
real minimum. Seven primitive dyadic endpoint repairs pay their entire
source-zero correction, with actual valuation distinguished from native
contact precision. Rational scalar controls retain the full coefficient
content; both a rank-three example and the complete native degree-61
zero-image space limit the determinant argument. The latter retains a
saturated useful/zero pair and three exact growing-content witnesses. The
construction uses no numerical optimizer or cached output and takes
less than one minute. Its generated result goes only to ignored `output/`.

The optional `--part face_transport` reconstructs five exact native head
optima and four complete window updates. Its `assets/face_transport.json`
contains rational inputs from coefficient optimization and exact linear
separation: two Farkas witnesses excluding continuation in a recorded old
dual face, one exact wider-degree restricted minimum, three exact minima
of the entire departure seminorm, and two seven-term Farkas witnesses
excluding zero-departure dual reselection for the specified old/new head
pairs. A third adaptive test has opposite nonzero signs. The original
five head certificates are read from `assets/joint_contacts.json` and
`assets/first_odd_contacts/`; no generated verdict is an input.
The replay reconstructs every native coefficient, all primal and dual
constraints, the removed and added boundary rows, and all original
primitive prices. It uses no discovery optimizer. These finite decisions
do not bound a cofinal source-conditioned rate. Allow one minute for
this reduced part.

`assets/specifications.json` declares the unchanged originals, maps and
orders. `assets/rectangular_witnesses.json` holds accepted integer coefficient
witnesses from the unequal-degree nearest-plane and coordinate-descent
search. Their provenance is this finite construction; they are not asserted
optimal. The checker independently reconstructs every contact matrix,
its saturated integer kernel and useful image, then checks each retained
row's coefficients, image and complete original price. It also verifies
the four declared zero-image cases. All other polynomial constructions,
states, full denominators, contents and selected representatives are
recomputed. Disposable exact
results are written to ignored `output/`; cached successes are never read.
The implementations in `util/` are exact finite constructions from the
displayed mathematical specifications. They use the shared `Checker` and
fail on a rejected obligation under ordinary or optimized Python.

The optional `--part dyadic_contact`, `--part exact_offset`,
`--part completion`, `--part inverse_geometry`, `--part degree_completion`
and `--part first_odd` select explicitly reduced
coverage. With no selection, all original and additional domains run.
The first three parts reconstruct
their inputs from the finite source/order lists and explicit constructions
in the corresponding modules under `util/`; their output JSON is not an
input or a required data asset. The inverse_geometry part also reads the
exact input certificates described below; it never reads generated outputs.

The degree_completion part reconstructs the full source-preserving
polynomial multiplier coordinates, 25 one-extra-degree rows, 19 neighboring
bank mixtures and their corrected images, 17 contacts on all four control
cycles, and 70 exact unit-order transition matrices. Its independent
`util/surplus_certificates.py` replay reads `assets/surplus_contacts.json`:
17 exact rational primal/dual witnesses generated by full signed
coefficient optimization. Seven certify the entire real minimum; ten
retain an exact feasible upper and lower without asserting a minimum.
The replay reconstructs the actual original source, every coefficient,
all high contact equations, the two complete source images, least clearing,
entire affine content, real dual and rounded odd-image price. It uses no
discovery optimizer. Fourteen rows satisfy the ordinary-source degree
ceiling; all seventeen have every high window nonzero. Finite prices and
cross-order transitions supply no uniform signed-height estimate.
Fifteen surplus prefixes are nonrepeating. The N=27,M=124 and N=871,M=200
prefixes contain the terminal cycle, with first repeated state 2 at
times 69,71 and 112,114 respectively; the replay verifies those controls.

The first_odd part reconstructs 395 positive ternary window systems and
15 signed/quinary control systems, retaining the literal first-odd clock,
the largest original odd part, and the full signed price. It checks the
fixed ceiling-source failure and five geometric controls. The nine files
in `assets/first_odd_contacts/` contain complete rational primal and dual
witnesses for nine full surplus-space minima on nonrepeating native
prefixes; six also contain exact head-only witnesses. Their provenance
is direct native-coordinate optimization followed by exact rational
reconstruction. They contain no cached verdicts or claimed prices.
The replay regenerates the complete source, every high and low coefficient,
every dual equation, and the least clearing, full original content,
primitive endpoint and actual price. It also checks the finite forms of
both head-to-full price implications and the stronger first-odd bounds.
The large source is retained through cut 564, before its first repeat.
No numerical optimizer, private input or asymptotic inference is used.

The seven groups are 56 full-module instances, 35 normalized differentials,
56 saturated contact lattices, 14 full-width boundary lifts, 22 coupled
contacts, 78 useful-quotient lifts and 63 source-affine Hankel instances.
The module group uses orders 2,3,4,6,8,12,16,24 at seven originals/maps.
The normalized group uses 4,8,12,16,24 at those same originals/maps.
The saturated group uses sources 27 and 871, those five orders, and each
distinct degree in (n-1,floor(3n/2)-1,2n-3), in both representations.
The full-width group uses precision 16 in both representations.
The coupled group uses the two positive ternary originals through order 24
and four signed/quinary cycles at orders 4,8,12. The quotient group uses
three representations through order 40 at the two originals and the same
four control cycles through order 12. The Hankel group uses all seven maps
at 2,3,4,8,12,16,24,32,40.

Checks include complete native endpoint identities; the full module
determinant and differential value; contact, degree and clearing; the
saturated integer kernel through a unimodular Hermite transformation;
exact image and kernel transformations; retained representative membership;
prescribed-boundary coefficients and their entire original content; the
source-affine determinant identity; compulsory two-content; primitive
valuation; parity reduction; the reduced inverse scalar; and its local
Smith-pole bound. The declared domains contain the (3x-1) cycles through
5 and 17 and (5x+1) cycles through 13 and 17. The cycle through 1 is also
included where explicitly listed above.

In the original seven groups, LLL, nearest-plane and finite sums of reduced rows produce candidates.
Their exact membership and prices are checked; they are never called
shortest representatives. Floating logarithms display prices or rank a
finite candidate set and carry no theorem predicate. The integer and
rational obligations remain exact regardless of that ranking.

The additional domains reproduce the finite statements in the
[Schur argument](../schur.md) and [full-conductor proof](../full_conductor.md):

- Schur matrices at every order through 48 for originals 27 and 871,
  and through 20 for the four signed/quinary control cycles: 120 normal
  orders, 61 unit orders and 114 complete updates, including singular
  intermediate orders and signed innovations.
- Seventy unequal-degree lattices with 66 retained useful representatives.
  The total coefficient count is 3n and the precision is 2n-2, with
  n=12,20,28 at 27/871 and n=8,12 on the controls. The five allocations
  are (n,n,n), (3n/2,n/2,n), (n/2,3n/2,n), (n,n/2,3n/2), and
  (n/2,n,3n/2). Every representative's complete integral split is checked.
- Every odd-ending prefix of length 2 through 120 at those six sources:
  390 exact endpoint-zero rows, with least odd clearing, primitive
  polynomial content, actual source value and the plus-map guard equality.
- Eighteen complete endpoint-zero saturations: (source,m,d)=(1,3,2)
  and (27,4,2); (m,d)=(22,11),(38,19),(54,27),(54,41) at 27/871;
  and (22,7),(22,11) at each control. The index-three fixture is included.
- Every unit parity order d through 40 at 27/871 and through 16 at
  each control: 108 exact ordinary/normalized odd-coset minima. All use
  exact Gram bounds and parity neighbors of convex breakpoints; 61 also
  undergo independent exhaustive rectangle enumeration. Fifty-four
  cases with d<=8 independently compute the saturated contact lattice,
  its odd image determinant and the entire polynomial determinant.
- Fifty-four exact comparisons between the two quotient norms and
  21 useful balanced projections. These comprise the displayed
  index-three endpoint fixture and every useful rectangular witness
  whose precision has a unit balanced order in the declared domain.
  Both original coefficients, their complete content and the valuation
  are preserved; the actual polynomial price is computed. Nonunit
  long examples are not counted as unit projections.

The [bounded-boundary continuation](../boundary_compactness.md) adds
144 determinant tests: sources 27,871,63728127 at every order 1 through 32,
and the four signed/quinary controls at every order 1 through 12. The
fixed source 1 for the ceiling map ceil(3x/2) adds 32 control orders.
Every test checks the complete difference determinant, least odd clearing,
compulsory two-content, entire affine content, primitive value and the
finite compactness bound. The 110 nonzero native/control rows include
101 apparent real discounts before odd clearing; the full bill remains
above the actual divisor. The source 27 order 32 fixture has an exact
paid-bound excess between 236 and 237 bits and actual scalar excess
between 91 and 92 bits. A further 22 ordinary/normalized unit-order
comparisons separate the continuous useful-direction minimum from its
odd-coordinate rounding price, at orders selected from
2,4,8,12,16,24,32 on those three positive ternary originals. These
calculations do not prove any uniform bound in time or an asymptotic
analytic continuation property.

The [shifted-source continuation](../shifted_contact.md) adds 801 transfers.
Its originals/maps are (27,3,1), (871,3,1), (63728127,3,1), (5,3,-1),
(17,3,-1), (13,5,1), (17,5,1). Every shift k from 0 through 64 whose
state x_(k+1) is odd is used. With G=a^o_k, the three local images are
(1,1), (3,G), and (u,G), where u is the least odd integer at least
G/x_(k+2). This domain deliberately includes rows outside the positive
slope cone. All exact original pairs, refunds, least clearings, affine
contents and primitive conductors are checked. The 152 positive-cone
rows attain their arithmetic floor, lose original-prefix contact at
degree zero, and have complete fixed-head repair price (2G-1) times
the floor.

At the three positive ternary originals, every positive-cone row with
even k<=62 and a unit original order (k+2)/2 undergoes balanced projection:
20 tests at 19 distinct source/order pairs. The full slope interval is
also minimized by exact convex breakpoints and odd neighbors; the entire
original pair, clearing and negative coefficient mass are retained.
The same-head repair equation against the complete reversed native
correction vector is checked. At (871,46) and (63728127,50) the cone
minimum exceeds its divisor by factors between 413/414 and 914/915,
respectively, although the full odd-coset minimum at each is less than
1.0001 times its divisor. An additional 448 tests check both literal
Hankel-reversal superdiagonal counts through order 64 at all seven
originals/maps, with the multiplier-specific endpoint inequalities.
All these domains are constructed in util/shifted.py and read no cached
data. None establishes affordable projection on an infinite source.

The odd-coset minimum is over the stated two-dimensional rational contact
space. LLL only changes its integer coordinates; the finite exact convex
enumeration proves optimality there. This optimality does not extend to
rectangular search representatives, all native generation rules, other
degree allocations or other valuations. No cached result file is a premise.

The [finite-contact continuation](../dyadic_contact.md) adds 42 strictly
positive relaxed lifts, including the nonunit N=27,M=8,d=4 fixture in
both channels; 31 of those cases attain the floor with the prescribed
native-prime budget. The 553 support/window cases use all seven
originals/maps at every d from 2 through 80. The ceiling-map control has
13 unit-order minima through d=32. Every unit d from 2 through 40 on
27,871,63728127 and through 16 on the four signed/quinary controls is
used for both channel support spaces: 120 spaces including 60 normalized
prime filtrations. The code enumerates all projective support breakpoints.

The [exact-offset continuation](../exact_offset.md) adds 28 native inverse
spaces, selected by the first two and last three eligible unit orders in
those same seven domains. Five fixed-source controls have
(N,K,H)=(27,2,32),(27,4,32),(27,8,32),(871,2,32),(27,8,64),
each with 128 explicit blocks and five selected spaces. A single-offset
search makes 991 Smith comparisons on sources 27 and 871 through d=18,
at depths H=1,2,3 and multipliers 1,2. It retains the detecting
N=871,d=4,H=1,b_5=769 case and checks its inverse too. Across all 54
spaces, every exact carry chain, least clearing, original gcd, rational
price, continuous minimum and certified odd minimum is checked. Twenty-one
spaces satisfy the strict endpoint-image v=1 selection certificate.
The finite Smith stability comparisons do not assert an infinite profile.

The [completion donor](../completion_minimum.md) adds 96 complete native
continuations: all 32 five-block A/B tails after the fixed head, at three
positive ordinary realizers each. Every literal head, parity, endpoint,
affine coefficient and original clock is checked. The same part checks
the signed/quinary companion constants, the three exact reciprocal-counting
certificates and convergence of each positive source through 19. These
finite checks do not acquire the infinite guarded cylinder at an arbitrary
minimum. L12344-L12347 retain the accompanying universal author arguments.

The universal module arguments are recorded in L11171-L11175, with the
additional interpolation and price arguments on the two pages above. These checks
supplement those author proofs and preserve their finite calibration;
they do not establish cofinality by enumeration, the open height L11176,
an infinite divergent orbit, an independent verification tier or a pillar.

## Source envelopes, terminal width and primitive endpoint refresh

Run the complete added domain with
`uv run --no-sync python -O wiki/research/models_computation/native_source_modules/evidence/main.py --part inverse_geometry`.
This selection omits the older domains and says so on stdout. It checks
the [inverse geometry](../inverse_geometry.md) and
[endpoint refresh](../endpoint_refresh.md) arguments at their declared
finite instances. All generated records are passed directly to separate
whole-pair checks in memory. The implementation uses only integers,
rational arithmetic and python-flint; no numerical optimizer runs in
the replay. All failed obligations exit nonzero under python -O.

The original/map list is (27,3,1), (871,3,1), (63728127,3,1), (5,3,-1),
(17,3,-1), (13,5,1), (17,5,1). The last four are the required signed
and quinary cycle controls. Bounded-offset controls use the explicit
construction in util/exact_offset.py at N=27,K=8,H=64,32 blocks and
are marked as nonliteral.

- Projective envelopes: every unit order d from 2 through 48 at the
  three positive ternary originals, and through 8,10,8,10 on the four
  cycles; also every unit order in 8,12,16,24,32,40 for the bounded-offset
  control. These are 72 spaces. Each checks all coefficient-zero rays,
  the real minimum, exact weighted median, negative mass, and the source
  lifts with multipliers 0,1,2,16,256 of 4^d. Separate exact fixtures
  retain both directions of source and order price change.
- Two-term wide contacts: every unit order through 48 on the three
  originals and through 9,10,9,10 on the cycles, starting at d=2,
  gives 70 spaces. The entire original pair, odd endpoint, conductor
  and balanced projection are recomputed.
- Anchor selection: on each original/map take the first pair of distinct
  anchor endpoints among odd positions 1 through 11 and every odd-ending
  cut from max(anchor)+3 through 96. The 366 cases include 119 selected
  rows with zero coefficient sum and the full shift refund. At eligible
  unit orders in 8,16,24,32,40,48, all pairs of distinct odd anchor
  endpoints with indices d-1 through 2d-2 are tried: 1196 pairs at
  eight horizons. Every fixed-image integer progression is minimized
  using all divisors of the actual odd image and exact breakpoints.
  Nineteen further comparisons explicitly clear the whole original pair
  on a containing integer interval; they are a separate arithmetic check,
  not independent review or a replacement for the global minimum proof.
- Fixed terminal width: b=1,2,4,8,16 and M=32,64,80,96 with b<M/2,
  using the first old unit columns up to min(2b+16,M-1), whenever acquired.
  The control additionally uses b=1,2,4,8 and M=64,80. These give 111
  successful spaces, including six control spaces. The full old inverse,
  terminal maximum, polynomial norm and primitive pair are retained.
- Rectangular certificates: native M=32,64,96,128,192; cycle M=12,20,32;
  distinct b in 1,2,floor(M/8),floor(M/4),floor(3M/8),M/2-1.
  The control uses M=32,64,96 and b=2,M/4,M/2-1. Every full-rank
  positive-weight triangle system in that grid has one certificate:
  139 exact primal/dual intervals, of which 118 attain equality and
  certify the triangle minimum. The other 21 remain intervals.
- Primitive endpoint refresh: native M=32,64,96,128,192; cycle
  M=20,32,48; b=1,2,4,8,16 with 2b+3<M. Early columns range from
  b+1 to min(M-2,2b+16); later columns range from floor(M/2) to M-2.
  Each acquired bank appends its next column. Control cuts M=64,96
  and b=1,2,4,8 use the early bank. The 211 cases include six control
  spaces. Every complete affine gcd equals the least odd clearing;
  every new primitive value is 2^M with odd head and conductor M.
- Near-balanced refresh: the projective native/cycle unit-order domain,
  without the bounded-offset spaces, gives 70 cases with b=d-1,
  Q=2d and M=2d+2. Exactly 29 prices decrease. At all 56 eligible
  original unit cuts in the 211-case refresh domain, the entire integer
  head progression is optimized before balanced projection; the rebuilt
  wide row at that parameter has exactly the same primitive pair.
- Literal rank acquisition: N=1 through 128,871,63728127 for 3x+1,
  all four cycles, and b=1 through 8 give 1072 cases, including 61
  actual early-cycle conclusions. The three native originals at b=1
  through 6 give 18 explicitly acquired endpoint banks. A separate
  N=15,K=4,H=3 bounded-offset path has 160 increasing ordinary steps
  and rank one, retaining the exact literal-offset distinction.

`assets/terminal_certificates.json` contains only the source/map/rectangle,
the sparse rational head and a rational dual, with common denominators
stored explicitly. Its provenance is a finite HiGHS linear-program
proposal followed by exact rational reconstruction and dual rescaling.
It contains no success flags, claimed prices or cached conclusions.
The replay constructs the complete declared grid, rejects missing or extra
certificates, reconstructs every correction from the same source, checks
the full high contact, evaluates every dual inequality, derives the entire
tail, and recomputes least clearing, original gcd, conductor and price.
Thus the asset is a retained exact input witness, not a cached run result.

The final separate arithmetic check rebuilds all literal prefixes for
the 281 refreshed and near-balanced rows and recomputes their primitive
pairs. It checks the displayed native intervals, including the distinct
N=63728127,M=192 floor refresh and the optimized balanced progression
at M=96,b=16,Q=65. Neither the rectangular triangle certificates nor
these finite exact minima supply the missing uniform balanced bound.

## Ordered native window cones

The separate `--part window_cones` replay reads `assets/window_cones.json`.
It contains 247 rational separating rows for every chronological cut in
the systems (N,M,D)=(27,64,36),(871,96,52),(63728127,96,52) and
(63728127,198,107). Four rational heads at (27,64,50) and
(63728127,198,D), D=150,170,186, are wider ordered contacts.
The [window-cone argument](../window_cones.md) states their finite scope.

The input provenance is a finite linear-program search followed by exact
rational reconstruction. The replay does not run that search or use its
infeasibility statuses. It rebuilds every literal orbit and complete high
column, checks each strict separating inequality, and reconstructs the
four full low polynomials. Least coefficient clearing, entire original
affine content, primitive conductor and odd endpoint are recomputed.
The displayed price intervals and endpoint bit lengths are exact checks.
No witness is claimed to be an optimum, a cofinal supplier, or an
infinite divergent source. Allow about a minute; Python -O executes all
checks. The default entry point includes this group.

## Paid binary block lifts

The separate `--part block_lift` replay reconstructs the
[literal block transfer](../block_lift.md) from exact polynomial identities.
Its entire input domain is specified in `util/block_lift.py`: all8190
binary words of lengths1..12 for243/128, and all126 words of lengths1..6
for each of9/8 and2187/2048. Each finite word has one positive ordinary
realizer in its complete native chart. It checks every literal intermediate
parity, full endpoint, an integer macro contact and its complete lifted
coefficients, odd clearing, two-coordinate gcd, valuation and odd endpoint.
Ninety-six further rows use geometric parameters(H,t)=(2,3),(3,6).

The surviving positive-root factor is checked both before and after full
polynomial division. Root deletion checks the exact terminal bank, first
nonzero error coefficient, full degree and failed actual window guard
where the stated degree hypothesis applies. The three positive zero
fixtures and all four complete signed/quinary cycles are retained.
Two-contact pole cancellation checks all42,2730,42 odd-normal cases in
the same three domains, with35,2728,40 actual guarded results. Four
macro lengths2,6,14,18 use one fixed positive original separately.
The complete division norm, pole values, derivatives, actual source value,
full coefficient clearing, content and odd endpoint are checked afresh.
These rows escape the positive-root class but supply no cofinal metric.
There is no external input, optimizer, numerical acceptance predicate,
or claim of one infinite source. Allow a few minutes. All checks execute
under Python-O, and the default entry point includes this group.

## Complete mixed-contact span

The separate `--part joint_lift` group checks the
[joint numerator and full-span argument](../joint_lift.md). It reconstructs
all 2814 odd-normal words in the block-lift domains, including 2669
explicit sign witnesses for another positive root; the remaining 145
words are not classified by that grid. An exact Sturm count checks one
guarded positive ordinary example with no head root at or above 2.
Four cuts of one fixed original test constant-basis invariance, higher
canonical pole order and fully paid positive multiplication.

`assets/joint_contacts.json` retains only the source, dimensions and
rational primal/dual vectors for three native head minima. Its provenance
is a finite linear-program proposal followed by rational reconstruction;
the replay does not run the optimizer or read its statuses. It rebuilds
all literal prefixes, high equations, dual stationarity and bounds,
complete low coefficients, full coefficient clearing, both original
coordinates, the entire affine gcd, primitive valuation and odd endpoint.
It reconstructs the fixed-divisor representation, degree budget and
finite-background cancellation that preserves full contact. The full
real prices are checked upper bounds, not certified real minima.
These finite statements prove no cofinal useful rate or infinite source.
Allow a minute; every check survives Python-O, and the default entry
point includes this group.

## Signed quotient and source-paid grouping

Run `uv run --no-sync python -O wiki/research/models_computation/native_source_modules/evidence/main.py --part quotient_metric`
from the repository root. This group checks the
[signed objective and grouping argument](../quotient_metric.md).
The domains are defined in `util/quotient_metric.py`: three divisors on
eight slow-sign lengths, three complete fixed-source overlap calculations,
two complete zero-value-to-state conversions, and nine odd-normal native
controls. The implicit length2^40 polynomials are evaluated exactly by
their finitely many constant convolution intervals, without allocating
their coefficient arrays.

The grouping test covers all8190 GE words of lengths1..12, all126 words
of lengths1..6 in each other alphabet, and all1554 mixed words of one
through four blocks. It checks the unchanged ordinary source, every literal
prefix, full carry, both primitive coefficients and the return endpoint.
The reset test uses the retained least positive original at T40, all40
summands, every intermediate endpoint and the full gcd. Four signed and
quinary cycles check the exact failed hypotheses. Every input is generated
from the stated finite domains or read from `assets/joint_contacts.json`;
no cached conclusion, optimizer or external source is consumed.

These tests certify finite controls and exact identities, not a cofinal
metric or one infinite ordinary survivor. The asymptotic counterfamilies
are proved on the owning page. Allow a minute; all predicates survive
Python-O, and the default entry point includes this group.
