---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/finite_cases
desc: Exact complete-frontier optima for automatic, quadratic and shallow-burst words, with actual-integer and signed root-capture controls.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/finite_cases

***

These are finite exact tests of the [coefficient-norm selector](selector.md).
For each cut $N$, use $H=N+E_N+1$, where
$2^{E_N}=1+\sum_{j\le N}c_j$. Direct parity composition computes the
source residue through more than $H$ letters. Every selected rational
preimage is cleared, and the entire coefficient gcd of its image is
divided before the gain is measured. The table gives certified integer
floors of $\log_2(2^H/h_n(z))$, using integer comparisons rather than
floating logarithms.

The TM word has $d_0=4$ and
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$,
with one zero after each odd run. The quadratic word has $d_i=4+i^2$
and the same zero gaps. The burst word has a deep run $d_i=16+i$ and
one zero, followed by $b_i$ copies of $(10)$, with

$$b_i=\left\lfloor
\frac{3(d_i+1)-(\lfloor\sqrt{d_i-1}\rfloor+1)-2}{4}
\right\rfloor.$$

All shallow entries are retained in its carry series and original prefix.
The [full-H1 ceiling account](../integer_ceiling/_index.md) explains why
shallow entries cannot be discarded when applying H1.

| Word | $n$ | $N$ | $H$ | Exact valuation | Gain log floor |
| --- | ---: | ---: | ---: | ---: | ---: |
| TM | 100 | 200 | 215 | 218 | 55 |
| TM | 200 | 400 | 422 | 424 | 105 |
| TM | 400 | 800 | 831 | 831 | 197 |
| TM | 800 | 1600 | 1645 | 1645 | 377 |
| Quadratic | 100 | 200 | 209 | 211 | 49 |
| Quadratic | 200 | 400 | 411 | 411 | 93 |
| Quadratic | 400 | 800 | 814 | 815 | 177 |
| Quadratic | 800 | 1600 | 1618 | 1618 | 348 |
| Burst | 100 | 200 | 282 | 282 | 122 |
| Burst | 200 | 400 | 570 | 570 | 253 |

All ten cuts are normal. These are minima in the full carry quotient
for the odd-slope frontier class, not just a span approximation or a
short-vector sample. All selected roots are negative, so these forms
are nonzero at every positive integer. Independently chosen finite
realizers are not identified with one infinite integer orbit.

For comparison, the individually normalized module rows at TM $N=1600$
have exact-valuation paid log surpluses approximately $-1850.92$ and
$-1840.47$. The complete frontier minimum has capped log gain
approximately $378.00$. At quadratic $N=800$ the individual values are
approximately $-184.71,-180.35$, versus approximately $177.48$ after
selection. These displays compare $D_n$ costs, not ordinary image heights.
No asymptotic rate is inferred from them.

## Actual source and signed controls

For actual seed $M=63728127$, the cut $N=129$ has reduced degrees
$64,65$, so the norm tested at $n=65$ is a two-row subspace norm. At
$H=196$ the unguarded optimum is $(1,-M)$, with apparent log gain
approximately $153.56$. Excluding that root gives approximately $23.78$.

At $N=152,n=76,H=232$ the cut is normal and the tested norm is the
entire kernel norm. The unguarded optimum is again $(1,-M)$, with
apparent log gain approximately $192.68$. The guarded complete frontier
gain has log floor $22$ and is below the directly checked finite width,
whose log lies between $25$ and $26$. The two exact rational quantities
are compared before any logarithm is displayed.

For seed seven, $N=40,80,160$ gives horizons $82,162,322$. The unguarded
minimum is $(1,-7)$, the primitive direction of the retained actual form
$\Delta(M)=9(M-7)/4096$. These cuts are nonnormal; the guarded
two-row subspace gain has log approximately $-1.29$. The original
four-bank annihilator is rechecked in the evidence.

For multiplier $a$ and offset $\eta$, use $y=(a-2)x+\eta$. If the
evaluated module row is $(A,B)$, its original image is
$((a-2)A,\eta(A+B))$ and its coefficient weights are $2^ia^{n-i}$.
Thus the five-map state filter is preserved: $y=3x+1$.

The $3x-1$ cycle from five and $5x+1$ cycle from thirteen have captured
roots $(1,-5)$ and $(1,-13)$. At the three cuts $N=40,80,160$, the
guarded two-row gains are strictly below $4$ and $40$, respectively.
Their certified log floors are $1$ and $5$. No limiting value is
claimed. Every control obeys the exact finite convolution inequality

$$|aM+b|\le h(a,b)\max_{0\le k\le n}
\left|(a_0-2)M+\eta+
\eta\sum_{j\le k}c_j(2/a_0)^j\right|,$$

where $a_0$ denotes the map multiplier and $a,b$ the selected image
coefficients. Since the guarded evaluation is a nonzero integer
divisible by $2^H$, the same expression bounds the capped gain.

The cycles have bounded depths and rational carry series, failing H1's
nonrationality hypothesis; they have no cofinal normal cuts. They do
refute dropping actual-root exclusion from a universal gain statement.
They do not refute the guarded H1 estimate (NS).

## Evidence scope

The [retained inputs](evidence/_index.md) contain the two complete module
rows, selected polynomial, full image content, primitive pair, exact
cost numerator and denominator, source valuation, and exhaustive-search
bound. The evidence reconstructs these from the word or actual seed and
compares the exact data. No cached success label is used as a certificate.
