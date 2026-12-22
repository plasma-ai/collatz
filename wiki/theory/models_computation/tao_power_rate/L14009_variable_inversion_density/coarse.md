---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/coarse
title: "A second projection at 456 trits"
desc: |
  An 800-bit preparation gives a second receiver test with spectral
  bound .143852. This test uses one binary cut below 2276 trits.
tags: []
sources: []
created: 2026-12-20T20:10:44Z
updated: 2026-12-20T20:10:44Z
---

# A second projection at 456 trits

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [same grid and notation](native.md), taking its profile
and arc bounds as inputs. The [revised calendar](early.md)
sets the threshold for this test. The calculation of the cost
and the projection bounds is in [preparations.py](evidence/util/preparations.py).

## Moving the preparation

The [seed condition](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveDefs.lean) only constrains the final mark count,
last bit, time and offset. It allows a preparation at 800 bits with
counts 335 through 405. Keep the native address, offset interval
$(a,a+c]$, normalization $K$, terminal clock and all other tests from
[the narrower preparation](native.md). Write $I$ for this
family before the final offset check. As before, the last bit is a mark,
the total count is 2044, and the length lies between 4088 and 4223.

Repeat the [41-mark enumeration](native.md) with positive
and negative multipliers .5638 and .5034. Keep all prefixes with
positive rounded credit. In the terminal price check let
$t_j=87+\operatorname{bitlength}(3^j)$ and use
$$
 J_j=\sum_{i=335}^{405}
   2^{t_j-800}\binom{800-t_j}{i-j}p(800,i)
$$
with $p$ the [clock probability](native.md).
The [checker](evidence/util/preparations.py) verifies the two-part integral bound
$(512(2P-N)_++489(2P-3N)_+)/2000\le(J_j-.0005)_+$
at every count from 41 until $2P\le N$, reached at 292.
All these cuts are below 800. The recursion for the remaining
bits, their binomial count at the cut and the uniform offset tail
[apply at this length](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeFuture.lean). The signed transfer is homogeneous
in each multiplier and the ratio $P/N$ increases in time, so the
last case terminates the same downward induction. The 42,240
positive credits give $K3^{41}\operatorname{bmass}(I)\ge
8.077143578434$.

Let $A_h$ be the subfamily passing the offset upper bound
$a+c+2^{-80}$ through bit $h$, taking the full word if shorter.
These families decrease with $h$. There is a single loss estimate
$$
 K3^{41}\operatorname{bmass}(I\setminus A_{4223})
 \le .751\cdot71\cdot2^{80}\frac{3^{405}}{2^{800}}
            \frac{4224\cdot4223}4 < 10^{-12}.
$$
This uses the [offset tail](native.md)
at the new count cap, and the histogram bound $.751$ at 41
trits for each initial count. Every word of $A_{4223}$ is a seed.
For the [shorter tests](native.md)
use $A_{3881}$, also a seed by the same bound on the remaining offset
from bit 3881. The uniform variation charge $v_q$ calculated by
[the receiver calculation](evidence/util/receivers.py) uses one cut
at 3881 even for $q<2276$, since this preparation is decided
before 3881. In that case apply the histogram estimate separately
to $(1-P_q)L$ and $(1-P_{2276})L$, with coefficients $1-\beta$
and $\beta$ from the score operator. The clock comparison only uses the seed
condition and unit weights.

## Mixed spectral estimate

Write $L_h=L(A_h)$ for the unscaled native forecast with all weights
one. Keep $\mathcal D,\rho$ from [the original score](native.md).
At the coarse projection $M=P_{456}\mathcal D L_{4223}$,
the mean is at least $\rho(8.077-10^{-12})$.
The cap is $.751\rho\sum_{i=335}^{405}p(800,i)<30.786$, by
enlarging to $I$ and applying $3^{456}2^{77}\le2^{800}$ in
the countwise histogram bound.

Partition the trits from 456 through 600 in steps of 11, shortening
the last step, then use the original [45 bands](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectSheet.lean) through 2400.
On a band $(l,u]$ use $h=77+\lceil1.585u\rceil$, so $800\le h<4088$.
Put $n=h-800$ and let
$$
 B_i=\Pr\big(i-405\le\operatorname{Bin}(n,1/2)\le i-335\big).
$$
For each fixed head count $335\le i\le\min(2043,405+n)$ the
normalized native histogram of heads at depth $u$ has maximum
at most $.751$, by the same strip estimate and $3^u2^{77}\le2^h$.
Its mean is at most $.751 B_i$. Indeed fix the last $n$ bits and
use the initial strip estimate at 41 trits for the prescribed
count on the first 800 bits, then average. Hence the $L^2$ norm
is at most $.751\sqrt{B_i}$.

For each count the clocked suffix is the original
[frameClock](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFinish.lean) at $h,i$. If $z_i$ bounds its Fourier
amplitude at all conductors in $(l,u]$ after subtracting $i$
marks, the [grouped Fourier argument](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFinish.lean) and Parseval give
$$
 \|(P_u-P_l)L_h\|_2\le .751\sum_i z_i\sqrt{B_i}.
$$
On each such character the head transform is multiplied
by the clock transform at frequency scaled by $2^{-h}$ and reduced
by $i$ trits. Restricting to the native address just changes the
character labeling and a unit phase since every head has that
address. Sum squared norms at one count first, then use the triangle
inequality over counts.

The function **amp** in [preparations.py](evidence/util/preparations.py) uses these bounds.

* Always take the smaller of the transform bound and $p(h,i)$.
  Counts with $i<2044-(4223-h)$ have zero clock probability.
* On a [tabulated count](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectRates.lean) use its digit divided by $2^{28}$.
  The early and late price lemmas there allow arbitrary clock position,
  and the rows depend only on $l,u,i$. The binomial charge test from
  the old preparation is unnecessary.
* Otherwise put $r=\min(800,l+1-i)$. At $r<20$ use the trivial
  bound. For $u\le2044$ use [ArcCover.band_price](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Arc/ArcCombined.lean) with
  arcMarked, selectU and selectSteep from the [weight bounds](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectUnmarked.lean).
  The extra bands below 600 use arc index zero since their remaining
  wait $2044-u$ is at least that for the first tabulated band.
  At index 40 use just the half-sum there.
* For $l\ge2044$ use [delay_half](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Arc/ArcDelay.lean) with unmarked bounds at
  $r$ and $l+1-2044$. They apply at larger conductors by
  unmarked_mono. The formulas use only [frameClock early and late](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectWindows.lean)
  and the same primitive profile and arc hypotheses as the old tests.

Each bound rounds up in units of $2^{-96}$. Multiply the band norm
by $\rho$ for $u\le2044$ and otherwise by one. The sum of the
squares is at most $.143852^2$. The bands are orthogonal even with
a different $A_h$ on each. The difference between their sum and
the detail of $L_{4223}$ costs at most $2\cdot10^{-12}$ in $L^1$,
by [the decreasing-family telescope](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectBands.lean). Applying $\mathcal D$
costs a factor at most $2-\rho$ on this remainder. Replacing the
final family by $A_{3881}$ also costs at most $(2-\rho)10^{-12}$.

Consequently for each test we have the
[quantile hypotheses](quantiles.md)
at precision 456 with $\sigma=.143852$, $\eta=3\cdot10^{-9}$,
threshold $s=4.352+v_q$, and normalization one. For $q=2400$
use $A_{4223}$, otherwise $A_{3881}$. Projecting the error to depth
$q$ can only reduce the norms and preserves the zero conditional
mean of the band sum. Apply [the same four-window proof](tilted.md)
with an address lift of $456-41=415$ and fine lift of $q-456$.
The lower endpoint of the main grid becomes $456+114=570$.
Every test there still has enough precision for its 22 marks.
The tilted-variance comparisons below width 1152 use the ordinary
variance.
