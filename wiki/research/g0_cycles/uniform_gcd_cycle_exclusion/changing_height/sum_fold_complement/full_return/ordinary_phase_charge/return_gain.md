---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/return_gain
desc: "The actual-height positive-leg bound, fixed-graph obstruction and a delayed changed-forcing H31 control."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/return_gain

***

## Gain identities and the lost frequency input

For nonzero signed states V following a normal or reversed step,

$$\log\mu=\log\frac{|V_{\rm end}|}{|V_{\rm start}|}
 -\sum_j\log\left|1-\frac d{3V_j}\right|.$$

The endpoint terms telescope around a closed signed walk. This is an exact
identity, not a gain bound. If small returns lose at least log 2 and other
returns have an upper log-gain G, the whole-source balance yields only

$$N_{\rm other}G\ge N_{\rm small}\log2-\lambda,
\qquad\lambda=\log(2^a/3^t)>0.$$

The ordinary source gives lambda<=t/(3*x_min), by summing
log(1+1/(3x_i)) over the 2t literal phases and dividing by two.
This uses total word length t, not the number of returns. Without a
mean-length or occupancy estimate the right side need not be positive.
Primitivity does not bound how often a subreturn can occur.

[[theory/g0_cycles/L2376_unbounded_seed_return_gain/_index|L2376 supplies the exact fixed-graph failure of the unrestricted G bound]]. Its first returns have fixed eligible outputs and peak but unbounded gain; the relaxed domain also admits complete primitive positive rational closures. That denominator is 1163 at H=3, so it fails actual height.

## A surviving actual-height bound below d

Suppose d<B=2^H. A positive state z<d cannot reverse at a high letter:
|3z-d|<2d<2B, so a nonzero numerator has valuation at most H.
While z>=d/3, the next normal positive state is strictly smaller.
For Z=d-z its recurrence gives

$$2^\alpha Z'=3Z+(2^\alpha-2)d\ge3Z.$$

Thus if a negative excursion's first reversed output s is below d,
it reaches the next crossing seed v without another reversal, and its
positive-leg gain obeys

$$\mu_{+}\le\frac{d-v}{d-s}.$$

For incoming crossing seed r<d/3, L2374's normal bound gives

$$\mu_{\rm return}<\frac{d-v}{d-s}
 \max\bigl((3/4)^H,\ s/(d-r)\bigr)<3d/2.$$

Indeed s,d are odd with s<d, so d-s>=2, while d-r>2d/3;
even the weaker estimates d-s>=1, d-v<d suffice for the displayed
3d/2 bound. This has no defect-count or path-length cutoff. The evidence
checks the positive-leg identity on all 1359 positive starts of the
fixed moduli H=3,5,7,9,11. It is not a denominator-orbit census.

The bound leaves outputs d/2<s<d without a closed ordinary decrease,
and leaves s>=d without a gain ceiling. Those outputs can enter positive
expanding loops. Their total contribution on the actual ordinary source
is unknown. Eligible counts and peak alone lost the relevant occupancy.

## A complete changed-forcing control at actual height 31

Let d=2^31-1 and P be the seed-1 normal excursion ending at -1, with a
reversal at its last letter. Its length is t=11545611, its total is
 a=23091106, its final valuation is 32, its earlier maximum valuation
is 24, and its peak is 4948022932601471. The normal negative loop
from -1 has length L=23091222, total a_L=46185374, exactly one letter
32, and peak 6695416263997739. The evidence replays both paths with
checked fixed-width arithmetic and refuses overflow or wrong closure.

Concatenate three returns P,P,P A_L, where the final high edge of the
third P is kept normal and the reversal is delayed until the end of the
negative loop A_L. All three reversal outputs are 1. The full normalized
word has length 57728055 and total 115458692, and its actual reduced
difference denominator is d=B-1. The total gain is below one, already
certified by 3*115458692>5*57728055 and 3^3<2^5.

The normalized word is primitive: its maximum letter 32 occurs four
times and its length is odd, so a repetition factor divides both four
and an odd number. The literal maximum letter 63 occurs three times,
with cyclic gaps 4t,2t,4t. Any repetition factor divides three, and
the unequal gaps rule out a cube. Thus the literal word is primitive.

At forcing

$$f=2^{2\cdot115458692}-3^{2\cdot57728055},$$

the ordinary cycle formula gives positive odd integer numerator phases
on this literal word. There is no need to expand those integers: every
positive affine numerator is odd and the exact cyclic recurrence proves
all phases and their exact exponents. This is a complete changed-forcing
source at actual height, with three small reversal outputs. It is outside
L2374's forcing-one hypothesis. Its coarse sum gcd is one, as exact modular
arithmetic checks, so it is also outside E_min.

The original H31 one-reversal path remains difference-only at forcing one.
The delayed construction does not turn it into an ordinary forcing-one
source, and neither H31 construction refutes an actual-source exclusion.
