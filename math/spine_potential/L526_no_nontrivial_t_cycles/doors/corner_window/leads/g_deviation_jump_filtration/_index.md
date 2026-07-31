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
  closure-free. Tier 0, author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T21:30:42Z
updated: 2026-07-31T22:45:29Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/g_deviation_jump_filtration

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/g_deviation_jump_filtration/evidence/_index|evidence/]]: Exact stdlib-only checks for the G-deviation jump filtration lead.
main.py: rungs 1-7 over the 62 cells with K < A < 2K, A <= 20 (normal
form on every word, admissibility both directions, telescoped J <= 3
congruence, each rung-5 step, stratum-size closed form, seven
verdict-flipping controls). window_mass.py: rung 8 (term identity,
sandwich, rigorous log2-3 enclosure, corner corridor constants,
two-level exclusion, five controls, computed values persisted).
t0_side_check.py: deeper enclosure deciding the corridor floor's
side. All exit 0 from this location; outputs land in the gitignored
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

## Frontier

Rung 8 re-scopes the frontier. The unrestricted two-term `S`-unit row —
**a corner closure whose high set is a single run exists iff
`G^a = 1 + G^b (mod Delta)` for some `1 <= a < b <= A-K`** (a two-parameter
congruence in `<G> = <2,3> mod Delta`; across every tested cell 1,047
interior-interval words are realised, all with `b <= alpha`, and the
congruence has **no** solution at any of them; the detector fires on a
planted `(N,G,a,b) = (7,2,1,3)`) — remains the sharpest open *algebraic*
statement, but it is no longer the demand's frontier: rung 8 kills its whole
stratum at the window. The priced object is now **rung 7's run-boundary
congruence restricted to the rung-8 corridor**: profiles with at most 6
elevated sites at levels `<= 2`, total mass in `(2 - 1e-22, 6.136)`, riding a valley
of depth `>= 65` — i.e. at most six raised runs over a deep valley, with the
valley's own run structure mass-capped. The three-level `J = 2` companion
`2G^(m_1) + G^(m_2) = 2` is likewise window-moot; its algebraic content
stays recorded.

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

Expected terminal lines of each engine:

```
failures=0
status=pass
```
