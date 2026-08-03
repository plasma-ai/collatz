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
  (2/3)-orbit; first-jump horizons 1/3/8). Rungs 14-16 close the ladder
  base: all four vertex rows are dead (oriented reduction 3^K -> 2^A plus
  a strict integer sandwich under Delta > 2^(A-74)); the fourth crown has
  one frozen one-site arc and one ladder with constants (39,16,3), floor
  13/3 - 4.9e-42 and horizon 5; the whole one-jump stratum is
  closure-free; and every surviving ladder obeys the m-cut recursion and
  adjacent-cut transfer. Its first jump lies in a K-independent window
  (ceiling 76/78/77/79 by crown), its last jump lies past 0.6309K, every
  internal quotient is even, and it has at least 91 jumps. The m-cut
  rows form one monotone telescope orbit; the internal-unit-quotient
  instrument and the valuation envelope past J = 91 are spent. Rung 17
  walls the odd-part rise congruence: localized at 2 it is an identity
  of the adjacent-cut transfer on every staircase (closure invisible to
  Z_(2) since Delta is odd), and every congruence read on the source row
  at 2-adic depth <= g_m+1 is content-blind, the first non-local bit
  sitting at a computed threshold d*_m — leaving the global-height/budget
  coupling at that depth as the priced object. The corrected
  constant certificate proves floor(T) = t_0 exactly, and the bottom
  233,899 integers of the demand window are closure-free, shrinking the
  live window to (Y, X*]. Rung 10 walls
  universal unit-gap telescopes (no bounded-term reduction of the valley
  below 6.8e19 terms). Tier 0, author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T21:30:42Z
updated: 2026-08-01T13:18:13Z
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
(arc-ladder factorization, horizons, sliver, vertex rows, 31 checks).
vertex_and_one_jump.py + vertex_and_one_jump_audit.py: rung 14 (vertex
rows dead, fourth crown, one-jump kill; 25 + 6 checks, two code
paths). mcut_recursion.py + mcut_recursion_audit.py: rung 15 (m-cut
family, K-free first-jump ceiling, jump-count floor; 12 + 14 checks,
two code paths). mcut_battery.py: rung 15 on every real analogue
ladder (2,501,389 words, 221,818 cut instances). mcut_transfer.py:
rung 16 (adjacent-cut transfer, parity/valuation, J >= 91 and
telescope; 64 checks). q_enclosure.py: corrected constant certificate
(7 checks). sliver_collapse.py: corrected bottom-window corollary
(8 checks). mersenne_rigidity.py + mersenne_rigidity_audit.py: rung 17
(the localized rise wall: trichotomy collapse, zero DEAD on all 44,368
nonclosing ladders, budget-endpoint domination, seven controls; audit
path with the row-depth ledger (DL0+), the uniform (W) wall, 400 blind
pairs, the integral population, order coarsening, and the rung 15(a)
iff stress; 17 + 33 checks, two code paths).
All exit 0 bare from this location; outputs land in the gitignored
output/; expected terminal line status=pass.

***

**Status: open.** A **lead**, not a claim. **Tier: 0** (author-recorded; every
rung below is a candidate proof awaiting adversarial audit). No full corner
exclusion is claimed. The exact partial movements claimed at tier 0 are the
zero/one-jump exclusions, the floor J >= 91, and the exclusion of the bottom
233,899 target integers; no gap bound is claimed on the surviving window
(Y, X*], and no movement of the census price is claimed.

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
  `delta* = A - K log_2 3 = 1.2841075423e-22` (certified by the
  exact-`Fraction` interval of `evidence/q_enclosure.py`; an earlier printed
  `1.2841079e-22` is refuted — wrong at the 7th digit), and — new in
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
  enclosure, `evidence/t0_side_check.py`; `2^A/Delta =
  11235001691093021257302.4389...`, so `floor(3^K/Delta) = t0` EXACTLY and
  the window floor is the mass-2 line to within `10^-22` — an earlier
  enclosure `11235001691093021491200 +- 1` is refuted, too large by 233,898:
  `evidence/q_enclosure.py`);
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

**The corridor's floor, honestly.** `t0 = 11235001691093021257301 = floor(T)`
EXACTLY (`T = 3^K/Delta = t0 + 0.43887...`, certified by
`evidence/q_enclosure.py`), so the demand window `(t0, X*]` and L619's
theorem interval `(T, X*]` contain the same integers, and over them the floor
is `3(t0+1)/T = 3 + 1.498e-22`, strictly above `3`. The
crown-`{beta}` standard-descent baseline has `M_w = 3 - O(1e-42)` — just
below the integer-window floor — and its `x` sits just under `T`, **inside** the demand
window `(t0, X*]` as a real though not as an integer. The exact corridor's
floor is attained; the inertness of the unweighted floor (rung 11) is an
artefact of that coordinate.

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
 \text{(i)}\quad 3C + 8\,(1-r^L) + 8\sum_k \delta_k\,(r^{j_k}-r^L)
 \equiv 0 \pmod{\Delta},\qquad 3C \in \{4, 7, 10\},
\]

(`C` is rung 12's crown sum in `G`-values, so `3C in {4,7,10}` for the three
single-run crowns; rung 12's normalized constant is `C' = 27C`.)

\[
 \text{(ii)}\quad \nu\,\Bigl(\tfrac{1-\nu^L}{1-\nu} + \sum_k \delta_k\,\tfrac{\nu^{j_k}(1-\nu^{L-j_k})}{1-\nu}\Bigr) \;\le\; \tfrac{3X^*}{t_0} - (\text{crown weight}),
\]

with `L = K-1` (`{beta}`) or `K-2` (`{0,beta}`). The fourth crown's demand is
the same congruence with `27C = 68` and TWO ladders (arcs from `sigma(beta)
= 2beta`, one site, and from `sigma(2beta-alpha) = 3beta-alpha`); its
combined form is derived at rung 14(b). In particular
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

### (e) The bottom-of-window stratum

`t_0 = floor(T)` exactly (`evidence/q_enclosure.py`), so `(t_0, T]` contains
no integers and the demand window `(t_0, X*]` carries the same integers as
L619's theorem interval `(T, X*]`. On its bottom stratum the corridor closes
almost completely: every corner-window closure with `x <= Y`,
`Y = 11235001691093021491200 = t_0 + 233,899`, has
`M_w <= 3Y/t_0 = 3 + 6.25e-17 < 3.75`, hence crown `{beta}` (every other
census crown, the fourth included, has floor `>= 3.75`); the stratum budget
is `(3Y/t_0 - floor_400)/nu = 9.37e-17` and the first jump obeys `j_1 >= 94`.
The bottom demand stratum is the baseline word plus jumps of arc-depth 94 or
more. (That stratum is EMPTY: the baseline dies at rung 14(a), and the depth
floor contradicts rung 15's first-jump ceiling — see the Frontier corollary.)

### (f) Per-crown x-localization

`x Delta = rho >= 3^(K-1) M_w >= 3^(K-1) floor(C)` gives
`x >= t_0 * floor(C)/3`: crown `{0,beta}(0,0)` closures have
`x >= 1.4044e22` (top 53.2% of the window); `{beta, 2beta-alpha}` closures
have `x >= 13 t_0/9 = 1.6228e22` (top ~16.8%); `{0,beta}(1,0)` closures have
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
denominators; the first two are associates). These rows are RESOLVED — dead
— at rung 14(a), by the oriented reduction `3^K -> 2^A` and the strict
integer sandwich (no small-order or factorization input consumed). The
baseline's `x` sits just under `T` and **inside** the demand window
`(t_0, X*]` as a real, so the first row was a live demand instance, not a
window artifact. The fourth crown's vertex row is derived and killed at
rung 14(a)-(b).

**Negative result (recorded so it is not re-bought).** The `(1,0)` crown is
NOT killable by mass: its weighted floor `4.5` is attained by its admissible
vertex word inside the corridor, so sharpening the arc floor cannot kill the
stratum; the only mass-side kill is `X*` falling below `1.5 t_0 =
1.68525e22` (a 2.21% improvement).

**Scope.** (a) and (b) are universal and crown-agnostic; (c)-(g) treat the
three single-run crowns explicitly, and their completeness clauses read
"every corner-window closure with a single-run crown" — the fourth census
crown's ladder form, horizons, and vertex row are open. Engine:
`evidence/arc_ladder.py` (31 checks: the telescoped congruence identity exact
on 94,228 words across five cells; weighted factorization to `< 1e-45`;
horizons, envelope, sliver and localization at Decimal-60; vertex-row
reductions inside literal `(Z/N)^*` at two positive-`Delta` cells including
the duality; the horizon mechanism validated exhaustively at `(27,17)`; twin
containment with target-swap; three verdict-flipping controls).

## Rung 14 — the vertex rows and the one-jump stratum (candidate proof)

Rung 13's base points are its four jump-free words, and its lowest inhabited
stratum is one jump. Both are closure-free at the corner.

### (a) All four vertex rows are dead

`gcd(6, Delta) = 1` (`Delta` is odd; `Delta == 2^A == (-1)^A == -1 (mod 3)`
since `A` is odd), so any `2^a 3^b` multiple is an equivalence modulo
`Delta`. Using
`3^K = 2^A (mod Delta)`:

| vertex word | row | reduces to | size |
| --- | --- | --- | --- |
| `{beta}`, `{0,beta}(1,0)` | `Delta \| 3^K - 2^K` | `Delta \| 2^alpha - 1` | `< 2^alpha` |
| `{0,beta}(0,0)` | `Delta \| 5*3^(K-1) - 2^(K+1)` | `Delta \| 5*2^(alpha-1) - 3` | `< 2^(alpha+2)` |
| `{beta, 2beta-alpha}` | `Delta \| 13*3^(K-2) - 2^(K+1)` | `Delta \| 13*2^(alpha-1) - 9` | `< 2^(alpha+3)` |

Each reduced integer is strictly positive, and by rung 8's `Delta > 2^(A-74) =
2^(alpha+K-74)` with `K > 77` each is strictly below `Delta`. Divisibility is
impossible. □

The first row has an independent kill: its word has `rho = 3^K - 2^K`, hence
`x = F`, and `L371(iii)`/`(iv)` (tier 1) exclude an integral closure there.

**Consequence.** Every corner-window closure on a census crown has at least one
ladder jump.

### (b) The fourth crown's ladder form and vertex

Under `sigma(m) = m - alpha (mod K)`, `beta -> 2beta -> c -> 3beta-alpha` with
`c = 2beta - alpha = 5K - 3A`. So the crown `{beta, c}` is separated by the
single site `2beta`, frozen at level `-1`: a length-1 arc carries only
`e_0 = 0` and therefore **no free ladder datum**. The other arc starts at
`3beta - alpha` and has length exactly `L = K - 3`; it is the only ladder.

Because `G` is a unit power with `G^K = 2` and `G^A = 3`, `G^(xK+yA) = 2^x 3^y`;
hence `G^beta = 4/3`, `G^c = 32/27`, `G^(2beta) = 16/9`,
`G^(3beta-alpha) = 128/81`. With rung 12's `C = 68/27`, the frozen site's
`G^(2beta)/2 = 8/9`, and rung 13(b)'s `u_0 = G^(3beta-alpha)/2 = 64/81`,
multiplying the closure condition by the unit `27/4` gives exactly

\[
 23 + 16\Bigl[1 - r^{K-3} + \sum_k \delta_k (r^{j_k} - r^{K-3})\Bigr]
 \equiv 0 \pmod{\Delta}.
\]

Jump-free this is `39 - 16 r^(K-3)`, i.e. `Delta | 13*3^(K-2) - 2^(K+1)`, the
fourth row of (a).

**Budget and horizon.** With `w(m) = 2^((m-beta)/K)` and `f = 2^(c/K)/2`, the
rigorous 400-term floor is
`F_(4,400) = 1 + 2^((3K-2A)/K) + nu + f(1-nu^400)/(1-nu)`, and

- `13/3 - F_(4,400) = 4.905614e-42` (so the crown's census floor is `13/3`
  **exactly** in the ideal limit `A/K -> log_2 3`, since
  `1 + 8/9 + 2/3 + 3(16/27) = 39/9`; the deficit is the 43rd convergent's
  error propagated through those four terms);
- available room `3X*/t_0 - F_(4,400) = 0.268417414746174510837833767314...`
  — the informal `3X*/t_0 - 13/3` UNDERSTATES it by that same `4.9e-42`;
- the first jump obeys `j_1 >= 5`, stated without logarithms: a first jump at
  depth `j` costs at least `f nu^j (1-nu^400)/(1-nu)`, which **exceeds** the
  room for `j = 1,2,3,4` and **fits inside** it at `j = 5`. So `5` is the exact
  horizon.

This discharges rung 13's scope debt: (c)–(g) now cover all four crowns.

### (c) No corner-window closure has exactly one ladder jump

Every crown's one-jump demand has the uniform form

\[
 a - b(1+\delta) r^{L} + b\,\delta\, r^{j} \equiv 0 \pmod{\Delta},
 \qquad 1 \le j \le L-1,\ \delta \ge 1,
\]

with `(a,b,ell)` equal to `(3,2,1)`, `(15,8,2)`, `(9,4,2)`, `(39,16,3)` and
`L = K - ell`. Clearing by `3^L`, multiplying by `3^(j+ell)`, substituting
`3^K -> 2^A` and stripping the 2-power gives the **head row**; multiplying only
by `3^ell` and regrouping at the common power before substituting gives the
**tail row** (its common divisors are `6, 12, 36, 24`):

\[
\begin{aligned}
 H &= a\,2^{\alpha'}3^{j} - (1+\delta)3^{j+\ell} + \delta\,2^{\alpha+j+\ell},\\
 Q &= 2^{n}\bigl(a'2^{\alpha} - b'\bigr) + b'\delta\bigl(3^{n} - 2^{n}\bigr),
 \qquad n = L - j ,
\end{aligned}
\]

where per crown (in the order above): the head's stripped 2-power is
`2^(L + v2(b))`, so `alpha' = alpha + ell - v2(b) = alpha, alpha-1, alpha,
alpha-1`; the tail's removed common divisor is `6, 12, 36, 24`; and
`(a', b') = (1,1), (5,6), (1,1), (13,18)`.

The corridor gives `delta < (40/3) nu^(-j) < 14 * 2^(alpha j / K)`. If
`j <= K/2` then `1+delta < 15*2^(3K/10) < (13/18)2^alpha` (the binding constant
is the fourth row's), so `H > 0`, and `H < 132*2^(alpha+8j/5) <
2^(alpha+4K/5+8) < 2^(A-74) < Delta` using `3^5 < 2^8`, `alpha < 3K/5` and
`K/5 > 82`. Otherwise `n < K/2`, `Q > 0` by the displayed regrouping, and
`Q < 265*2^(alpha+8n/5) < 2^(alpha+4K/5+9) < Delta` using `K/5 > 83`. Every
depth lies in exactly one case, so no such closure exists. □

The proof permits every integer `delta >= 1`; the Mersenne restriction
`delta = 2^e - 1` is not needed.

### Orientation, the `+1`, and twins

Oriented at `t = 0`; no absolute value anywhere. For the baseline crown the
exact carry row is `rho = 3^K - (1+delta)2^K + delta 2^(j+1) 3^(K-1-j) = x
Delta`, and replacing `3^K` by `2^A - Delta` moves one determinant to the
demand side: `2^A - (1+delta)2^K + delta 2^(j+1) 3^(K-1-j) = (x+1) Delta`. The
`+1` is that literal determinant, and the contradiction is the strict integer
sandwich, never an estimate. The sign site is real: at the inhabited twin
`(K,A) = (7,11)` the determinant is negative and an actual `{beta}`-crown
one-jump closure occurs at `(j,delta) = (3,1)`, so replacing `Delta` by
`|Delta|` would prove a falsehood.

### Relation to L619

The arc coordinate `j` counts carry-summand steps from a crown-dependent valley
start; L619's `k` counts shortcut-map time from a fixed orbit element. The
origins differ by a crown- and rotation-dependent cyclic shift, so `j = k` is
false and L619's scope `k <= 122` is neither used nor extended. The shared
feature is only the geometric budget. This proof uses no fixed local threshold
at all: it pairs each head depth with its complementary tail length.

### Scope and dependencies

Tier 0, author-recorded. Inherits rung 8's `(D)`, rung 12's four-crown census,
rung 13(a)/(b)'s arc factorization, and rung 13(d)'s budget — none re-proved
here. This kills the zero- and one-jump strata only; the multi-jump demand is
open (see rung 15).

**Engines.** `evidence/vertex_and_one_jump.py` (25 checks: exact-Fraction
re-certification of `Delta > 2^(A-74)`; 2,501,389 words enumerated at all 15
reachable analogue cells, the whole demand hitting exactly `(2,1)` and `(4,2)`;
440 structurally applicable one-jump rows at the 7 non-degenerate empties with
direct/raw/head/tail agreement and zero mismatches, 87 of them fourth-crown;
Decimal-60 budget and horizon) and `evidence/vertex_and_one_jump_audit.py`
(6 checks, an independent second code path: 560 arbitrary-height algebra rows,
split-boundary probes at a `(A,K) = (793,500)` proxy, and a fourth-coefficient
mutation firing 125 times). Every mandated control flips in the same run:
translated target, unrelated same-cardinality replacement, planted modulus,
`Delta +- 2`, and the two inhabited twins.

## Rung 15 — the m-cut family and the ladder recursion (candidate proof)

Rung 14's head and tail rows are the two ends of a one-parameter family of
exact reformulations, one per cut index, and the family is usable at every
intermediate cut. The consequence is a recursion that bounds how fast a ladder
may descend — and, at `m = 0`, a bound on the first jump's depth **that does
not contain `K`**.

### (a) The family

Fix a census crown with constants `(a,b,ell)` (rung 14(c)), `L = K - ell`, and a
ladder `(j_1 < ... < j_J)` with heights `delta_k >= 1`, `D = sum_k delta_k`. Put
`j_0 = 0`. For each `m in {0,...,J}` multiply the ladder row by `3^(K+j_m)`,
substitute `3^K = 2^A (mod Delta)` in the constant term and in the jump terms
`k <= m` — legal precisely because those terms carry 3-exponent
`K + j_m - j_k >= K` — leave the terms `k > m` unreduced, and strip the unit
`2^s` with `s = j_(m+1)` (`s = L` when `m = J`):

\[
 R_m = a\,2^{A-s}3^{j_m} - b(1+D)\,2^{L-s}3^{\ell+j_m} +
     b\!\!\sum_{k\le m}\!\!\delta_k 2^{A+j_k-s}3^{j_m-j_k} +
     b\!\!\sum_{k>m}\!\!\delta_k 2^{j_k-s}3^{K+j_m-j_k}.
\]

`Delta | R_m` iff the word is a closure, for every `m`. `m = 0` is rung 14's
tail row and `m = J` is its head row.

### (b) `R_m > 0`, with no hypothesis on the jump heights

Split the single negative term `b(1+D)2^(L-s)3^(ell+j_m)` into its `1`-share
and its per-jump `delta_k`-shares. The `1`-share is dominated by the constant
term (`a 2^(alpha+ell) > b 3^ell`). The `delta_k`-share is dominated by that
jump's own term: the ratio is `(2/3)^(j_k+ell) 2^alpha >= 1` for a reduced term
(`j_k + ell <= K` since `j_k <= L-1`) and `(3/2)^(L-j_k) >= 1` for an unreduced
one. Hence `R_m > 0` unconditionally. □

### (c) `R_m` is small, via the position-weighted corridor

Rung 13(d)'s budget bounds the position-weighted sum
`sum_k delta_k nu^(j_k) <= B(C)` with `B(C) = 2.4026 / 1.2776 / 0.1526` and,
by rung 14(b), `0.45295` for the fourth crown. Since
`(2/3)^j = nu^j 2^(theta j / K)` with `theta = A - K log_2 3 = 1.284e-22 > 0`
and `j <= K`,

\[
 \sum_k \delta_k (2/3)^{j_k} \;\le\; 2^{\theta} B(C).
\]

The reduced block of `R_m` is exactly, and the unreduced block is (after
`3^K < 2^A`) strictly less than, `3^(j_m) 2^(A-s)` times its share of that
sum; the two shares partition the ladder, so the single budget covers both:

\[
 0 \;<\; R_m \;<\; \bigl(a + b\,2^{\theta} B(C)\bigr)\,2^{A-s}\,3^{j_m}.
\]

### (d) The recursion

`Delta | R_m` with `0 < R_m` forces `R_m >= Delta > 2^(A-74)`, hence for every
`m in {0,...,J-1}`

\[
 \boxed{\ j_{m+1} \;<\; 74 + j_m\log_2 3 + \log_2\!\bigl(a + b\,2^{\theta}B(C)\bigr).\ }
 \tag{REC}
\]

and, at `m = J` (where `s = L`), `3^(j_J) (a + b 2^theta B) 2^ell > 2^(K-74)`.
(`2^theta B(C) < B(C) + 10^-21`, so any rational upper bound on `B(C)` padded
by `10^-4` absorbs the transfer factor; the engines do exactly that. The
jump-count iteration in `mcut_recursion.py` conservatively runs (REC) with the
WEAKER constant `a + 2bB` at intermediate cuts — weakening (REC) only lowers
the floor it proves — and the audit engine re-verifies `J >= 90` under the
sharp constant.)

**Consequences at the corner constants.**

| | value |
| --- | --- |
| first-jump ceiling (`m = 0`, `j_0 = 0`) — **no `K` in it** | `j_1 <= 76 / 78 / 77 / 79` per crown |
| the same under the crude position-blind bound `B = 14` | `j_1 <= 82` — so the ceiling does not depend on `B(C)`'s accuracy |
| last-jump floor (`m = J`) | `j_J > 129739485180145375336 = 0.630929754 K` |
| jump-count floor (iterate (REC)) | `J >= 90` on every crown |
| `J = 1` | impossible — rung 14(c) is the `J = 1` corner of this rung |

With rung 13(d)'s first-jump horizons (`1 / 3 / 8`) and rung 14(b)'s (`5`), the
first jump lives in a **finite, `K`-independent window**:

```
  {beta}         j_1 in [1, 76]        {0,beta}(0,0)  j_1 in [3, 78]
  {0,beta}(1,0)  j_1 in [8, 77]        {beta, c}      j_1 in [5, 79]
```

The ceiling is fixed by the determinant's bit-deficit alone (`Delta > 2^(A-74)`)
— not by `K`, not by the window width.

### (e) Not claimed

Emptiness. Ladders with `J >= 90`, first jump inside a `<= 79`-deep window and
last jump past `0.6309 K`, survive every row of the family. Sharpening `B(C)`
moves the ceiling only logarithmically. The obstruction is structural: at cut
`m` the reduction can only bring 3-exponents down to `j_m`, so the row's size is
`~2^(A-j_(m+1)) 3^(j_m)` and the sandwich closes only when the ratio
`3^(j_m)/2^(j_(m+1))` is below `2^(-74)` — a single scalar inequality per cut,
which a geometrically-growing ladder satisfies at no cut.

### Fences

Oriented at `t = 0` throughout; no absolute value, no magnitude estimate, no
normalized-kernel aggregate, no witness search. The only modulus read is the
literal full `Delta`. The `+1` is spent at orientation exactly as in rung 14.
The orientation premise is checked to FAIL at the inhabited twin
`(K,A) = (7,11)` (`2^11 - 3^7 = -139 < 0`), which is where genuine closures
live.

### Scope and dependencies

Tier 0, author-recorded. Inherits rung 8's `(D)`, rung 12's census, rung
13(a)/(b)'s factorization, rung 13(d)'s `B(C)`, and rung 14(b)'s fourth-crown
budget.

**Engine.** `evidence/mcut_recursion.py` — 12 checks, 0 failures: every `R_m` an
exact reformulation and strictly positive over 7,520 (cell, crown, ladder, cut)
instances at 7 cells with `J` up to 6; the `m = 0` and `m = J` ends reproducing
rung 14's `Q` and `H` identically as integers (up to their unit scales) on 96
one-jump instances; the `log_2 3` enclosure pinned to `1e-193`; the three
corner consequences with exact integer/Fraction arithmetic; and discriminating
controls — the sandwich CLOSES one above the ceiling (8/8 rows) and genuinely
FAILS at the ceiling itself (4/4 crowns, so the bound is not padded),
coefficient mutation fires 8/8, and the twin orientation control fires.

**Audit engine.** `evidence/mcut_recursion_audit.py` — 14 checks, 0 failures,
an independent second code path (fresh `R_m` implementation with every
substitution/strip legality condition asserted, adversarial heights to
`2^200 - 1`, boundary depths `j_1 = 1`/`j_J = L-1`, and a `log_2 3` enclosure
by direct big-integer power comparison at `q = 10^6`): reproduces the
ceilings and floors, re-verifies `J >= 90` under the sharp (REC) constant,
verifies the sliver composition with the baseline case named, and pins the
slack-constant display defect (the slack constant
`a + 2bB` yields ceilings 77/79/77/79, contradicting the table on two
crowns).

**Analogue-cell battery.** `evidence/mcut_battery.py` — 7 checks, 0 failures:
every one of the 2,501,389 words at the 15 reachable cells is enumerated, the
44,368 real admissible census-crown ladders (per crown 20,299 / 9,611 / 9,611 /
4,847; per jump count `J = 1..7` with 43,928 of them multi-jump) are run through
every cut index for 221,818 instances, with zero reformulation mismatches and
zero nonpositive rows; the whole-demand ground truth still hits exactly `(2,1)`
and `(4,2)`; and the constant-perturbation control fires on 44,368/44,368 words
in the same run. The battery's `J = 1` count is exactly 440 — rung 14's own
figure, reproduced through a third code path.

## Rung 16 — the adjacent-cut transfer, the quotient parity wall, and `J >= 91` (candidate proof)

Rung 15's m-cut family is not a set of independent rows. Consecutive cuts are
joined by an exact integer identity at the full modulus, and that identity kills
the forced-unit-quotient instrument outright while buying one more jump.

### (a) The transfer identity

Fix a census crown `(a,b,ell)` (rung 14(c)), `L = K - ell`, sentinels `j_0 = 0`
and `j_{J+1} = L`. For every `0 <= m < J`, **exactly as integers**,

\[
 2^{j_{m+2}-j_{m+1}} R_{m+1} - 3^{j_{m+1}-j_m} R_m = b\,\delta_{m+1}\,\Delta.
 \tag{T}
\]

*Proof.* Multiply rung 15(a)'s `R_m` by `3^{j_{m+1}-j_m}` and `R_{m+1}` by
`2^{j_{m+2}-j_{m+1}}`. Term by term the two agree: the constant term is
`a 2^{A-j_{m+1}} 3^{j_{m+1}}`, the `(1+D)` term is
`-b(1+D) 2^{L-j_{m+1}} 3^{ell+j_{m+1}}`, the reduced block `k <= m` is
`b delta_k 2^{A+j_k-j_{m+1}} 3^{j_{m+1}-j_k}`, and the unreduced block
`k >= m+2` is `b delta_k 2^{j_k-j_{m+1}} 3^{K+j_{m+1}-j_k}`. The single
disagreement is the pivot `k = m+1`, unreduced (`b delta_{m+1} 3^K`) on the
current row and reduced (`b delta_{m+1} 2^A`) on the next. Their difference is
`b delta_{m+1}(2^A - 3^K)`. □

On a corner closure `R_m = x_m Delta` with `x_m` a positive integer, so dividing
by the **oriented** `Delta > 0`,

\[
 2^{g} x_{m+1} = 3^{h} x_m + b\,\delta_{m+1},
 \qquad g = j_{m+2}-j_{m+1},\; h = j_{m+1}-j_m.
 \tag{Q}
\]

### (b) The parity wall: no internal cut has quotient one

Every gap is positive (`g >= 1`, including the terminal `L - j_J`) and every
crown coefficient `b in {2,8,4,16}` is even, so reducing `(Q)` modulo two gives

\[
 2 \mid x_m \qquad (0 \le m < J).
 \tag{E}
\]

With `x_m > 0` (rung 15(b)) this forces `x_m >= 2`: **no internal cut satisfies
`R_m = Delta`.** Only the terminal cut `m = J` can carry quotient one. In
particular two consecutive forced unit equations would need
`2^{g} = 3^{h} + b delta_{m+1}`, even on the left and odd on the right.

The named instrument "obtain extra rigidity by forcing one or more internal
rung-15 quotients to equal one" — rung 15's Frontier candidate (1) — is
therefore **dead as a class**, with an exact obstruction rather than a soft
failure. The wall does **not** cover the full recursion `(Q)` with `x_m >= 2`.

The one escape `(E)` leaves — the terminal cut, which `(T)` does not reach — is
closed to a point by (e) below: with `x_J = 1` the telescope window forces
`j_J` into an interval of length `log2(1 + b 2^theta B(C)/z_0)/lambda`, which is
`0.7183 / 0.4497 / 0.0011 / 0.0977` at the smallest admissible `z_0` — **below 1
on every crown**. So a terminal unit quotient pins `j_J` to at most one integer,
determined by the first cut `(j_1, x_0)`.

### (c) The quotient valuation

Writing `t = v_2(b delta_{m+1})`, the left side of `(Q)` is divisible by `2^g`
and `3^h` is a unit modulo every power of two, so

\[
 v_2(x_m) \ge \min(g, t), \quad\text{with equality } v_2(x_m) = t \text{ when } g > t.
 \tag{V}
\]

For an actual closure the heights are rung 13(b)'s
`delta_k = 2^{e_{j_k}} - 2^{e_{j_k-1}}` with `(e_i)` the nondecreasing excess
staircase, so `v_2(delta_k) = e_{j_k-1}` exactly, and after `k-1` strict rises
`e_{j_k-1} >= k-1`. Hence with `v = v_2(b)`,

\[
 t_m := v + m \le v_2(b\,\delta_{m+1}).
 \tag{V'}
\]

(For the fourth crown this uses rung 13(c)'s reading that its short arc is the
single site `2beta` and carries no jump, so the crown has one excess staircase.)

### (d) The jump floor improves to `J >= 91` on all four crowns

Write `Q = 2^A/Delta`, `C = a + b 2^theta B(C)`, `c = log2(CQ)`,
`lambda = log2 3`. Rung 15(c)/(d) is exactly `x_m < 2^{eps_m}` with
`eps_m = c + lambda j_m - j_{m+1}`, and the terminal bound is
`j_J > (L - c)/lambda`.

Fix rational upper endpoints `lam_hi >= lambda`, `c_hi >= c` and set

\[
 N_0 = 0, \qquad N_{m+1} = \lceil \mathrm{lam\_hi}\,N_m + c\_hi - t_m\rceil - 1.
\]

Suppose `j_m <= N_m`. If `g > t_m` then `(V)`+`(V')` give `x_m >= 2^{t_m}`,
which with the size bound gives `j_{m+1} < lambda j_m + c - t_m`, hence
`j_{m+1} <= N_{m+1}`. If `g <= t_m` then `x_m >= 2^{g}`, hence
`g < eps_m`, i.e. `j_{m+2} < lambda j_m + c`, and the bridge
`N_{m+2} >= ceil(lam_hi N_m + c_hi) - 1` (certified for every `m < 90`) gives
`j_{m+2} <= N_{m+2}`. Starting from `j_0 = 0 = N_0`, each step advances the
index by one or two, so a `J = 90` ladder is bounded at index 90 or at the
sentinel 91. Both are contradicted:

| crown | terminal floor | `N_90` | `N_91` | `L` |
| --- | ---: | ---: | ---: | ---: |
| `beta` | `129739485180145375341` | `125686738157043280483` | `199208766816872478576` | `205632218873398596255` |
| `00` | `129739485180145375339` | `124623474384229269726` | `197523533608586972809` | `205632218873398596254` |
| `10` | `129739485180145375340` | `123878734428828631194` | `196343148706488214437` | `205632218873398596254` |
| `fourth` | `129739485180145375338` | `124617646374161948353` | `197514296431176443052` | `205632218873398596253` |

So `J = 90` is impossible, and with rung 15(d)'s `J >= 90`:

> **Every corner-window closure has `J >= 91`, on every census crown.**

The exact size ledger independently needs `5 / 0 / 3 / 0` forced internal cuts
at `J = 90` (monotone dynamic program over `U(j) = ceil(lambda j + c - 1) - 1`
and `V(j) = ceil(lambda j + c) - 1`); parity alone kills the two positive rows,
and the valuation envelope kills all four. At `J = 91` every crown admits a
zero-forced, budget-admissible staircase profile (first jump 75–77, later gaps
`>= 4`), so no positive forced fraction survives one jump above the old floor.

### (e) The telescope, and what remains

Put `z_m = 2^{j_{m+1}} x_m / 3^{j_m}`. Multiplying `(Q)` by
`2^{j_{m+1}}/3^{j_{m+1}}` gives, exactly,

\[
 z_{m+1} = z_m + b\,\delta_{m+1}(2/3)^{j_{m+1}}.
 \tag{TEL}
\]

Consequences, each immediate: `z` is strictly increasing; rung 15(c)'s whole
size sandwich is the single statement `0 < z_m < CQ`; by rung 15(c)'s budget
transfer all `J+1` values lie in the window `[z_0, z_0 + b 2^theta B(C)]` with
`z_0 = 2^{j_1} x_0`; and since `x_J >= 1`,

\[
 j_J \ge \bigl(L - \log_2(2^{j_1}x_0 + b\,2^{\theta}B(C))\bigr)/\lambda,
\]

a last-jump floor sharper than rung 15(d)'s by up to `46 / 46 / 42 / 46`
positions, and the first relation the filtration has between its first cut and
its last. Taking `x_J = 1` in the same window gives the terminal statement used
in (b): `(L - log2(z_0 + b 2^theta B))/lambda <= j_J <= (L - log2 z_0)/lambda`,
an interval shorter than one integer on every crown. (TEL) also explains rung
15's Frontier pre-check (ii): the m-cut rows
are **one orbit** — `z_m` is determined by `z_0`, and `z_0` by `x_0` — so the
family carries exactly one arithmetic condition and no subsystem of its rows is
independent information.

### Not claimed

Emptiness. The floor moves `90 -> 91` and no further by this route: the envelope
kills every `J <= 90` and no `J >= 91` (`N_91/floor = 1.51-1.54`), so a further
`+1` needs the envelope cut by `~34%` — about `0.6` extra bits of penalty at
every step, where the entire valuation penalty currently buys `4%` at `J = 91`.
`(V')` is tight (the unit-rise staircase `E_m = m` is budget-admissible), so
sharpening it is not the missing `34%`. What `(V)` does leave is the **odd
part**: wherever `g > t` it is an equality, `x_m = 2^{v_2(b)+E_m} u_m` with
`u_m` odd, and by (TEL) the `u_m` are one orbit. How often that equality is
guaranteed is bounded but small — the budget alone
(`t <= log2(b 2^theta B(C)) + (lambda-1) j_{m+1}`) forces `g > t` at **at least
2 of the 90 steps (1 on the fourth crown)**, by an exact rational dynamic
program; a sharper count needs a two-index program over `(j_m, j_{m+1})` that
has not been run. The odd part is the priced object; its coverage is not yet
priced.

### Fences

Oriented at `t = 0`; the only modulus read is the literal full `Delta`. No
absolute value, no magnitude estimate, no auxiliary invertible modulus, no
p-adic read of the pivot value, no normalized-kernel aggregate, no witness
search, no Baker–Davenport input. The `+1` is consumed at orientation
(`Delta = 2^A - 3^K > 0` is what makes each `R_m` a *positive* integer multiple
of `Delta`); `(T)` then shows the literal `+1` cannot occur internally. The
orientation premise is checked to FAIL at the inhabited twin `(K,A) = (7,11)`
(`Delta = -139`, signed quotients `(-6,-20)`), where genuine closures live.

### Scope and dependencies

Tier 0, author-recorded. Inherits rung 15(a)'s `R_m` and (b)/(c)/(d)'s
positivity, sharp size bound and terminal bound; rung 13(b)'s excess-staircase
heights and 13(c)'s fourth-crown arc reading; rung 13(d)/14(b)'s budgets
`B(C)` (re-derived independently on the verifying pass — all four values
reproduce, and the engine's `pb_hi` dominates `2^theta B(C)` with margins
`7.4e-5 / 7.4e-5 / 7.4e-5 / 4.6e-5`); rung 8's `Q` **on its upper side only**
(the historic lower endpoint is refuted — `evidence/q_enclosure.py` — and
every statement here is checked to use `Q` only where the upper side is the
conservative one, with the filed integers' invariance under the corrected
bracket certified in the engine's corrected-`Q` block).

**Engine.** `evidence/mcut_transfer.py` — 64 checks, 0 failures, stdlib only,
exact `Fraction`/big-integer arithmetic: the exact accounting and envelope on
all four crowns; the 15-cell analogue battery (all 2,501,389 words enumerated,
44,368 admissible crown ladders, 177,450 adjacent pairs, `(T)` exact on every
one); a deterministic nonvacuous parity population (16 small-cell ladders
genuinely satisfying `Delta | R_0`: 53 internal cuts, 53 even, 0 odd, with the
valuation law `(V)` checked at every one) and an odd-`b` control producing odd
quotients on the same code path; a corrected-`Q` invariance block (every
integer in the tables above unchanged under `evidence/q_enclosure.py`'s
bracket, with a firing sensitivity control); and five discriminating controls,
each shown to fire in the same run — translated target (`t = 10 mod 13`:
correction `-1`, odd quotient, evenness fails off the literal phase),
same-cardinality structure-blind odd-`b` family (`4/4` unit hits against `0/4`
for the real even coefficients), inhabited-twin absolute-value mutation,
coefficient mutation, and a five-bit inflation of the sharp size constant that
reverses the `J = 90` exclusion on `4/4` crowns.

## Rung 17 — the localized rise congruence is a transfer tautology, and the row-depth wall (candidate proof)

Rung 16(c)'s odd-part face does admit an exact DEAD/FORCED/DEEP classification.
It is not an instrument: its source coordinate extends canonically to every
**nonclosing** staircase in the 2-local rationals, where the congruence is
already the adjacent-cut transfer. This walls the source-faithful local
rise class, and (f)–(g) widen the wall to every rejection event read below a
computed 2-adic depth.

### (a) Indices and the universal localized recurrence

Fix a crown `(a,b,ell)`, `L = K - ell`, sentinels `j_0 = 0`, `j_{J+1} = L`. Let
`rho_k >= 1` be the excess staircase's rise at `j_k` and put

\[
 p_m=\rho_1+\cdots+\rho_m=e_{j_{m+1}-1},\qquad
 \delta_{m+1}=2^{p_m}\bigl(2^{\rho_{m+1}}-1\bigr),
\]

so `v_2(delta_{m+1}) = p_m` exactly (rung 13(b), and (V') is `p_m >= m`). For
`0 <= m < J` set `h_m = j_{m+1}-j_m`, `g_m = j_{m+2}-j_{m+1}`,
`q = odd(b)`, `v = v_2(b)`, `tau_m = v + p_m = v_2(b delta_{m+1})`. The last
transition is `m = J-1` with `g_{J-1} = L - j_J`; there is no transition at the
terminal cut `m = J`.

Since `Delta = 2^A - 3^K` is odd and nonzero, the rational

\[
 X_m := R_m/\Delta
\]

lies in `Z_{(2)}` for **every** admissible staircase, whether or not
`Delta | R_m`. Dividing rung 16(a)'s integer transfer `(T)` by `Delta` gives,
in `Z_{(2)}` and **with no closure hypothesis**,

\[
 2^{g_m}X_{m+1}=3^{h_m}X_m+b\,\delta_{m+1}. \tag{Qloc}
\]

This is the recurrence `(Q)` used on closures; `(Qloc)` already holds on all
nonclosures.

### (b) The exact trichotomy, and its collapse

Let `g_m > tau_m`. The left side of `(Qloc)` has `v_2 >= g_m` while the forcing
term has `v_2 = tau_m` exactly; unequal valuations on the right would give the
sum valuation `min(v_2(X_m), tau_m) < g_m`, so

\[
 v_2(X_m)=\tau_m .
\]

(The same argument excludes `X_m = 0`; independently `R_m > 0` by rung 15(b).)
Write `X_m = 2^{tau_m}U_m` with `U_m` a unit of `Z_{(2)}` and
`s_m = g_m - tau_m >= 1`. Then
`2^{s_m}X_{m+1} = 3^{h_m}U_m + q(2^{rho_{m+1}}-1)`, hence

\[
 2^{\rho_{m+1}}\equiv 1-3^{h_m}U_mq^{-1}\pmod{2^{s_m}}. \tag{M}
\]

Because `2^rho mod 2^s` runs over `2,4,\dots,2^{s-1}` for `rho < s` and equals
`0` for every `rho >= s`, and because `(M)` is satisfied by the **actual** rise:

- **DEAD:** never, on an actual staircase;
- **FORCED:** exactly when `rho_{m+1} < s_m`, the forced value being the
  already-present `rho_{m+1}`;
- **DEEP:** exactly when `rho_{m+1} >= s_m`.

The boundary `s_m = 1` is always DEEP. Solving `(M)` for the unit,

\[
 U_m\equiv q3^{-h_m}\bigl(1-2^{\rho_{m+1}}\bigr)\pmod{2^{s_m}}, \tag{S}
\]

the first `s_m-1` rises give distinct odd classes and all rises `>= s_m` give
the single class `q3^{-h_m}`: the sector **adds no information beyond the
staircase** — it is the truncated-rise datum itself.

With `underline_tau_m = v + m <= tau_m`: if `g_m <= underline_tau_m` the
congruence is vacuous as posed, and the formerly unresolved rows
`underline_tau_m < g_m <= tau_m` are vacuous for the same reason once `tau_m`
is read — by `(Qloc)` both terms are divisible by `2^{g_m}`. They are "neither"
only for the coarse lower envelope, not a third arithmetic branch.

### (c) The exact odd-part update

Write `X_m = 2^{w_m}U_m` with `U_m` a 2-local unit (`w_m` for the valuation, to
keep `r_m` free for the least residue in (e)), and

\[
 N_m=3^{h_m}2^{w_m}U_m+2^{\tau_m}q\bigl(2^{\rho_{m+1}}-1\bigr),\qquad
 d_m=v_2(N_m),
\]

so `w_{m+1} = d_m - g_m` and `U_{m+1} = N_m/2^{d_m}`. Explicitly: if
`w_m < tau_m` then `d_m = w_m >= g_m`, `w_{m+1} = w_m - g_m` and
`U_{m+1} = 3^{h}U_m + 2^{tau_m-w_m}q(2^{rho}-1)`; if `w_m > tau_m` then
`d_m = tau_m >= g_m`, `w_{m+1} = tau_m - g_m` and
`U_{m+1} = 2^{w_m-tau_m}3^{h}U_m + q(2^{rho}-1)`; if `w_m = tau_m`, with
`eta = v_2(3^hU_m+q(2^{rho}-1))`, then `w_{m+1} = tau_m + eta - g_m` and
`U_{m+1} = (3^hU_m+q(2^{rho}-1))/2^{eta}`. The equality branch is the last row
with `eta >= g_m - tau_m`, which is precisely `(M)`: the update chains the
transfer identity and adds no closure test.

The prospective reading fares no better. With `G = sum_m g_m = L - j_1`,
`H = sum_m h_m = j_J`, `c_m = b delta_{m+1}`, composition gives

\[
 2^Gx_J=3^Hx_0+\sum_{m=0}^{J-1}c_m3^{\sum_{r>m}h_r}2^{\sum_{r<m}g_r}. \tag{CY}
\]

`3^H` is invertible mod `2^G`, so `(CY)` selects exactly one residue class of
integer starts mod `2^G`; reducing mod `2^{g_0}` (every later term carries
`2^{g_0}`) recovers the first division, and dividing through gives the same
statement for the shifted profile, so induction shows every positive member
threads **all** intermediate divisions, with all quotients positive. Hence
every jump profile carries infinitely many positive integer recurrence orbits,
and the local trichotomy merely reads that one cylinder cut by cut. Only a
further proof that the cylinder misses a prescribed Archimedean range could add
content — the original completion pinch, not rise-phase rigidity.

### (d) The exact budget/depth consequence, and why it adds nothing

Let `D_set` be the DEEP equality cuts. Rung 15(c)'s transferred budget
`sum_k delta_k (2/3)^{j_k} <= P_C` carries the **certified rational upper
endpoints** (upper bounds on `2^theta B(C)`, not exact values of it)

| crown | `P_C` |
| --- | ---: |
| `{beta}` | `24027/10000` |
| `{0,beta}(0,0)` | `12777/10000` |
| `{0,beta}(1,0)` | `1527/10000` |
| fourth | `4530/10000` |

Since `rho_{m+1} >= s_m` on `D_set`, and `delta_{m+1}` sits in the budget sum
under `k = m+1` with weight `(2/3)^{j_{m+1}}`,

\[
 \sum_{m\in D_{\mathrm{set}}}2^{p_m}\bigl(2^{s_m}-1\bigr)(2/3)^{j_{m+1}}
 \;\le\;\sum_k\delta_k(2/3)^{j_k}\;\le\;P_C, \tag{B1}
\]

and, using `2^s - 1 >= s`,
`sum_{m in D_set} 2^{p_m}s_m(2/3)^{j_{m+1}} <= P_C`  (B2). This is the exact
Archimedean depth pricing, but it is inherited shape data: by (b),
`m in D_set` means exactly `rho_{m+1} >= s_m`, so `(B1)` merely replaces the
already-given `delta_{m+1}` by an evident lower bound. It carries no phase and
no closure divisibility.

### (e) The wall and its exact scope

Call a separator **source-faithful local rise** if its cut state is
`X_m = R_m/Delta` (or its 2-local unit/sector), its rejection event is failure
of `(M)`, and its other consequence is only the DEEP pricing of (d). Parts
(a)–(d) prove:

> Every source-faithful local rise separator accepts every admissible
> staircase, closing or nonclosing. Hence no separator in this class
> distinguishes the corner closure demand.

Requiring `X_m in Z` is not an escape: by rung 15(a), `X_m in Z` is exactly the
closure divisibility `Delta | R_m` the instrument was meant to infer. Nor are
floor quotients: with `R_m = Q_m Delta + r_m`, `0 <= r_m < Delta`,

\[
 2^{g}Q_{m+1}-3^{h}Q_m-b\delta_{m+1}
 =\frac{3^{h}r_m-2^{g}r_{m+1}}{\Delta}, \tag{C}
\]

so any apparent DEAD verdict obtained by discarding the right side is paid for
by reading the target displacement, which is barred.

### (f) The row-depth ledger (candidate proof)

The collapse in (b) has an exact cause, visible term by term in rung 15(a)'s
row. Fix a cut `m` and put `s = j_{m+1}`. Of the four groups of terms of `R_m`,
every one except the `k = m+1` term carries `2^{g_m}`:

| term | its 2-power | why `>= g_m` |
| --- | --- | --- |
| constant `a2^{A-s}3^{j_m}` | `A-s` | `j_{m+2} <= L < A` |
| global `b(1+D)2^{L-s}3^{ell+j_m}` | `L-s` | `L-s = g_m+g_{m+1}+\cdots` |
| reduced block `k <= m` | `A+j_k-s` | `>= A-s` |
| unreduced block `k >= m+2` | `j_k-s` | `>= j_{m+2}-j_{m+1}=g_m` |
| **next-rise term `k = m+1`** | `0` | — |

Hence, for every admissible staircase,

\[
 R_m\equiv b\,\delta_{m+1}3^{K-h_m}\pmod{2^{g_m}}. \tag{DL0}
\]

`(DL0)` alone re-proves (b): dividing by `2^{tau_m}` gives
`v_2(R_m)=tau_m` on the equality branch, and since
`Delta \equiv -3^K \pmod{2^{s_m}}` (as `s_m <= g_m <= L < A`) it returns `(M)`
with no reference to `(T)`.

The congruence is never tight at `2^{g_m}`, for two structural reasons: every
census `b` is even, and `D = sum_k delta_k` is **odd** (`delta_1` is odd
because `p_0 = 0`; every later `delta_k` is even), so `1+D` is even. Taking the
exact valuation of each non-next-rise term — `A-j_{m+1}` for the constant term
(`a` odd), `v+v_2(1+D)+(L-j_{m+1})` for the global term,
`v+p_{k-1}+(A+j_k-j_{m+1})` for the reduced block, which always exceeds the
constant term's, and `v+p_{k-1}+(j_k-j_{m+1})` for the unreduced block, least at
`k = m+2` — **no** non-next-rise content appears below

\[
 d^*_m=\min\bigl(v+p_{m+1}+g_m,\;\; v+v_2(1+D)+(L-j_{m+1}),\;\; A-j_{m+1}\bigr)
 \;>\;g_m ,
\]

so `R_m \equiv b delta_{m+1}3^{K-h_m} \pmod{2^{d^*_m}}`. (The bound is one-sided
by construction: accidental cancellation among the omitted terms can push the
first informative bit deeper still, which only widens the wall. Generically it
is attained — in a 777,636-cut sweep the congruence fails one bit past `d^*_m`
at 726,867 cuts. At `m = J-1` the unreduced block above `k = m+1` is empty, so
the first entry of the min is absent there; dropping an entry of a min only
raises the true first-informative depth, so the displayed `d^*_m` remains a
valid one-sided bound at that boundary too.) The depth of `R_m` is
thus a clock reading the ladder in a fixed order: **the next rise alone** below
`d^*_m`; then the later jumps `delta_k` in order, at `j_k - j_{m+1}`; then the
**global height** `(1+D)` at `L - j_{m+1}`; then the reduced block and the
constant term — the past — at `A - j_{m+1}`.

### (g) The depth-bounded wall (candidate proof)

Since `v >= 1`, `p_{m+1} >= 1`, `v_2(1+D) >= 1` and
`g_m <= L-j_{m+1} <= A-j_{m+1}-1`, every entry of `d^*_m` is at least
`g_m + 1`, giving the uniform statement

\[
 R_m\equiv b\,\delta_{m+1}3^{K-h_m}\pmod{2^{g_m+1}}\quad\text{at every cut},
 \tag{W}
\]

whose right side depends only on the four-number local tuple

\[
 \bigl(b,\;K,\;h_m,\;\delta_{m+1}\bigr) ,
\]

and note what is absent from it: the absolute positions `j_m, j_{m+1}` enter
only through their difference `h_m`, and nothing beyond the next height appears
at all. Therefore:

> **(W')** Every separator whose rejection event is a congruence on the source
> row — equivalently on `X_m`, since `Delta` is a 2-adic unit — modulo `2^d`
> with `d <= g_m+1` factors through `(b, K, h_m, delta_{m+1})`. It is a per-cut
> local shape test, which the door's content-blindness fence bars, and it cannot
> separate closure from nonclosure.

The tuple is sufficient, and the read is in fact coarser still: `3` has
multiplicative order `ord_{2^d}(3) = 2^{d-2}` modulo `2^d` for `d >= 3`
(order `1` at `d = 1`, `2` at `d = 2`), so `3^{K-h_m}` mod `2^d` depends on
the exponent only through `(K - h_m) mod ord_{2^d}(3)` — at the deepest
admissible read `d = g_m + 1`, through `(K - h_m) mod 2^{g_m - 1}` for
`g_m >= 2` and mod `2` at `g_m = 1`. So a depth-bounded read sees
`b`, the next height `delta_{m+1}`, and the gap `h_m` only modulo a power of two
set by the gap `g_m` itself. Nothing else about the ladder, and nothing about
`A` beyond what `K` carries, reaches it.

The instrument walled in (e) reads at depth `s_m = g_m - tau_m <= g_m`, so
(a)–(e) are the `d = s_m` corner of `(W')`. The concrete form is an exhibit:
pairs consisting of one ladder with `Delta | R_m` and one with
`Delta \nmid R_m`, at the same cell and sharing a cut's local tuple, are
congruent mod `2^{g_m+1}` while the full modulus separates them at once. For
instance at `(A,K) = (6,4)`, `Delta = -17`, crown `{beta}`, `m = 0`, depth
`2^2`: `pos = (1,2)`, `rises = (2,2)` gives `R_0 = 306 = -18 Delta`, while
`rises = (2,1)` gives `R_0 = 210 \equiv -11 \pmod{Delta}`; the difference `96`
has `v_2 = 5`.

### Sign-site, fences, and analogue calibration

The `+1` is encoded in the oriented determinant and the crown forcing term, but
the sign-bearing factor `Delta` cancels from this comparison when `(T)` is
divided by `Delta`, and the surviving odd factor `q` only permutes the sector
classes in `(S)`. `(Qloc)` holds for both signs of `Delta`: **the class is
sign-blind, which is the obstruction, not a sign-bearing proof.** At the
inhabited twin `(K,A) = (7,11)` the signed rows give quotients `(-6,-20)` and a
FORCED rise `rho = 1`; replacing `Delta = -139` by `|Delta|` flips both the
transfer and the phase verdict. The twin is consumed there and never at the
corner, where the twin is empty by the sign of `Delta`.

No pivot value modulo a proper 2-power or 3-power is decoded, and no auxiliary
invertible modulus is read — the coordinate is the source row at the literal
full `Delta`; `(f)`/`(g)` read the depth of that **row**, not of a pivot value.
No magnitude cancellation, normalized-kernel aggregate, witness search, or
Baker–Davenport input occurs. The floor-quotient escape is excluded by `(C)`.

**Engines.** Two independent code paths, stdlib only, exact `Fraction`/big
integers, both bare-run from this directory with outputs in the gitignored
`evidence/output/`, terminal `status=pass`.

1. `evidence/mersenne_rigidity.py` — 17 checks, 0 failures: all 2,501,389
   words at the 15 reachable analogue cells, all 44,368 admissible crown
   ladders, all 177,450 adjacent cuts classified — 30,767 equality cuts
   splitting 14,563 FORCED / 16,204 DEEP with **zero DEAD**, 144,948
   certified-vacuous and 1,735 neither rows all carrying `v_2(X_m) >= g_m`,
   and a positive integer recurrence cylinder for every one of the 44,368
   profiles. `cuts + ladders = 221,818` reproduces rung 16's filed
   `mcut_transfer.py` instance count. Ground truth still hits exactly
   `(A,K) = (2,1),(4,2)`. The budget check asserts, per crown, that the
   `P_C` endpoints dominate rung 15(c)'s exact filed `B(C)` plus its
   `10^{-21}` transfer pad (margins `1/10000, 1/10000, 1/10000, 1/20000`).
   Seven controls each silent on the real input and firing on a
   perturbation in the same run: planted rise, structure-blind
   same-bit-length odd factor, signed-to-absolute twin, translated target
   (`t = 10 mod 13`, correction `-1`), budget depth, 2-local phase shift
   (FORCED → DEAD, so the zero-DEAD sentinel demonstrably can fail), and
   the neighbouring integer-cylinder class.
2. `evidence/mersenne_rigidity_audit.py` — the independent audit path,
   33 checks, 0 failures, on a fresh implementation of rung 15(a)'s row
   (1-indexed, a deliberately different code shape): the sweep over a
   **strictly larger** family — 81 cells including negative-`Delta` twins
   (39,612 instances) and corner-like ratios `(1000,630)`, `(1001,631)`,
   `(4001,2524)` — with `(T)`, `(Qloc)`, the valuation lemma and `(M)`
   holding at all 126,168 cuts and zero DEAD over 48,603 equality cuts;
   the row-depth ledger `(DL0+)` at 777,636 cuts with `d^*` attained at
   726,867 of them and the trichotomy's reading depth never reaching
   `d^*`; `(W)` at 1,293,432 cuts; 400 blind integral/non-integral pairs,
   all separated at the full modulus; an integral population of 20
   ladders over 5 cells whose 11 nonvacuous equality cuts (8 DEEP,
   3 FORCED) are all accepted with the identity holding — one of which is
   the certified genuine twin closure `(-6,-20)`; the order-coarsening
   identity with its wrong-class control; and the rung 15(a) iff stress:
   zero integral rows among all 44,368 nonclosing crown ladders (221,818
   rows), with a 200/200 planted-divisible control. Five further
   perturbation controls on its own code path (unit-phase shift to DEAD,
   twin `|Delta|` mutation, floor-quotient correction `(C) = -1`, the
   `(CY)` cylinder with neighbour-class failure, budget-endpoint
   domination).

**Analogue calibration, honestly.** All 44,368 analogue crown ladders are
**nonclosing**, so the zero-DEAD result there is the wall rather than
discrimination; the two true-cycle cells `(2,1)`/`(4,2)` have no applicable
crown-jump sites (`Delta = 1`; `gcd(4,2) = 2`), so their consistency check is
explicitly **vacuous**. The nonvacuous genuine-closure check is the inhabited
twin, extended by the audit engine's integral population (whose nineteen
non-twin members satisfy `Delta | R_m` at every cut but are not certified
carry words).

### Scope and dependencies

Tier 0, author-recorded candidate proof. Inherits rung 15(a)'s `R_m` and (b)'s
positivity, rung 16(a)'s exact integer transfer, rung 13(b)'s staircase
heights, and rung 15(c)'s four rational budget upper endpoints. It consumes the
closure hypothesis nowhere except to explain why the integrality escape is
circular. It walls the named source-faithful local rise class and, by (g),
every rejection event at 2-adic row depth `<= g_m + 1`. It does **not** wall a
noncircular integrality certificate for `R_m/Delta`, a read at depth
`>= d^*_m`, a global observable not factoring through `(Qloc)`, or an
Archimedean theorem that the `(CY)` cylinder misses the admissible size range.
No emptiness and no L526 consequence is claimed.

## Frontier

Rungs 14–16 close the base of the ladder filtration. The four vertex rows are
dead, the one-jump stratum is dead on all four crowns, every surviving ladder
satisfies the m-cut recursion (REC) and the quotient recurrence (Q), and every
internal quotient is even (rung 16(b)). The demand that remains is exactly:

> a census crown, a ladder with `J >= 91` jumps, first jump in the
> `K`-independent window `[horizon, 79]`, last jump past `0.6309 K`,
> `j_(m+1) < 74 + j_m log_2 3 + O(1)` at every step, and `2 | x_m` at every
> internal cut.

**The forced-`x_m = 1` candidate — formerly priced here as candidate (1) — is
DEAD.** Consecutive m-cuts obey the exact oriented transfer `(T)` (rung 16(a));
since all four crown coefficients `b = 2/8/4/16` are even, reduction modulo two
forces `2 | x_m` for every internal cut. Hence no internal equation
`R_m = Delta` can occur; only the terminal cut can carry quotient one, and the
telescope window pins that case to at most one `j_J` (rung 16(b)/(e)). The
forced-strip accounting confirms the collapse quantitatively: at `J = 90` the
exact size ledger needs `5/0/3/0` forced internal cuts on crowns
`beta/00/10/fourth` — parity kills the positive-count rows, and the valuation
envelope kills all four, giving `J >= 91` (rung 16(d)). Already at `J = 91`,
all four crowns admit zero-unit-forced-cut staircase profiles inside the
position-weighted budgets: no positive unit-forced fraction survives one jump
above the old floor. The wall covers only instruments whose added rigidity is
one or more internal unit quotients; it does not wall the full quotient
recurrence.

**The odd-part rise-phase candidate — ranked object 1's rejection event — is
DEAD.** Rung 17 proves the congruence holds identically off closures, so no
member of the source-faithful local rise class rejects any staircase; 17(g)
widens this to all row reads below depth `g_m + 1`. The wall does **not**
cover the full quotient recurrence, a noncircular integrality certificate
for `R_m/Delta`, deeper row reads, or a global observable outside `(Qloc)`.

**Re-priced objects, in order:**

1. **The quotient-valuation recurrence (the surviving face), with its
   odd-part rise congruence now WALLED.** `(Q)` gives
   `v2(x_m) >= min(g, v2(b delta_(m+1)))`, with equality when
   `g > v2(b delta_(m+1))` (rung 16(c)); the one-or-two-step Archimedean
   envelope is SPENT: it kills every `J <= 90` and no `J >= 91` (a further
   `+1` needs it cut ~34% while `(V')` is tight — do not buy "a sharper
   `E_m`"). Wherever `g > t` the valuation is exact,
   `x_m = 2^(v2(b)+E_m) u_m` with `u_m` odd, and by (TEL) the `u_m` are one
   orbit determined by `x_0` — that full-modulus orbit coupling survives.
   **The odd-part rise congruence itself is dead as a class** (rung 17): it
   is an identity of the localized transfer on every staircase, closing or
   not, so its DEAD branch is empty; and rung 17(g) extends the wall to
   every congruence read on the source row at 2-adic depth `<= g_m + 1` —
   such a read factors through the local tuple `(b, K, h_m, delta_(m+1))`
   (positions enter only through `h_m`, and `h_m` only modulo
   `ord_(2^(g_m+1))(3)`, i.e. `2^(g_m-1)` for `g_m >= 2`) and is
   content-blind. What is priced next on this face is therefore a read at
   depth `>= d*_m`, where by rung 17(f) the row first learns something
   other than its next rise: either the following jump `delta_(m+2)` (at
   `v + p_(m+1) + g_m`) or the **global height** `(1+D)` (at
   `v + v2(1+D) + L - j_(m+1)`). The second is the only non-local layer,
   and rung 15(c)'s budget constrains the same object — that coupling is
   unposed and unpriced. Any instrument here remains a full-modulus
   quotient read — not a pivot-depth read and not a normalized aggregate;
   it must exploit structure in the residues, never their scarcity (the
   vacuity trap and the no-witness-search fence bind), and the
   displacement-tautology fence kills the floor-quotient route by rung
   17's `(C)`.

   **Exact local odd-part form (candidate proof).** At a cut where
   `g > t = v2(b delta_(m+1))` (this `t` is the display above's
   `v2(b) + E_m`), write `x_m = 2^t u_m` and `b delta_(m+1) = 2^t w_m`
   with `u_m, w_m` odd. Dividing (Q) by `2^t` gives

   \[
    x_{m+1}=\frac{3^h u_m+w_m}{2^{g-t}},\qquad
    3^h u_m\equiv-w_m\pmod{2^{g-t}}.
   \]

   The size bound `x_m < 2^(eps_m)` also gives `1 <= u_m < 2^(eps_m-t)`, so
   the exact range-to-modulus ratio is `2^(eps_m-g)`. Equivalently
   `eps_m - g = c + lambda j_m - j_(m+2)`, so the ratio falls below 1
   exactly on rows with `j_(m+2) > lambda j_m + c`; on rung 16(d)'s
   complementary branch `g <= t_m` the page already proves
   `j_(m+2) < lambda j_m + c`, and the rows with `t_m < g <= t` are in
   neither branch. This is the local integrality form of the odd-part
   orbit; no uniform uniqueness or density consequence is claimed. The
   derivation is one line from (Q). Rung 17's localization to `Z_{(2)}`
   removes the integrality requirement, and the same 15 cells and 44,368
   ladders then furnish 30,767 classified equality-branch cuts. The branch
   is no longer thinly populated, and the verdict it returns is rung 17's
   wall: the congruence is an identity on every staircase, so this face
   carries no rejection event. It remains tier-0 candidate-proof ground.
2. **`x`-localizations times the corrected jump floors.** Rung 13(f)'s crown
   intervals now compose with `J >= 91` on every crown.
3. **The bounded first pair `(j_1, delta_1)`.** It now carries the exact
   extra facts `2 | x_0` and the first quotient-transfer row, plus (TEL)'s
   first↔last coupling (`z_J >= z_0` relates `j_J` to `(j_1, x_0)`). Any
   instrument must price the quotient without re-reading target displacement
   (the displacement-tautology fence remains live).

**Sign and scope of the wall.** The argument is oriented at `Delta > 0`; the
positive quotients are where the map's `+1` is consumed. At the inhabited twin
`Delta = -139`, signed quotients are negative and the absolute-value mutation
fails the transfer control. Evidence: rung 16's `evidence/mcut_transfer.py`
(the analogue battery and the translated-target, structure-blind, twin, and
coefficient-mutation controls all live there).

**Corollary (verified, `evidence/sliver_collapse.py`, 8 checks, 0 failures).**
Rung 13(e) confines the bottom-of-window stratum (`x <= Y = t_0 + 233,899`)
to the baseline word plus crown-`{beta}` ladders with `j_1 >= 94`. The
baseline word is dead by rung 14(a); for the ladders, rung 15's ceiling for
crown `{beta}` is `j_1 <= 76` (the collapsed bottom-stratum budget tightens
it to `75`), contradicting the floor. So **the bottom 233,899 integers of
the demand window carry no corner-window closure** — a composition of rungs
13(e), 14(a) and 15: the demand window shrinks from `(t_0, X*]` to
`(Y, X*]`. (There is no sub-`T` integer stratum at all: `floor(T) = t_0`
exactly, so `(t_0, T]` is integer-free — `evidence/q_enclosure.py`; an
earlier reading of this corollary as removing "integers below `floor(T)`"
rode the refuted rung-8 enclosure.)

The vertex rows are no longer open base points: rung 13(g)'s annotations are
resolved by rungs 14(a)-(b).

## Open items: verification and kernel handoff

These are verification obligations, not additional mathematical conclusions.

1. **Corrected four-crown census (rung 12): fresh-context verification.** A
   commissioned verifier should reconstruct the one-/two-/three-run screen in
   both orientations from the statement, reproduce the exact short-arc prices
   and the `(12,7)`/`(16,9)` brute-force ground truth, and preserve a runnable
   independent leg under `evidence/verify/`. Until that pass lands, the rung
   remains tier 0.
2. **Kernel-target candidates.** The rung-16 package (T/Q/E/V/TEL and the
   rational endpoint computation proving `J >= 91`) and
   `evidence/q_enclosure.py`'s exact interval certificate are candidates for a
   statement-faithful Lean split. Under the standing verification policy,
   material that reaches the two-independent-cycle ceiling routes to kernel
   verification rather than a third adversarial audit. No tier movement or
   kernel warrant is asserted here.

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

`evidence/t0_side_check.py` (rung 8, the corridor floor's side) — decides
`t_0(1 - nu) - 1` NEGATIVE at certified depth by exact-`Fraction` series
enclosures (atanh series for `ln 2` and `ln(3/2)`, a three-term exponential
bound) and confirms the corridor-floor bracket `2 - 1e-22 < floor < 2`;
its verdicts are asserts, so it prints decided lines and `status=pass` with
no `[PASS]` lines. Display caveat: its printed `2^A/Delta in [...]` line
renders exact endpoints through float64 — at magnitude `~1.1e22` the double
spacing is `~2.1e6`, so the printed digits `...491200` are one-ULP rounding
noise that happens to coincide with the refuted historic pin; the exact
value is `evidence/q_enclosure.py`'s
`floor(2^A/Delta) = 11235001691093021257302`.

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

`evidence/corner_arc_floor.py` (rung 11) — 26 checks: the slope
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

`evidence/arc_ladder.py` (rung 13) — 31 checks as listed at the rung.

`evidence/vertex_and_one_jump.py` (rung 14) — 25 checks: exact-Fraction
re-certification of `Delta > 2^(A-74)`; 2,501,389 words at all 15 reachable
analogue cells with the whole demand hitting exactly `(2,1)` and `(4,2)`;
440 one-jump rows at the 7 non-degenerate empties with direct/raw/head/tail
agreement (87 fourth-crown); Decimal-60 budget and horizon; every mandated
control flipping in the same run. `evidence/vertex_and_one_jump_audit.py` —
the independent second code path (6 checks: 560 arbitrary-height algebra
rows, split-boundary probes, coefficient mutation firing 125 times).

`evidence/mcut_recursion.py` (rung 15) — 12 checks: every `R_m` an exact
reformulation and strictly positive over 7,520 instances; the ends
reproducing rung 14's `Q`/`H`; the corner ceilings/floors in exact
arithmetic; the not-padded control (the sandwich genuinely fails AT the
ceiling, 4/4) and the kill-above-ceiling proxy (8/8).
`evidence/mcut_recursion_audit.py` — the independent second path (14
checks: legality-asserted `R_m`, adversarial heights to `2^200 - 1`,
`log_2 3` by direct big-integer power comparison, `J >= 90` under the
sharp (REC) constant, the slack-display defect pinned).
`evidence/mcut_battery.py` — the analogue battery (7 checks: all 44,368
real admissible census-crown ladders at every cut, 221,818 instances,
zero mismatches/nonpositives).

`evidence/sliver_collapse.py` (Frontier corollary) — 8 checks: the
floor-vs-ceiling contradiction, the baseline's rung-14(a) exponent
sandwich, and the removal of the window's bottom 233,899 integers.
`evidence/q_enclosure.py` — the exact-`Fraction` fourth-route interval
certificate for `2^A/Delta` (7 checks: `floor(T) = t_0`; the historic pin
and the historic `delta*` digits excluded; firing sensitivity control).

`evidence/mcut_transfer.py` (rung 16) — 64 checks in five blocks: the exact
corner accounting (per crown, the `J = 90` forced-transition minimum, its DP
endpoint, and an all-internal-cuts-unforced `J = 91` profile with gaps `>= 4`
inside the weighted budget), the analogue-cell battery, six verdict-flipping
controls (translated target, structure-blind coefficient family, inhabited
twin under sign mutation, RHS coefficient mutation, sharp-constant inflation,
odd-`b` parity), the nonvacuous `(E)`/`(V)` population count, and the
corrected-`Q` invariance of every rung-16 integer under the rung-8 repair.

Expected terminal lines of every engine (all run bare from this directory;
outputs land in the gitignored `output/`):

```
failures=0
status=pass
```
