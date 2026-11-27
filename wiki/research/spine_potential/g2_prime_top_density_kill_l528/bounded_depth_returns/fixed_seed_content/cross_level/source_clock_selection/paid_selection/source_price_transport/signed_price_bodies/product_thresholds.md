---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/product_thresholds
title: Elementary product comparisons for rational-power controls
desc: |
  Exact product enclosures and gap-digit restrictions, without importing an external theorem.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Elementary product comparisons for rational-power controls

The [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|ordinary bridge fixes three relevant ratios and the exact permitted radii]].
For ratio p/q these radii are1/p. The following calculation is only
an elementary comparison of explicit functions; it invokes no theorem
about fractional parts or algebraic power sequences.

For `0<r<1`, set

```
T(r)=product_(j>=0)(1-r^(2^j)),
E(r)=[1-(1-r)T(r)]/(2r),
O(r)=[1-T(r)]/r.
```

Ten factors give an upper bound T_10. Using
`sum_(j>=10) r^(2^j)<=r^1024/(1-r^1024)` and
`product(1-u_j)>=1-sum u_j` gives the lower bound
`T_10(1-r^1024/(1-r^1024))`. Exact rational arithmetic yields:

| p/q | E(q/p), approximately | O(q/p), approximately |
| --- | ---: | ---: |
| 9/8 | 0.56222328214 | 1.12001907854 |
| 243/128 | 0.80828346651 | 1.30283273672 |
| 2187/2048 | 0.53392146130 | 1.06742785405 |

In all cases E(q/p)<1. A hypothetical lower threshold only
E(q/p)/p would therefore not exceed the required allowed radius1/p.
This arithmetic does not claim that such a theorem is available or
that its hypotheses fit the ordinary bridge.

The raw bridge gaps are `s_i=e_(i+1)-e_i` for binary e_i, so
they lie in {-1,0,1}, not an odd-integer alphabet. If all gaps
were odd eventually, the binary labels would eventually alternate,
giving a periodic expanding affine macro. Such a positive ordinary
integer macro cannot persist indefinitely. Indeed for its period
`q^r X'=p^r X+C`, with C>0 and coprime p>q, put
`D=(p^r-q^r)X+C`. Iteration gives
`(p^r-q^r)X_j+C=(p/q)^(rj)D`. Integer X_j for every j
forces `q^(rj)|D` for every j, hence D=0 and X<0, a contradiction.

Replacing gaps by odd labels `2e_i-1` changes the series. Its
unrestricted formal tail range reaches1/(1-r), which is strictly
larger than each displayed O(r). No exclusion follows just from
that recoding. A proposed external application must state and derive
its full hypotheses and actual digit map. That link remains open.

The hard instances remain M98 (every nonzero real xi has some
`||xi(9/8)^i||>1/9`), the ratio243/128 with radius1/243
and coset `s_i=17+62e_i mod115`, and ratio2187/2048 with
radius1/2187 and coset `s_i=15e_i mod139`. The
[[theory/g2_divergence/L10266_formal_window_multiplier_barrier/_index|formal-window and two-sided-clock tests retain their exact obstruction]].
A next comparison must produce a restriction below these actual
windows, with the original integer cosets still paid. No theorem
outside the corpus is used as a premise in this note.
