---
name: theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/report
title: L579 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L579 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): THEOREM U, the f-bracket, the
  depth pinch, LTE sparsity, the (iii) pigeonhole and collision, the L29
  transport and the telescope re-derived; seventeen attacks with five exact
  scripts, the author evidence rerun and thirteen planted controls; nine
  findings, none a counterexample or an unproved load-bearing step; verdict
  refutation-failed, L379 and L29 read at tier 0 under part (e).
tags: []
sources: []
created: 2026-09-18T06:10:00Z
updated: 2026-09-18T06:10:00Z
---

# L579 whole-claim refutation-charge review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1.
- **Charge:** refutation. Whole-claim review of L579 (statement field, six
  clauses (i)-(vi), and the proof page), with the author evidence rerun.
- **Frozen subject:** the paths named below as of 2026-09-18.
- **Extraction folder read:** a frozen extraction of the subject as of
  2026-09-18, in scratch outside the repository at review time; its files
  and their sources are listed next.
- **Repository-relative paths the extraction files name as their source:**
  - `statement.md`: the statement field of L579 (status proved, tier 0,
    depends_on L379, L29, L683); the card is
    `theory/g1_tower/L579_bounded_recycling_exclusion/_index.md` per
    `standing_rows.md`. No separate conventions paragraph was found by heading;
    the statement field carries its conventions (`[map: T]`, anchor coordinates
    of L379).
  - `_proof.md`: `theory/g1_tower/L579_bounded_recycling_exclusion/_proof`.
  - `evidence/_index.md`:
    `theory/g1_tower/L579_bounded_recycling_exclusion/evidence`.
  - `evidence/main.py`:
    `theory/g1_tower/L579_bounded_recycling_exclusion/evidence/main.py`.
  - `premises/L379_statement.md`: statement field of L379
    (`theory/g1_tower/L379_break_rewrite_dissolved/_index.md`), tier 0.
  - `premises/L29_statement.md`: statement field of L29
    (`theory/wall/foundations/L29_divergence_dichotomy/_index.md`), tier 0.
  - `premises/L683_statement.md`: statement field of L683
    (`theory/spine_potential/L683_garcia_tal_floor/_index.md`), tier 2,
    Lean `Collatz.L683.claim`.
  - `standing_rows.md`: the `collatz/standing.md` rows of L29, L379, L579,
    L683 as of 2026-09-18.
- **Law pages read** (from a read-only worktree of that revision):
  `wiki/verification.md` in full; `wiki/anatomy.md`, section "Tiers" only.
- **Shared package:** `evidence/main.py` imports only `json`, `math`, `sys`
  and `fractions`; it does not import `tools`, so nothing under `tools/` was
  needed or read.
- **Not read:** the L579 card file itself, any other card, any research page,
  any `evidence/verify/` folder (the extraction's `evidence/_index.md` links to
  one and summarizes a prior pass; that summary was read as part of the index
  but the folder was not opened), any review or grade, and no tree search.
- **Exact claim scope and convention:** shortcut map `T(x) = (3x+1)/2` (odd),
  `x/2` (even), positive orbits, plus lane, anchors = maximal-odd-run starts,
  `x_r + 1 = 2^d m` with `d = v_2(x_r+1) >= 1`, `m` odd; hop identity
  `m' 2^{d'+g} = 3^d m + (2^g - 1)`, `g = v_2(3^d m - 1) >= 1`;
  `L3 = log2 3`, certificates `3/2 < L3 < 8/5`.
- **Independent reasoning and code:** re-derivations are in this report;
  runnable checks are under
  `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/`:
  `attack_theoremU_pinch.py`, `attack_sparsity.py`, `attack_dstar.py`,
  `attack_telescope.py`, `attack_pinch_implication.py`, and the author run's
  results file `author_results.json`; the planted-control copies (`p0`..`p12`,
  each with its log) and the author run's log were scratch copies at review
  time and are not filed (attack 17 records each control and its outcome).
  Rerun: `python3 <script>` (Python 3.13, standard library only, exact
  integers/rationals in every decision). `attack_dstar.py` takes about two
  minutes; the others seconds.

## (a) Restatement

Setting: positive `T`-orbits in anchor coordinates. Every consecutive-anchor
hop satisfies `m' 2^{d'+g} = 3^d m + 2^g - 1` with `g = v_2(3^d m - 1) >= 1`.

- **(i)** For fixed positive integers `mu, mu', c`, any two distinct positive
  integer solutions `(a_1,b_1) != (a_2,b_2)` of `2^a mu = 3^b mu' + c` have
  distinct `a`'s, distinct `b`'s, the same order in both coordinates, and
  `|a_2-a_1| 3^{v_3(mu)+1} >= 2 3^{min(b_1,b_2)}`; the same with `c` negated.
- **(ii)** Every hop has `2^{d'+g} m' >= 3^d + 1`; if `2^g <= 3^d` also
  `2^{d'+g} m' < 3^d (m+1)`. Hence on a hop with `g <= G`, `m, m' <= M`:
  `L3 d - G - log2 M < d' < L3 d + log2(M+1) - 1`, and with
  `C = G + log2 M`, `d > C/(L3-1)` gives `d' > d`.
- **(iii)** For integers `G, M >= 1`, `S` = odd positive integers `<= M`,
  `P = |S|^2 G`, `D_0 = (G + log2 M)/(L3-1)`: if `P+1` consecutive hops
  `N..N+P` all have `g_n <= G` and `m_n, m_{n+1} <= M` and `d_N > max(D_0, G)`,
  then `2 3^{d_N-1} <= M (L3^{P+1}(d_N + 2 log2(M+1)) + G)`. With `d*(G,M)`
  the least `D >= 1` violating that display, no such window has
  `d_N > d*(G,M)`. Uppers with `L3 < 8/5`: `d*(1,9) <= 17`, `d*(2,9) <= 28`,
  `d*(3,27) <= 261`. At fixed `M`, `d* = alpha P + o(P)` with
  `alpha = log_3(log_2 3)`; the threshold `max(D_0, G, d*)` is dominated by
  `d*` only when `alpha ceil(M/2)^2 > 1/(L3-1)`; at `M = 1` it is
  `D_0 = G/(L3-1) + O(1)`, about four times the `alpha P` slope.
- **(iv)** No divergent positive `T`-orbit has an infinite anchor tail with
  `g_n <= G` and `m_n <= M` (via L29(i) transported to `T`).
- **(v)** On a divergent orbit every infinite anchor tail has
  `limsup max(g_n, m_n) = infinity`; quantitatively, (iii) contraposed with
  `M = B`: a stretch of more than `ceil(B/2)^2 G` consecutive hops with gaps
  `<= G` whose first depth exceeds `max(D_0(G,B), G, d*(G,B))` contains a
  mantissa `> B`. Inventory-scoped inversion with the `ceil(B/2)` display; no
  constant-2 bound on `B` and no uniform variable-`B` asymptotic is claimed.
- **(vi)** Exact telescope `log2 m_N - log2 m_0 = sum_{n<N}(L3 d_n - d_{n+1}
  - g_n) + sum_{n<N} eps_n`, `eps_n = log2 f_n`,
  `f_n = 1 + (2^{g_n}-1)/(3^{d_n} m_n)`, `0 < eps_n < log2(1 + 1/x_{r_{n+1}})`.
  On an orbit with pairwise-distinct values, `sum_{n<N} eps_n < log2(N+1)`.
  On a divergent orbit `sum_n eps_n <= C < infinity` (orbit constant, no
  effective bound), via `eps_n <= u_n / ln 2`, `u_n < 1/x_{r_{n+1}}` and
  L683's FLOOR. No divergence of the deficit is claimed. Scope: consecutive
  stretches only; nothing about unbounded bank or gaps.

## Attacks run

Each attack is named with its outcome. All arithmetic decisions are exact.

1. **THEOREM U re-derived from the map definition** (no reliance on L379's
   page). For an anchor `x = 2^d m - 1`, `m` odd: `T^j(x) = 3^j 2^{d-j} m - 1`
   for `j <= d`, odd exactly for `j < d`, so the odd run has length `d` and the
   exit value is `3^d m - 1`; then `g = v_2(3^d m - 1)` halvings give the odd
   `x' = (3^d m - 1)/2^g = 2^{d'} m' - 1`, i.e. `m' 2^{d'+g} = 3^d m + 2^g - 1`.
   Checked on 42,000 hops from 3,000 random 64..400-bit odd seeds (12 hops
   each, no orbit-to-1 requirement) plus an orbit-free algebraic sweep
   `d <= 12`, odd `m <= 999` (`attack_theoremU_pinch.py`, exit 0). Outcome:
   no failure.
2. **f-bracket re-derived.** With `y = 3^d m = 2^g x' + 1` and `c = 2^g - 1`:
   `c x' = y - 1 - x'`, so `f = 1 + c/y` satisfies `c x' < y` (upper) and
   `c(2x'+1) >= y` with equality iff `g = 1` (lower). Verified on the same
   42,000 hops and in `attack_pinch_implication.py` (identity exact on 12,000
   constructed hops). Outcome: holds; the upper is loose by `x'+1`, which is
   why planted control `p12` (tightening the S8 check to `c x' <= y - 2`) still
   passes: that is a true fact, not a defect.
3. **Depth pinch, both legs, including `2^g > 3^d`.** Lower leg
   `2^{d'+g} m' >= 3^d + 1` from `m >= 1`, `g >= 1`. Upper leg case
   `2^g <= 3^d`: `< 3^d(m+1)`. Case `2^g > 3^d`: `2^{d'+g} m' < 2^g(m+1)` so
   `2^{d'} m' < m+1`, `d' < log2(m+1) < L3 d + log2(m+1) - 1` since
   `L3 d > 1`. The statement's combined upper `d' < L3 d + log2(M+1) - 1` was
   checked in the exact form `2^{d'+1} < 3^d (m+1)` on all 42,000 hops, 10,756
   of them in the `2^g > 3^d` case. Planted control `p9` (dropping the case
   guard from the author's S5 upper check) fails S5, confirming the battery
   contains `2^g > 3^d` hops where the simple upper leg is false and the case
   split is needed. Outcome: no failure.
4. **The `d > C/(L3-1)` implication.** One line:
   `d' > L3 d - g - log2 m' >= L3 d - C > d`. Searched for concrete hops
   meeting the antecedent with `M = max(m, m')` (`d <= 120`, odd `m < 200`) and
   for single hops meeting (iii)'s window hypothesis at the three displayed
   inventories (`d <= 400`): none exist in those ranges. The antecedent forces
   roughly `d' > d + log2 m`, which is a Pillai-type near-coincidence and is
   met only along a bounded-data tail with `d_n -> infinity` (the situation
   (iv) constructs). This is a remark on the hypothesis' strength, not a
   defect: the implication is a valid conditional.
5. **Clause (i) by a structurally different enumeration** (`attack_sparsity.py`,
   exit 0). The author's S3 loops `b` per type and tests for a power of two;
   mine enumerates `(a, b, mu, mu')`, computes `c = 2^a mu - 3^b mu'` of either
   sign, and groups by `(mu, mu', c)`, covering every `c` (not only `2^g - 1`),
   both lanes, `mu` with `v_3(mu)` up to 5 (`3^k`, `5 3^k`), plus a supplement
   with even `mu, mu'`. 755 + 1,152 solution pairs, 0 violations of any of the
   four coordinate/bound claims; 180 pairs tight (e.g. `(mu, mu', c) =
   (3, 1, -3)` with `(1,2), (3,3)`: `2 3^2 = 2 3^2`), and 368 pairs where the
   bound one power of 3 stronger fails, so the LTE `+1` is necessary. LTE
   `v_3(2^t - 1)` checked to `t = 3000`; `ord(2 mod 3^k) = 2 3^{k-1}` to
   `k = 9`. Outcome: no failure.
6. **Clause (i) re-derived.** Subtracting, `v_3(3^{Delta b} - 1) = 0`, so
   `v_3(2^{Delta a} - 1) >= b_1 - v_3(mu) =: k`. For `k >= 1`,
   `2 3^{k-1} | Delta a`; for `k <= 0` the display is trivial from
   `Delta a >= 1`. Coordinates: `a_1 = a_2` forces `b_1 = b_2` and
   conversely; monotonicity in both exponents gives the sign. Outcome: complete.
7. **Clause (iii) pigeonhole and collision re-derived.** Strict increase
   `d_N < ... < d_{N+P+1}` by (ii) using `m_{n+1} <= M` for every window hop;
   `d_n > G` gives `2^{g_n} <= 2^G < 2^{d_n} < 3^{d_n}` so the upper leg
   applies; iteration gives `d_{N+k} < L3^k (d_N + log2(M+1)/(L3-1))`, with
   `1/(L3-1) < 2` from `2^3 < 3^2`. `P+1` hops into `|S|^2 G = P` types
   collide; the shared type fixes `g`, so `Delta a = Delta d'` and the `+G`
   slack is unnecessary but harmless. `min(b_1, b_2) = d_{n_1} >= d_N`,
   `3^{v_3(mu)} <= mu = m' <= M`, `Delta a < d_{N+P+1}`. The proof yields the
   display with strict `<`. Outcome: complete.
8. **Least-violating `D` equals the threshold** (the step "exponential vs
   linear" in the proof). With `f(D) = 2 3^{D-1} - M(L3^{P+1}(D + 2 log2(M+1))
   + G)`: `f(D+1) = 3 f(D) + M L3^{P+1}(2D + 2 log2(M+1) - 1) + 2MG`, so
   `f(D) > 0` and `D >= 1` imply `f(D+1) > 0`. Verified symbolically and
   numerically for 200 further `D` at each displayed inventory. Outcome: true,
   but not written in the proof (Finding 2).
9. **The explicit thresholds 17, 28, 261** (`attack_dstar.py`, exit 0).
   Recomputed with (a) the author's substitutes (`L3 -> 8/5`,
   `2 log2(M+1) -> 2 bit_length(M+1)`): 17, 28, 261; (b) `8/5` with a
   certified rational bracket on `log2(M+1)`: 17, 28, 261; (c) exact `d*` with
   certified brackets `L3` in `(1.58496189, 1.58496285)` from integer power
   comparisons: `d*(1,9) = 17`, `d*(2,9) = 27`, `d*(3,27) = 256`. The
   displayed values are correct uppers (`<=`), reproduce exactly as the
   `8/5`-certificate values, and `28`, `261` are not the exact `d*`.
   `D_0` at the three inventories is about 7.1, 8.8, 13.3, so `d*` dominates
   the threshold there. Outcome: no failure.
10. **Asymptotics and domination criterion** (`attack_dstar.py`). `d*/P` at
    `M = 9`: 0.472, 0.436, 0.424, 0.4212 for `P = 125, 500, 2000, 5000`
    against `alpha = 0.41922`; `d* - alpha P` grows like `log P` (6.6 .. 9.9),
    consistent with `alpha P + O(log P)`. `alpha ceil(M/2)^2` vs
    `1/(L3-1) = 1.7095`: `M = 1`: 0.419; `M = 3, 4`: 1.677 (D_0 dominates);
    `M >= 5`: 3.773 (d* dominates), so "e.g. `M >= 5`" is the correct
    boundary. `M = 1`: threshold is `D_0` at every tested `G`; ratio
    `(1/(L3-1))/alpha = 4.08`. `alpha` brackets from `3/2, 8/5`: 0.369, 0.428.
    Outcome: no failure.
11. **L29 transport to `T`.** `T(x) = C(x)` for even `x`, `T(x) = C(C(x))` for
    odd `x`, so the `T`-orbit is a subsequence of the `C`-orbit; unbounded `T`
    gives unbounded `C`; L29(i) gives `C`-values `-> infinity` and pairwise
    distinct; both pass to subsequences. Also re-derived directly on `T`
    (a repeated value makes the orbit eventually periodic hence bounded; an
    unbounded orbit therefore has distinct values and at most `B` of them are
    `<= B`, so values `-> infinity`), so the consumed content of L29 is
    elementary. Outcome: transport valid.
12. **Clause (iv).** `x_{r_n} + 1 = 2^{d_n} m_n <= 2^{d_n} M` with
    `x_{r_n} -> infinity` gives `d_n -> infinity`; a divergent orbit has
    infinitely many anchors (an infinite odd run needs `x = -1`; an infinite
    even run is impossible for positive integers); pick `N` with
    `d_N > max(D_0, G, d*)` and apply (iii) to hops `N..N+P`, all of whose
    mantissas lie on the tail. Outcome: complete.
13. **Clause (v).** First display is (iii) contraposed under the reading that
    a hop carries both its mantissas (Finding 3 on wording); `limsup` from
    (iv); inversion algebra checked (`ceil(B/2) >= sqrt(d/(alpha G))(1+o(1))`
    at fixed `B`, `G -> infinity`, `B >= 2 ceil(B/2) - 1` always). Outcome:
    no mathematical failure.
14. **Clause (vi) telescope and log-in-count bound** (`attack_telescope.py`,
    exit 0). Exact identity `m_N 2^{sum(d'+g)} prod y_n = m_0 3^{sum d}
    prod (y_n + c_n)` on 399 distinct-value prefixes of random 30..300-bit
    seeds (`N <= 40`); the bound in exact form `prod f_n < N+1` on all 399;
    `sum_{k<=N} log2(1+1/k) = log2(N+1)` is a telescoping product;
    majorization of `N` distinct positive integers by `1..N` is standard.
    Outcome: no failure. Counter-witness for the hypothesis (Finding 1): the
    trivial cycle `1 -> 2 -> 1` is an anchor tail with `(d, m, g, d', m') =
    (1,1,1,1,1)`, `f_n = 4/3`, and `(4/3)^N > N+1` for `N >= 9`
    (`13.3 > 10`), so the `log2(N+1)` display is false without
    pairwise-distinct values.
15. **Clause (vi) divergent-orbit constant.** `log2(1+u) <= u/ln 2`
    (`ln(1+u) <= u`), `u_n = c_n/y_n < 1/x_{r_{n+1}}` (attack 2), anchor
    values are odd orbit points at distinct times, so `sum eps_n <= (1/ln 2)
    sum_{odd p} 1/x_p < infinity` by L683 exactly as its statement reads
    (same map convention `T`). Outcome: complete; effective bound correctly
    not claimed.
16. **Evidence program rerun verbatim.** `python3 main.py <out.json>` from the
    extraction's `evidence/`: exit 0, 27 `PASS` lines, `ALL CHECKS PASS`,
    0.2 s. Counts match `_index.md`: 28,343 hops, 1,524 orbits, 139 grid types
    with solutions, 7 multi-solution types / 7 pairs, 1 in-vivo recurrent
    pair, longest bounded stretches 3/3/9 against `P+1 = 26/51/589`, all six
    recorded mutation flags true.
17. **Planted controls on copies** (scratch copies at review time, each with
    its log; not filed):
    forcing each of the four exit-determining mutation flags to `False`
    (`p1`..`p4`) exits 1 naming exactly that check; `d_star` returning 1
    (`p5`) exits 1 on the three `S6_d_star_certified_upper_*` pins; halving
    the display's left side (`p6`) or using the wrong pigeonhole count
    `P = ceil(M/2) G` (`p8`) exits 1 on the pins; halving the left side and
    updating the pin to 18/29/262 (`p7`) exits 0; dropping the S5 case guard
    (`p9`), strengthening the lower leg to `3^d + 2` (`p10`), or the sparsity
    constant to 3 (`p11`) each exits 1 on its own check. The `_index.md`
    reproducibility sentence is confirmed verbatim. Outcome: the controls are
    exit-determining as claimed; the `d*` pin is a self-consistency check
    between the program's formula and the statement's numbers (Finding 5).

## Findings

1. **(vi) scope sentence overreaches its hypothesis. Severity: low. Not
   load-bearing.** The NOT-claimed clause says "on general tails the
   log2(N+1) display is the claim". The display holds only on orbits with
   pairwise-distinct values, which the display sentence itself states. On the
   trivial cycle `1 -> 2 -> 1` (an anchor tail, every hop
   `(d, m, g, d', m') = (1,1,1,1,1)`, `eps_n = log2(4/3)`),
   `sum_{n<N} eps_n = N log2(4/3) > log2(N+1)` for all `N >= 9`. The claim is
   not refuted because the display carries its hypothesis, but the words
   "general tails" should read "tails with pairwise-distinct values".
2. **(iii) least-violating `D` to threshold needs monotone violation.
   Severity: low. Load-bearing for the consequence sentence, but true.** The
   sentence "no such window exists with `d_N > d*(G,M)`" needs every `D > d*`
   to violate the display, not only `d*`. The proof says only "exponential vs
   linear". It is true: `f(D+1) = 3 f(D) + M L3^{P+1}(2D + 2 log2(M+1) - 1)
   + 2MG > 0` whenever `f(D) > 0` and `D >= 1`. One line should be added.
3. **(v) "stretch ... with mantissas <= B" is ambiguous about the last
   anchor. Severity: low. Not load-bearing under the intended reading.**
   (iii) requires `m_n, m_{n+1} <= M` on each of the `P+1` hops (`P+2` anchor
   mantissas). Read with each hop carrying both its mantissas, as the setting's
   hop type `(m', m, 2^g - 1)` does, (v)'s display is exactly (iii)
   contraposed. Under the alternative reading (only the `P+1` hop-start
   mantissas bounded), the last hop's type is not pinned inside `S x S x [G]`
   and the pigeonhole over `P+1` hops gives no collision; the proof would then
   need `P+2` hops. Recommend "(all anchor mantissas the stretch touches)".
4. **Displayed `d*` uppers are correct but two are not sharp. Severity:
   informational.** Exact values with certified brackets: `d*(1,9) = 17`,
   `d*(2,9) = 27`, `d*(3,27) = 256`. The statement writes `<= 17, 28, 261`
   and labels them "with the 8/5 upper certificate", which is accurate.
5. **Evidence covers ingredients, not the composition. Severity:
   informational; disclosed in `_index.md`.** `main.py` verifies THEOREM U,
   LTE, the sparsity grid, both pinch legs, the telescope identity and the
   f-bracket on finite data, and pins the `d*` arithmetic to the statement's
   numbers. It cannot detect an error in the pigeonhole count, the collision
   step, the asymptotics, or clauses (iv)-(vi): planted control `p7` (wrong
   display constant plus matching pin) passes with exit 0. The stretch-scan
   legs `S6_no_violating_window_*` have no failing input on this battery (the
   index says so; longest stretch 9 against 589). The four mutation controls
   do fire and are exit-determining as stated.
6. **(vi) strict inequality fails at `N = 0`. Severity: nit.** "Over any `N`
   consecutive hops ... `sum_{n<N} eps_n < log2(N+1)`" reads `0 < 0` at
   `N = 0`; `N >= 1` is intended.
7. **Redundant terms, harmless. Severity: informational.** `D_0 > G` always
   (`1/(L3-1) > 1`), so `max(D_0, G)` is `D_0`; the `+G` slack in (iii)'s
   display is unnecessary since the colliding hops share `g` (the proof says
   so).
8. **"Bank spike of size `S`" must be read in `log2` units. Severity: low,
   wording.** The certificate "deficit `>= S - log2(N+1) - log2 m_0`" is exact
   with `S = log2 m_N`; with `S = m_N` it would be false. The paragraph
   identifies the bank with `log2 m`, so this is the intended reading.
9. **(ii)'s implication and (iii)'s window hypothesis have no single-hop
   instances in searched ranges. Severity: informational.** No hop with
   `d <= 400`, `g <= G`, `m, m' <= M`, `d > D_0` exists at the three displayed
   inventories; the hypothesis is met only along a bounded-data tail with
   `d_n -> infinity`, which is where (iv) uses it. Not a defect.

No finding refutes the frozen statement or breaks a load-bearing step.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** Every clause carries its
  quantifier; (iii) is windowed and hypothesis-carrying.
- induction presupposing termination: **not present.** The hop-by-hop depth
  induction runs over a finite window with a stated base `d_N > D_0`.
- probabilistic or averaging heuristics as proof: **not present.**
- circular use of a statement equivalent to the claim: **not present.** THEOREM
  U, LTE and L29(i) are elementary and re-derived; L683 is deeper and not
  equivalent to any clause.
- exceptional sets dropped from density arguments: **inapplicable** (no
  density argument).
- finite verification cited as more than base-case coverage: **not present.**
  The evidence index explicitly says the exclusion is proved, not tested.
- convergence of a relaxed or averaged system for the actual objects:
  **not present.**

Named patterns:

- Model-class transport instead of entailment: **inapplicable.**
- Uniformity over an infinite family from finitely many instances: **not
  present.** The `o(P)` is stated inventory-scoped (fixed `M`); the statement
  explicitly denies an inventory-free asymptotic and gives the `M = 1`
  counterinventory, which I confirmed.
- Extremal claims audited in the claim's own units: **checked.** The `d*`
  values were recomputed as least violating `D` with certified rational
  brackets (attack 9); `alpha`, `1/(L3-1)`, the ratio 4.08 and the domination
  boundary `M >= 5` were recomputed (attack 10).
- Consequence sentences are claim surfaces: **checked separately.** "No such
  window exists with `d_N > d*`" (Finding 2, true), "hence `d' > d`" (attack
  4), (iv) and (v) as consequences of (iii), the "certifies accumulated
  deficit" sentences (Finding 8), and the NOT-claimed scope sentence
  (Finding 1, wording overreach, not a refutation).
- Carry hypotheses actually used: **satisfied.** Bounded `(g, m)` inventory is
  stated in every clause that uses it; divergence and L683 are named exactly
  where consumed.
- A composition inherits its unproved premises: **see (e).** L379 and L29 are
  tier 0; their consumed content is re-derived here; L683 is tier 2.
- Reproducibility notes are claims: **verified.** Exit 0, `ALL CHECKS PASS`,
  the counts, the stretch lengths and the mutation-forcing sentence all
  reproduce (attacks 16, 17).
- Verifier quotations are claims: **not checked.** `evidence/_index.md`
  summarizes a prior verification pass; the `evidence/verify/` folder was
  outside the read set (Limitation 3).
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **satisfied.** `d_star` raises on
  cap exhaustion; its substitutes (`8/5`, `bit_length`) are upper bounds, so
  its output is a certified upper; my independent bracket agrees.
- A harness leg with no failing input is decoration: **partly present,
  disclosed.** `S6_no_violating_window_*` cannot fail on this battery (index
  says so). `S1_mutation_carry_reversed_fires` fires on every hop trivially.
  Every other leg has a failing input (demonstrated by `p9`, `p10`, `p11`).
- A gate that reads caches: **not present.** `main.py` recomputes everything
  from raw orbits each run.
- 2-adic conjugacy misuse (Collatz-specific): **inapplicable.** All objects are
  integer orbits.

The two neighboring disciplines: no statistical inference is made; the
evidence's coverage matches its stated scope (Finding 5).

## (c) Weakest steps, re-derived

1. **Strict depth increase through the window and the upper-leg
   applicability.** Hop `n` with `g_n <= G`, `m_n, m_{n+1} <= M`:
   `2^{d_{n+1}+g_n} m_{n+1} > 3^{d_n}` gives `d_{n+1} > L3 d_n - g_n - log2
   m_{n+1} >= L3 d_n - C`; if `d_n > C/(L3-1)` then `L3 d_n - C > d_n`. Since
   `D_0 > G`, every window depth exceeds `G`, so `2^{g_n} <= 2^G <= 2^{d_n-1} <
   3^{d_n}` and `2^{d_{n+1}+g_n} m_{n+1} < 3^{d_n}(m_n + 1)` gives
   `d_{n+1} < L3 d_n + log2(M+1)`. Iteration:
   `d_{N+k} < L3^k d_N + log2(M+1)(L3^k - 1)/(L3-1) < L3^k(d_N + 2 log2(M+1))`.
2. **Collision.** Shared type `(mu, mu', c) = (m', m, 2^g - 1)` at hops
   `n_1 < n_2`, solutions `(d_{n_i+1} + g, d_{n_i})`, distinct since
   `d_{n_1} < d_{n_2}`. (i): `Delta a 3^{v_3(m')+1} >= 2 3^{d_{n_1}} >= 2
   3^{d_N}`. `3^{v_3(m')+1} <= 3M`; `Delta a = d_{n_2+1} - d_{n_1+1} <=
   d_{N+P+1} - 1`. So `2 3^{d_N} < 3M L3^{P+1}(d_N + 2 log2(M+1))`, which is
   the display with strict inequality and without the `+G`.
3. **Least violating `D` is the threshold.** Finding 2's one-line recursion.

## (d) Strongest attack

The strongest attack was on the composition in (iii): trying to make the
pigeonhole or the collision fail. Routes tried: (1) a hop type that does not
determine `g`, so that the two colliding hops could have different `g` and
`Delta a != Delta d'`: impossible, since `c = 2^g - 1` determines `g`; the
`+G` slack would cover it anyway. (2) Two colliding hops with equal depths, so
that (i) does not apply: excluded by strict increase, which needs
`m_{n+1} <= M` on every window hop, which the hypothesis supplies. (3) A
window whose last hop lacks the upper leg because `2^{g} > 3^{d}`: excluded
since `d_n > D_0 > G`. (4) Breaking `3^{v_3(mu)} <= mu`: trivial. (5) Making
the least violating `D` not a threshold: Finding 2 shows violation is
monotone. (6) Undercutting the displayed uppers 17/28/261 by exact
recomputation with certified brackets: the exact `d*` are 17, 27, 256, all
`<=` the displays. (7) Breaking (i) itself outside the author's grid (both
lanes, any `c`, `v_3(mu)` up to 5, even `mu`): 1,907 pairs, 0 violations,
180 tight. Every route failed. The one true statement the proof leaves
unwritten (monotone violation) is a one-line recursion.

The strongest attack on (vi) succeeded only against the wording of the scope
sentence, not the display: the trivial cycle violates `sum eps_n < log2(N+1)`
for `N >= 9`, and the display excludes it by its pairwise-distinct hypothesis
(Finding 1).

## (e) Dependencies

Standing read from `standing_rows.md` as of 2026-09-18; no live ledger was
available in the read set (Limitation 2), so the frozen reading is the only
reading reported.

| Premise | Row as of 2026-09-18 | Consumed content | Load-bearing | Uses more than stated? |
|---|---|---|---|---|
| L379 | proved, **tier 0** | THEOREM U hop identity; f-bracket `f in [1 + 1/(2x'+1), 1 + 1/x')`; anchor convention on `T` | Yes, every clause | No. Both consumed facts appear verbatim in the statement field; both were re-derived here from the `T` definition (attacks 1, 2). Nothing about cycles or the dagger lemmas is used. |
| L29 | proved, **tier 0** | (i) only: unbounded `C`-orbit has values `-> infinity`, pairwise distinct | Yes, (iv), (v), (vi)'s distinct-values case | No. Only clause (i) is used; the transport `C -> T` is the proof's own and is valid; the consumed content is elementary and was re-derived on `T` directly (attack 11). |
| L683 | proved, **tier 2**, `Collatz.L683.claim` | convergence of `sum 1/x_p` over odd points of a divergent positive `T`-orbit, same map convention | Yes, (vi)'s divergent-orbit constant only | No. The proof uses exactly the FLOOR sentence and none of L683's downstream remarks. |

Under the contract's strict (e) rule, the two tier-0 load-bearing citations
(L379, L29) fail the audit for a tier-1 warrant. The reviewer notes for the
grader that the content consumed from each is elementary and was
independently re-derived in this report, so the mathematical verdict below
does not rest on any unverified assertion of those pages; the grader decides
what standing this warrants. L683 satisfies (e).

## Verdict

**refutation-failed.** No clause of the frozen statement is refuted and no
load-bearing step of the proof is unsupported. The findings are wording
precision (Findings 1, 3, 6, 8), one unwritten but trivially true step
(Finding 2), and informational notes on sharpness and evidence coverage
(Findings 4, 5, 7, 9). Dependency standing under (e) is as recorded above:
two load-bearing tier-0 citations whose consumed content is elementary and
re-derived here.

## Limitations

1. The `wiki/anatomy.md` evidence contract section was outside the
   commissioned read set (only "Tiers" was named); evidence coverage was
   judged against `wiki/verification.md`'s checklist.
2. No live `collatz/lemmas.md` or `collatz/standing.md` was in the read set;
   dependency standing is the frozen `standing_rows.md` as of 2026-09-18. If
   any premise's standing changed after that revision, the grader must apply
   the live reading.
3. `evidence/_index.md` summarizes a prior verification pass and links to
   `evidence/verify/`; that folder, its report and grade were not opened, so
   the index's characterization of that pass is unverified here (the
   "verifier quotations are claims" item is marked not checked).
4. The claim's card file `_index.md` was not read; the statement field was
   read from `statement.md`, and no conventions paragraph beyond the statement
   field was found by the extraction. The paths given as repository-relative
   are as the extraction files and `standing_rows.md` name them.
5. Clause (iii)'s hypothesis has no single-hop witnesses in the ranges
   searched, so the display could not be exercised on real orbit data; it was
   verified by proof only, which is what the claim and its evidence index
   assert.
6. No independent check of L683 was attempted (tier 2, consumed as stated).

## Independence

- Fresh context: this session was given only the assignment text, the frozen
  extraction folder, `wiki/verification.md`, and `wiki/anatomy.md` "Tiers".
  It did not author, co-author or previously build on L579, L379, L29 or L683.
- Material actually read: the eight extraction files listed in the subject
  block, the two law-page reads, and the import lines of `evidence/main.py`
  (which showed no `tools` import, so `tools/` was not read).
- Frozen subject unchanged: all work was done on the extraction copy; the
  worktree and the main checkout were not modified, and no file under them was
  created or deleted. Reports and code lived only in scratch outside the
  repository at review time.
- No messages were received or sent; no delegation; no search of the
  repository tree; no other cards, research pages, reviews or grades were
  opened.
- Reviewer identified by role and model only: fresh-context session, Claude
  Fable 5.1.
