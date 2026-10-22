---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence
desc: |
  Integer boundary and height bounds for changed-endpoint separator
  transfers, exact binary-to-ternary basin-kernel transfer and conditional
  rigidity. Total periodic repair and finite basin-kernel construction
  remain open, with exact failures of the proposed suppliers.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T22:52:30Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel|basin_kernel]]: Exact transfer between binary and unit ternary kernels, elementary rigidity consumers, and failed finite-state constructions for an actual integer basin. Cycle phases do not bound the carried multiplier; finite kernel closure and full cycle exclusion remain open.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/changed_endpoint_selectors|changed_endpoint_selectors]]: Exact failures of phase ceilings, arbitrary-clock smaller separator
returns, and inverse rules that only insert shortcut time.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/controls|controls]]: Literal shortcut clocks, signed carries, physical cuts, rational
periodic boundaries and local doubling traps retained as exact controls.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/evidence/_index|evidence/]]: Exact current-endpoint construction tests, one-to-three-period traces,
finite certificates for separator renewal, basin-kernel constructions,
bounded-clock obstructions and literal signed and rational controls.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/separator_renewal|separator_renewal]]: A locally accepted separator transfer need not renew through the next
block. Exact current-endpoint guards reject a rational periodic control,
including every placement of its next two even steps.

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
through an actual positive integer basin or a periodic coalescer.
The finite-kernel construction attempts to make the basin of every
hypothetical nontrivial cycle recognizable in two bases and thereby
force it to contain one. Its deciding test is whether the proposed
state identities hold on every nonnegative input; formal coefficient
growth and a positive family with arbitrarily long collision delays
reject specific finite-state constructions. The alternative periodic
repair must construct a bounded whole integer past through a smaller
coalescer. Neither universal supplier is proved.

All new arguments and computations are author work by Plasma AI. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
route]] owns the final composition. No cycle exclusion is asserted here.

The local separator operation in
[[theory/g0_cycles/L973_separator_clock_transfer/_index|L973, author tier 0]],
has an exact acceptance test and positive integer examples at every
finite depth. It does not provide renewal through an arbitrary input
period. The tested phase-bound, clock-insertion and separator-renewal
rules fail in the scopes stated below. An all-cycle supplier remains unproved.

## Basin-kernel construction

The editable argument in [basin_kernel.md](basin_kernel.md) starts from
the actual basin indicator, with zero extended by zero, and retains
the literal equations `f(2n)=f(n)` and `f(2n+1)=f(3n+2)`.
[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974, author tier 0]],
identifies its binary kernel with the function and all unit ternary
restrictions. Each unit state generates every higher unit state by
actual binary restrictions, and the unit family is closed in both
bases. The source-qualified Cobham consumer would then give ultimate
periodicity of `f(3n+2)` if the binary kernel were finite.
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975, author tier 0]],
proves that this ultimate periodicity, or the single all-input equality
`f(3n+1)=f(3n+2)`, forces positive constancy and hence cycle exclusion.

The finite cycle boundary does not supply finite kernel or that equality.
Cycle-phase identification, finite saturation, bounded literal collision
proofs and finite residue closure fail their stated tests. Exact parity
transduction retains infinitely many residual states. These failures
leave semantic basin identities open; they do not refute the full
conditional construction. The linked page gives their proofs, scope,
post-mortems and the current map. The separator argument below retains
its own input, output and uncovered-case obligations.

## Actual inverse data

At odd reference phases write

\[
 x_{j-1}=\frac{2^{a_j}x_j-1}{3},\qquad a_j\ge1.
\]

The reference data include all these values, their cyclic order and the
sum of the exponents, which is elapsed shortcut time. Given a displaced
endpoint `y`, its own odd predecessors have the form

\[
 R_\ell(y)=\frac{2^\ell y-1}{3},\qquad \ell\ge1,
\]

with the positive integer and parity guards checked at that endpoint.
For an infinite past with infinitely many odd branches, positive multiples
of three must be avoided: their only ancestors are successive doublings.

Signed differences and clocks are explicit:

\[
 \delta_{j-1}
 =\frac{(2^{a_j}-2^{\ell_j})x_j+2^{\ell_j}\delta_j}{3},
 \qquad \delta_j=x_j-y_j.
\]

The two accumulated clocks increase by `a_j` and `ell_j`; they need not
agree. The value equations retain the literal minus one, even though it
cancels in this difference. A return of the reference phase does not
assert a return of the displaced value. At a shortcut step without an
odd-step alignment, the fully signed equation is

\[
 2\delta_{i+1}=3^{c_i}\delta_i+(b_i-c_i)(2x_i+1),
 \qquad \delta_i=x_i-y_i,\quad b_i=x_i\bmod2,\ c_i=y_i\bmod2.
\]

Neither the literal one nor the intermediate negative differences may
be dropped.

## Local operation and attempted continuations

For `r>=2`, `b>=1`, and `0<=t<b`, L973 changes the actual block

\[
 1\,0^{b-1}1^{r-1}
 \quad\longmapsto\quad
 1\,0^{b-t-1}1^{r-1}0^t.
\]

At a current endpoint difference `d`, the earlier difference is exactly

\[
 D_{r,b,t}(d)=
 \frac{2^{b-t}\bigl(2^{r-1+t}d-(2^t-1)(3^{r-1}-2^{r-1})\bigr)}{3^r}.
\]

For a positive integer current endpoint, integrality of `D` is exactly
the acceptance condition: integer inverse boundaries are automatically
positive. A smaller earlier origin additionally requires `D>0`.
These conditions are recomputed at the current endpoint; a word accepted
at an original endpoint is not automatically reusable. Both block clocks
are `b+r-1`, while the intermediate clocks change.

For `r=2,d=1`, acceptance of an integral difference requires
`t=3 (mod 6)`. Choosing `t=3^(s+1)` makes that difference divisible
by `3^s` and permits `s` further supplied original inverse odd steps.
Their integer boundaries are positive. The explicit family in L973
realizes this for every finite `s`. It uses an inverse
exponent `b>=3^(s+1)+1`, meaning at least `3^(s+1)` even steps in
that separator. It is not a bounded history of one fixed point.

There is one height bound for decreasing accepted transfers through a
fixed reference period. Let `M` bound its block origins and `R` its
block odd counts. At an odd step, `T(z)+1=3(z+1)/2`; at an even
step, `T(z)+1<=z+1`. Thus every intermediate state of a changed block
with origin below its reference origin is at most

\[
 H_0=(3/2)^R(M+1)-1.
\]

This bound is independent of history length. Constructing
`ceil(H_0)` backward shortcut edges with positive integral block
differences would suffice for the bounded-history consumer. The missing
assertion for this fixed-block rule is totality of those accepted
decreasing transfers, not an additional intermediate-height estimate.
Rules allowing unbounded odd counts per block still owe a bound.

| Proposed continuation | Deciding result | Remaining scope |
| --- | --- | --- |
| Largest legal predecessor below each reference odd phase | Fails in the second period of the rational `19/5` control | Integer-cycle-specific height forcing is unproved |
| Arbitrary clock and odd count, retaining a smaller odd separator boundary | The same rational basin has no second smaller return through the selected seed | Extra clocks alone do not supply this boundary invariant |
| Only insert shortcut time into original inverse odd steps | Any complete infinite path from `n-1`, `n>2`, grows beyond every bound | Shortening and redistributed clocks are outside this failure |
| Move available even steps across each earlier separator | L973 gives a local accepted bridge; renewal fails before one period on the retained rational control, even with every placement of the next two even steps | Additional clocks, odd counts or a different invariant remain unconstructed |

The first three arguments and their exact one-, two- and three-period
tests are in [changed_endpoint_selectors.md](changed_endpoint_selectors.md).
The last argument and its first failed continuation are in
[separator_renewal.md](separator_renewal.md). Rational controls disprove
claims based only on the stated real and lattice invariants; they are
not counterexamples to the positive integer conditional target.

## Local seed and uncovered inputs

An actual shortcut block `1^d00` from `x` has the unit coalescer
`x-1`, with word `0 1^(d-1)01`. If its positive odd part is used
instead, every removed factor of two is an actual forward step and changes
the coalescence clock. Bounded ancestry of this odd part does not establish
periodicity of `x-1`; the odd part itself must satisfy the minimum comparison.

The carry difference of these two words is `3^d`, which proves their
common endpoint; L973's integer-endpoint argument proves the actual
parities. This elementary seed identity does not require a long run.
For unit displacement, this transfer family can start only with `r=2`
and `b>=4`; neither the availability of that block nor its later
acceptance conditions is forced here. The restricted long-run domain
`d>=(2e+2)(2^(e+1)-1)` at an actual `1^d0^e` is not known to
cover cycles. Short-run and missing-block complements remain open at
this input boundary. Repetition does not lengthen a maximal odd run.
The local family `x=7*2^d-1`, odd `d`, has `x-1` divisible by three
and hence no bounded whole past, even for `d>=43` with `e=2`.
It is not a periodic input. This prevents a local seed theorem from
being used as a periodic-boundary theorem.

At the output boundary, neither a decrease from an arbitrary high phase
nor finite coalescence alone decreases a cycle's global minimum. The
signed, rational, trivial and transient controls in
[controls.md](controls.md) retain these distinctions.

## Periodic-repair proof map

1. **Held, author tier 0:** L973 gives the changed-word boundary equation,
   all literal parity guards, automatic inverse positivity, the explicit
   intermediate-height bound and a positive finite family.
   It consumes the whole actual input block, current signed difference,
   separator length and both clocks. It does not force its acceptance
   conditions on arbitrary cyclic data.
2. **Open:** force an accepted decreasing sequence through a whole period
   and every repetition. For the fixed-block transfers, the displayed
   height bound would then apply. None of the tested rules forces these
   choices. Allowing overlaps or variable clocks is permission to seek
   a new rule, not evidence that one exists.
3. **Held, elementary consumer:** `B` backward edges with all `B+1`
   positive integer states in `[1,B]` contain a repeated state. The
   subsequent deterministic path, including its terminal point, is then
   periodic. Thus arbitrarily long histories with one bound would suffice.
   The bound cannot increase with requested length. If only odd boundary
   values are bounded by `M`, every intervening odd-to-odd shortcut path
   is at most `(3M+1)/2`; a rule must actually establish that odd bound.
4. **Held, elementary consumer:** two periodic points with a common
   future lie on the same cycle. **Open:** supply a periodic coalescer
   strictly below the input cycle's global minimum, or a periodic cycle
   with smaller minimum. The balanced route owns this final comparison,
   composition and the short-run and missing-block complements.

The conjunction of the open construction and comparison is equivalent
to L526 by contradiction in one direction and vacuity in the other.
No strict relaxation has been established. The revised live sketch must
use integer periodicity to force acceptance, with the proved height bound
when its fixed-block hypotheses apply;
reusing a local finite bridge or positing an accepting path would leave
the same hard link unchanged. [separator_renewal.md](separator_renewal.md)
states the precise reopening obligation.
