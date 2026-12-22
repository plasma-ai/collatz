---
name: theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs
desc: |
  The earliest observation date and the number of scheduled
  corrections give the sharp leading Shannon entropy of joint
  affine records. Collision entropy can differ at early dates.
tags: []
sources: []
id: L14045
statement: |
  Use binary logs and g=1-(log 3)/2. Fix r=r(m)>=1 with
  r=o(m/log m), a nonnegative integer budget q=o(m) and
  dates n_i>=0 with minimum n_*. Start from positive floors
  of r affine functions of one uniform t on [0,1), all slopes
  of magnitude at most 2^m. Use the shortcut map with at most
  q scheduled integer additions in total, preserving positivity.
  Fix the inputs, dates and schedules before sampling t.
  Over coefficients and schedules the supremum of the Shannon
  entropy of the joint odd counts and endpoints at the given
  dates is min(m,(m-g n_*)_+ + (q/2)log r)+o(m). The same holds
  for collision entropy when liminf n_*/m>=1/g. It can fail
  for collision entropy at n_*=floor(m/2) with one input.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T10:11:10Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_proof|_proof]]: Count records at successive drops in the multiplier. Store partial counts in large additions.

***

## Joint observation at prescribed dates

All logs are binary. Put $g=1-(\log 3)/2$. For a positive integer $m$ tending to infinity, prescribe integers
$$
 1\le r=o(m/\log m),\qquad 0\le q=o(m),\qquad
 n_i\ge0\quad(1\le i\le r),\qquad n_*=\min_i n_i .
$$
Use a common uniform parameter $t\in[0,1)$. For each coordinate take
$$
 x_i=\lfloor b_i+v_it\rfloor,\qquad |v_i|\le2^m,\qquad
 y_{i,0}=x_i,\qquad y_{i,h+1}=T(y_{i,h})+c_{i,h},
$$
where $T(2z)=z$, $T(2z+1)=3z+2$. The real coefficients and integer additions are fixed before sampling $t$. The starts and all subsequent states through date $n_i$ must be positive. At most $q$ pairs $(i,h)$ with $0\le h<n_i$ have $c_{i,h}\ne0$. Their magnitudes are unrestricted.

Write $J_{i,n_i}$ for the number of odd departures before date $n_i$ and let $Y$ record all pairs $(J_{i,n_i},y_{i,n_i})$. For its positive masses $p_y$, write
$$
 H(Y)=-\sum_y p_y\log p_y,\qquad
 H_2(Y)=-\log\sum_y p_y^2 .
$$
Over the coefficients and schedules, with $r,q$ and all the dates prescribed,
$$
 \sup H(Y)=\min\{m,(m-gn_*)_++(q/2)\log r\}+o(m).
$$
The same formula holds for $\sup H_2(Y)$ if $\liminf n_*/m\ge 1/g$. An early date can change the leading term for collision entropy, even for $r=1$.

In particular, take $r\to\infty$, $q=\lfloor\lambda m/\log r\rfloor$ for fixed $\lambda\ge0$ and $\liminf n_*/m\ge1/g$. Both suprema are $\min(1,\lambda/2)m+o(m)$. The lower construction uses only positive additions in the first $m$ steps and slopes in $[2^{m-1},2^m]$.

## Roadmap

The Shannon estimate is sharp. The collision example prevents
extending the same conclusion to all earlier dates.
