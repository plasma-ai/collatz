---
name: research/g0_cycles/nonaffine_words/source_coupling/pair_selection
desc: "Large-exponent native escapes, finite signed antipodal failures and the unresolved ordinary basin selection."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_coupling/pair_selection

***

Let T_d(x)=oddpart(3x+d) for positive odd integers and positive odd d.
For a positive exponent word w, write K=length(w), A=sum(w),
D=2^A-3^K and C=sum_i 3^(K-1-i)*2^(sum_(j<i)e_j). A positive cycle at
forcing d is admitted exactly when D>0 and D divides dC. Its unit conductor
is q=D/gcd(D,C). Rank means the original actual primitive odd period K,
then the odd maximum M. At forcing d the distinguished fixed point is x=d.

The [[research/g0_cycles/nonaffine_words/source_coupling/_index|whole-source sketch]]
needs ordinary coverage or exclusion in both the equal-half and no-half
branches. The source-derived family considered here is

    z=oddpart(abs(2^r*x_i+s*x_j)), i!=j, r>=0, s in {-1,+1}.

Every nonzero seed and every literal iterate is integral at its stated forcing.
That fact alone gives neither closure, nontriviality nor lower original rank.
An inverse of a successful many-to-one return needs source decoration and the
inverse trajectory data; no uniform reversible word transformation is supplied.

## Large exponents escape a native terminal

[[theory/g0_cycles/L11645_large_exponent_pair_escape/_index|The two explicit large-exponent descents]]
start from d=2428309 and the primitive word

    (1,2,1,2,1,2,2,1,1,2,2,2,1,1,3),

of minimum 50325527 and maximum 134002709. For p=186793, the powers of 2
have order 46698 modulo p. Source-selected exponents solve
2^r=-s*x_j/x_i modulo p, with zero-based phase indices.

| sign and phases | r | seed expression | transient | target word | target maximum |
| --- | ---: | --- | ---: | --- | ---: |
| +, (8,12) | 1556 | 2^1556*88525703+57936259 | 4638 | (2,2,1,1,2) | 121975829 |
| -, (14,7) | 3112 | 2^3112*133391969-58207699 | 9014 | (4) | 186793 |

Both seeds have full gcd 186793 with d, and both targets have unit conductor
13. The second target is the non-distinguished native fixed point 186793,
whose unit value is 1/13. The original primitive periods decrease from 15
to 5 and 1 respectively.

Cancellation and target selection remain distinct. At r=1556 the positive
pair (3,7) cancels p but reaches period 15 and maximum 346127429 after 4576
steps. At r=3112 the difference pair (9,2) has that same target rank after
9244 steps. These comparisons use complete literal trajectories.

The successful seeds have 1583 and 3139 bits and exceed the source maximum.
They are outside the bounded-height hypotheses of L2392 and L2828. They
repair this particular rational terminal when the initial-height restriction
is removed. At d=1 no conductor prime is available for this exponent rule;
the construction supplies no ordinary coverage.

## Finite signed banks and an available target that they miss

On each of the 164 retained native half sources, form all distinct nonzero
antipodal seeds with i ranging over every source phase, j=i+K/2 modulo K,
r=0,...,5, and both signs, retaining the absolute value. The domain is exactly
`native_traces/evidence/assets/plus_sources.json`, relative to the parent
nonaffine_words directory.

| finite seed family | sources with lower-rank non-distinguished target | sources with such target at unchanged conductor |
| --- | ---: | ---: |
| r=0 sums and absolute differences; positive 2^r*x_i-x_j for 1<=r<=5 | 138/164 | 137/164 |
| both signed absolute families for 0<=r<=5 | 150/164 | 148/164 |

Swapping i and j does not generally replace taking the absolute value of a
negative difference at fixed r. Omitting weighted positive sums is also a
strict restriction. All trajectories in these finite banks close.

The retained non-antipodal witnesses give smaller targets of unchanged
conductor for 112 of the 164 sources. Thirteen of the fourteen failures of
the larger antipodal bank have such a witness. This certifies a sub-bank;
it is not an absence classification for the remaining sources.

[[theory/g0_cycles/L11646_signed_antipodal_failure/_index|The complete d=14303 counterexample]]
has source counts (34,54), minimum 463393 and maximum 36714175. Its 352
antipodal seeds have the following exact eventual ranks and conductors:

| seeds | primitive period | maximum | unit conductor |
| ---: | ---: | ---: | ---: |
| 6 | 1 | 14303 | 1 |
| 65 | 34 | 36714175 | 14303 |
| 103 | 68 | 4033973023 | 14303 |
| 178 | 1092 | 2570731 | 14303 |

None lowers original rank. The non-antipodal pair (3,29), however, gives seed
8148011 and a period-17 target of maximum 6435619 after 129 steps, with the
same conductor 14303. The failure is target reach, not nonexistence of a
smaller same-class target. Escaping both the distinguished and source basins
is insufficient: a higher-period cycle can even have a smaller maximum.
This is a native finite-bank obstruction, not an ordinary-source exclusion.

## Literal midpoint clocks

For odd x,y with exact common source valuation e, write

    3x+d=2^e*x',  3y+d=2^e*y',  x',y' odd.

Then x=y modulo 2^(e+1), so m=(x+y)/2 is odd. With m'=(x'+y')/2,

    3m+d=2^e*m',
    T_d(m)=oddpart(m'),
    v2(3m+d)=e+v2(m').

Thus normalized midpoint values follow exactly at equal exponents, but their
literal target clocks can change. At d=125, source states 899 and 13759
both have exponent 1 and successors 1411 and 20701. Their midpoint row is
3*7329+125=2^5*691, with m'=11056. Across the 164 sources, all 1253
applicable antipodal rows satisfy the identity and 683 change the clock.

For unequal e<f and an odd midpoint, the exact repair is
T_d((x+y)/2)=x'+2^(f-e)*y'. If h=v2(x+y)>1, putting z=(x+y)/2^h instead gives

    2^h*(3z+d)=2^e*x'+2^f*y'+(2^h-2)*d.

The forcing offset cannot be discarded. The
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|decorated coefficient recurrence]]
retains it, without proving bounded coefficients or a useful return.

No source in the 164 bank has a full cyclic normalized-midpoint
semiconjugacy. On the 26 failures of the smaller signed bank, the maximum
literal tracking lengths have counts 1:1, 2:8, 3:9, 4:4, 5:2, 6:1, 8:1.
The d=14303 counterexample tracks eight steps from midpoint seed 702241,
then fails. Long exact prefixes do not select the eventual basin.

These midpoint identities also hold at their stated equal-valuation positions
on the 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and 17 and
(1,3), and the negative unit cycles through -5 and -17. They do not exclude
any of those cycles. A discrepancy threshold sufficient for ordinary basin
selection remains unspecified and unproved; the finite data do not refute
all possible thresholds.

## Full count class and scope of the remaining obstructions

At d=2^A-3^K>0 every positive word of counts (K,A) is admitted, with phases
its rotated carries. For (K,A)=(15,24), exhaustive positive-composition
enumeration gives 54484 cyclic words, including repeated words. The least
maximum among primitive words is 109352117, attained at

    (1,2,1,2,1,2,2,1,2,1,2,2,1,2,2).

There are 187 primitive cycles below maximum 134002709 and 2063 below
163666289. The r<=5 all-phase signed bank at maximum 134002709 has 2310
distinct seeds, all of which close, with no lower rank. The presence of
smaller same-count cycles does not force this finite seed family to reach one.
The large-exponent construction supplies a different-count escape.

Two narrow obstructions must retain their hypotheses. A continuous invariant
of the shortcut map S(x)=x/2 for even x and S(x)=(3x+1)/2 for odd
x on all of Z_2, with values in a Hausdorff space, is constant: parity coding gives the full one-sided shift, and that shift has a
dense orbit, constructed by concatenating all finite binary blocks. Every
finite parity prefix specifies one residue class, proving the required coding
homeomorphism by induction. This does not exclude discontinuous arithmetic or
source-conditioned arguments, and does not prove that every proof must use an
archimedean estimate.

Likewise, a common divisor of determinants for counts (K,A) and (K',A')
divides 2^|AK'-A'K|-1 when the exponent is nonzero. Eliminate powers of 3
modulo that divisor and use invertibility of 2. Farey-adjacent count vectors
therefore have coprime determinants. This excludes common-divisor transport
in that case, not all direct constructions of a new target numerator.

## Standing and remaining link

The finite constructions and obstructions are author-recorded. Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py`
from the repository root. The entry point reconstructs the complete seed banks,
checks all return words and full conductors, and reruns the count-class census.
It reads no cached success report.

Ordinary coverage remains open in both original branches. The source half
identities retain both full cancellations D_h|Sigma and E|Delta. They have not
selected a seed whose unit-forcing trajectory closes nontrivially at smaller
original (K,M), nor excluded the hypothetical source. The no-half branch
still needs a separate construction or exclusion. Their conjunction implies
L526, and L526 makes their least-countercycle domain empty; neither branch
has a confirmed strict-weakness ruling. No implication to a separate recognized
published open problem is established.
