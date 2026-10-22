---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence
desc: |
  Exact finite controls of balanced carry convolution, closing residues,
  rotation, centered pair laws, crossing slices, repetitions, unit-error
  compensation and failed phase suppliers. Exact integer counts and
  rational bounds retain the full conductor. Coarse-shadow controls include
  a finite minimum certificate and actual suffix lattices. No scan proves
  a phase bound.
tags: []
sources: []
created: 2026-10-20T19:53:00Z
updated: 2026-10-20T20:03:35Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python` followed by this
folder's `main.py` path. Default and `--quick` enumerate all binary words
through length 12 and all their weight cells. Group-ring orthogonality is
checked with integer residue counts, not floating Fourier samples.
The driver also checks the named controls and deliberately wrong dilation
and phase replacements. The expected runtime is several seconds. It uses
the repository's `tools.Checker` and Python's standard library, writes no
files, and keeps its explicit checks under `python -O`.

The centered-law checks cover 8190 words and 1820 pair profiles, the
6138 repetition identities for lengths through ten and repeat factors
two through four, and the explicit deep-conductor multiplier on all
43 positive cells through length twelve with positive weight. The signed
pair recurrence is checked as an integer group-ring identity through
length eight at global moduli `5,13,37,139`.

For the positive-peak family, all 4368 mixed orientations at `n=1,2,3`
are checked against the full-order modular transform and its exact
rational cosine lower bound. For the interval obstruction the driver
derives the base ternary relation, checks its repeated form at
`r=1,2,3,14,15`, and checks the actual eight-step profiles of every
integer in the bounded interval, including the three possible starts
`23,27,31`. Allowing a forbidden zero orientation creates a false hit
that the binary law rejects. All witness inputs are explicit in the
retained helper `util/pair_checks.py` and on the mathematical pages.

The helper `util/crossing_checks.py` adds these exact checks:

- Every cut of every binary word of lengths two through twelve has a
  central upward crossing exactly when it is not periodic with the
  stated gcd period. The divided carry, product-slice size and rotation
  count cover are checked over the same finite domain, including both
  conductor signs and unequal cuts.
- The tail ratios and fourth-power form of the binomial entropy bound
  hold in all `267` cut-cell instances in the strip with lengths from
  twenty through eighty: the nearest-half cut at every length, and
  the shifted cut at even lengths.
- The first-disagreement factorization, both orientations, exact
  mixture mass, binary valuation and carry-range inequality hold for
  all `17066` ordered unequal equal-weight pairs through half-length
  eight. The repeated-word graph is checked on all `511` words
  `0u1` of lengths two through ten, without assuming they close.
- All `6012006` opposite-first-bit central pairs at `(30,18)` are
  reconstructed. The counts `61,1503090,18` give the strictly positive
  covariance on the actual two-conductor near-zero band. The displayed
  pair with carries `46790,99241` is reconstructed separately. The
  comparison is exact integer arithmetic, not numerical Fourier data.
- Deleting the forced offset loses the trivial closure in the `(6,3)`
  slice. A translated carry can close without its rotation closing;
  the actual negative cycle with conductor `-139` remains covered.

The helper `util/unit_checks.py` reconstructs the complete near-balanced
crossing products at `(24,14)`, `(22,14)` and `(6,3)`, of respective
sizes `166320`, `27720` and `3`. It checks literal unit transport, the
no-winding filter and its terminal equivalence with the zero residue,
the integer shadow with the conductor sign retained, and the exact parity
surplus minus real escape. The `(24,14)` counts refute the proposed
uncompensated contraction. The `(22,14)` product keeps its two negative
closing labels through the terminal horizon.

The same reconstruction evaluates the valuation weights with exact
fractions, checks their contraction and initial dyadic-tail identity,
and retains the whole terminal zero bill when zero is omitted. These
identities do not prove an affordable initial bound. At time one in
`(24,14)`, every surviving label's actual adjacent exchange is tested
against its full survival history. The fixed, boundary and paired counts
are `9156,6184,4124`, with signed surpluses `1172,84,0`. There is no
current real escape to pay the positive total. The displayed word with a
missed excursion, the separate trivial and negative cycles, and a deliberate
translated-residue mutation are also checked. Inputs are given on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/unit_rotation_balance|unit-rotation
page]] and directly in the helper; no scratch artifact is an input.

The same helper tests the balanced-prefix involution on every binary
block of lengths one through twelve, its exact fixed fractions and odd
literal carry jumps. It reconstructs the late-history control for every
even `m` from six through twenty: the repeated trivial word survives
every test, while its exchanged partner fails at time zero and is close
again at the final filter step. This control is outside the nontrivial
density strip, as the mathematical statement specifies.

The helper `util/folded_crossing_checks.py` checks the direct preimage
and square-norm bounds on the complete `(8,4)`, `(22,13)` and `(24,14)`
crossing products at widths `2,8,16`. It retains the full left set,
each two-bit prefix restriction and a singleton restriction. The exact
two-address closing mask is checked on every pair, including trivial
closures. Integer comparisons check the entropy constants on all even
lengths from 32 through 256 in the strip and the polynomial threshold
from 1024 through 4096. These finite comparisons corroborate, rather
than replace, the all-length inequalities proved on the route page.

The helper `util/mixed_capacity_checks.py` reconstructs every parity in
the sixteen descent witnesses for odd starts from three through 33. On
the full `(8,4)`, `(22,13)` and `(24,14)` crossing products it checks the two
conductor folds, the literal offset, the change to full-carry addresses,
the mixed matching predicate and the exact endpoint inclusion. It keeps
the trivial closure and reproduces the counts `61,29,19,11` witnessing
positive binary and ternary one-digit increments. The parameter cell
`(2000,1256)` checks that the explicit label range can stop before an
atom even inside the minimum fence; its precision satisfies the proved
capacity bound. All exponent comparisons are rational or integer.

These finite checks are corroboration. The all-length repetition
consumer, positive-peak family and all-frequency interval obstruction
rest on the route's proofs, as do the crossing reduction and entropy
inequalities and the unit-filter and compensation identities. The signed
phase estimate remains open.

The helper `util/coarse_shadow_checks.py` supplies the finite input to the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|coarse
conditional consumer]] and the controls for its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|real-window
attempt]]. It checks every start `2<=n<=200000` until the literal
shortcut map first reaches a positive value below `n`. Induction from
the separately checked trivial cycle gives convergence on this finite
range. A repeated value, nonpositive value or exhausted step guard fails
the check. Changing the additive offset to minus one fails at five.

On every positive word cell through length nine it checks the unique
last-ones cut and its exact weights, the real interval recursion, actual
ternary addresses, all-lattice distances and integer suffix trajectories.
The carry `1` in the mod-five cell gives the explicit translate control:
`x=1/5`, ternary residue `2 mod 3`, distance `6/5` to the full lattice,
but distance `9/5` to its zero translate. At radius `3/2`, deletion of
the other translates changes the event.

Rational logarithm enclosures, each with its explicit series remainder,
certify `alpha_star>1/20`, the linear-window exponent separation, the
fourth-power tail constant and its necessary rate tests on the negative
cycles through `-1,-5,-17`. The cell `m=1024`, `A=4m^2`,
`K=ceil(630929 A/1000000)` is checked for the actual density and depth
conditions and the original suffix-weight lower bound; its words are
not enumerated. Decorated affine identities use every prefix through
length five and repetitions one through four of the trivial positive
cycle and the three negative controls. Two positive finite parity
cylinders corroborate the weighted height-potential calculation.

These controls do not establish a uniform window estimate. In particular,
passing the three negative rate tests is no estimate on other suffixes,
and the large cell check is not a phase census. The infinite counterfamily,
height-potential obstruction and explicit conditional implication are
proved on their mathematical pages.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-shadow
diagnostic]] uses a fresh literal check of every negative start through
absolute value 267. Each reaches a separately checked representative
`-1`, `-5` or `-17`; omitting the cycle through `-5` fails at that
start. Exact fractions check the rotation distance and address identities
and the kernel-zero escape at 64 and 128 repetitions of each known
negative word, using prefixes `(10)^(r*r)`. These tractable prefixes
check the identities, not the asymptotic narrow-density family. No
floating-point sine evaluation supplies the nonzero margin.

Every positive cell through length nine additionally checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]]: the surviving suffix offset and slope, the exact
prefix cutoff and positive unit-window integer endpoints. Its uniform
quantitative bound remains unproved.

The helper `util/compact_phase_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
variant]] on all positive conductor cells through length eight, every
suffix weight, radii `1,1/2,1/8` and the adaptive dyadic radius.
It compares direct lattice distances with independently evaluated formal
prefixes and literal suffix trajectories, retains singleton fibers and
boundary endpoints, and detects deletion of the prefix shift and real
cut. It verifies that the scalar relaxation majorizes the exact sum
and admits fake suffixes. The nonclosure `11100010` has exact positive
tent value `1089/175` at `q=9,tau=1`.

Rational logarithm certificates verify `kappa_1<630929/1000000<pc`
and the fixed base slope below one half; integer inequalities put the
scalar counterfamily in its domain for every parameter `t>=64`.
Falling-factorial and deep rotation controls cover lengths two through
ten. No huge counterfamily word is materialized. L906's infinite upper
bound and L907's scalar obstruction rest on their written proofs.

The same helper's separate `inverse_transfer_checks` controls
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908's
fixed-endpoint transfer]]. Every positive cell through length eight
with `K/A>1/2`, every suffix weight and endpoint in `[1,A]` is
checked against an independent recursion over inverse exponents.
The literal suffix sets, original binomial coefficients and geometric
weights agree, including the factor for completing an even endpoint.
Direct endpoint slices at radii `1,1/2,1/8` satisfy the proved
upper bound. A mutation detects deletion of that completion factor.
No finite inverse spectrum is substituted for the open strict gain.

The helper `util/minimum_floor_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions|minimum-floor
attempt]]. Every positive conductor cell through length nine, every
suffix weight, every odd endpoint in `[1,A]`, and radii `1,1/2`
retain the original binomial denominator. Direct shortcut-floor tests
agree with an independently enumerated inverse odd-path set, and the
restricted phase slice obeys its truncated inverse upper bound. The
actual path `37 -> 7 -> 11` detects replacing the full path floor
by tests of the endpoints alone.

At floors `1,5,7,11`, every band root, odd length one through four
and total exponent at most ten, rational weights at `u=2` check
the complete first-return renewal equation. The exponent budget is
split exactly between the first return and continuation; terminal
paths and repetitions remain. The first-return columns have at most
one target and length. Omitting returns changes the mass; at minimum
one the exponent-two self-loop has unit weight after its boundary
time tilt.

The two return paths through `y=200323` are reconstructed from
their actual exponents and checked in both directions. The rational
inequality `95913/65536>1` corroborates the nondecreasing-potential
obstruction. The congruence construction is tested for requested
initial increasing climbs of lengths one through 64, using its exact
integer formula, and the specified floor-band boundary rule is
checked directly. The unbounded family and spectral equivalence
rest on the written argument, not this finite scope. The boundary
rate and time-weighted terminal estimate remain open.

The helper `util/proportional_prefix_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|proportional-prefix
test]]. Every positive conductor cell through length eight, every
suffix weight, odd endpoints below the cell length with `3` not
dividing the endpoint, and radii `1,1/4` are compared in three ways:
direct phases, reverse literal paths and the scaled carry sum. Each
fixed cut and each conditional balanced fiber retains its full weight.
Mutations delete the length coefficient, endpoint shift or conductor
factor and are detected.

Exact hypergeometric sums check the conditional moment bound through
length fourteen. Outward rational square-root enclosures check the
fractional prefix moments through length ten, at starting values
`0,1,17`, and certify the stated constants `11,84`. The finite
negative-binomial tail identity and its two modes are checked for
weights one through ten; balanced weights and variance are checked
for half-parameters one through twenty-four.

Trivial literal suffixes with `64,256,2048` odd steps and prefixes
of lengths `4,8` test the uncapped suffix-based radius, both coarse
scales, the signed affine identity and the polynomial central mass.
These are deliberately outside the nontrivial density strip. No
large word cell is enumerated. Literal odd paths from starts below
512, through eight odd steps, check the first-entrance product and
height bound. The first entrance `1365 -> 1` with exponent twelve
has a separated central window. The return `1 -> 2 -> 1` detects
the forbidden substitution of a first-entrance sum for the full law.
All inputs are in the helper. The infinite estimates and finite
consumer rest on their proofs; the possible endpoint-return component
and L526 remain open.

The helper `util/periodic_repair_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary|periodic-repair
boundary]]. Integer origins `1..40`, through eight shortcut steps,
test the inverse endpoint fibers and every reconstructed branch guard.
Actual coalescing pairs test the signed difference equation, including a
mutation that deletes its additive offset. The `369` and `63` controls
retain negative intermediate carries and the distinction between strict
physical cuts and enlarged searches. The `27` clock control, trivial
cycle, `3 -> 5 -> 1` odd-map path with its five shortcut steps, and
negative conductor `-139` keep their exact domains.

The rational words `11100`, `01101` and their displayed repetitions
check the changed periodic boundary, the failed inverse lattice and the
fact that a marked increase can coexist with a smaller cycle minimum.
A catalog from the actual integer phase `2`, containing both `1 -> 2`
and `2 -> 1 -> 2`, is padded by the displayed formula; every nontrivial
concatenation through three catalog words tests the rational boundary,
both integer guards and exact varying clocks. Same-phase unit surgery
identities are checked on every applicable positive-conductor word
through length nine, every nonempty selection of copies through three
repeats, and the full conductor quotient.

The actual integer unit-neighbor family is reconstructed at depths
`1,3,43,45,61`; the unbounded-family assertion has a separate proof.
The phase-copying selector is checked on the actual trivial cycle, and
the closest-predecessor selector on the stated rational cycle. All
ancestors of `14/5` in the lattice `(1/5) Z` below the input maximum
`76/5` are reconstructed through exhaustion. These finite controls do
not prove a periodic construction or an all-cycle exclusion. All exact
inputs are in the helper, and its default and quick domains agree.

The helper `util/basin_repair_checks.py` reconstructs the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/basin_minimum_repair|least-basin
repair controls]]. The positive rational cycle with numerator word
`23,37,58,29,46` is checked in the lattice `(1/5) Z`. Every positive
numerator below `23` is followed to one of the three stated disjoint
cycles. This complete finite partition proves absence of a smaller
basin member in that lattice at every clock; it is not an integer-cycle
counterexample. Literal integer paths reconstruct the asynchronous
`27` and `15` collision, its odd counts and all smaller hitting-time
invariants.

The fixed-block inverse identity and its ternary criterion are checked
on 3,840 choices of word, signed endpoint and repeat count. The fixed
prefix/block/suffix identity is checked on 9,360 choices, including a
mutation dropping the tail's power of three. Trivial, negative and
rational cycles test the independent-clock formula with its literal
offset. The convergent integer address family is reconstructed for
precision `1..6`; the infinite obstruction to its height estimate is
proved in the account. The one-block attempt at `7` checks every
parameter allowed by the written height bounds.

The ternary return and basin companion identities are checked at
quotients `0..256`, with the literal one- and two-step return clocks.
The two failed shadows retain complete finite forward orbits; the
valuation-reset family is tested for parameters `1..32`. Its smallest
witness rejects the full proposed coefficient range by an exact rational
inequality. The rational quotient cycle retains its physical clocks
and lack of the specified bridge. Finally, both phases of the trivial
integer cycle test the homogeneous completion through `1..16` periods,
signed rounding defects, exact zero-block divisibility and the uniform
reciprocal-cost bound. All inputs and guards are reconstructed in the
helper. No cycle-excluding supplier is inferred from these controls;
the infinite assertions use the displayed proofs. Default and quick
domains agree for this helper.
