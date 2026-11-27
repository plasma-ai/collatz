---
name: theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction/_proof
desc: |
  Author proof of L10768, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction/_proof

***

For a positive rational cycle write $D_i=a_i-\rho i$, periodically,
and $f_i=\log_2(1+1/(Qm_i))>0$. Its recurrence gives

$$\log_2m_i=-D_i+\log_2m_0+
 \sum_{j<i}f_j-i\varepsilon/t,\qquad \sum_j f_j=\varepsilon.$$

The last two varying terms have oscillation at most $\varepsilon$:
their difference over any proper interval is a partial sum of the
$f_j$ minus the same fraction of their total. Adding a function of
oscillation at most $\varepsilon$ changes a function's oscillation by at
most that amount. Thus $|\log_2R-W|\le\varepsilon$.

For a bound independent of $\varepsilon$, put $c_i=2^{D_i}$ and
$b_k=Q^{t-1-k}2^{\rho k}$. The rotation starting at $j$ has numerator

$$S_j=c_j^{-1}\sum_{k=0}^{t-1} b_k c_{j+k}.$$

Every weighted sum lies between $\min(c)\sum b_k$ and
$\max(c)\sum b_k$. Comparing any two rotations therefore gives
$R\le(\max c/\min c)^2=2^{2W}$.

For the proposed strip, $0\le\lceil\rho i\rceil-\rho i<1$ and
$0\le e_i\le B$, so $W<B+1$. Conversely, any word with $W<B+1$
can be rotated at a minimum of $D$. Its new discrepancies are nonnegative,
so the integer prefixes are at least $\lceil\rho i\rceil$, and their
integer excesses are less than $B+1$. Thus the strip describes all words
of this discrepancy width up to rotation. Its letters satisfy
$K_i\ge\lfloor\rho\rfloor-B=h$.

If it were a native integer cycle, the product identity would give
$\rho\le\log_2(Q+1)<2d$. Hence $B<2d-1$ and
$\ln R\le2W\ln2<4d$. But L10767 gives
$\ln R>d^2/(720\ln d)>4d$ for $d\ge65536$. Indeed, $d/\ln d$
is increasing and
$65536/(720\ln65536)>65536/(720\cdot16)=256/45>4$.
This proves the uniform exclusion. Combining the general ratio bound
with L10767 also gives $W>d^2/(1440\ln2\ln d)$.

At the nearest positive clock, $N=\lceil t\log_2Q\rceil$, one has
$\varepsilon<1$, giving the stronger necessary condition
$W>d^2/(720\ln2\ln d)-1$. This still permits sufficiently long,
coordinated low-letter excursions. Neither the strip theorem nor its
exact decoder excludes those words.

The geometry and the ratio bound use positivity of the rational banks,
not their integrality. Integrality enters only when invoking L10767.
The analogous weighted-sum bound holds for negative-three with the
appropriate denominator sign, and the same exact decoding works for both
controls; no control cycle at small depth is excluded.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
