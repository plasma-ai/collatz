---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/g_deviation_jump_filtration
desc: |
  Open lead: an exact full-modulus normal form for corner carries in
  which the geometric progression is fixed and all word-dependence is a
  vector of powers of two -- rho(w) = 2^(A-2) sum_(m<K) 2^(d_m) G^m mod
  Delta, where (d_m) is the word's deviation from the standard
  (Sturmian) word read in standard order and G^K = 2, G^A = 3.
  Equivalently a corner closure is exactly a vanishing at X = G of a
  degree-<K polynomial with power-of-two coefficients, and since
  1,...,X^(K-1) is a Z-basis of Z[X]/(X^K-2) no such polynomial
  vanishes for polynomial reasons. Grading by the jump count J(w) of
  (d_m) collapses the K-term congruence to J+1 terms; grading instead
  by the run count of the superlevel sets collapses it to a single
  congruence sum_j 2^(j-1) sum_i (G^(b_ji) - G^(a_ji)) = -1 whose only
  free data are run boundaries. The J <= 1 strata are proved
  closure-free unconditionally, by admissibility geometry that exists
  only because K < A < 2K, and the single-run classification leaves
  exactly one open row: a closure with one raised run exists iff
  G^a = 1 + G^b (mod Delta) for some 1 <= a < b <= A-K. Carries the
  integer lift, so it sits outside the quotient-blind kernel-phase
  class. The Archimedean half (the window mass collapse) pins every
  corner-window closure's deviation mass sum_m 2^(d_m) into the
  corridor (2 - 1e-22, 6.136): at most 6 sites at or above the standard word,
  max deviation 2, a forced valley of depth >= 65, and the whole
  two-level layer (including the open S-unit row) is corner-window
  closure-free. Above the corridor the crown collapses: rung 9's normal
  form and deep-arc bound give six level signatures; rung 12's exact
  weighted coordinate M_w = sum 2^(d_m) 2^((m-beta)/K) (the term identity
  with nothing thrown away; corridor ceiling 3X*/t0 = 4.6018) forces
  E <= 3 and exactly FOUR surviving crowns -- {beta}, {0,beta} at (0,0),
  the two-run {beta, 2beta-alpha} at (0,0), {0,beta} at (1,0) -- so every
  corner-window closure satisfies 27(valley sum) + C = 0 mod Delta with
  C in {36, 63, 68, 90}. Rung 13 grades both completion halves of the
  single-run crowns by one jump ladder (budgeted subset-sum over the
  (2/3)-orbit; first-jump horizons 1/3/8; two open two-term S-unit vertex
  rows). Rung 10 walls universal unit-gap telescopes (no bounded-term
  reduction of the valley below 6.8e19 terms). Tier 0, author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T21:30:42Z
updated: 2026-08-01T01:37:39Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/g_deviation_jump_filtration

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/g_deviation_jump_filtration/evidence/_index|evidence/]]: Exact stdlib-only checks for the G-deviation jump filtration lead.
main.py: rungs 1-7 over the 62 cells with K < A < 2K, A <= 20.
window_mass.py: rung 8 (term identity, sandwich, rigorous log2-3
enclosure, corridor constants, two-level exclusion).
t0_side_check.py: the corridor floor's side.
crown_normal_form.py + crown_normal_form_audit.py: rung 9 (crown
normal form, 647,787 words, translated-target and mutation controls).
unit_gap_telescope.py: rung 10 (telescope identities, the oriented
sign-site identity, the corner large-defect family).
corner_arc_floor.py: rung 11 (the arc floor Phi, the E=4 census, five
controls). crown_constant.py, ceiling_sensitivity.py,
window_repricing.py: rung 11 constants and thresholds.
weighted_census.py: rung 12 (corrected FOUR-crown census, exact short
arcs both orientations, two controls). crown_census_audit.py: rung 12
independent audit path (fourth-crown floor 13/3, brute-force ground
truth at two cells, the 68/27 constant). weighted_verify.py: the
weighted sandwich literal on analogue words. arc_ladder.py: rung 13
(arc-ladder factorization, horizons, sliver, vertex rows, 32 checks).
All exit 0 bare from this location; outputs land in the gitignored
output/; expected terminal line status=pass.

***

**Status: open.** A **lead**, not a claim. **Tier: 0** (author-recorded; every
rung below is a candidate proof awaiting adversarial audit). No corner
exclusion, no corner gap bound, and no movement of the census price is claimed.

## Setting

`A > K >= 2`, `gcd(A,K) = 1`, **`K < A < 2K`**, `N = |2^A - 3^K| > 1`, and

\[
 \rho(w)=\sum_{i=1}^{K}3^{K-i}2^{q_i},\qquad 0\le q_1<\cdots<q_K<A .
\]

The corner cell satisfies every hypothesis: `A/K = 1.584962500721...` is the
43rd convergent of `log_2 3`, so `gcd(A,K)=1` and `K < A < 2K`, and
`Delta = 2^A - 3^K > 0`.

Fixed data of the cell. Write `t = A-K-1`, `alpha = A-K`, `beta = 2K-A`
(both positive, `alpha+beta = K`).

- **Standard word** `E_s = floor((sA+t)/K)`, `0 <= s < K`. It is admissible,
  with `E_0 = 0` and `E_(K-1) = A-2`.
- **Standard index** `m(s) = K-1-((sA+t) mod K)`, a bijection of `[0,K)`;
  equivalently `m(s) = (K E_s - A s) - (A-2K)`, which is a bijection because
  `K E_s - A s` sweeps the `K` consecutive integers `[A-2K, A-K-1]`.
- **Generator** `G = 2^u 3^(-v) mod N` with `Ku-Av = 1`, so that `G^K = 2` and
  `G^A = 3` in `(Z/N)^*`.
- **Deviation vector** `delta_s = q_(s+1) - E_s`, read in standard order as
  `d_m = delta_(s(m))`. The map `w <-> (d_m)` is a bijection onto admissible
  vectors.

## Rung 1 — the G-deviation normal form (candidate proof)

For every admissible word `w`,

\[
 \boxed{\ \rho(w)\equiv 2^{A-2}\sum_{m=0}^{K-1}2^{d_m}G^{m}\pmod N.\ }
\]

*Proof.* From the exact `G` presentation
`rho(w) = 3^(K-1) sum_s G^(K q_(s+1) - A s)`, substitute
`q_(s+1) = E_s + delta_s` to get exponent `zeta_s + K delta_s` with
`zeta_s = K E_s - A s`, and use `G^(K delta) = (G^K)^delta = 2^delta`.
Re-indexing by `m` and evaluating the prefactor
`3^(K-1) G^(A-2K) = 3^K 2^(-2) = 2^(A-2)` (using `3^K = 2^A mod N`) gives the
displayed identity. □

**Consequence.** `w` is a closure only if `P_w(G) = 0 (mod Delta)` for
`P_w(X) = sum_(m<K) 2^(d_m) X^m`. Because `1, X, ..., X^(K-1)` is a `Z`-basis
of `Z[X]/(X^K-2)` and `X |-> G` is a ring map onto `Z/Delta`, no nonzero `P_w`
vanishes for polynomial reasons: every closure is an arithmetic coincidence in
the rank-`K` kernel lattice.

**Fence note.** The `d_m` are integer lifts, so this coordinate is *not* a
quotient-blind kernel-phase datum: it lies outside the class walled by the
kernel-phase wall, and is a positive instance of the quotient-aware
representation that wall says any survivor must carry.

## Rung 2 — `S` is a unit (candidate proof)

`(G-1) sum_(m<K) G^m = G^K - 1 = 1 (mod N)`. Hence `S = sum_(m<K) G^m` and
`G-1` are units, with no coprimality hypothesis.

## Rung 3 — admissibility in the standard coordinate (candidate proof)

Passing `s -> s+1` moves the standard index by `+beta` when `m(s) <= alpha-1`
(the **long** step, `E_(s+1)-E_s = 2`) and by `-alpha` otherwise (the **short**
step, `E_(s+1)-E_s = 1`). Since strict increase of `q` reads
`delta_(s+1) >= delta_s - (E_(s+1)-E_s) + 1`, a vector `(d_m)` is admissible
iff

\[
\text{(C1)}\ d_{m-\alpha}\ge d_m\ (\alpha\le m<K),\quad
\text{(C2)}\ d_{m+\beta}\ge d_m-1\ (0\le m<\alpha),\quad
\text{(C3)}\ d_\beta\ge0,\ d_0\le1 .
\]

## Rung 4 — the jump filtration (candidate proof)

Let `J(w)` count the `m in [1,K)` with `d_m != d_(m-1)`, at positions
`m_1 < ... < m_J` with block levels `d^(0), ..., d^(J)`. Then
`sum_m 2^(d_m) G^m = S * B(w)` with

\[
 B(w)=2^{d^{(J)}+1}-2^{d^{(0)}}
 +\sum_{j=1}^{J}\bigl(2^{d^{(j-1)}}-2^{d^{(j)}}\bigr)G^{m_j},
\]

so, `S` being a unit, `rho(w) = 0 (mod N)` **iff** `B(w) = 0 (mod N)`. A
`K`-term congruence collapses to `J+1` terms, graded by a word invariant.

## Rung 5 — the `J <= 1` strata are closure-free (candidate proof)

*No admissible word with `J(w) <= 1` satisfies `rho(w) = 0 (mod N)`.*
Unconditional: no size chain, no factorisation of `N`, no certified bound.

1. `J = 0`: `B(w) = 2^(d)`, a unit. (The stratum is the two words `d in {0,1}`.)
2. `J = 1`: dividing `B(w) = 0` by the unit `2^(d^(0))` gives
   `(1-2^e) G^(m_1) = 1-2^(e+1)`, `e = d^(1)-d^(0) != 0`.
3. `|e| = 1`: a drop of at most one is allowed between consecutive sites; if no
   pair drops then `delta` is monotone and pinned by `delta_0 >= 0` and
   `delta_(K-1) <= 1`.
4. `e = -1` gives `2^(-1) G^(m_1) = 0`, i.e. `G^(m_1) = 0` — impossible.
5. `e = +1` never occurs: `m = max(alpha, m_1)` satisfies `alpha <= m < K`,
   `m >= m_1` and `m-alpha < m_1` (using `alpha = A-K <= K-1`, i.e. `A < 2K`),
   so `(C1)` fails and no such admissible word exists. □

**Size of the stratum.** `|{w : J(w) <= 1}| = A` exactly. At the corner that is
`325919355854421968365` words against `C(A,K) ~ 2^(0.9489 A)` — a negligible
fraction. This rung is structural, not a price movement.

## Rung 6 — the whole two-level stratum, graded by run count (candidate proof)

`J` is not the sharpest grading. Grade by **level count** `L` and **run count**
`R` of the high set instead.

- Every admissible two-level word has levels `{c, c+1}` (rung 5 step 3 never
  used `J`).
- With `d_m = c + 1_U(m)`, `sum_m 2^(d_m) G^m = 2^c (S + T_U)` for
  `T_U = sum_(m in U) G^m`, so `rho(w) = 0 (mod N)` iff `(G-1) T_U = -1`,
  i.e. `sum_i (G^(b_i) - G^(a_i)) = -1 (mod N)` over the runs `[a_i, b_i)`
  of `U`: `2R` terms, whatever `J` is.
- Admissibility of a two-level word is exactly the `alpha`-chain condition:
  `m in U` and `m >= alpha` imply `m - alpha in U`. (`(C2)` is automatic.)

**The single-run classification.** For `U = [a,b)` the criterion is
`G^a - G^b = 1 (mod N)`, and:

| `U` | `J` | criterion | verdict |
| --- | --- | --- | --- |
| `[0,K)` | 0 | `1-2 = 1` | impossible (`N > 2`) |
| `[0,b)`, `b<K` | 1 | `G^b = 0` | impossible |
| `[a,K)`, `a>0` | 1 | `G^a = 3` | **no admissible word exists** |
| `[a,b)`, `0<a<b<K` | 2 | `G^a = 1 + G^b` | admissible iff `b <= alpha`; **open** |

## Rung 7 — the general superlevel-run criterion (candidate proof)

With no restriction on `d`: put `c = min d`, `h_m = d_m - c`, and let
`U_j = {m : h_m >= j}` be the nested superlevel sets with runs
`[a_(j,i), b_(j,i))`. Then `2^h = 1 + sum_(j<=h) 2^(j-1)` gives
`sum_m 2^(d_m) G^m = 2^c (S + sum_j 2^(j-1) T_(U_j))`, hence

\[
 \rho(w)\equiv0\ (\mathrm{mod}\ N)\iff
 \sum_{j\ge1}2^{\,j-1}\sum_i\bigl(G^{b_{j,i}}-G^{a_{j,i}}\bigr)\equiv-1\ (\mathrm{mod}\ N).
\]

The corner closure condition is one congruence whose only free data are the
**run boundaries of the deviation vector's superlevel sets**, weighted by
powers of two. Rungs 4 and 6 are its `J`-graded and two-level specialisations,
and `J = 0` is the case where the left side is empty.

## Rung 8 — the window mass collapse (candidate proof)

The rungs above live on the `Z/Delta` side of the completion pair. This rung
is the Archimedean half, met in the same coordinate. Write
`W_s = 3^(K-1-s) 2^(E_s)` (the standard-word terms), `r_s = (sA+t) mod K`,
and the **deviation mass** `M(w) = sum_m 2^(d_m) = sum_s 2^(delta_s)`.

- **Term identity** (any cell, any odd base `b`, no slope or sign condition):
  `W_s^K * b^(Ks) * 2^(r_s) = b^(K(K-1)) * 2^t * 2^(As)` — division with
  remainder, nothing else. So the `K` standard terms form a geometric ladder
  in `R = 2^A/b^K` damped by one binary digit, and at a convergent cell all
  `K` of them agree to within a factor `< 2 * max(R, 1/R)^((K-1)/K)`.
- **Sandwich** (any word, admissibility not needed):
  `min_s W_s * M(w) <= rho(w) <= max_s W_s * M(w)`, since
  `rho(w) = sum_s W_s 2^(delta_s)` exactly. For `R > 1` and `rho(w) = xN`:
  `2x(1-nu) < M(w) <= 4x(1-nu)/nu * 2^(1/K)`, `nu = 1/R`.
- **Corner instantiation.** With the L619 window `x in (t0, Xstar]` (cited,
  never re-proved) and a rigorous elementary enclosure of `log_2 3`
  (`Fraction` atanh series with explicit tails, validated in-run by exact
  big-integer power comparisons; no linear forms in logarithms):
  `(A,K)` is the 43rd convergent, the next partial quotient is `37`,
  `delta* = A - K log_2 3 = 1.2841079e-22` (16 digits pinned), and — new in
  both directions — `2^(A-74) < Delta < 2^(A-73)` (lower agrees with the
  certified chain, nearly sharply; upper is new). **Every corner-window
  closure has**

  \[
   2 - 10^{-22} \;<\; M(w) \;<\; 6.136
  \]

- **Corollaries (exact).** `max_m d_m <= 2`; at most 6 sites carry
  `d_m >= 0`, at most 3 carry `d_m >= 1`, at most one carries `d_m = 2`
  (`#{m : d_m >= j} < 6.136 * 2^(-j)`); `min_m d_m <= -65` (a forced valley);
  the floor is `2(t0+1)(1-nu) = 2 - 7.8e-23` (side decided by a deeper
  enclosure, `evidence/t0_side_check.py`; `2^A/Delta = 11235001691093021491200
  +- 1`, so `t0` agrees with the classical minimum-element bound to 17
  significant digits and the window floor is the mass-2 line to within
  `10^-22`);
  and the **entire two-level layer is corner-window closure-free** (levels
  `{c, c+1}` with `c >= -1` by rung 6 + (C3) give `M >= K/2 ~ 1.03e20`,
  margin `1.7e19`) — in particular rung 6's open row `G^a = 1 + G^b` is moot
  for the corner demand: any word it certifies has `x = rho/Delta` outside
  the window. The corridor is inhabited by admissible words (explicit
  piecewise witness at mass `6.03`; its own window membership is a factor-2
  interval and is not claimed).

## Rung 9 — the corridor crown normal form (candidate proof)

Write `sigma(m) = m - alpha (mod K)` and `epsilon(m) = 1_(m < alpha)`; rung 3's
(C1)+(C2) are exactly

\[
 d_{\sigma(m)} \ge d_m - \epsilon(m)\quad (0 \le m < K),
\]

one `K`-cycle since `gcd(alpha, K) = 1`. A transition is **long** when
`epsilon = 1` (the level may drop by one) and **short** otherwise (it may not
drop). For a corridor vector put `U = {m : d_m >= 0}` (the **crown**),
`E = sum_(U) 2^(d_m)`, `V = M - E`.

**Exit shape.** If `m in U` and `sigma(m) not in U` then `d_m = 0`,
`m < alpha`, and `d_(sigma(m)) = -1`: a crown run is left only by a long
transition from level zero, onto level exactly `-1`. In particular every
valley arc starts at a site `m_c + beta` with `m_c < alpha`, i.e. **in
`[beta, K)`**.

**Rotation carries.** The long sources are `[0, alpha)`; from a long source `m`
the next long source is `m + beta (mod alpha)` and a short transition
intervenes exactly at the carry, so among the first `r` long transitions the
number of shorts is `floor((m0 + r beta)/alpha)`. At the corner
`2 beta > alpha` and `3 beta > 2 alpha`.

**Deep-arc mass.** If `|U| <= 6` then some valley arc holds more than
`(alpha-6)/6 > 75` long sources, and every such arc has mass at least
`11/8 - 2^-75`. *Proof.* Its first site is at level `-1`. If that site is
`< alpha` it is the arc's first long source `m0 >= beta`, so the carry count
gives `floor((m0+beta)/alpha) >= floor(2beta/alpha) = 1` and
`floor((m0+2beta)/alpha) >= floor(3beta/alpha) = 2`: shorts at both of the
first two long transitions. A short cannot drop, so the level reached by long
transition `k` carries two sites; with the descent supplying one site per level
the mass is at least `1 + 2^-2 + 2^-3 - 2^-r = 11/8 - 2^-r`. If instead the
first site is `>= alpha`, the following short holds the level, giving two sites
at level `-1` and mass at least `3/2 - 2^-r`. Every other valley arc has mass
at least `1/2`, so `V >= 11/8 - 2^-75 + (B-1)/2` for `B` crown runs. □
(The arc-start bound `m0 >= beta` is load-bearing: with only `m0 >= 0` the
argument yields `19/16`, not `11/8` — an earlier draft of this proof carried
exactly that gap, caught and repaired in-chain.)

**Theorem (six signatures).** Every corridor vector has `E <= 4`, every crown
level is `0` or `1`, and `(n_0, n_1) = (#{d=0}, #{d=1})` is one of

`(1,0), (2,0), (3,0), (1,1), (4,0), (2,1)`;

at `E = 4` the crown has at most two `sigma`-runs.
*Proof.* `E` is an integer and `V > 0`, so `E <= 6` and `|U| <= 6`. Then
`5 + 11/8 - 2^-75 > 767/125` forces `E <= 4`, and
`4 + 11/8 - 2^-75 + 1 > 767/125` forces `B <= 2` at `E = 4`. A crown level
`>= 2` would, walking `sigma` to the forced level-zero exit, produce distinct
sites at levels `2, 1, 0` and `E >= 7`; the same walk from a level-one site
produces a level-zero site, so `n_0 >= 1`. The nonnegative solutions of
`n_0 + 2 n_1 <= 4`, `n_0 >= 1` are exactly the six rows. □

**Theorem (positions).** With `delta = alpha - beta > 0`, every crown is
`U = R sqcup (alpha + T)` with `R subset [0,alpha)`, `T subset [0,beta)`,
`beta in R`, `T subset R`, `|R| + |T| <= 4`, levels in `{0,1}` with
`lambda_t >= lambda_(alpha+t)`, and: a level-one root `r` forces `r + beta in R`
when `r < delta` and `r - delta in T` when `r >= delta`. Conversely every such
datum extends — take equality in (C1)/(C2) at every valley site — to an
admissible vector with exactly that crown, pointwise minimal on every valley
arc. *Proof.* `2 alpha > K` makes every site either a root `r < alpha` or the
unique top `alpha + r`, `r < beta`; the bullets are (C1), (C3) and (C2) at
level-one roots verbatim. The extension keeps valley levels `<= -1`, so the
crown is reproduced exactly. □

**Exact load screen.** For crown data `C` let `d^min(C)` be that minimal
extension and `V_min(C)` its valley mass. Every admissible vector with crown
`C` dominates `d^min(C)` pointwise on the valley, so
`V_min(C) < 767/125 - E` is necessary for `C` to occur in the corridor; it is
also sufficient, since `d^min(C)` then has mass in the corridor and depth
below `-65`. This is an exact crown-existence classification from (C1)-(C3)
and the corridor alone.

**Scope.** The engine battery runs the corner's slab constants at every
analogue cell (hence its seven analogue-only signature rows) and cannot test
the deep-arc lemma, which is corner-geometric; that lemma's constant is
verified separately in rung 11. Engines: `evidence/crown_normal_form.py` and
the independent `evidence/crown_normal_form_audit.py`.

## Rung 10 — the unit-gap telescope wall (candidate proof)

Write `T_s = 3^(K-1-s) 2^(q_(s+1))`, so `rho(w) = sum_s T_s`. A unit gap
`q_(s+2) - q_(s+1) = 1` gives `T_(s+1) = (2/3) T_s`, hence a maximal unit-gap
segment telescopes exactly: `sum_(s=a..b) T_s = 3T_a - 2T_b`. Call a
**universal unit-gap telescope** the reduction that partitions at the non-unit
gaps, applies this, and collects equal integer `2`-`3` monomials — no
modulus-specific coincidence. Collecting at a gap of size `g` leaves
`(2^g - 2) T_s`; for `g = 2` this is `2^(q_(s+1)+1) 3^(K-1-s)`.

**Theorem (fixed-crown large-defect family).** For every integer
`1 <= n <= min(alpha - 151, floor((K-302)/3)) = 68544072957799531984` there is
an admissible corner-corridor word with crown exactly `{beta}`, `d_beta = 0`,
and exactly `n` gaps of size two. Take the standard-descent baseline
`q_(s+1) = s` (deviation `d_(m(s)) = -L_s`, `L_s = floor(((s+1)alpha - 1)/K)`),
let `D = n + 150`, `s0` the least `s` with `L_s >= D`, and
`q_(s+1) = s + min(n, max(0, s - s0 + 1))`. Its mass is at least the
baseline's and at most baseline `+ K 2^-150`, its depth is below `-150`, and
`q_K = K - 1 + n < A`. Its universal unit-gap telescope collects to

\[
 \rho(w) = 3^K - 2^{K+n} + \sum_{j=1}^{n} 2^{q_{b_j+1}+1} 3^{K-1-b_j},
\]

exactly `n + 2` distinct formal monomials.

**Oriented sign site.** If such a word were a demand closure `rho = x Delta`,
then `3^K = 2^A - Delta` turns the display into the full-modulus oriented
equation

\[
 \sum_{j=1}^{n} 2^{q_{b_j+1}+1} 3^{K-1-b_j} + 2^A - 2^{K+n} = (x+1)\,\Delta ,
\]

with no absolute value; the `+1` is consumed explicitly and is worth exactly
one `Delta` (drop it and the identity fails by `-Delta`).

**Wall.** The middle block realises every cardinality `n` in the range above
on a single fixed crown, so **no term cap below `n_max + 2` covers the class
of universal unit-gap telescopes at the actual corner** — in particular a
hoped `<= 13`-term reduction is false. Bounded dyadic mass plus the unit-climb
discipline does not yield a small bounded-term relation: below level `-150`
the corridor's mass cap has no purchase, so the number of run boundaries is
free while the mass stays fixed.

**Scope, stated plainly.** This is a wall on a named class only. A
modulus-specific cancellation among the literal middle monomials of the
oriented equation remains open, and this rung does **not** establish that no
oriented comparison separates the corner cell. Engine:
`evidence/unit_gap_telescope.py`.

## Rung 11 — the arc-mass floor and the `E = 4` census (candidate proof)

**Superseded in part by rung 12** (whose exact coordinate empties the `E = 4`
stratum); kept for the arc floor, the inertness result, and the pinning
method rung 12's census inherits.

**The floor.** For a valley-arc start `m` put
`mu(m, s) = sum_(i<s) 2^(-1-L_i(m))`, `L_i(m) = #{j < i : sigma^j(m) < alpha}`
— the pointwise-minimal descent mass. Every valley arc dominates it (rung 9's
minimal extension), every arc start lies in `[beta, K)` (rung 9's exit shape),
and the length-`N` itinerary is constant on the intervals cut by
`{j alpha mod K}`. Minimising over all 236 classes at `N = 400`:

\[
 \Phi = 1.4291338580330526\ldots \qquad(\text{exact rational in the report}),
\]

with small-arc floors `g(1..8) = 1/2, 3/4, 1, 9/8, 5/4, 21/16, 43/32, 11/8`
and the un-inspected tail below `K 2^-233 < 1.5e-50`. Case-1 arcs (start
`< alpha`) run in `[1.42913, 1.46457]`; case-2 arcs (start `>= alpha`) in
`[1.71457, 1.92913]`. In particular `Phi > 11/8`, rung 9's deep-arc constant.

**The floor half of the corridor is inert.** `beta in U` always, so `E >= 1`;
if `|U| <= 6` some arc holds `(alpha-6)/6 = 2.0e19` sites and `V >= Phi`, and
if `|U| >= 7` then `M >= 7`. Hence every admissible corner vector has
`M >= 1 + Phi = 2.42913...`, with `min M = 2 Phi = 2.858267716066105...`
attained exactly at the crown-`{beta}` standard-descent baseline. So rung 8's
lower inequality `M > 2 - 1e-22` — the Archimedean image of the successor
floor `x >= t0 + 1` — is implied by admissibility alone and excludes nothing
at the corner; **all corridor content is in the ceiling.** (No rung-8
corollary is affected: they all ride the ceiling.)

**The `E = 4` census.** Three arithmetic facts pin the geometry:
`Phi + 2 g(1) = 2.4291 > 767/125 - 4` (three or more crown runs impossible at
`E = 4`); `Phi + g(2) = 2.1791 > 2.136 > Phi + g(1) = 1.9291` (with two runs
the short arc is exactly one valley site); and
`min(case-2) + g(1) = 2.2146 > 2.136` (the long arc is a case-1 arc). The
crown therefore sits in a `sigma`-window of width `<= 5` containing `beta`.
Enumerating every legal pattern and labelling and screening with rung 9's
load screen leaves exactly six crowns
(offsets `j` in `beta + j alpha (mod K)`; levels in the same order):

| offsets `j` | levels | runs | `V_min` |
| --- | --- | ---: | ---: |
| `2, 1, 0` | `0, 1, 0` | 1 | 1.858268 |
| `0, -1, -2` | `1, 0, 0` | 1 | 1.716535 |
| `1, 0, -1, -2` | `0, 0, 0, 0` | 1 | 1.716535 |
| `3, 2, 1, 0` | `0, 0, 0, 0` | 1 | 1.858268 |
| `0, -1, -2, -4` | `0, 0, 0, 0` | 2 | 1.933071 |
| `0, -2, -3, -4` | `0, 0, 0, 0` | 2 | 1.933071 |

with four further `(C1)-(C3)`-legal configurations excluded by the ceiling.
Each of rung 9's six signature rows has an explicit corner witness passing
the load screen, so the six-row list is attained at the corner itself, not
merely at analogue cells.

**The crown side as explicit constants.** `G^alpha = 3/2` and `G^beta = 4/3`
in `(Z/Delta)^*` (immediate from `G^K = 2`, `G^A = 3`), so a crown site
`beta + j alpha (mod K)` contributes the explicit rational
`(4/3)(3/2)^j 2^(-t_j)` with `t_j` its wrap count. The six `E = 4` crowns give
`C in {29/6, 152/27, 143/27, 119/24, 1300/243, 1252/243}` — a stratum rung 12
shows to be empty; the mechanism (positions pinned ⟹ the crown's congruence
contribution is a constant, no `G` survives) is what rung 12's corrected
census consumes. Engines: `evidence/corner_arc_floor.py`,
`evidence/crown_constant.py`, `evidence/ceiling_sensitivity.py`,
`evidence/window_repricing.py`.

## Rung 12 — the exact weighted mass and the FOUR-crown census (candidate proof)

Rung 8's sandwich bounds `rho(w) = sum_s W_s 2^(delta_s)` by
`max_s W_s * M(w)`, which throws away the factor `~2` by which the standard
terms `W_s` spread. Nothing needs to be thrown away.

**The coordinate.** Division with remainder gives `K E_s = A s + t - r_s`,
hence exactly

\[
 W_s = 3^{K-1} R^{s/K} 2^{(t-r_s)/K},\qquad R = 2^A/3^K \ge 1 ,
\]

and with `r_s = K-1-m`, `t = alpha-1` the exponent is `(m-beta)/K`. Define
the **weighted deviation mass**

\[
 w(m) = 2^{(m-\beta)/K}\in[3/4,\,3/2),\qquad M_w = \sum_m 2^{d_m}\,w(m).
\]

Then `rho(w) >= 3^(K-1) M_w` with **no error term** (only `R >= 1` is used),
so every corner-window closure `rho = x Delta` with `x <= X*` obeys

\[
 M_w \le \frac{3x}{T} \le \frac{3X^*}{t_0} = 4.601750748\ldots
\]

**The corridor's floor, honestly.** Over the demand window `x in (t0, X*]`
the floor is `3(t0+1)/(T+1) = 3 - 6.24e-17`, not `3`: L619's theorem interval
is `(T, X*]` with `T = 3^K/Delta`, while the certified demand window is
`(t0, X*]` with `t0 = 11235001691093021257301 < floor(T)` (the two floors
differ by ~2.3e5; rung 8's enclosure pins `T + 1 = 11235001691093021491200
± 1`). The crown-`{beta}` standard-descent baseline has
`M_w = 3 - O(1e-42)` — essentially the `(T, X*]` floor from below — and its
`x` sits just under `T`, **inside** the demand window `(t0, X*]` as a real.
The exact corridor's floor is attained; the inertness of the unweighted floor
(rung 11) is an artefact of that coordinate.

**Consequences.** With the weighted long-arc floor `WAF = 1.498402011930`
(rung 11's itinerary-class enumeration, weighted, with a rigorous per-class
shrink; valid for arcs of at least 400 sites) and `w(m) >= 3/4`,
`w(beta) = 1`:

* **`E <= 3`.** A crown of mass four has `M_w >= 1 + 3(3/4) + WAF =
  4.748402`, above the ceiling by `0.146651` (the bound spends only the one
  long arc every crown has, so it is valid for any run count). Rung 9 gave
  `E <= 4`; the `E = 4` stratum is empty.
* **Three-run crowns are excluded:** `1 + 2(3/4) + WAF + 2(1/2) = 4.9984 >
  4.6018` (each extra arc starts at a site `>= beta`, weight `>= 1`, level
  `-1`, so it costs at least `1/2`).
* **Two-run crowns with both arcs of >= 400 sites are excluded:**
  `1.75 + 2 WAF = 4.7468 > 4.6018`. Two-run crowns with a SHORT gap are
  **not** excluded — pricing every arc at `WAF` is invalid for a short arc
  (truncation lowers a positive sum), and an earlier version of this census
  did exactly that and missed the fourth crown below. The corrected
  enumeration prices short arcs exactly, per configuration, in both
  orientations.
* **The complete census — FOUR crowns survive the exact ceiling:**

| crown | levels | runs | `M_w` floor |
| --- | --- | ---: | ---: |
| `{beta}` | `0` | 1 | 3.000000 |
| `{0, beta}` | `0, 0` | 1 | 3.750000 |
| `{beta, 2beta-alpha}` | `0, 0` | 2 | 4.333333 (`= 13/3` to within `1e-12`) |
| `{0, beta}` | `1, 0` | 1 | 4.500000 |

  Here `0 = alpha + beta (mod K) = sigma^{-1}(beta)`, and the fourth crown is
  the two-run configuration `run {beta}` / one valley site at `2beta` at
  level `-1` / `run {2beta-alpha}` (both exits are wrap sites at level 0;
  `2beta - alpha = 5K - 3A > 0` and `< beta` at the corner slope). The
  nearest excluded rows: the gap-three two-run at `4.7778`, the three-site
  run `{alpha, 0, beta}` at `4.8750`, a second three-site run at `5.0000`.
  The fourth crown's shape is realised by admissible words at the analogue
  cells (6 of 792 words at `(12,7)`, 90 of 11,440 at `(16,9)`), and the
  legality rules used by the census match a brute-force enumeration of every
  word at those cells with zero violations.

* **The closure congruence, with no free crown data.** `G^beta = 4/3`,
  `G^0 = 1`, `G^(2beta-alpha) = 32/27`, so the crown contributes `4/3`,
  `7/3`, `68/27` or `10/3`, and every corner-window closure satisfies

\[
 \sum_{m\notin U} 2^{d_m} G^{m} \equiv -C \pmod{\Delta},
 \qquad C\in\{4/3,\ 7/3,\ 68/27,\ 10/3\},
\]

  equivalently `27 * (valley sum) + C' = 0 (mod Delta)` with
  `C' in {36, 63, 68, 90}`. Oriented, full modulus, no absolute value, the
  sign carried by the constant.

**Defect record (audit trail).** As first derived this census claimed three
crowns and constants `{4, 7, 10}` (after multiplying by 3): the two-run
exclusion priced both arcs at `WAF`, which is not a floor for a short arc.
The adversarial audit exhibited the fourth crown at exact floor `13/3` (the
`2 WAF`-style floor for it reads `4.886 > ceiling`; the exact floor is
`4.333 < ceiling`) and re-proved the census by an independent enumeration.
Both engines carry the discriminating controls.

**Not claimed.** Emptiness. The corridor floor is attained, so the corner
window is not closed by this rung; the valley data is the single remaining
unknown, and rung 10 says no universal unit-gap telescope reduces it.
Engines: `evidence/weighted_census.py` (corrected census, controls),
`evidence/crown_census_audit.py` (independent audit path, analogue ground
truth), `evidence/weighted_verify.py` (the sandwich verified literally on
903 analogue words with a weight-shift control firing 401/401; the census
constants recomputed through the `G`-power machinery).

## Rung 13 — the arc-ladder (budgeted jump) normal form (candidate proof)

For a valley arc — a maximal run of sites with `d_m <= -1` in the sigma-cycle
— write `L` for its length, `s_0` for its first site, `d^min` for the descent
that starts at `-1` and drops exactly one level at each wrap step, and
`e_i = d_i - d^min_i` (the **excess**); put `nu = 2^(-alpha/K)`,
`r = 2/3 in (Z/Delta)^*`.

### (a) Universal arc structure (any cell `K < A < 2K`, `gcd(A,K) = 1`)

Every crown run exits at a wrap site at level exactly 0, and every valley arc
starts at level exactly `-1`; along each arc the excess `(e_i)` is a
nondecreasing sequence of nonnegative integers with `e_0 = 0`. Conversely
every such staircase, appended to a census crown, reconstructs an admissible
vector: words with a given crown are in bijection with excess staircases
(one per arc). □ (proof as rung 9's exit shape plus the walk form of
(C1)+(C2))

### (b) Exact factorizations (the two halves in ONE index)

Along one arc, with `f_0 = 2^(-1) w(s_0)` and `u_0 = 2^(-1) G^(s_0)`:

- **Weighted mass:** the arc's contribution to `M_w` is
  `f_0 * sum_(i<L) nu^i 2^(e_i)` — the minimal-descent terms are exactly
  geometric with ratio `nu`.
- **Congruence:** the arc's contribution to `sum_m 2^(d_m) G^m (mod Delta)`
  is exactly `u_0 [3(1-r^L) + 3 sum_k delta_k (r^(j_k) - r^L)]`, summed over
  the **jumps** — the positions `j_k` with `e_(j_k) > e_(j_k-1)` — with
  `delta_k = 2^(e_(j_k)) - 2^(e_(j_k-1))` (Abel summation; the
  minimal-descent congruence terms are exactly geometric with ratio `r`).

The two halves of the completion pair — rung 12's Archimedean corridor and
rung 7's run-boundary congruence — are graded by the SAME free data: the jump
ladders `(j_k, delta_k)`, position-indexed along the sigma-orbit. The
factorization is per-arc and applies to every census crown (the fourth,
two-run crown carries two ladders, one per arc).

### (c) The corner demand in arc-ladder form (single-run crowns)

For the three SINGLE-RUN census crowns the single arc starts at
`s_0 = 2beta`, so `u_0 = G^(2beta)/2 = 8/9` and `f_0 = nu`, and a
corner-window closure with that crown is exactly a jump ladder satisfying

\[
 \text{(i)}\quad 3C' + 8\,(1-r^L) + 8\sum_k \delta_k\,(r^{j_k}-r^L)
 \equiv 0 \pmod{\Delta},\qquad 3C' \in \{4, 7, 10\},
\]

\[
 \text{(ii)}\quad \nu\,\Bigl(\tfrac{1-\nu^L}{1-\nu} + \sum_k \delta_k\,\tfrac{\nu^{j_k}(1-\nu^{L-j_k})}{1-\nu}\Bigr) \;\le\; \tfrac{3X^*}{t_0} - (\text{crown weight}),
\]

with `L = K-1` (`{beta}`) or `K-2` (`{0,beta}`). The fourth crown's demand is
the same congruence with `27 C' = 68` and TWO ladders (arcs from `sigma(beta)
= 2beta`, one site, and from `sigma(2beta-alpha) = 3beta-alpha`); its
combined form is not written here — named open work. In particular
`d_(2beta) = -1` for every corner-window closure (in the fourth crown `2beta`
is the short arc's single site, forced to `-1`).

### (d) Horizons and the envelope (corner constants, Decimal-60)

Write `B(C) = (3X*/t_0 - floor_400(C))/nu` with `floor_400(C)` the 400-term
truncation of the crown's minimal weighted mass (a rigorous floor; neglected
tail `< 1.1e-70`). The first jump of the single arc obeys
`nu^(j_1) (1-nu^400)/(1-nu) <= B(C)`:

| crown | `floor_400` | `B(C)` | first jump `j_1 >=` |
| --- | ---: | ---: | ---: |
| `{beta}` | `3 - 2.6e-42` | 2.402626 | 1 (no constraint) |
| `{0,beta}(0,0)` | `3.75 - 2.3e-42` | 1.277626 | **3** |
| `{0,beta}(1,0)` | `4.5 - 1.9e-42` | 0.152626 | **8** |

with the per-position envelope
`2^(e_i) <= 1 + (1-nu) B(C) / (nu^i (1-nu^400))` — e.g. for the `(1,0)`
crown, `e_i = 0` for `i <= 7` and `e_i <= 1` through `i = 10`. The
log-thresholds sit at 0.548 / 2.105 / 7.346, far from integer boundaries.
(The fourth crown's budget `3X*/t_0 - 13/3 = 0.2684` splits across its two
ladders; its horizons are not computed here.)

### (e) The sub-`T` sliver

`L619`'s theorem interval is `(T, X*]` with `T = 3^K/Delta`, while the
certified demand window is `(t_0, X*]` — a sliver of ~2.3e5 integers below
`floor(T)` on which `M_w <= 3x/T <= 3`. There the corridor closes almost
completely: every corner-window closure with `x <= Tlow + 2`,
`Tlow = 11235001691093021491198 <= T`, has `M_w < 3.75`, hence crown `{beta}`
(every other census crown, the fourth included, has floor `>= 3.75`); with
`x <= Tlow` the budget collapses to `2.6e-42` and the first jump obeys
`j_1 >= 238` (`j_1 >= 123` for the boundary pair). The sub-`T` demand stratum
is the baseline word plus jumps of arc-depth 238 or more.

### (f) Per-crown x-localization

`x Delta = rho >= 3^(K-1) M_w >= 3^(K-1) floor(C)` gives
`x >= Tlow * floor(C)/3`: crown `{0,beta}(0,0)` closures have
`x >= 1.4044e22` (top 53.2% of the window); `{beta, 2beta-alpha}` closures
have `x >= 13 Tlow/9 = 1.6228e22` (top ~16.8%); `{0,beta}(1,0)` closures have
`x >= 1.6852e22` (top **6.35%**). Any instrument priced per-`x` (e.g. the
L619 prefix-budget sieve) may consume these strata bounds.

### (g) The vertex rows (the jump-free words), and a duality

The no-jump words are the census crowns' minimal extensions; for the three
single-run crowns their closure demands reduce, EXACTLY, to two-term S-unit
rows in `<2,3>`:

| vertex word | closure iff |
| --- | --- |
| `{beta}` minimal (the baseline, `q_i = i-1`, `rho = 3^K - 2^K`) | `Delta \| 3^K - 2^K` |
| `{0,beta}(1,0)` minimal | `Delta \| 3^K - 2^K` — **the same row** |
| `{0,beta}(0,0)` minimal | `Delta \| 5*3^(K-1) - 2^(K+1)` |

(from (i): `12 - 8r^(K-1)`, `18 - 8r^(K-2)`, `15 - 8r^(K-2)` cleared of
denominators; the first two are associates). These are OPEN: no small-order
or factorization input is consumed, and the outside-subtree sieve scan is not
cited. The baseline's `x` sits just under `T` and **inside** the demand
window `(t_0, X*]` as a real, so the first row is a live demand instance. The
fourth crown's minimal extension is a fourth vertex word whose reduced row is
not derived here — named open work beside (c)'s.

**Negative result (recorded so it is not re-bought).** The `(1,0)` crown is
NOT killable by mass: its weighted floor `4.5` is attained by its admissible
vertex word inside the corridor, so sharpening the arc floor cannot kill the
stratum; the only mass-side kill is `X*` falling below `1.5 t_0 =
1.68525e22` (a 2.21% improvement).

**Scope.** (a) and (b) are universal and crown-agnostic; (c)-(g) treat the
three single-run crowns explicitly, and their completeness clauses read
"every corner-window closure with a single-run crown" — the fourth census
crown's ladder form, horizons, and vertex row are open. Engine:
`evidence/arc_ladder.py` (32 checks: the telescoped congruence identity exact
on 94,228 words across five cells; weighted factorization to `< 1e-45`;
horizons, envelope, sliver and localization at Decimal-60; vertex-row
reductions inside literal `(Z/N)^*` at two positive-`Delta` cells including
the duality; the horizon mechanism validated exhaustively at `(27,17)`; twin
containment with target-swap; three verdict-flipping controls).

## Frontier

Rungs 9-13 re-price the demand. The source side has **no free crown data
left**: by rung 12's corrected census every corner-window closure satisfies

\[
 27 \cdot (\text{valley sum}) + C' \equiv 0 \pmod{\Delta},\qquad
 C' \in \{36,\ 63,\ 68,\ 90\},
\]

one constant per surviving crown, and by rung 13 the valley data of the three
single-run crowns is one jump ladder `(j_k, delta_k)` grading BOTH completion
halves — congruence (i) as a budgeted subset-sum over the `r`-orbit
`{(2/3)^j mod Delta}` with the Archimedean budget (ii), first-jump horizons
`(1, 3, 8)`, the sub-`T` sliver collapsed to arc-depth `>= 238`, and the
x-localizations of (f). The two vertex rows — `Delta | 3^K - 2^K` (shared by
two crowns, a live demand instance at `x` just under `T`) and
`Delta | 5*3^(K-1) - 2^(K+1)` — are its explicit base points, both OPEN.

**The priced objects, in order:** (1) the budgeted subset-sum congruence (i)
on the three single-run crowns — rung 10's wall bars universal endpoint
telescopes, nothing bars modulus-specific treatment of the budgeted ladder;
(2) the fourth crown's arc-ladder form, horizons, and vertex row (open work
named at rung 13 — it carries TWO ladders); (3) the two vertex rows as
two-term S-unit demands in `<2,3> mod Delta`. A first word-side valuation
probe is recorded at rung 11's engines and non-excluding (`v_2(x) = d_beta`,
`v_3(rho) = 0`) — do not re-buy.

**Where the remaining Archimedean slack is.** The exact coordinate removed
the ladder spread (rung 8's factor `~2`). What remains: the window width
itself (`X*` falling below `1.5 t_0`, a 2.21% improvement, kills the `(1,0)`
crown — the arc-floor route to that crown is closed, its floor is attained);
and per-`x` composition on the localized strata of (f). Emptiness by mass
alone is impossible: the corridor floor is attained by the baseline word,
itself a live demand instance.

The unrestricted two-term `S`-unit row (`G^a = 1 + G^b`) and the `J = 2`
companion stay recorded and window-moot, as rung 8 left them; rung 13's
vertex rows are their corridor-sharpened descendants.

## Fences and sign

Oriented at `t = 0`, no absolute values, no magnitude estimate, no nonnegative
kernel or average or cover, no witness search, no Baker–Davenport step, no
fixed conductor. The only modulus read is the literal full `N`; no residue
modulo `2^h`, `3^m` or a small invertible `M` decides anything. The `+1` is
spent at orientation (`Delta > 0` makes the demand a successor question) and at
the twin duty: the inhabited twin `(A,K) = (11,7)` has all eleven of its
closures at `J in {4,5}`, outside the excluded strata — had one sat at
`J <= 1`, rung 5 would be false.

Rung 8 adds the Archimedean spend, with its own fences: the window is
consumed on the demand itself (`rho = x Delta`, `x` in the literal L619
window), not as a magnitude estimate of any mod-`Delta` object — no
`|f(xi)|`, no Fourier block, no kernel or average (eighth amendment
untouched), and the corner conclusion performs no mod-`Delta` computation at
all. Its enclosure of `log_2 3` is an elementary proof-carrying series, not
a Baker–Davenport step. It is not a successor-query mechanism (nothing for
the displacement-tautology fence to bite).

**Currency.** Rungs 1–4 and step 4 of rung 5 transport to any odd base (they
use only `G^K = 2`, `G^A = b`). Step 5 consumes `K < A < 2K` — the literal
corner slope — through `alpha <= K-1`. Rung 8's identity and sandwich
transport to any odd base (proved and checked at the base-5 rigs); its
corner corollaries consume the literal convergent quality of `A/K` (through
`1 - nu ~ 8.9e-23`) and the literal window — at the base-5 rigs the same
slab is wide enough that two-level closures sit inside it (exhibited
in-run: `(5,2)` closure `(0,1)`, `x = 1`, `M = 3/4`; `(7,3)_5` closure
`(0,1,4)`, `x = 17`, `M = 5/4`), so the exclusion does not transport. The
discriminating content is corner-geometric, not base-formal.

**Novelty.** The ingredients are individually standard (single-generator
reduction of 2-3 monomials; Sturmian/Christoffel standard words; Ostrowski
coordinates). Rung 8's size mechanism is classical in kind (Eliahou-style
continued-fraction pinches; the observed `t0 ~ 2^A/Delta` consistency says
the in-tree window already encodes the classical minimum bound) — the
site-resolved corridor in this coordinate and its coupling to the
filtration are what this page adds. Whether the composition is new is
**not established here** and no literature search backs this page.

## Check

`evidence/main.py` — 37 checks over the 62 cells with `K < A < 2K`, `A <= 20`:
the normal form on every word (647,787), the admissibility characterisation in
both directions (647,787 words and 425,339 box vectors), the telescoped
equation for `J <= 3` (12,178 words), each step of rung 5 at every
`(cell, m_1)` pair plus a second enumeration proof that no admissible `e = +1`
word exists, the stratum-size closed form, and seven verdict-flipping controls
(twin, injected-`J<=1`, planted-hit, size-step liveness, structure-blind,
index-mutation, and the refuted-conjecture check) each shown silent on the
literal input and firing on a perturbation in the same run.

`evidence/window_mass.py` (rung 8) — 43 checks: the term identity at every
site of 85 cells (both signs of `Delta`, plus the base-5 rigs), the sandwich
at 222,240 words exact (full enumeration where `binom(A,K) <= 25000`,
stride-sampled otherwise, coverage printed), the mass slab at all 30
divisible words met (the eleven `(11,7)` twin closures detected by
containment, never excluded), the rigorous `log_2 3` enclosure with 16 exact
big-integer power validations, the corner corridor constants, the deep
witness, and five verdict-flipping controls (identity, planted-`Theta`,
provably-disjoint slab translate, planted-shallow vs deep-witness exclusion
pair, planted enclosure) — every control's computed values persisted, none
literal.

`evidence/crown_normal_form.py` (rung 9, with `crown_normal_form_audit.py`
as an independent second path) — all 647,787 admissible words at the 62
cells: (C1)-(C3) and the local crown implications on every word; the `R,T`
normal form and minimal-extension properties at all 60,864 `2alpha>K`
corridor instances; the 13-row normalized-slab signature list exactly
attained (seven rows declared analogue-only); the eleven `(11,7)` twin
closures structurally contained; a translated-target detector finding three
genuine `t=1` words with both populations flipping under target exchange;
mutation, structure-blind and containment controls, each silent on the real
input and firing on a perturbation in the same run.

`evidence/unit_gap_telescope.py` (rung 10) — the collected endpoint formula
against literal `rho` on 1,600 gap patterns; the gap-two display on every
all-gaps-in-`{1,2}` word with a gap-three scope control; the oriented
equation as an exact integer identity with a sign-site control that drops
the `+1` and leaves residue exactly `-Delta`; the corner family's side
conditions at `n = 1, 13, 10^3, 10^6, 10^12, n_max`.

`evidence/corner_arc_floor.py` (rung 11) — 17 checks: the slope
inequalities, the `g` table, `Phi`, the tail bound, the mass minimum against
the independent `sum_s 2^(-L_s)` formula to `2^-100`, the ten-row `E = 4`
census, the six corner witnesses, five discriminating controls, and a
small-cell brute force at `(27,17)`. `evidence/crown_constant.py`,
`evidence/ceiling_sensitivity.py`, `evidence/window_repricing.py` — the
`G`-power site formula in a literal `(Z/Delta)^*`, the stratum thresholds,
and the slack decomposition.

`evidence/weighted_census.py` (rung 12, corrected) — the weight range and
ceiling; `WAF`; the baseline calibration; the `E = 4`, three-run, and
both-arcs-long exclusions; the full one- and two-run enumeration in both
orientations with exact short arcs, yielding EXACTLY the four census crowns;
and two controls (the `2*WAF`-style floor wrongly excludes the fourth crown;
dropping the exit-label-0 rule admits a spurious fifth crown).
`evidence/crown_census_audit.py` — the independent audit path: the fourth
crown's exact `13/3` floor, the nearest excluded rows, the legality rules
against brute force at `(12,7)`/`(16,9)` (12,232 words, zero violations),
the fourth crown's shape realised among admissible words, and the `68/27`
constant in a literal `(Z/N)^*` with a wrong-constant control.
`evidence/weighted_verify.py` — the sandwich literal on 903 analogue words
(weight-shift control firing 401/401) and the census constants through the
`G`-power machinery.

`evidence/arc_ladder.py` (rung 13) — 32 checks as listed at the rung.

Expected terminal lines of every engine (all run bare from this directory;
outputs land in the gitignored `output/`):

```
failures=0
status=pass
```
