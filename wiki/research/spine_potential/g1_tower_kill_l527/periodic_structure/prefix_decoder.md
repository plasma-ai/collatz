---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/prefix_decoder
desc: |
  A complete integer decoder for a specified floor-safe prefix strip, with exact finite scope and a uniform native obstruction.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/prefix_decoder

***

For a fixed clock $(N,t)$ put $\rho=N/t$, $A_i=\lceil\rho i\rceil$,
$B=\lfloor\rho\rfloor-h\ge0$, and choose $e_0=e_t=0$,
$e_i\in\{0,\ldots,B\}$. The prefixes are $a_i=A_i+e_i$ and
the letters are $K_i=a_{i+1}-a_i\ge h$. This independently selectable
family, including all its periods, is excluded natively for $d\ge65536$
by [[theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction/_index|L10768]].
Its exact decoder is still useful for checking the finite construction and
its controls.

## Complete coefficient decoder

For $Q=q^d$ and $\sigma\Delta>0$ define

$$w_i=Q^{t-1-i}2^{A_i},\quad S_0=\sum_iw_i,\quad
S_{\max}=w_0+2^B(S_0-w_0),\quad D=|2^N-Q^t|.$$

Every integer source lies in the interval and residue class

$$\left\lceil\frac{S_0}D\right\rceil\le m\le
\left\lfloor\frac{S_{\max}}D\right\rfloor,\qquad
mD\equiv w_0\pmod{2^{A_1}}. \tag{1}$$

For such a source set $T=mD-S_0$. Closure is precisely

$$T=\sum_{i=1}^{t-1}c_iw_i,\qquad
c_i\in\{0,1,3,\ldots,2^B-1\}. \tag{2}$$

After removing preceding terms, $T$ is divisible by $2^{A_i}$. With
$g_i=A_{i+1}-A_i\ge\lfloor\rho\rfloor>B$, reduce modulo $2^{g_i}$:

$$c_i\equiv(T/2^{A_i})Q^{-(t-1-i)}\pmod{2^{g_i}}.$$

Every permitted coefficient is smaller than the modulus, so the residue
uniquely selects it or rejects the source. Subtract $c_iw_i$ and
continue, rejecting a negative residual. A zero final residual recovers
$e_i=\log_2(c_i+1)$ and the exact word. For $t=1$ there are no
coefficients and the criterion is $T=0$. By
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]], successful
decoding recovers every positive integer bank and every exact valuation.

Thus the decoder covers every prefix choice in its specified strip
without enumerating $(B+1)^{t-1}$ words. Its finite source interval is
exhausted, never replaced by a capped orbit sample.

## Retained finite domain

The inputs are the exact clocks in `evidence/assets/clocks.json`:
for each native/control sign and $1\le d\le12$, up to the first three
coprime nearest-clock product-window candidates with $t\le20000$.
The finite decoder test uses $t\le5000$, $h\in\{1,2,4,8\}$, and
the maximal $B$ for each eligible floor. All 345 tested clock/floor cases
have only 241 candidate sources from (1); no source interval is truncated.
The five omitted clocks are all positive-five:

| Depth | $(N,t)$ |
| --- | --- |
| 10 | $(129819,5591)$, $(154385,6649)$ |
| 11 | $(248848,9743)$, $(258145,10107)$, $(267442,10471)$ |

The decoder returns the native depth-one fixed point, negative-three
depth-one fixed/two-cycle and depth-two fixed point, and the five-map
cycles with rotations $(4,1)$ and $(3,3,1)$. Direct enumeration of all
prefix choices in 64 short cases checks the decoder independently of its
coefficient strategy. The evidence also checks rational discrepancy/range
identities on 1200 deterministic samples.

The unbounded strip supplier is false by the all-period theorem, not by
these finite absences. Increasing this exact clock list cannot repair
that supplier. The open replacement needs coordinated excursions with
discrepancy exceeding $d^2/(1440\ln2\ln d)$.
