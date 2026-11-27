---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/controls
desc: "Exact failures of coarse guards, composite-height order, residue counting and the unexcepted width bound, with literal changed-map controls."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/controls

***

## Coarse guards do not give the actual sum denominator

At $H=4$ take the primitive word $(1^8,5,2^9)$. It has length 18,
total 31, every rational phase above one, and largest exponent 5. Its
unreduced denominator is $D=1760063159$ with $\gcd(D,17)=17$, but
its actual denominator is all of $D$; its minimum is
$2363583305/1760063159$. Its full sum $17z$ has denominator 103533127.
Thus replacing the actual SH denominator condition by the coarse sum
guard is false. The true denominator-17 cycle of the same length and
total has minimum $23/17$ and largest exponent 4; totals and the coarse
gcd do not distinguish the two.

A residual-height version uses $H=42$ and word $(1^{74},43,2^8)$.
It has $t=83$, $a=133$, $g_D=5$, $g_M=7$, every phase above one,
and actual sum-cycle denominator

$$D=6898197347282690901293740762244233731365.$$

The corresponding paired return, cut after the reversal, has half word
$(2^8,1^{74},43)$ and literal original word

$$(2^8,1^{74},85,2^8,1^{74},1).$$

It is primitive, has original rank 166 and total 266, constant absolute
half-height 42 and every original phase above one. Both actual complete
planes are nonintegral. The [evidence](evidence/_index.md) constructs
every rational phase, checks exact exponents and every half-height, and
retains the actual denominators. This refutes a coarse-guard repair, not
SH, SC or the ordinary target.

## Joint order is not full sum order at composite height

At $H=6$, let the actual normalized sum denominator be 5 and difference
denominator be 7. Their joint order is
$\operatorname{ord}_{35}(2)=12=2H$, while the sum order is only 4:
$2^2=2^6=-1\pmod5$.

These data occur in a positive ordinary forcing-7469 return with half
word $(1,1,7)$, last letter reversed, and initial pair $(17803,19)$:

$$17803\to30439\to49393\to19,\qquad
19\to3763\to9379\to17803.$$

The first two exponent pairs are $(1,1)$; the final pair is $(13,1)$.
The normalized sum and difference are $1463/5$ and $1843/7$.
This is an exact changed-forcing counterexample to the order inference,
not a lower-height forcing-one lift or an ordinary target counterexample.
[[theory/g0_cycles/L2006_constant_height_fiber_order/_index|The held fiber obstruction]]
retains its actual full-sum-order hypothesis, automatic at odd prime
height under its stated assumptions. Full joint order alone does not
supply that hypothesis at every composite height.

## Repetition and the inconclusive residue test

For a signed half word with odd reversal parity, put $P=2^b$, $R=3^n$,
and let $N,T$ be its sum and signed difference numerators. Odd $k$
repetition gives

$$N_k=N\frac{P^k-R^k}{P-R},\qquad
T_k=T\frac{P^k+R^k}{P+R}.$$

The reduced rational planes are unchanged. Their automatic factor
cancellation does not create a primitive longer source.

The recorded joint-residue test uses sum cycles reached from odd
$S\le8(B+1)$ at $2\le H\le12$, repeats a normalized sum word, and
enumerates odd reversal subsets containing a distinguished final high
slot, with at most 13 high slots. After retaining both coarse guards and
the complete sum condition, eight parameter rows remain: height 4 at
2, 6 and 10 copies of $(2,5)$, and height 8 at 2, 4, 6, 10 and 12
copies of its retained length-16 sum word. The 1574 signed patterns
include 1566 primitive literal words, but none satisfies the complete
difference condition. The loops have minimum $S=1$ and their uniform
residue expectations are all below one, so this is inconclusive for the
ordinary source range. Repeated sum loops with nonrepeated reversal
patterns remain legitimate candidates.

## Width and reachability

The unexcepted assertion $2^{\Lambda(d)}\le3d$ is false. For $d=19$,
seed 1 first gives the signed edge $1\to-1$ with exponent 4. Negative
magnitudes then follow

$$1,11,13,29,53,89,143,\qquad 3\cdot143+19=2^6\cdot7.$$

The output is eligible since $3\cdot7\ge19$, but $64>57$.
This does not violate the height/order bound: $\operatorname{ord}_{19}(2)=18$.
The complete held denominator computation has $\Lambda(19)=6$.

Conditionally, if $d$ is a proper odd divisor of $2^H-1$ and
$2^{\Lambda(d)}\le3d$, its odd cofactor is at least three, so
$2^{\Lambda(d)}\le2^H-1$ and $\Lambda(d)<H$. The bound outside
$d=19$ and the surviving full-denominator branch remain open.

The open valuation bound also implies the following no-walk statement.
For a signed walk $y'=\epsilon(3y-d)/2^\alpha$ with actual
$d\mid2^H-1$, only a reversal may have $\epsilon=-1$, and it
requires $\alpha>H$. A crossing seed $0<3v<d$ immediately goes
normally negative. Following a walk to its first eligible positive
reversal output, every earlier positive output is another crossing seed.
The first eligible output is therefore in the same seed-generated
$3Y+d$ union and contradicts
$\Lambda(d)\le\operatorname{ord}_d(2)\le H$. This implication needs
no finiteness of that union or ordinary-source premise. Applying it to
the target consumes [[theory/g0_cycles/L2017_first_large_event_valuation/_index|the actual-source first-large-event reduction]],
including [[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|the strict ordinary-source decrease]].
Rational closure alone does not supply the eligible output.

## Natural changed-forcing tests

For multiplier $p$ and forcing $f$, the paired equations are
$2^\alpha S'=pS+f(B+1)$ and
$2^\alpha W'=\epsilon(pW-f(B-1))$. The positive $3x-1$ cycles
through 5 and 17, positive $5x+1$ cycles through 1, 13 and 17, and
negative $3x+1$ cycles through -1, -5 and -17 are replayed literally.
Their primitive period and exponent totals are coprime, so this even-even
target passes those controls vacuously. No separation theorem follows
from that scope fact. The local $(213,35)\mapsto(5,53)$ transition is
also retained and remains nonclosed.

Forcing 59 gives an inhabited ordinary pair at height 2: $(l,\sigma)=(589,133)$,
half word $(1,1,3)$ with the last letter reversed. Its sum loop is
$(1121,1829,2891)$. The finite pair graph has an edge from 133 to itself
with one reversal. This tests complete reconstruction and graph transport
away from a domain where all integrality checks merely return false.
