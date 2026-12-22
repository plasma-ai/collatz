---
name: theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima
desc: |
  Compare the mean of four or five raised to the maximum
  incoming odd count on every sufficiently long interval
  with its mean on a complete period. The smaller initial
  windows in L7785 remain open.
tags: []
sources: []
id: L14109
statement: |
  Use the positive shortcut map T. Let h_n(y) be the largest
  odd count among the first n departures of any positive
  start reaching y at time n. Let N_h(I) count the y in I
  with h_n(y)>=h and d_h be the corresponding proportion
  on 1..3^n. Write alpha for the unique root in (0,1) of
  H_2(alpha)=alpha log_2 3, with H_2 binary entropy.
  For w=5 take G=8/3 and beta=83/125. For w=4 take
  G=4^alpha and any fixed beta>alpha. In each case for
  some C,c>0 and all n>=1 and all intervals I of X>=3^(beta n)
  consecutive positive integers,
  sum_{h=1}^n w^h |N_h(I)-X d_h| <= C X G^n exp(-c n).
  The mean of w^(h_n(y)) on I divided by its mean on 1..3^n
  is 1+O(exp(-c' n)) for some c'>0 uniformly on these I.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14051]
created: 2026-12-19T03:44:52Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_proof|_proof]]: Count endpoints with a fixed middle word from both ends.
One end limits the number of sources, the other the number
of possible outputs.

***

**Every interval in the stated range has the same weighted
mean as a complete period, up to exponentially small relative
error.** The estimate controls all count levels together.

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Let $J_n$
count odd departures through $n$ steps. For each $y\ge1$ put
$$
 h_n(y)=\max_{T^n x=y}J_n(x),\qquad
 R_n(w)=\sum_{y=1}^{3^n}w^{h_n(y)}
$$
as in [[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|L7782]].
A source always exists by repeated doubling. For an interval $I$
of $X$ consecutive positive integers write
$$
 N_h(I)=\#\{y\in I:h_n(y)\ge h\},\qquad
 d_h=3^{-n}N_h([1,3^n]).
$$

Let $\theta=\log_2 3$ and let $\alpha$ solve
$H_2(\alpha)=\theta\alpha$ in $(0,1)$ with binary entropy
$H_2$. Take the following parameters.

| Weight $w$ | Scale $G$ | Interval exponent $\beta$ |
| --- | --- | --- |
| $5$ | $8/3$ | $83/125$ |
| $4$ | $4^\alpha$ | any fixed $\beta>\alpha$ |

For $X\ge3^{\beta n}$ and $n\ge1$ there is $c>0$ depending
only on the row and the choice of $\beta$ such that
$$
 \sum_{h=1}^n w^h\left|N_h(I)-Xd_h\right|\ll XG^n e^{-cn}.
 \tag{1}
$$
For some possibly smaller $c'>0$,
$$
 \frac1X\sum_{y\in I}w^{h_n(y)}
 =\frac{R_n(w)}{3^n}\big(1+O(e^{-c'n})\big).                \tag{2}
$$
The implied constants are uniform in the location of $I$,
including intervals starting at one.

The count bound (1) is elementary.
[[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|L14051 (3)]]
gives a lower bound for the period mean to pass to (2).
No positive limiting constant for $R_n(5)/8^n$ is assumed.

## Roadmap

The prescribed initial windows in
[[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|L7785]]
have length at most $O(n)(3/2)^n$, eventually below the range of (1).
Neither estimate rules out an individual exceptional start.
