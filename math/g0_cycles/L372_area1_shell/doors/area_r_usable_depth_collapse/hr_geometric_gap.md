---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/hr_geometric_gap
title: The HR clause as a geometric-gap demand on large continued-fraction digits
desc: |
  Bar item 4's heavy-run clause, reduced twice. Depth-free: (G) is monotone in
  the depth, so q_j > 2^(j-2) alone gives HR(j) for ANY position of the large
  digits, and the exact form is the deficit inequality r_j > j + 1 - log_2 q_j
  -- so the residue is a ladder-GROWTH demand (above one bit per index; the
  all-1 floor is 0.6942, the measured value 1.60-1.68, Levy's a.e. value
  1.7118), not a run-length demand, and the corpus's run-length sentence states
  one horn of a disjunction. Ladder-free: because q_j >= F_(j+1) for every continued
  fraction, HR(j) holds whenever F_(j+1) > 2^(t+2), so HR can fail only if the
  continued fraction of log_2 3 has no digit >= 3 in the window
  (j/c_phi + 2.694, j-1] -- equivalently only if the positions n_k of the
  digits >= 3 violate n_(k+1) < c_phi*n_k - c_phi(2+log2 phi) (the constant
  = 8.8117, certified bracket (8.8116, 8.8119)), with the exact constant
  c_phi = 1/log_2(2/phi) = 3.27055945... The constant is SHARP: the completion
  1^(h-1) 3 1^inf kills HR at j/h -> c_phi. The companion facts: the exact
  dyadic threshold for {1,2}-runs is strictly above average digit 3/2 (at
  average exactly 3/2 no arrangement survives), and the (W) allowance at a
  depth is EXPONENTIAL in the index while the (G) allowance is LINEAR -- which
  is why the 2-bar wall family dies through (W) and never through (G).
  Checker: evidence/depth_free/hr_geometric_gap.py.
tags: []
sources: []
created: 2026-07-30T20:00:00Z
updated: 2026-07-30T20:00:00Z
---

# The HR clause as a geometric-gap demand on large continued-fraction digits

**Standing:** author-recorded, tier 0. Results (A), (A'), (A''), (B), (C), (D)
and the characterization in (G2) are proved here from the definitions and cited
rows only; results (E), (F) and every count in (G2) are exact finite
computations, labelled as such. Nothing below is independently verified.

Throughout, `alpha = log_2 3` with convergents `p_i/q_i`, `D_i = 2^(p_i) - 3^(q_i)`,
and the selector predicates are the ones fixed in
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]:

\[
 N_r=2(p_{r+1}-p_r)-b-23=p_{r+1}-3p_r-21,\qquad b=p_{r+1}+p_r-2,
\]
\[
 W(r,j):\ N_r\ge0\ \wedge\ 2^{N_r}q_{r+1}^4>\bigl(q_j(q_j+q_{j+1})9^{j-r-2}\bigr)^4,
 \qquad
 G(r,j):\ q_j>2^{\,j-r+1}.
\]

For a level `j >= 8` let `r_j = max{r : 3 <= r <= j-2, N_r >= 0}`, and put
`h = r_j + 1`, `t = j - h`. Clause **HR(j)** is `G(r_j, j)` (the heavy-run
clause of the demand set: (G) at the last active depth, which by monotonicity
of (G) in `r` is the easiest depth to satisfy it).

Write `F_1 = F_2 = 1` for the Fibonacci numbers, `phi = (1+sqrt 5)/2`, and

\[
 c_\varphi=\frac1{\log_2(2/\varphi)}=3.27055945395966379797\ldots,
 \qquad
 \frac1{c_\varphi}=1-\log_2\varphi=0.305758\ldots
\]

## (A) HR is exactly a dyadic condition on the level denominator

`2^(j-r_j+1) = 2^(t+2)`, so

\[
 HR(j)\iff q_j>2^{t+2}. \tag{A}
\]

Verified against the raw `(G)` predicate at every one of the 110 levels
`8 <= j <= 117`.

## (A') The exact deficit form, and the depth-free reduction

`(G)` is monotone in `r`, and the *hardest* admissible depth is the smallest,
`r = 3`. Therefore

\[
 q_j>2^{\,j-2}\ \wedge\ {\cal A}_j\ne\varnothing
 \ \Longrightarrow\ HR(j), \tag{A'}
\]

with **no reference at all to where the large digits sit**. Activation is
level-free (`N_r` does not depend on `j`), so `A_j` is monotone increasing in
`j` and `A_j != empty` is permanently satisfied once one active depth exists
(the first is `r = 6` for `log_2 3`). The exact form of HR is the deficit
inequality

\[
 HR(j)\iff q_j\,2^{\,r_j-1}>2^{\,j}
 \iff r_j>j+1-\log_2 q_j, \tag{A''}
\]

checked to agree with the raw `(G)` predicate at all 110 levels.

**This is the residue's sharpest statement, and it is not a run-length
condition.** It says the ladder must sustain growth of more than about one bit
per index. The three reference points:

| growth `log_2 q_j / j` | value |
|---|---|
| all-1 continued fraction (the absolute floor) | `log_2 phi = 0.6942` |
| **what clause HR demands** | **1** |
| almost every real (Lévy's constant, `pi^2/(12 ln 2 * ln 2)`) | `1.7118` |
| measured for `log_2 3` on the certified prefix (`j = 20, 60, 117`) | `1.6500, 1.6833, 1.5983` |

On the certified range `q_j > 2^(j-2)` holds at every level with a minimum bit
surplus of 2 (at `j = 8`), so HR is free there **for any positions of the large
digits whatsoever**; the position demand of (B)-(D) binds only if the growth
drops toward the all-1 floor.

Consequently the demand is a **disjunction**, not a run-length bound: HR(j)
follows from ladder surplus (A') *or* from large-digit position (B)-(D), and
the exact condition is the trade-off (A''). Filing the residue as "no 1-heavy
run may outlive the (G) ceiling" states one horn of a disjunction as if it were
the whole demand.

## (B) Ladder-free sufficient criterion

Every continued fraction with digits `>= 1` satisfies `q_n >= F_(n+1)`
(induction: `q_0 = 1 = F_1`, `q_1 = a_1 >= 1 = F_2`, and
`q_n = a_n q_{n-1} + q_{n-2} >= q_{n-1} + q_{n-2}`). With (A):

\[
 F_{j+1}>2^{t+2}\ \Longrightarrow\ HR(j). \tag{B}
\]

**This consumes no ladder data at all** — not `q_h`, not the digits, not an
irrationality measure. On the certified range it already fires at **110 of 110**
levels, i.e. HR is unconditional there.

## (C) Closed form: the window in which a large digit must sit

`F_(j+1) >= phi^(j-1)`, so `(B)` holds as soon as `(j-1)log_2 phi > t + 2`,
i.e. (using `t = j - h`)

\[
 h>\frac j{c_\varphi}+2.694\ \Longrightarrow\ HR(j). \tag{C}
\]

Contrapositive, and this is the usable form: **HR(j) can fail only if the
continued fraction has no digit `a_i >= 3` (with `p_{i-2} >= 21`, the finite
activation boundary) at any index `i` in `( j/c_phi + 2.694,\ j-1 ]`** — a run
of more than `(1 - 1/c_phi) j = 0.694 j` consecutive digits `<= 2` ending at `j`.

## (D) The geometric-gap demand, and its sharpness

Let `n_1 < n_2 < ...` be the indices of the digits `>= 3` past the activation
boundary. For `j` in `(n_k, n_{k+1}]` we have `h = n_k`, and the left side of
(B) grows by a factor `~phi` per level against a factor `2` on the right, so
(B) is hardest at `j = n_{k+1}`. Hence

\[
 \bigl(\forall k\bigr)\ F_{n_{k+1}+1}>2^{\,n_{k+1}-n_k+2}
 \quad\Longrightarrow\quad
 HR(j)\ \text{at every level } j\ge 8, \tag{D}
\]

whose closed form is `n_{k+1} < c_phi * n_k - c_phi(2 + log_2 phi)` (the
subtracted constant is `8.8117`, certified bracket `(8.8116, 8.8119)`).
**The whole heavy-run
clause is therefore a geometric-gap condition on the positions of the large
digits, with ratio exactly `c_phi`.**

*Sharpness.* On the completion `1^(h-1) 3 1^inf` (digits 1 everywhere but a
single 3 at index `h`), the exact last level at which HR survives is
`j = h + t` with `j/h -> c_phi`: computed exactly, `j/h = 3.00000, 3.16000,
3.22000, 3.24500, 3.25750` at `h = 20, 50, 100, 200, 400`. So no ladder-free
criterion can allow a geometric ratio above `c_phi`, and (D) is the best
constant of its kind.

*Measured on the certified prefix.* 45 digits `>= 3` occur among
`a_1..a_119`, at positions `5, 7, 9, 14, 16, 17, 20, 22, 24, 25, 28, 29, 31,
33, ...`; the worst consecutive ratio is `n_{k+1}/n_k = 14/9 = 1.5555...` (at
`9 -> 14`), against an allowance of `c_phi = 3.2706` — a factor `2.10` of
headroom, and (D) holds in its exact Fibonacci form at all 44 consecutive
pairs. The ladder-aware allowance is far larger still: comparing the exact
all-1 ceiling `F_{t+1}q_h + F_t q_{h-1} > 2^{t+2}` with the actual run length
gives a worst-level margin of `19/3 = 6.333...x` (at `j = 14`, actual run 5,
allowance 37) and `149.25x` at `j = 117` (actual run 3, allowance 596).

## (E) The exact dyadic threshold for {1,2}-runs (exact finite computation)

The residue paragraph of the door's `_index.md` states the enemy as "a run
whose digits average below 3/2 falls behind (G)". The average is not the
invariant — the normalized continuant is — and the threshold constant is
**strictly above** average `3/2`:

* the periodic word `(2,2,1,2,1,2,1)`, average `11/7 > 3/2`, has period matrix
  `[[97,41],[71,30]]`, trace 127, determinant −1, and
  `f(2^7) = 2^14 - 127*2^7 - 1 = 127 > 0`, so its Perron root is below `2^7`
  and repeated copies fall behind (G);
* at 2-density exactly `1/2` (average exactly `3/2`) **no** arrangement
  survives: every periodic `{1,2}`-word of period `<= 12` and density `1/2`
  has `f(2^k) > 0`;
* exhaustively over ALL words in `{1,2}^t`, `t <= 18`, by the exact Perron
  criterion (2.10 correction: the continuant entry `K` vs `2^T` is a proxy
  the blocked word at `(13,7)` refutes — `K = 6656 <= 2^13` yet trace 8358
  gives `f(2^13) = -1359873 < 0`, it SURVIVES): the lowest density at which
  *some* arrangement survives is **`7/13`** (average `20/13 = 1.5384...`; the
  survivors at `(13,7)` are exactly the 13 rotations of the blocked word
  `2^7 1^6`; `6/11` was the period-`<= 12` box only); the lowest at which
  *every* arrangement survives is `7/12` (average `19/12`);
* at `t = 18` the order-dependent band is **`{10}` twos alone** (zero
  failures among all 31,824 words at `(18,11)`); every order fails at
  `<= 9` twos, every order wins at `>= 11` twos. The extremal arrangements
  are recorded, not assumed: the maximiser (by continuant) is the blocked
  word `2^a 1^b 2`, the minimiser the alternating word — display only; the
  band is decided by the Perron criterion;
* with the norm bound below, the some-survive crossover density is
  **exactly `sigma*`** with
  `sigma* = (1 - log_2 phi)/(log_2(1+sqrt2) - log_2 phi)` certified in
  `(0.5296, 0.5297)`: densities below `sigma*` die by the norm bound,
  and every fixed rational density above `sigma*` survives at a
  sufficiently large scale (blocked products `M(2)^{na} M(1)^{nb}`
  have exponential Perron rate `(a/(a+b)) log(1+sqrt2) +
  (b/(a+b)) log phi`, the eigenvector overlap changing only a bounded
  prefactor) — a finite blocked witness survives already at
  `52/98 = 26/49 < 7/13` (pool7 lot-5 correction of the earlier
  `(sigma*, 7/13]` interval sentence).

## The norm bound (2.10, RESOLVE seat): one direction IS a theorem

**Standing: author-recorded, tier 0 (candidate proof).**


**Theorem (norm bound; candidate proof).** Let `w in {1,2}^t` have `a`
digits equal to 2, and let `M(w)` be its transfer-matrix product
(`M(d) = [[d,1],[1,0]]`), with Perron root `lambda(M(w))`. Then

    lambda(M(w))  <=  (1+sqrt2)^a * phi^(t-a).

In particular, if `a <= t/2` — equivalently, if the digit average is at
most `3/2` — then `lambda(M(w)) < 2^t` strictly, so a tail that repeats
`w` makes `q_j / 2^(j-h)` decay geometrically and **(G) fails at every
sufficiently late level**, for every incoming ladder and every word
length. The one-directional sentence of the door's residue paragraph
("average at most 3/2 falls behind (G)") is therefore a theorem, not a
finite computation.

## Proof

Each `M(d)` is symmetric, so its spectral norm equals its spectral
radius: `||M(1)||_2 = phi` (eigenvalues `phi, -1/phi`) and
`||M(2)||_2 = 1+sqrt2` (eigenvalues `1±sqrt2`). Submultiplicativity of
the spectral norm gives `lambda(M(w)) <= ||M(w)||_2 <= (1+sqrt2)^a
phi^(t-a)`. If `a <= t/2` then `a <= t-a`, and

    (1+sqrt2)^a phi^(t-a) < 2^t
        <=>  ((1+sqrt2)/2)^a < (2/phi)^(t-a),

which follows from `(1+sqrt2)/2 < 2/phi`, i.e. `phi(1+sqrt2) < 4`, i.e.
`(1+sqrt5)(1+sqrt2) < 8`, i.e. `sqrt2 + sqrt5 + sqrt10 < 7` — certified
by integer squaring (upper brackets at denominator 10^6 sum to
`6.812560 < 7`; the engine re-proves the three bracket squarings). Both
sides exceed 1, so `a <= t-a` preserves the strict inequality. For the
decay: `||(q_(h+kt), q_(h+kt-1))|| <= ||M(w)||^k ||(q_h, q_(h-1))||`, so
`q_(h+kt)/2^(kt) -> 0` geometrically at ratio `||M(w)||/2^t < 1`, and the
within-period fluctuation is bounded by the fixed factor
`max_s ||M(w_(1..s))|| <= (1+sqrt2)^t`, so `q_j/2^(j-h) < 4` at every
late level; (G) at the frozen last active depth is exactly that
inequality failing. (No new activation occurs inside a {1,2}-run:
`N_r < 0` whenever `a_(r+1) <= 2`.)

## Quantitative form and the critical density

For ANY `{1,2}`-run (periodicity not needed): with `a` twos among the
first `s` tail digits, `q_(h+s) <= (1+sqrt2)^a phi^(s-a) *
sqrt2 * q_h`. The run ceiling therefore degrades continuously in the
2-density `sigma = a/s`: the decay rate per step is
`1 - sigma*log2(1+sqrt2) - (1-sigma)*log2(phi)` bits, which is positive
exactly for `sigma < sigma* = (1 - log2 phi)/(log2(1+sqrt2) - log2 phi)`,
certified `0.5296 < sigma* < 0.5297` (integer-bracket powers at scale
10^40: `(1+sqrt2)^5296 phi^4704 < 2^10000 < (1+sqrt2)^5297 phi^4703`).
At `sigma = 0` the ceiling constant is `c_phi` — the bound is tight
against the exact all-1 ceiling — and it diverges at `sigma*`.

**The true crossover is exactly `sigma*`.** The norm bound proves
every word with density `< sigma*` (in particular `<= 1/2`) dies; in the
other direction the survival infimum is not interior to any interval:
for every fixed rational density `a/(a+b) > sigma*` the blocked products
`M(2)^{na} M(1)^{nb}` survive at all sufficiently large `n` (exponential
Perron rate `(a/(a+b)) log(1+sqrt2) + (b/(a+b)) log phi` against the
all-1 ceiling; the positive Perron-eigenvector overlap changes only the
bounded prefactor), so the infimum of surviving densities equals
`sigma*` exactly. Finite witnesses: the exhaustive `t <= 18` sweep
(exact Perron criterion) exhibits survivors at density `7/13` — the 13
rotations of the blocked word `2^7 1^6` (trace 8358,
`f(2^13) = -1359873 < 0`) — and a blocked witness survives already at
density `52/98 = 26/49 < 7/13`. (The page's earlier "crossover lies in
`(sigma*, 7/13]`" sentence was refuted by the Perron-rate argument —
pool7 lot-5 verdict; the norm bound's own direction stands.)

## Fences and scope

- The bound consumes nothing but the symmetry of `M(d)` and integer
  square-root certificates — no ladder data, no Diophantine input, no
  L328. It is twin-neutral by role (a hypothesis-feeder fact about (G)).
- It does NOT decide the order-dependent band above `sigma*`: at
  `(t,a) = (18,10)` both behaviors occur (order decides), and at
  `(18,11)` all 31,824 words survive (exact sweep) — the norm bound is
  silent there, and no claim is made.
- Nothing here proves HR for the actual continued fraction of `log2 3`;
  this sharpens what the demand IS, not whether log2 3 meets it.

## Checker

    python3 evidence/depth_free/norm_bound_check.py out.json
    # exit 0; controls: --control cert_break, --control k_proxy each exit 1

The `k_proxy` control re-runs the (13,7) classification under the
continuant-entry proxy (the defect this pass found in the first sweep
engine) and must fail: `K = 6656 <= 2^13` misclassifies a word whose
Perron root `~8357.999` survives.


## (F) Two-regime ceilings: why the wall dies through (W), never through (G)

At an active depth `r`, the two clauses have allowances of different orders:

* the **(G)/HR** allowance is at most linear in the index: the exact all-1
  ceiling is `T_1(r) = max{t : F_{t+1}q_{r+1} + F_t q_r > 2^{t+2}} =
  c_phi*log_2 q_{r+1} + O(1)`;
* the **(W)/WR** allowance is exponential in the index: the exact rational
  bound of `demand_set_theorem`'s clause WR gives
  `T_W(r) >= (N_r/4 - (133/10)l - 2 + 572/25)/(572/25 + 4)` with
  `l = bitlength(q_{r+1})`, and `N_r >= p_{r-1} - 21 >= F_r - 21 >=
  phi^(r-2) - 21`, while `l = O(log_2 q_{r+1})`. In both activation cases
  (`a_{r+1} = 3`, where `N_r = p_{r-1} - 21`; and `a_{r+1} >= 4`, where
  `N_r >= a_{r+1}p_r/4`) the ratio `N_r/l` grows exponentially in `r`.

Measured, exactly (2.10 correction — `T_1` is the last PASSING `t`, so
`T_1(8) = 37`: `t = 38` gives `1012694259971 <= 2^40`): `T_W/T_1 = 5.25`
at `r = 8`, `2.17e3` at `r = 13`, `1.27e27` at `r = 60`, `6.65e44` at
`r = 100`.

**Consequence (the reconciliation, sharpened).** Which clause binds is decided
by the 2-density of the run following the last large digit. Below the crossover
of (E) the run falls behind (G) after a *linear* number of steps, so HR binds.
Above it, HR never fails, and the only death available is the *exponential*
expiration of (W) — which is exactly the wall's family: on `beta_10` (the
2-bar completion), `(G)` at the last active depth `r = 8` still holds at
`j = 950` and at `j = 1100`, while the exact `(W)` reach of that depth on an
all-2 continuation is `m = 941`, i.e. the first dead level is `8 + 941 + 1 =
950` — independently reproducing the corpus's `j*(10) = 950` as a (W)
expiration.

## (G2) Clause CP as a witness-period condition on the intermediate continuants

The determinant modulus of the demand-set draft's identity (9),
`H_d = gcd(2^d - 1, 3^d - 1)` with `d = |p_r q_j - p_j q_r|`, satisfies

\[
 H_d>1\iff \hbox{some \emph{witness period} } w=\mathop{\rm lcm}(\mathop{\rm ord}_\ell2,\mathop{\rm ord}_\ell3)
 \hbox{ divides } d,
\]

the lcm running over primes `l >= 5` (immediate: `l | H_d` iff `ord_l 2 | d` and
`ord_l 3 | d`). The smallest witness periods (the sorted value set, not a
divisibility-minimal list) are

`4, 6, 10, 11, 12, 16, 18, 23, 28, 30, 35, 36, 40, 42, 43, 48, 52, 58, 60`

from `l = 5, 7, 11, 23, 13, 17, 19, 47, 29, 31, ...`; no `d <= 120` with
`H_d > 1` is left unexplained by the periods coming from primes `l < 20000`,
and `89` of the `200` values `d <= 200` are witness-free (`H_d = 1`).

Two exact consequences, from the standard determinant identities
`|p_{j-1}q_j - p_j q_{j-1}| = 1` and `|p_{j-2}q_j - p_j q_{j-2}| = a_j` (both
checked at every `j <= 119`):

* **`gcd(D_{j-1}, D_j) = 1` unconditionally** — `d = 1`, `H_1 = gcd(1,2) = 1`.
  Confirmed by direct big-integer gcd at `j = 4..11`. (The door's depth range
  `r <= j-2` never uses this depth, but it fixes the base of the ladder of
  determinants.)
* **CP at the adjacent depth (`m = 2`) is automatic iff no witness period
  divides `a_j`** — true at **88 of the 110** levels `8 <= j <= 117`. The 22
  exceptions are exactly the levels whose digit is
  `a_j in {4, 6, 8, 10, 11, 12, 16, 18, 20, 23, 55}`, each divisible by a
  witness period (`4|4, 6|6, 4|8, 10|10, 11|11, 4|12, 4|16, 6|18, 4|20, 23|23,
  11|55`).

Every level `8 <= j <= 117` has *some* depth within `k <= 5` of `j` whose
determinant is witness-free. That is a statement about determinants only:
witness-freeness does not by itself supply a **usable** depth, because the
depth must also pass (W) and (G). Whether the modular residue step of
identity (9) is what decides CP varies by level and is not summarized
here: the page's earlier ten-level census sentence ("at 10 levels every
(W)/(G) survivor has `H_d != 1`") was refuted at the exact witness
`(r, j) = (15, 24)` — active, (G), and (W) all hold, `d = 13263`, and
`H_d = gcd(2^13263 - 1, 3^13263 - 1) = 1`, cross-conductor coprime
outright — and the advertised engine printed, never computed, that
inventory (pool7 lot-5 verdict).

**Consequence for the demand set.** With (A')-(D) for HR and (F) for WR, all
three clauses now read as explicit conditions on continued-fraction
combinatorics: HR on ladder growth (or, worst-case, large-digit gaps with ratio
`c_phi`); WR on an exponential renewal allowance; CP on divisibility of the
intermediate continuants by witness periods. Checker:
`evidence/depth_free/cp_witness_periods.py` (control `fake_period` must exit
nonzero).

## (S) Scope: Cond_3 fails exactly at the small-digit levels

`Cond_3` fails at `j` iff `a_j <= 2` — 68/110 levels on the certified
prefix with zero mismatches. The forward direction is an unconditional
theorem (`q_j < (a_j+1)q_{j-1}`); the converse is exact on
`8 <= j <= 117` and proved for every `j >= 15` from three applications
of L328's interface (safe constants `log_2 3 > 158/100`,
`log_2 49 < 6`; threshold `L0 = 17`, reached at `n = 13`). Rung:
**candidate proof, conditional on L328 (ledger tier 1)** — the only
inputs are L328 and the finite check. Consequence, with (C) and (D)
(both one-way, sufficient): the HR half of DE(b) *follows from* "for
every index `j` with `a_j <= 2` there is a digit `>= 3` in
`(j/c_phi + 1.864, j-1]`" — a sufficient digit-sequence condition, not
an equivalence: (A'') is ladder-aware, no reverse implication is
supplied, and an abstract CF with a huge digit at index 20 and all
later digits 1 has HR at `j = 100` with no digit `>= 3` in the stated
window (pool7 lot-5 correction of the earlier "is exactly"). Checker:
`evidence/depth_free/cond3_scope.py` (control `assume_all_levels` must
exit nonzero).

## Checker

`evidence/depth_free/hr_geometric_gap.py` (and, for (G2),
`evidence/depth_free/cp_witness_periods.py`) — exact integers and `Fraction`s
only, no floats in any decision. It re-certifies the 120 CF digits by an
independent route (`decimal.Decimal.ln()` at 400 digits, cross-checked by
exact integer power comparisons on the cylinder/mediant test), then checks
(A) at all 110 levels, the soundness of (B) at all 110 levels, (D) at all 44
consecutive large-digit pairs, the sharpness family, (E)'s exhaustive box and
periodic certificates, and (F)'s per-depth ceilings including the exact all-2
(W) reach. Three planted controls must exit nonzero:
`n1_ratio_too_big` (a claimed geometric ratio above `c_phi`, refuted by the
sharpness family), `n2_threshold_half` (asserting density `1/2` survives),
`n3_linear_reach` (asserting the two ceilings are comparable).

## Sign-site and scope

HR, and the geometric-gap demand it reduces to, are hypothesis feeders and are
sign-neutral by role: they select a usable depth, and the `+1` enters only
downstream through the Böhm–Sontacchi equation `D_j x = rho(w')`, where
L372's carried pinch targets `D_j \nmid rho(w')`. Nothing here is a step
toward a cycle exclusion by itself, and nothing here proves the geometric-gap
demand for the actual continued fraction of `log_2 3` — that remains the open
obligation. What is proved is that the demand needs **no** ladder data and
**no** Diophantine input to state, that its constant is sharp, and that it is
the binding clause exactly on 1-heavy runs.
