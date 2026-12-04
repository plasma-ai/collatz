---
name: research/models_computation/ordered_phase_cover/filters
desc: Exact positive-gap and Green filters, finite repairs, and the missing simultaneous sign, cancellation and linear-norm construction.
tags: []
sources: []
created: 2026-10-29T01:46:18Z
updated: 2026-10-29T04:30:37Z
---

# research/models_computation/ordered_phase_cover/filters

***

## Exact nonvanishing and the missing construction

Let P be the specific transformed unit input of one complete native
word, D=2^A-3^r its conductor, and C_i all its cyclic numerators.
In coprime coordinates q=Aj mod r, the integer Green numerator T has
T_(Aj mod r)=3^(j-1)2^(A-floor(jA/r)) for 1<=j<=r. Its complete
identity TP=DU keeps all C_i and the source's exact diagonal scales.
An arithmetic coordinate is identified with an actual sorted phase rank
only under the corresponding ordering theorem.

[[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|L11007]]
proves that integer Q with TQ>=0 nonzero has positive compression N
after multiplication by the original P. The original condition D|C_0
implies D|N after dyadic clearing. A strict size bound or native radix
reduction then excludes the source. There is no assertion that general
filtering preserves the exact gcd or produces another unit cycle.

For an ordinary band source, the
[[theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_index|linear-norm
consumer]] needs l1(Q)<=r and L=10*(floor(log_2 r)+1) cancelled
times. Above r=2^25 its qualified Rhin size estimate gives a strict
contradiction. This sufficient-sign route needs simultaneous sign, cancellation and cost.
The broader [[research/models_computation/ordered_phase_cover/nonzero_lifts|nonzero
lift construction]] replaces sign by a unit endpoint or another valuation
certificate; its exact image theorem leaves the coefficient cost open.

## Tested passage beyond the positive cumulative obstruction

[[theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters/_index|Positive
cumulative filters]] use Q=(1-Y)R with R>=0 and the actual ordered
gaps. This cone cannot cancel eight times on the exact r=17,A=27,
J={2,4,7} source, by
[[theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_index|the
strict dual and seven-time witness]]. The Green filter with norm seven
does cancel eight, has positive TQ and mixed cumulative signs. Thus
the broader condition directly repairs a proved limitation.

| Complete source | Cancelled times | l1(Q) | Cumulative minimum | Cumulative maximum | Strict original-D certificate |
| --- | ---: | ---: | ---: | ---: | --- |
| 17-phase obstruction | 8 | 7 | -1 | 2 | yes |
| Dense band, r=306,A=485 | 40 | 34 | -2 | 2 | yes |
| Full wide word, r=306,A=485 | 40 | 175959 | -1595 | 27795 | yes |
| Full prime word, r=306,A=485 | 40 | 14044 | -878 | 682 | yes |
| Same dense band | 64 | 106 | -4 | 7 | yes |
| Same dense band | 90 | 255 | -8 | 8 | yes |
| Nonidentity-order word, r=13,A=21 | 9 | 2 | 0 | 1 | yes |

The final row's retained filter cancels the specified first 9 times;
its full product has a single nonzero coefficient. The exact replay
checks the complete support, not only that prescribed window.
The 90-time row has sum(Q)=1 and coefficients from -7 to 6. It tests
the full linear-norm/window condition but does not settle the restricted
{-1,0,1}, sum-zero problem. None of these proper-denominator rational
sources is claimed ordinary.

The two mandatory words retain original gcds one and 929, their actual
minimum rotations, every original numerator and their rational phases.
The full conductor D, never 929, is used for every size test. Their
maximum actual scales are 22 and 17. No phases are rounded.

## Integer correction and the role of discovery

Let f=(1-Y)P and S=sum Y^q. Since fS=P/2, a constant-background
positive filter R=mS+delta cancels a window exactly when
K delta+m K S=0, where K selects the rows of multiplication by f.
An integer lattice embedding penalizes nonzero residual coordinates;
only rows with exactly zero residual are kept. On the dense 306-phase
source a retained m=1 correction gives R entries zero through three,
l1(R)=298, a 24-time window and a strict certificate. This is a
construction, without a universal bound on the correction.

Rational linear programming also discovers feasible positive vectors.
The retained 39 candidates are reconstructed exactly; some fail because
their odd denominator-clearing cost makes N too large. Solver success
does not supply a coefficient bound. Conversely, a selected reduced
lattice basis with no good row, an inconclusive bounded search or a
timeout proves no infeasibility. The replay requires neither a solver
nor lattice reduction: its premises are the retained exact vectors.

## The sufficient-sign intersection and broader cost gap

Structured rank patterns offer a separate construction within the same
cover. For a pattern of period d, R=1+Y+...+Y^(d-1) is positive
and Q=1-Y^d cancels its interior forcing. The period-two exclusion
is the complete first test of this repair. Its utility depends on the
remaining boundary support and integer coefficient cost; no useful small
period is assumed for arbitrary J.

The explicit F_J=2(1-Y)P has l1 norm 2m+1<=r and positive
T F_J=2D(1-Y)U. This uses the actual ordered phase vector, with
its original odd integer gaps in an ordinary source. It supplies the
sign and norm together, but not a long zero window. The counting
construction supplies cancellation and norm separately in its own
large-period range, but not the sign. The hard input is a simultaneous
integer vector. The exact duals and the abstract bounded-entry matrix
counterexample show why generic positivity or counts alone cannot be
the missing argument.

This formulation keeps the complete target: even a large-band existence
theorem would leave smaller periods, arbitrary levels, nonidentity actual
order, noncoprime coordinates and the ordinary unit descent alternative.
No universal size estimate or new cycle has been constructed for those
cases. The wider 13-phase example removes an ordering hypothesis only
from the nonvanishing identity.
