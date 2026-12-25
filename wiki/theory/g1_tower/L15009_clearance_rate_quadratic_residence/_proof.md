---
name: theory/g1_tower/L15009_clearance_rate_quadratic_residence/_proof
desc: |
  A mu-dominated time in a pd hop sees the next pd anchor,
  so (1 + mu) d_t >= mu b_(r+1) - G_r; a clearance rate therefore
  forces H1_mu, and the remark of L13495 turns H1_mu into an exponent.
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/L15009_clearance_rate_quadratic_residence/_proof

[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|..]]

***

This proves [the claim](_index.md), in its notation. Clauses (a) and
(b) use the anchors and the run law of
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577, the anchor-clearance reduction]],
and its clause (F). Clauses (c) and (d) use the remark on the weight of
the score of
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]],
derived in section 7 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|its proof page]].
No published theorem is used.

## 1. What is used from L577

The statement of L577 gives three facts on every positive orbit.

- *The run law.* "for odd x, v_2(T(x)+1) = v_2(x+1) − 1, so depth
  decrements by exactly one through an odd run". An anchor r of depth
  d occupies "times r, …, r+d−1 at depths d, …, 1 with even exit
  e(r) = r + d". So for an anchor `c_r` and `0 <= j < b_r`,
  `d_(c_r + j) = b_r - j`.
- *Anchors.* An anchor is "a maximal-odd-run start (a_r >= 1 and r = 0
  or a_{r−1} = 0)", with `a_k = v_2(x_k + 1)`; since `a_(r-1) = 0`
  means that `x_(r-1)` is even, this is the definition on the card.
  Every anchor has depth at least 1.
- *Clause (F).* "for every index k there is a pd anchor rho >= k", with
  no hypothesis on the orbit beyond positivity. So the pd anchors form
  an infinite strictly increasing sequence `c_0 < c_1 < ...`, and
  every time `t >= c_0` lies in exactly one interval
  `[c_r, c_(r+1))`.

L577's pd times are those of L527, `3 a_k - 2k >= 3 a_j - 2j` for all
`j >= k`; dividing by 2 and writing `j = k + h`, these are the
3/2-dominated times of the card.

The exit `c_r + b_r` is even, so it is not an anchor, and the times
`c_r + 1, ..., c_r + b_r - 1` follow odd values, so they are not
anchors either. Hence `c_(r+1) > c_r + b_r` and `G_r >= 1`; also
`b_(r+1) >= 1`, so the ratio `G_r/b_(r+1)` is a positive real number.

## 2. Clause (a)

Fix `mu > 0`, `r >= 0` and a mu-dominated time t with
`c_r <= t < c_(r+1)`. First,

    (2.1)    c_(r+1) - t <= d_t + G_r.

If `t < c_r + b_r`, write `t = c_r + j` with `0 <= j < b_r`. The run
law gives `d_t = b_r - j`, so
`c_(r+1) - t = (c_r + b_r + G_r) - (c_r + j) = d_t + G_r`. If
`t >= c_r + b_r`, then
`c_(r+1) - t <= c_(r+1) - c_r - b_r = G_r <= d_t + G_r`, since
`d_t >= 0`.

Now take `h = c_(r+1) - t >= 1` in the definition of mu-dominated:
`mu d_t >= mu d_(c_(r+1)) - (c_(r+1) - t) = mu b_(r+1) - (c_(r+1) - t)`.
By (2.1),

    mu d_t >= mu b_(r+1) - d_t - G_r,

which is `(1 + mu) d_t >= mu b_(r+1) - G_r`. ∎

The bound is sharp: on the orbit of 37 the pd anchors 0 and 4 have
`b_0 = 1`, `G_0 = 3` and `b_1 = 3`, and the time 1, with value 56 and
depth 0, is 1-dominated with `2 * 0 = 1 * 3 - 3`. The evidence checks
this and finds many other equalities.

## 3. Clause (b)

Let the orbit satisfy H1, put `rho = limsup_(r -> infinity) G_r/b_(r+1)`,
and suppose `rho < mu`. Fix `mu'` with `rho < mu' < mu`. There is
`R_1` with `G_r <= mu' b_(r+1)` for every `r >= R_1`. The `c_r` are pd
times and tend to infinity, so H1 gives `b_r -> infinity` as
`r -> infinity`.

Fix an integer `V >= 0`. Choose `R >= R_1` such that
`(mu - mu') b_(r+1) > (1 + mu) V` for every `r >= R`, and put
`K = c_R`. Let `t >= K` be mu-dominated, and let r be the index with
`c_r <= t < c_(r+1)`, so `r >= R`. By (a),

    (1 + mu) d_t >= mu b_(r+1) - G_r >= (mu - mu') b_(r+1)
                 > (1 + mu) V,

so `d_t > V`. This is H1_mu. ∎

## 4. The remark of L13495

Section 7 of L13495's proof page defines, for a real mu with
`alpha - 1 < mu < 1/(alpha - 1)`, the score
`D^mu_t = max_(h >= 0) (mu d_(t+h) - h)`, calls t mu-dominated when
`D^mu_t = mu d_t`, lets H1_mu be H1 with mu-dominated times in place of
pd times, and puts `f_mu = 1/(1 + mu)`. Its remark reads:

**Remark (L13495).** "Every divergent orbit satisfying H1_mu has
`limsup_{X -> infinity} log2 R_n(X) / log2 X <= g(f_mu)`."

The term `h = 0` of `D^mu_t` is `mu d_t`, so `D^mu_t = mu d_t` exactly
when `mu d_t >= mu d_(t+h) - h` for every `h >= 0`. So its
mu-dominated times and its H1_mu are those of the card, and its g is
the card's g. The same section proves three facts used below:
`g'(f) = log2 u < 0` with `u = (p - f)/(1 - f)`, so g is strictly
decreasing on `[0, p)`; exactly one `f*` in `(2/5, 1/2)` has
`g(f*) = 1/2`, and `g(f) < 1/2` exactly when `f > f*`; and
`alpha - 1 < mu* < 3/2 < 1/(alpha - 1)`, which its evidence checks in
ball arithmetic and the [evidence of this claim](evidence/_index.md)
checks again. The last inequality is also elementary:
`3/2 < 1/(alpha - 1)` means `alpha < 5/3`, and `3^5 < 2^8` gives
`alpha < 8/5`. The function g is continuous on `[0, p)`, as a
composition of continuous functions there.

## 5. Clause (c)

Let the orbit be divergent and satisfy H1, let a be in `[2/5, p)`,
and suppose `rho <= m_0`, where `m_0 = (1 - a)/a`. Since `a < p`,
`m_0 > (1 - p)/p = alpha - 1`; since `a >= 2/5`, `m_0 <= 3/2`, and
`3/2 < 1/(alpha - 1)` by section 4. So `alpha - 1 < m_0 < 1/(alpha - 1)`.

Take a sequence `mu_k` that decreases strictly to `m_0` with
`m_0 < mu_k < 1/(alpha - 1)`. For each k, `rho <= m_0 < mu_k`, so
clause (b) gives H1_(mu_k). Also `alpha - 1 < mu_k < 1/(alpha - 1)`,
so the remark applies:

    limsup_(X -> infinity) log2 R_n(X) / log2 X <= g(1/(1 + mu_k)).

The points `1/(1 + mu_k)` lie in `[0, a)` and increase to
`1/(1 + m_0) = a < p`. By continuity of g at a, the right side tends
to `g(a)`. ∎

At `a = 2/5` the bound is `g(2/5) = s*`, which is L13495(a).

## 6. Clause (d)

Let the orbit be divergent and satisfy H1 with `rho < mu*`. By
section 4, `alpha - 1 < mu*`, so there is a real mu with
`max(rho, alpha - 1) < mu < mu*`. Clause (b) gives H1_mu, and
`alpha - 1 < mu < 3/2 < 1/(alpha - 1)`, so the remark gives

    sigma = limsup_(X -> infinity) log2 R_n(X) / log2 X <= g(f_mu).

Here `f_mu = 1/(1 + mu)` lies in `(f*, p)`: `mu < mu*` gives
`f_mu > 1/(1 + mu*) = f*`, and `mu > alpha - 1` gives `f_mu < p`. So
`g(f_mu) < 1/2` by section 4. Put `delta = (1/2 - g(f_mu))/2 > 0`. By
the definition of the upper limit there is `X_1` such that
`log2 R_n(X) / log2 X <= g(f_mu) + delta = 1/2 - delta` for every
`X >= X_1` at which the quotient is defined. For `X >= n` the value
`x_0 = n` gives `R_n(X) >= 1`, and for `X >= 2`, `log2 X > 0`. With
`X_0 = max(X_1, n, 2)`, every `X >= X_0` has
`R_n(X) <= X^(1/2 - delta)`, and then
`R_n(X)/sqrt(X) <= X^(-delta) -> 0`.

*The clearance form.* `Q_r/b_(r+1) = 3 - 2 G_r/b_(r+1)` for every r,
so `liminf Q_r/b_(r+1) = 3 - 2 rho`, and `rho < mu*` exactly when
`liminf Q_r/b_(r+1) > 3 - 2 mu*`. ∎

The choice of `delta` uses the orbit only through `rho`. If an upper
bound `m < mu*` for `rho` is given, every mu with
`max(m, alpha - 1) < mu < mu*` qualifies, and
`delta = (1/2 - g(1/(1 + mu)))/2` is explicit. `X_0` depends on the
orbit through the upper limit and is not effective.

## 7. Where each hypothesis enters

- Clause (a) uses only the run law, the definition of mu-dominated and
  the definition of `G_r`. It holds on every orbit, terminating or not.
- H1 enters clause (b) once, through `b_r -> infinity` along pd
  anchors. The rate hypothesis enters there too, through
  `G_r <= mu' b_(r+1)`.
- Divergence enters only through the remark of L13495, in (c) and (d).
- The range `alpha - 1 < mu < 1/(alpha - 1)` of the remark is why (c)
  stops at `a < p` and why (d) takes `mu > alpha - 1`. Ratios below
  `alpha - 1` are covered by (d), since then every mu in
  `(alpha - 1, mu*)` qualifies.
