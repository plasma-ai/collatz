---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence
desc: |
  Integer and interval checks for the binary rows, the tree estimates,
  all six sweeps and the final exponents.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-22T16:11:01Z
---

# theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/main.py|main.py]]: ...

***

Run from the repository root with a C++17 compiler named `c++`
supporting threads, 128-bit integers and the leading-zero builtin.
On macOS use Apple Clang with blocks enabled.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/main.py
~~~

Allow tens of minutes and at least 12 GiB of available memory.
The tree calculations run successively. All binaries, generated
coefficient tables and expanded cells live in a temporary directory.
The full computation needs dedicated machine time. Append `--quick`
for a smaller check taking seconds. It checks the input structure,
the earlier policy inequalities, the five-mark header and tangent bounds,
the rational estimates and the first eleven header rows, and
constructs the first tree vectors only at depth 11. It checks the
segment arithmetic, skipping the new variance, coverage, profile
and recurrence calculations.

The [segment calculation](util/segments.py) also checks the
bound through height 9000. The [calendar calculation](util/calendar_bounds.py)
reads [calendar.txt](assets/calendar.txt) to bound early and late
errors in the [shorter clock argument](../deadline.md). These
scalar bounds do not establish the visit pack.

## Adaptive count

The quick and full checks both run [the scalar calculation](util/adaptive.py)
and [the terminal comparison](util/terminal.py), which includes the
[calendar check](util/calendar_bounds.py). The [segment bounds](util/segments.py)
use first height 270, initial allowance 20000 and retained mass $.19$
for the adaptive row. The [stationary table](assets/stationary.txt)
lists integer weights and mark flows by residue modulo $3^7$.
Its scale cancels. Check the stationarity equations, the cost of
observing the first count, the reset, the 110 ranges of remaining
precision, the moment divisors and the final inequalities with
integer roots and rational outward rounding.

The full check adds the following calculations.

* [Product coefficients](util/products.py) and [17-trit maxima](util/products.cpp)
  give the four exponential moments in [the comparison](../comparison.md).
* [The first 42 positions](util/bridge.cpp) use a count modulo
  six in the last 34 forward steps. The conditional probability
  recursion rounds down in units of $2^{-45}$ with error at most
  $m/2^{45}$ after $m$ steps. Bound the opposite branch probability
  from both sides, then propagate signed bounds on 13 trits.
  Group by eight trits and use common multipliers on 88 bias
  intervals. Floating point proposes the multipliers. The upper
  estimates use their rounded integer values.
* [Logarithm bounds](util/grid.py) and [hinge costs](util/hinges.cpp)
  use 97 thresholds, 210 reverse steps at 11 trits and 60 more
  at 17 trits after adding the preceding prices and the density
  correction. The full numerator includes the grid unit $2^{20}$.
  The replay checks these finite prices. The likelihood estimates
  for arbitrary binary laws remain hypotheses.
* [The sumset calculation](util/interval.cpp) checks the two
  correction intervals for [seven marks](../interval.md).
  The [transfer](util/whole.cpp) uses the same 61 rows and opening
  weights as the eighteen-class check. Its fourth argument selects
  the extra first-window option and checks every $(q,C,e)$ in the
  [165 continuations](assets/continuations.txt) against the recurrence.
  The [starting triples](assets/starts.txt) are maxima of the
  preparation bounds with dominated rows omitted as described
  in [the starting calculation](../continuation.md). Both tables
  give precision, duration and deficit in units of $2^{-16}$ bits.
  The starting inequalities, their applicability to every lift
  and the two counting laws are inputs.

## From the native grid to the two calendars

The full run uses numerical fields from the same
[pinned development](https://github.com/anotb/collatz-density-local/tree/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count) as the [forecast table](assets/forecast.txt).
It needs the Git LFS object for [native.bin](assets/native.bin).
No network access is needed during the replay.

* [preparations.py](util/preparations.py) evaluates the signed
  [prefix integrals](../native.md) for both preparations. Read the
  hexadecimal integers of `Data/NativeData` with suffixes `AFirst`,
  `A`, `BFirst` and `B` in that order. Reverse groups of 16 integers
  within each file and split each integer into eight 432-bit records,
  low bits first. Keep the low 352 bits of the first 194561 records,
  44 bytes each in little-endian order. The knot is the low 32 bits.
  The two 60-bit heights start at bits 32 and 92 and the two 80-bit
  primitives at 192 and 272. The sums in trillionths are
  8475399427924 and 8077143578434.
* [spectral.json](assets/spectral.json) gives `cut600` plus 41
  from `Selection/SelectSheet`, the last three fields of the 45
  rate rows from `Selection/SelectTests` and both multiplier lists
  from `Arc/ArcCombined`. The arrays `low` and `steep` are the
  first 801 and 177 entries from `Selection/SelectWeights`.
  Each word has 32 digits of width 128 and 100 bits respectively,
  low digits first. The [456-trit calculation](../coarse.md)
  checks the resulting bound $.143852$.
* [renewal.json](assets/renewal.json) uses columns `e,y` of
  `Forecast/ForecastLedger` and `e` of `Forecast/ForecastPower`
  in the same format as [the calendar](../deadline.md). It includes
  the 53 hexadecimal words of `Comparison/ActiveAtoms` and the
  packed integer in `Forecast/ForecastRenew`. [renewal.py](util/renewal.py)
  reads the 637-bit rows starting at row 117 and the corresponding
  224-bit atoms. It checks [both initial comparisons](../early.md)
  through their returns to the power induction at dates 28 and 67.
  The quick run skips these three data files.

## Eighteen units modulo 27

[receivers.py](util/receivers.py) with `--union` generates 115374
starts at 600 trits and 89897 at 456 trits, each using threshold
$4.352$. The second run of [the grid](util/tilted.cpp) uses
`-DSHORT_GRID`. At repeated cells keep the largest deficit.

[high.txt](assets/high.txt), [compact.txt](assets/compact.txt) and
[extra.txt](assets/extra.txt) add 37 transfer rows to the 24 below.
The first four header fields use the same scales. Next come the
proposal quota in units of $10^{-8}$ and the vertex count.
Each vertex gives the eighteen coordinates in [unit order](../eighteen.md)
and a divisor, all in trillionths. A field `n*x` repeats $x$ exactly
$n$ times. [moves.cpp](util/moves.cpp) proposes flows, using
`-DREDUCED` for the compact family. [moves.py](util/moves.py)
checks the flow, the bound on each coordinate and the support
inequalities before pricing the eight openings.

Compile [openings.cpp](util/openings.cpp) and [whole.cpp](util/whole.cpp)
with `-DTHREE_TRITS` for the long openings and this sweep.
[short.cpp](util/short.cpp) counts the 57-step openings.
[exclusions.py](util/exclusions.py) checks the [common bound](../discard.md)
of 13009, the deficit of 27444615 units at $(4091,44795)$ and
the two [exponent costs](../eighteen.md). These steps require the
full run.

## Six-state transfer

In the full run, after the variance calculation below, the
[chain check](util/chain.cpp) verifies the cost at 26 positions.
[tilted.py](util/tilted.py) checks the binomial and final profile
inequalities against the regenerated curves. The [tilted grid](util/tilted.cpp)
uses 23-step ticks with a shift by precision. The same quantile
evaluator adds 110431 rows to the first 1449775 starts. The
[opening counts](util/openings.cpp) cover all five mark ranges
on every input class and for each prescribed output modulo nine.

Each of the 24 blocks of [vertices.txt](assets/vertices.txt) starts
with five integers. Divide the first four by $1000,100,10^8,10^8$
respectively to read $\lambda,g,a,\sigma$ in the [entropy
inequality](../six.md). The fifth counts the following rows.
Each row gives six positive coordinates in order $1,4,7,2,5,8$
and a common divisor. [propose.cpp](util/propose.cpp) divides by
that last entry, rounds to a $10^{-12}$ grid and proposes moves
using floating point. The proposals may vary across platforms.
[rates.py](util/rates.py) checks the integer moves, scale and
all vertices of the upper envelope by exact inequalities and
rounds the geometric weights and opening costs upward.

[whole.cpp](util/whole.cpp) uses these weights, the three lists
of starts and [charged.txt](assets/charged.txt) to find a deficit
of 27767429 units of $1/65536$ bit at 4149 trits and 51212
shortcuts. [whole.py](util/whole.py) checks the entry, deletion
and displacement costs, overlap with the direct count and both
final exponents. Reduced mode omits these steps.

## Variance and quantile estimates

The full run is offline. The [six receiver hypotheses](../receivers.md)
specify the external score, support, expansion and counting inputs.

1. [receivers.py](util/receivers.py) reads the 117 fields in
   [forecast.txt](assets/forecast.txt). It computes the cap and
   six thresholds and rounds the resulting lower bounds on the
   fractions of classes down on the $2^{-40}$ grid.
2. [histograms.py](util/histograms.py) checks the four-bit
   comparison. [gaussian.py](util/gaussian.py) and [curves.py](util/curves.py)
   enclose the normal and Laplace convolution with dyadic intervals
   and outward rounding of decimal exponentials. The two ranges
   of widths share one temporary curve file.
3. [small.cpp](util/small.cpp) and [prefix.cpp](util/prefix.cpp)
   test the address starts, including [prefix.txt](assets/prefix.txt).
   [differences.cpp](util/differences.cpp), [average.cpp](util/average.cpp)
   and [either.cpp](util/either.cpp) bound the first variance.
   [coarse.cpp](util/coarse.cpp) builds 1328451 entries by nested
   transfer. [fast.cpp](util/fast.cpp) uses the same growth laws
   on a quantile grid. [quantile.cpp](util/quantile.cpp) evaluates
   the convex maxima for 121324 further entries. Only the inputs
   and programs are retained.
4. The first 105 rows in [variance.txt](assets/variance.txt)
   use [profiles.py](util/profiles.py), the next 16 use the
   [four-bit bound](../fourbits.md), and the last 322 use
   [digits.py](util/digits.py). [charged.py](util/charged.py)
   checks the 148 opening policies in [charged.txt](assets/charged.txt).
   All are in the [integer policy format](../headers.md).
   The programs with matching names regenerate the tables
   [counts](assets/counts.txt), [independent](assets/independent.txt),
   [cond](assets/cond.txt), [smallcov](assets/smallcov.txt) and
   [paircoverage](assets/paircoverage.txt) for the low masks,
   header numerators and coverage of the two output digits.
5. [opening.cpp](util/opening.cpp) with `-DVARIANCE` runs the
   31-step schedule. The check requires exactly 43387383 units at
   6860 trits and 103757 shortcuts. [segments.py](util/segments.py)
   uses the paired tree certificates below and checks the new
   sum over segments. [variance.py](util/variance.py) verifies the
   two [exponent costs](../variance.md) with rational arithmetic.

## Earlier inputs and the sweep with five odd inversions

- [cells.txt](assets/cells.txt) holds 70571 fine ledger cells in
  the [input format](../inputs.md). The check expands their clocks,
  tests order, ranges and coverage, and uses their values as hypotheses.
- [headers.txt](assets/headers.txt) is compared with the bitset
  calculation for all widths through 132 and counts through 22.
  [policies.txt](assets/policies.txt) supplies 342 candidate mixtures
  in 66 families. The [profile proof](../headers.md) explains how
  to test the continuum inequality with integers.
- The [preliminary row](../five.md) needs a fivefold sumset interval
  of length 1025000 for each of 486 unit residues. Only whole words
  of 64 bits count toward that length.
- The [direct count](../band.md) uses the minimum over secondary
  lifts at depths 11, 19 and 20. The [segment estimate](../tree.md)
  uses a power mean at depth 20. Floating point proposes upper
  coefficients for one table. Integer powers certify every entry.
- [The recurrence](../sweep.md) rounds probabilities up and
  deficits down. It must return 48490392 units of $1/65536$ bit at
  7108 trits and 170686 shortcuts. The final comparison uses exact
  fractions for the [two exponents](../_proof.md).

## Five doublings with 62-step ticks

- [The profiles](assets/profiles.txt) and [mesh](assets/mesh.txt)
  are the numerical inputs to [the ten nested sets](../nested.md).
  [The coarse calculation](util/nested.py) reconstructs 13218
  additional triples of precision, duration and deficit in the
  same units. The sweep takes the larger bound at a repeated pair.
- [The 81 gap counts](assets/gaps.txt) come from [the header recurrence](util/gaps.cpp).
  [The main table](assets/opening.txt) has 343 policies in 112
  families. The [averaged profile](../averaged.md) discounts
  weights only for the expansion test. The recurrence uses the
  original weights. [The window table](assets/preliminary.txt)
  has 58 policies in the same format with the [window radii](../windows.md).
- [The direct test](util/direct.cpp) checks four header numerators
  and the fourfold interval. [The restricted test](util/near.cpp)
  permits at most 18895 gaps in an interval of length 552384.
- [The paired tree](../paired.md) checks the two vector inequalities
  and the sum over possible crossings in each residue class. The
  [integer comparison](util/paired.py) checks the proposed upper
  coefficients by powers.
- [The sweep](util/opening.cpp) must return 45282304 units at
  7073 trits and 147436 shortcuts. [The rational check](util/opening.py)
  bounds the errors and the [two costs](../opening.md).

These tests cover finite steps of the proof. They do not count
visitors at the largest scales, establish the outside inputs, or
verify the entropy, stopping and limiting arguments.
