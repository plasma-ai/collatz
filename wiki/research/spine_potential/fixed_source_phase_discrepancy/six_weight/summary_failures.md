---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/summary_failures
desc: "Exact norm and cone failures distinguish missing ordered source information from counterexamples to the actual six-weight window conjecture."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/summary_failures

Every failure below names its class. None refutes the literal
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|six-weight window conjecture]].
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|evidence entry point]]
checks the exact finite witnesses. The remaining repair uses actual
preceding source slots and full suffix multiplicities, followed by the
proved infinite-source tail.

## Smoothing and summary cones

Linear four-weight smoothing would replace $K_n$ by
$\sum_m4^{o_n(m)}(R-T^n(m))_+$ and the budget by $R4^h/2$.
Its normalized value at $(n,h)=(3,3)$ is $451/864>1/2$, so this proposed
sufficient estimate is false even for the actual source family.
Using endpoint maxima $4^{\max o_n(m)}$ instead passes every tested
window through depth 22, with maximum $55/144$ at $(2,2)$, but its
inductive summary cone also fails.

In the literal depth-seven maximum profile, change only $h_7(13)$ from
four to six. The positive-source floor and three separate suffix-height
bounds permit this formal change. Every parent smoothed window passes,
with numerator/denominator pairs
$(7360,248832)$, $(3914151,8957952)$ and $(86119540,179159040)$.
The exact child at $(n,h)=(8,7)$ has ratio
$91940516/143327232>1/2$. This is a nonliteral profile, not a
counterexample to the maximum-window estimate.

The unsmoothed ordered-window cone fails even when all parent windows
are kept together. Change only $h_8(7)$ from its actual value three to
six. The three parent sums are $1025<4096$, $11611<16384$ and
$39338<65536$. The exact successor has $V_9(R_{9,7})=22020>16384$.
The source floor is $1792/729>2$, and suffix heights $0,1,1$ at lengths
one through three allow height six. Thus separate suffix maxima and
scalar window constraints do not fix the ordered phase.

For the six-weight linear profile, move one depth-seven word
$(r,q,o)=(728,729,6)$ to $(13,729,6)$ and retain every other word.
This preserves the entire binomial height histogram and period mass
$9^7$, and has positive source floor $1664/729>1$.
Its three parent ratios are
$68425/1889568$, $4573711/11337408$ and
$949988413/3061100160$, all below $1/2$.
Its child $(8,7)$ ratio is $185130739/306110016>1/2$.
This move fails stronger source-packing and multiplicity conditions;
those conditions are therefore a repair to test, not something this
counterexample has ruled out.

The strongest retained formal witnesses are
[[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_index|L7790]]
and its three-step companion. At depth ten they preserve the full
height histogram, actual top three layers, full parent bit bounds,
every source-packing cut, every parent S6 window, and suffix multiplicity
bounds through length three or six respectively. The child $(11,9)$
ratios are

$$
\frac{5687921027}{5509980288}>1,\qquad
\frac{16759064767}{16529940864}>1.
$$

The finite integer profiles are retained with the claim's shared
executable evidence. They are not assignments of the true original
sources to the proposed phases. Actual preceding source-slot matching
is strictly more information than their scalar packing conditions.

At depth ten with the full nine-step suffix capacities, a finite dual
upper bound pays every one of the five child windows. The exact ratios
for child $h=7,8,9,10,11$ are respectively

$$
\frac{56218134572507}{2391484500000000},\quad
\frac{2543832602902193}{14348907000000000},\quad
\frac{30620390119997611}{129140163000000000},\quad
\frac{2625435902959877}{15496819560000000},\quad
\frac{57400234852012857047}{292889889684000000000}.
$$

This diagnostic model assumes the full parent bit bound, stronger than
S6 supplies, so it is not the current induction. Its retained integer
prices are checked without an optimizer: each nonnegative inequality
price and unrestricted equality price is added to the objective;
every positive residual coefficient is then paid with its finite
variable cap. All five values are below $1/2$. This finite success
motivates the full-capacity repair but proves no uniform inequality.

## Signed phase norms

Dropping the phase error in
[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_index|the exact expansion]]
is false. At $(n,h,j)=(16,14,7)$, $R=33480783/65536$, the normalized
literal value and continuous bulk are

$$
\frac{9193600069569169}{62468894597013504}
>\frac{301327047}{2147483648}.
$$

Even keeping $RA_n$, the valid absolute Bernoulli bound

$$
K_n(R)\le\frac{3^n}{2}R^2+RA_n+\frac{19^n}{8}
$$

does not pay S6. It follows from the range $[-1/12,1/6]$ of $B_2$ and
$\sum_w6^oq=19^n$. At $(n,h,R)=(3,3,27/4)$ this upper estimator is
$24763/32>729$, against budget $729$; the actual hinge is $837/2$.
This refutes sufficiency of the estimator, not its upper-bound property.

The unweighted Fourier Cauchy estimator also grows after normalization.
Take $h=n$, $q=3^n$ and $R=j(3/2)^n$. The all-odd phase $r=q-1$ lies
outside this window for large $n$, so it contributes zero to the actual
hinge. Yet $Z_n(q-1)\ge6^n$. For the unnormalized discrete Fourier
transform, the nonzero energy is
$q\sum_rZ_n(r)^2-(9^n)^2\ge q36^n-81^n\ge q36^n/2$ for large $n$.
The triangular window $g(r)=(R-r)_+$ has nonzero energy at least
$cqR^3$, since $R/q\to0$ and $R\to\infty$.
Thus Cauchy's proposed error bound, divided by $R6^n$, is at least
$c'\sqrt R\to\infty$. This is a lower bound on an upper estimator,
not a lower bound on the signed error.
Removing finitely many top height layers leaves a word of height
$n-O(1)$ and the same exponential energy obstruction.

Smoothing does isolate a genuinely decaying nonsingleton bulk. For the
linear four-weight hinge, put $\alpha_4=\log_3 4>1$. A word with
$q=3^o\le R$ contributes at most $2R^{\alpha_4+1}$.
Summing over at most $2^n$ words and normalizing at $R=j3^h/2^n$ gives
at most $2n^{\alpha_4}(2^{1-\alpha_4})^n\to0$.
This leaves the singleton phases; it proves no impossibility of their
signed cancellation.

## Why source payment is necessary

Without any source, half-bit or fixed-family restriction, the capacities
from a preceding word $(r,q,o)$ consist of its original progression with
weight one and its three lifts modulo $3q$ with relative weight six.
The lifts partition the same positive progression. Therefore their total
child benefit is exactly seven times the true $n$-step hinge at that
radius. At parent $n=3$, child $h=4$, $R=243/16$, the normalized value
is $26761/34992>1/2$. The ordered fixed-family estimator there is
$23735/104976$. Scalar multiplication of the parent bound cannot replace
the source deficits in the matching payment.

## Controls and fixed sources

The same starts 27 and 31 are tested at every prefix through 400.
Their exact $\theta$ values at horizons 22 and 55 are:

| Source | Horizon 22 | Horizon 55 |
| --- | --- | --- |
| 27 | $3732930560/129140163$ | $4395513236313604096/150094635296999121$ |
| 31 | $1400897536/43046721$ | $1657324662872342528/50031545098999707$ |

All tested prefixes meet the half-bit bound. This is finite evidence for
these fixed starts, not an estimate for all sources.
For $3x-1$, source 5 on the cycle $5,7,10$ at $n=31$ has
$x_n=7$, $o_n=21$, $j=3$ and
$\theta_n=15032385536/10460353203<3/2$. Its own normalized contribution
exceeds $1/2$, defeating the analogous S6 supplier. Positive carry and
$\theta_n\ge m$ are unavailable for this control.
For $5x+1$, source 7 at $n=33$ has $x_n=417208$, $o_n=21$, $j=16$ and
$\theta_n=3583789431259136/476837158203125<8$.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula|fair bulk calculation]]
locates the loss of decay without assuming a divergent orbit.

The all-odd ordinary source $2^H-1$ has
$\theta_H=2^H-(2/3)^H$, and contributes zero at its own dangerous
window. The tests include $H=2,4,8,16,32,64,128$.
Moving this word to a bounded source would lose the divisibility
$2^H\mid m+1$. Translation-uniform discrepancy is not a premise,
and these moving sources do not refute a fixed-source bound with
source-dependent constants.
