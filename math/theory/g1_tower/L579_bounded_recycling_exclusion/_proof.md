---
name: theory/g1_tower/L579_bounded_recycling_exclusion/_proof
title: Proof
desc: |
  Proof of L579: the LTE recurrence-sparsity lemma for hop types,
  the depth pinch and strict depth growth through bounded windows,
  the pigeonhole collision giving the explicit threshold d*(G, M),
  the tail exclusion via L29(i), the bank-churn reading, and the
  exact bank telescope with its log-in-count error bound.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-07-29T14:30:41Z
---

# Proof

***

All hops below are consecutive-anchor hops of a positive shortcut-`T` orbit
in the anchor coordinates of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U (cited,
never re-derived; quantifier-free per hop):
`m'·2^{d'+g} = 3^d·m + (2^g − 1)`, `g = v_2(3^d·m − 1) >= 1`, `d' >= 1`.

**(i) Recurrence sparsity.** Let `(a_1, b_1) ≠ (a_2, b_2)` solve
`2^a·mu = 3^b·mu' + c` in positive integers. If `a_1 = a_2` then
`3^{b_1}·mu' = 3^{b_2}·mu'` forces `b_1 = b_2`; symmetrically `b_1 = b_2`
forces `a_1 = a_2` — so both coordinates differ, and monotonicity of both
sides in their exponents forces `(a_2 − a_1)(b_2 − b_1) > 0`. Take
`b_2 > b_1`, `Δa = a_2 − a_1 > 0`, `Δb = b_2 − b_1 > 0` and subtract:

```
2^{a_1}·mu·(2^{Δa} − 1) = 3^{b_1}·mu'·(3^{Δb} − 1).
```

`v_3(3^{Δb} − 1) = 0` (it is `≡ −1 mod 3`), so taking `v_3`:
`v_3(mu) + v_3(2^{Δa} − 1) = b_1 + v_3(mu') >= b_1`. Lifting the exponent at
3 (with `v_3(2^t − 1) = 0` for odd `t` — `2^t ≡ 2 mod 3` — and
`v_3(2^t − 1) = 1 + v_3(t/2)` for even `t`, from `4 ≡ 1 mod 3` and
`v_3(4^s − 1) = 1 + v_3(s)`): `2^{Δa} − 1` is divisible by `3^k` only when
`ord(2 mod 3^k) = 2·3^{k−1}` divides `Δa`. With `k = b_1 − v_3(mu)` (the
nontrivial regime `k >= 1`; for `k <= 0` the display below is trivially true
since `Δa >= 1`): `Δa >= 2·3^{b_1 − v_3(mu) − 1}`, i.e.

```
|a_2 − a_1| · 3^{v_3(mu) + 1}  >=  2 · 3^{min(b_1, b_2)}.
```

The valuation step never reads the sign of `c`, so the display transports
verbatim to the twin lane.

**(ii) Depth pinch.** From the hop identity, `m >= 1` and `g >= 1` give
`2^{d'+g}·m' = 3^d·m + 2^g − 1 >= 3^d + 1`, so
`d' + g + log2 m' > d·L3`, i.e. `d' > L3·d − g − log2 m'`. If `2^g <= 3^d`
then `2^{d'+g}·m' < 3^d·m + 3^d = 3^d(m+1)`, so
`d' < L3·d + log2(m+1) − g <= L3·d + log2(m+1) − 1`. If instead `2^g > 3^d`
then `2^{d'+g}·m' = 3^d·m + 2^g − 1 < 2^g·(m+1)`, so `2^{d'}·m' < m+1` and
`d' < log2(m+1) < L3·d + log2(m+1) − 1` (as `L3·d >= L3 > 1`); so the
statement's upper bound `d' < L3·d + log2(M+1) − 1` holds on every hop with
`m <= M`, while (iii)–(vi) invoke the upper leg only at hops with
`2^g <= 3^d`, where the sharper `− g` form is available. On a hop with
`g <= G` and `m, m' <= M`, with `C = G + log2 M`: `d' > L3·d − C`, and
`d > C/(L3−1)` gives `(L3−1)·d > C`, hence `d' > d`.

**(iii) The windowed exclusion.** Let the `P + 1` consecutive hops
`n = N, …, N+P` all have `g_n <= G` and `m_n, m_{n+1} <= M`, with
`d_N > max(D_0, G)`, `D_0 = C/(L3−1)`.

*Depths strictly increase through the window.* By (ii), `d_N > D_0` gives
`d_{N+1} > d_N > D_0`, and the hypothesis carries forward hop by hop; so
`d_N < d_{N+1} < … < d_{N+P+1}`, and every window depth is `> G`, so
`2^{g_n} <= 2^G < 2^{d_n} < 3^{d_n}` and (ii)'s upper leg applies at every
hop: `d_{n+1} < L3·d_n + log2(M+1)`. Iterating,
`d_{N+k} < L3^k·(d_N + log2(M+1)/(L3−1)) < L3^k·(d_N + 2·log2(M+1))` (using
`1/(L3−1) < 2`, certificate `2^3 < 3^2`).

*Pigeonhole.* A window hop's type `(m', m, 2^g − 1)` ranges over at most
`|S|^2·G = P` values, so two hops `n_1 < n_2` in the window share a type
`(mu, mu', c) = (m', m, 2^g − 1)`. Both solve `2^a·mu = 3^b·mu' + c` with
`(a, b) = (d'_{n_i} + g, d_{n_i})`; strict depth increase makes
`b_1 = d_{n_1} < d_{n_2} = b_2`, so the solutions are distinct and (i)
applies with `min(b_1, b_2) = d_{n_1} >= d_N`:

```
Δa · 3^{v_3(mu) + 1}  >=  2 · 3^{d_N}.
```

*Collision.* `3^{v_3(mu)} <= mu = m' <= M`, so the left side is at most
`3·M·Δa`; and `Δa = d_{n_2+1} − d_{n_1+1} < d_{N+P+1} <
L3^{P+1}·(d_N + 2·log2(M+1))`. Hence

```
2·3^{d_N − 1}  <=  M·( L3^{P+1}·(d_N + 2·log2(M+1)) + G ),
```

(the `+G` is slack absorbing the `a`-coordinates' shared `g`). The left side
is exponential in `d_N`, the right side linear, so the display fails for all
`d_N` past an explicit threshold `d*(G, M)` — computable in integers via the
certificate `L3 < 8/5` — and no such window exists with `d_N > d*(G, M)`. ∎

**(iv) Tail exclusion.** On a divergent orbit the values tend to infinity
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)). L29 is stated
on the charter map `C` and consumed here on `T`: the `T`-orbit's values are a
subsequence of the `C`-orbit's values from the same start (each shortcut odd
step `x → (3x+1)/2` is the `C`-step `x → 3x + 1` followed by one halving), so
an unbounded `T`-orbit has an unbounded `C`-orbit, L29(i) makes that
`C`-orbit's values tend to infinity and be pairwise distinct, and both
properties pass to the subsequence — this is the transport (iv) and (vi) both
use. On a tail with `m_n <= M`, `x_{r_n} + 1 = 2^{d_n}·m_n <= 2^{d_n}·M`
forces `d_n → ∞`.
Choose `N` on the tail with `d_N > max(D_0, G, d*)`; the next `P + 1` tail
hops form a window contradicting (iii). ∎

**(v) Bank churn.** The first display is (iii) contraposed with `M = B`. If
both `g_n` and `m_n` were bounded on an infinite tail, (iv) fires — so
`limsup max(g_n, m_n) = ∞`. Quantitatively: a gap-`<= G` stretch of length
`> ceil(B/2)^2·G` with mantissas `<= B` forces its first depth
`<= max(D_0(G,B), G, d*(G,B))`, and `d*(G,B)` grows as `α·P + o(P)` with
`P = ceil(B/2)^2·G` and `α = log_3(log_2 3) ≈ 0.4192` at fixed `B` (the
threshold where the exponential passes the linear side; certified brackets
from `3/2 < L3 < 8/5`). The threshold itself is `max(D_0, G, d*)`, and no
inventory-free asymptotic holds for it (at `B = 1` the `D_0` term dominates
by a factor ≈ 4). Inverting on inventories where the `d*` term dominates
gives the first-depth reading: sustaining such a stretch from first depth `d`
needs bank `B` on the order of `sqrt(d/(α·G))`; the explicit-constant form of
that inversion is not carried by this claim.
Nothing here bounds the depth a shorter stretch can reach — by (ii) depth
multiplies by `~L3` per hop, so reached depth grows geometrically in stretch
length.

**(vi) The bank telescope.** Taking `log2` of THEOREM U in the factor form
`m_{n+1}·2^{d_{n+1}+g_n} = 3^{d_n}·m_n·f_n`,
`f_n = 1 + (2^{g_n} − 1)/(3^{d_n}·m_n)`:
`log2 m_{n+1} − log2 m_n = L3·d_n − d_{n+1} − g_n + eps_n` with
`eps_n = log2 f_n`, and the sum telescopes as displayed. L379's f-bracket
gives `0 < eps_n < log2(1 + 1/x_{r_{n+1}})`, equivalently the integer check
`(2^{g_n} − 1)·x_{r_{n+1}} < 3^{d_n}·m_n`. On an orbit with
pairwise-distinct values (L29(i) supplies this on divergent orbits), the `N`
anchor values `x_{r_{n+1}}` are distinct positive integers, so the multiset
`{1/x_{r_{n+1}}}` is majorized termwise (after sorting) by `{1/k : k = 1…N}`
and `Σ eps_n < Σ_{k<=N} log2(1 + 1/k) = log2(N+1)` exactly. On a DIVERGENT
orbit the error is an orbit constant: `eps_n = log2(1 + u_n) <= u_n/ln 2`
(from `ln(1 + t) <= t` at `t = u_n > 0`) with
`u_n = (2^{g_n} − 1)/(3^{d_n}·m_n) < 1/x_{r_{n+1}}` (the f-bracket above);
anchor values are odd points of the orbit, so FLOOR
([[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], consumed here: a
divergent positive T-orbit's reciprocal sum over its odd points converges)
gives `Σ_n eps_n <= (Σ_n 1/x_{r_{n+1}})/ln 2 < ∞` — the claim's `C`, an
orbit-dependent constant with no effective bound claimed, making the deficit
certificate N-free on divergent orbits. The claim's NOT-claimed clause
bounds what this proves: no divergence of the accumulated deficit is
asserted anywhere; on general tails the log-in-count display is the claim. ∎
