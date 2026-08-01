# 130.4 Survey — Angle 4: pricing the growing look-back backward toll

**Charge.** Price the flagged possible-and-unpriced growing look-back
variant of the backward toll (route page, honest scope, verbatim:
"Growing look-back `m(i) ≈ 0.2·d_i` is possible-and-unpriced, flagged,
not coverage.").

**Tier-0 law compliance.** Everything below is facts and graded-lead
input — never a claim of record; no tier is asserted for anything
produced here. Rows consumed are read live from `math/lemmas.md` at the
time of writing: L604 (proved, tier 0 — candidate proof,
author-recorded), L605 (proved, tier 0), L577 (proved, tier 1), L614
(proved, tier 0; **READ-ONLY** — a pending surface re-check rides it;
cited, never consumed), L527 (open). Every statement built on L604/L605
inherits their tier-0 candidate-proof standing and says so.
Quantifier convention: L527's horn is the TENDING form
(eventually-always past every bound); anything quantified against
merely-unbounded depths overlaps H2 and is flagged as such below
wherever it could arise.

**Sources read whole (paths, this worktree):**

- `math/spine_potential/L527_g1_tower_kill/routes/backward_toll_window/_index.md`
  (BW-1..BW-4, sign-site, honest scope incl. the flag, closed lanes).
- `math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md`
  (the fixed-look-ahead ceiling wall with its measured margin grid;
  escapes (a)/(b); the horizon clause; the cylinder-coordinate PRE-KILL
  box; the saturation-demand record and escape-(ii) pricing wall; the
  corrected 3-adic dictionary with the `a = b` cancellation face).
- `math/g1_tower/L604_toll_transfer_seed_lift/_index.md` (the hit
  recurrence `2^{A_j}H_{j+1} = 3^{d_j}H_j + e_j`, the run law, the
  transfer, the sign-site).
- `math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/_index.md`
  (the toll-corrected deficit criterion:
  `Λ_i = 3^{O_i} + C_{t_i}`, `δ_i = ⌊log₂Λ_i⌋ − t_i − d_i`,
  `δ̂_i = ⌊O_i log₂3⌋ − t_i − d_i`; the bracket
  `log₂(M+1) ≥ ρ_i − δ_i − 2` under `δ̂_i ≥ 0`).
- `math/lemmas.md` rows L527, L577, L604, L605, L614 (live).

**Notation.** `α = log₂3 = 1.5849625007211562…` (never consumed as a
float: every decisive comparison below is an exact integer certificate
`3^a` vs `2^b`, and `⌊xα⌋` is computed exactly as
`bit_length(3^x) − 1`). Blocks `(d_j, g_j)`, carries
`e_j = 2^{g_j} − 1`, `A_j = g_j + d_{j+1}`. The staircase = L614's
family: `d_{i+1} = d_i + 1`, `g ≡ 1`, `d_0 ≥ 4` (family definition
only; none of L614's clauses are consumed).

**Computational spot-checks** (exact integers, stdlib only):
`tmp/survey_1304_04/probe.py` and `tmp/survey_1304_04/probe2.py` in
this worktree; both print green; runtimes 3.8 s and 1.1 s. Every
decisive claim below is stated as arithmetic; the probes only confirm
the algebra on finite instances.

---

## 1. Findings

### 1.1 The instrument at growing look-back (BW-1′), and the nested-tower lemma

Composing L604's hit recurrence backward across the `m` blocks before
run `i` (exactly the route's BW-1, no change to the algebra):

    2^{K} H_i = 3^{D} H_{i−m} + E^{(m)},
    D = D^{(m)} = Σ_{j=i−m}^{i−1} d_j,   K = Σ_{j=i−m}^{i−1} A_j,
    E^{(m)} = Σ_{k=1}^{m} 3^{σ_k} 2^{κ_k} e_{i−k},

where, walking down from the top, the composition step is
`E ← 3^{D_partial}·e_j + 2^{A_j}·E` — so each monomial carries exactly
one carry, the bottom block's monomial carries the 3-power `3^0`, and
the 3-powers strictly increase toward the top of the window (each step
up adds `d_j ≥ 1` to every earlier monomial's exponent). Reducing mod
`3^D` kills the unknown `H_{i−m}`:

    (BW-1′)   H_i ≡ ε_i^{(m)} := [E^{(m)}·2^{−K}] (mod 3^{D})  — word-computable, seed-free,

for **any** `m ≤ i` (the window may not pass the first anchor). The
growing variant sets `m(i) = ⌈c·d_i⌉ ∧ i` with parameter `c`.

**Nested-tower lemma (derived here; four lines).** For `m' ≤ m ≤ i`:

    ε_i^{(m)} ≡ ε_i^{(m')}  (mod 3^{D^{(m')}}).

*Derivation.* Split the `m`-window at run `i−m'`: over the lower
`m−m'` blocks `2^{K''}H_{i−m'} = 3^{D''}H_{i−m} + E''`; over the upper
`m'` blocks `2^{K'}H_i = 3^{D'}H_{i−m'} + E'`. Multiplying the upper
identity by `2^{K''}` and substituting the lower gives
`2^{K'+K''}H_i = 3^{D'+D''}H_{i−m} + (3^{D'}E'' + 2^{K''}E')`, so
`E^{(m)} = 3^{D'}E'' + 2^{K''}E'` with `K = K'+K''`, `D = D'+D''`.
Reduce mod `3^{D'}`: `E^{(m)} ≡ 2^{K''}E'`, hence
`ε^{(m)} ≡ 2^{K''}E'·2^{−K'−K''} = E'·2^{−K'} = ε^{(m')}`. ∎

So the growing-`m` congruence family is a **consistent nested tower**:
`ε_i^{(m)}` determines `ε_i^{(m')}` mod `3^{D^{(m')}}` for every
`m' < m`. Verified exactly at `i = 60`, all pairs
`m ∈ {5,12,30,55}`, `m' ∈ {1,3,5,12,30}` (probe, "nested tower … OK").
The congruence itself was verified on realized data at **all** window
sizes: 78,000 checks (every odd seed 3..201, 400-step prefixes, every
interior `i < 40`, every `m ≤ i`), zero failures; the wrong-carry
mutation (`e_j → 2^{g_j}+1`) fails 116/116 windows.

### 1.2 The two constants on the staircase (the exact fight)

**Deficit constant — DERIVED HERE.** Neither the door nor the route
pins the staircase deficit constant: the nearest print is the door's
size-argument-wall display `δ̂_i/d_i → (α−1−β)/(R−1) − 1` for geometric
`(R, β)`, which **diverges** as `R → 1` and is inapplicable. From the
deficit criterion's definitions on the staircase word: `d_i = d_0 + i`,
`g ≡ 1` gives exactly

    O_i = Σ_{j<i} d_j = [d_i(d_i − 1) − d_0(d_0 − 1)] / 2   (exact),
    t_i = O_i + i,
    δ̂_i = ⌊αO_i⌋ − t_i − d_i = (α−1)O_i − 2i − d_0 − frac,  frac ∈ [0,1)
        = ((α−1)/2)·d_i² − ((α+3)/2)·d_i + [d_0 − ((α−1)/2)d_0(d_0−1)] − frac.

**Staircase deficit constant: `(α−1)/2 = 0.2924812503605781…` per
`d_i²`,** with linear term `−((α+3)/2)d_i` and explicit constant.
Also `δ_i = δ̂_i + O(1)`: `δ_i − δ̂_i = ⌊αO_i + log₂(1+S_i)⌋ − ⌊αO_i⌋`
with `S_i = C_{t_i}/3^{O_i} ≤ Σ_j 2^{−(δ̂_j + d_j)}`, a convergent sum
on the staircase (each block's letters contribute
`≤ 2^{t_j − αO_j} = 2^{−(δ̂_j+d_j)}` up to a factor `< 3`); measured
`δ − δ̂ ∈ {1, 2}` at every tabulated anchor. Sub-criticality
`δ̂_i ≥ 0` holds from `i = 4` at `d_0 = 4` (measured onset:
`δ̂ = −4, −4, −3, −2, 0, 3, 6, 10` at `i = 0..7`), and in general from
the explicit quadratic once `((α−1)/2)d² ` dominates — the criterion's
hypothesis is eventually-always on this family.

**Supply constant (window sum — an arithmetic run).** The `m` depths
before run `i` are `d_i − 1, d_i − 2, …, d_i − m`:

    D^{(m)} = m·d_i − m(m+1)/2      (exact),

and at `m = ⌈c·d_i⌉` (write `m = cd_i + r`, `0 ≤ r < 1`):

    D^{(m(i))} = c(1 − c/2)·d_i² + (r − c(2r+1)/2)·d_i + O(1).

**Supply constant: `c(1 − c/2)` per `d_i²`** (times `α` on the pinch's
left side) — confirming the flag's `D ~ c(1 − c/2)d_i²` display exactly.

**The pinch margin (BW-2′).** The pinch is the route's verbatim BW-2
with `D = D^{(m(i))}`: either `H_i = ε_i^{(m(i))}` exactly, or
`H_i ≥ 3^D` and the deficit criterion's bracket (under `δ̂_i ≥ 0`)
gives `log₂(M+1) ≥ ⌊Dα⌋ − δ_i − 2` for every positive realizer `M`.
On the staircase:

    ⌊D^{(m(i))}α⌋ − δ_i = ((1 − α(1−c)²)/2)·d_i² + O(d_i).

**Threshold (exact).** The margin tends to `+∞` (eventually-always,
from the quadratic display) iff

    α·c(2 − c) > α − 1   ⟺   (1 − c)² < 1/α   ⟺   c > c* := 1 − α^{−1/2} = 1 − √(log₃2).

    c* = 0.2056891329136573…

Companion closed form: the forward-orientation growing threshold is
`√α − 1 = 0.2589528…` (§1.6), and `(1 + c*_forward) = 1/(1 − c*_backward) = √α`.

**Exact rational certificates (same certificate class as the corpus's
`3^d` vs `2^k` certificates):**

| `c` | fires iff | certificate | verdict |
|---|---|---|---|
| `1/5` (the flag's figure) | `(4/5)²α < 1` ⟺ `3^{16} < 2^{25}` | `3^{16} = 43,046,721 > 33,554,432 = 2^{25}` | **FAILS** — margin `→ −∞` at rate `((16α−25)/50)d² = 0.0071880…·d²` |
| `21/100` | `6241·α < 10000` ⟺ `3^{6241} < 2^{10000}` | `⌊6241α⌋ = 9891 < 10000` | **fires**, `+0.0054125·d²` |
| `1/4` | `9α < 16` ⟺ `3^{9} < 2^{16}` | `19,683 < 65,536` | **fires**, `+0.054229·d²` |
| `1/2` | — | — | fires, `+0.301880·d²` |
| `c → 1⁻` | — | — | fires, `→ +d²/2` (the supremum) |

**The flag's own figure `c ≈ 0.2` is below threshold.** The
possible-and-unpriced variant, priced, covers the staircase exactly on
the band `c ∈ (1 − 1/√α, 1)` — and `0.2` is outside it by
`0.0056891…`. Measured (exact integers, `d_0 = 4`): at `c = 1/5` the
margin rises through the linear transient (+89 at `d = 44`, +196 at
`d = 164`), peaks, and flips sign between `d = 324` (+17) and `d = 334`
(−7) — the fitted transient `−0.0071880d² + 2.396d − 3.6` predicts the
zero at `d ≈ 333` — then falls away (−211 at `d = 404`, −830 at
`d = 544`). At `c = 21/100` the margin climbs monotonically at the
tabulated anchors: +1206 (`d = 304`), +1696, +1821, +2513, +3273
(`d = 544`). Measured `margin/d²` at `d = 304` matches the predicted
coefficient to the expected `O(1/d)` drift for every `c` tabulated
(e.g. `c = 1/4`: measured `+0.061104` vs asymptote `+0.054229`;
`c = 9/10`: `+0.497457` vs `+0.492075`).

**Fixed `m` fails everywhere on this family, for every fixed `m`:**
`αD^{(m)} = αm·d_i + O(1)` is linear against the quadratic deficit —
margin `→ −∞`. The anchor-keyed form fails too, structurally: on the
staircase **every** anchor is pd (scores strictly decrease — this is
L614(a)'s content, re-derivable in two lines from L577(A) and
`B_{r_{i+1}} − B_{r_i} = 3d_{i+1} − 5d_i − 2 < 0`), so "the window from
the previous pd anchor" is the window from the immediately previous
anchor: `m = 1`. The residual named by the route is real for the
anchor-keyed form, and growing `m` with `c > c*` is, on this pricing,
the first backward-window parametrization that clears it.

### 1.3 Coverage law (BW-3′): the three shape classes

Legend: "supply" = `αD` at the stated window; "deficit" = leading term
of `δ_i` (=`δ̂_i + O(1)` in every case below).

| shape | deficit (leading) | fixed `m` | growing window | growing-window threshold |
|---|---|---|---|---|
| geometric `(R, β)`, `R > 1`, sub-critical | `[(α−1−β)/(R−1) − 1]·d_i` (linear) | fires at `m ≥ m*(R,β) = ⌈log_R(α/(R+β))⌉`, finite (re-derived below) | fires for **every** `c > 0`; margin `→ ((R+β)/(R−1))·d_i` | `c*(geom) = 0` |
| interpolating `d_{i+1} = d_i + ⌈d_i^θ⌉`, `g ≡ 1`, `0 < θ < 1` | `((α−1)/(2−θ))·d_i^{2−θ}` | fails (supply `αm·d_i` linear vs `d^{2−θ}`, `θ < 1`) | `m = ⌈c·i⌉` (fraction of history; see legality note): fires iff `c > c*(θ)` | `c*(θ) = 1 − α^{−(1−θ)/(2−θ)}` |
| arithmetic staircase (`θ → 0`; L614 family) | `((α−1)/2)·d_i²` | fails for every fixed `m`; anchor-keyed = `m = 1` fails | `m = ⌈c·d_i⌉`: fires iff `c > c*` | `c* = 1 − α^{−1/2} = 0.2056891…` |

**Geometric re-derivation (one line, so the growing law demonstrably
contains the route's law).** `D^{(m)} = d_i(1 − R^{−m})/(R−1)·(1+o(1))`;
pinch fires iff `α(1 − R^{−m}) > (α−1−β) − (R−1)` iff
`α·R^{−m} < R + β` iff `m > log_R(α/(R+β))` — exactly the route's
`m*(R, β)`, with the growing window the `m → ∞` limit: margin per
`d_i` is `(R+β)/(R−1) > 0` always. Coverage strictly contains fixed-`m`
coverage and loses the threshold entirely.

**Interpolating derivation.** `i(d) ≈ d^{1−θ}/(1−θ)`,
`O(d) ≈ d^{2−θ}/(2−θ)`, `t_i + d_i = O_i + i + d_i` with
`i, d = o(d^{2−θ})`, so deficit `= ((α−1)/(2−θ))d^{2−θ}(1+o(1))`.
**Legality note:** the linear-in-`d` window `m = ⌈c·d_i⌉` is eventually
ILLEGAL on every `θ > 0` shape — `m ≤ i ≈ d^{1−θ}/(1−θ)` fails at
large `d` — so the correct growing parametrization is
fraction-of-history `m = ⌈c·i⌉` (on the staircase the two coincide up
to `d_0`). Window bottom index `(1−c)i` has depth
`(1−c)^{1/(1−θ)}·d`, so
`D = (d^{2−θ}/(2−θ))·[1 − (1−c)^{(2−θ)/(1−θ)}]`, and the fight
`α[1 − (1−c)^{(2−θ)/(1−θ)}] > α − 1` gives

    c*(θ) = 1 − α^{−(1−θ)/(2−θ)}.

Checks: `θ → 0` recovers `c* = 1 − α^{−1/2}` (staircase); `θ → 1`
gives `c* → 0` (geometric limit — any positive fraction of history).
`c*(1/2) = 1 − α^{−1/3} = 0.142317…`; measured at `i = 400`
(`d = 41,006`, exact `δ̂`-margins): sign flips between `c = 1/10`
(margin/`O_i` = −0.1522; predicted −0.1554) and `c = 1/7 = 0.14286`
(+0.0113; predicted +0.0019, just above threshold), with three-decimal
agreement at `c ≥ 1/5` (`c = 1/4`: measured +0.3314, predicted
+0.3313; `c = 1/2`: +0.8027 vs +0.8019).

**One-parameter summary.** Writing every shape's history fraction as
`c`, the growing backward window fires iff the window's withheld-history
factor beats `1/α`:

    (fraction of 3-adic depth-mass withheld) = (1−c)^{(2−θ)/(1−θ)} < 1/α,

with the geometric class at the `θ → 1` boundary (threshold 0) and the
staircase at `θ → 0` (threshold `1 − 1/√α`). Fixed `m` is the `c = 0`
edge and covers exactly the shapes whose deficit is linear (`R > 1`).

### 1.4 The kill condition (BW-4′) and the open input on the staircase

(KC) is unchanged in form — it never touches the window parameter:

    (KC_i)  v₂(3^{d_i}·ε_i^{(m(i))} + 2^{g_i} − 1) = g_i + d_{i+1},

demanded of the forward continuation `0^{g_i}1^{d_{i+1}}` (runs
maximal). On the staircase `g_i = 1`, `d_{i+1} = d_i + 1`: demanded
valuation `d_i + 2`, i.e. one demanded `(d_i + 3)`-bit pattern
(`3^{d_i}ε_i ≡ 2^{d_i+2} − 1 (mod 2^{d_i+3})`).

**The minimal open quantum survives growing `m`, verbatim.** `H_i` is
odd by construction. If `ε_i^{(m(i))}` is EVEN at anchor `i`, the exact
face `H_i = ε_i` is impossible, so `H_i ≥ 3^{D^{(m(i))}}` and every
realizer pays `log₂(M+1) ≥ ⌊D^{(m(i))}α⌋ − δ_i − 2` — the margin of
§1.2. Hence the kill, in the route's contrapositive shape with
quantifiers exact (do-not-weaken):

> **Kill display (lead language, tier 0 by inheritance from L604 and
> the route's bracket).** Let `w` be the staircase word (`d_0 ≥ 4`),
> fix `c ∈ (1 − α^{−1/2}, 1)`, `m(i) = ⌈c·d_i⌉ ∧ i`. The pinch margin
> `⌊D^{(m(i))}α⌋ − δ_i → ∞` **eventually-always** (for every `B` there
> is `I` with margin `> B` for ALL `i ≥ I`; the quadratic display). If
> `ε_i^{(m(i))}` is even at **infinitely many** `i` — one bit per
> anchor — then no nonnegative integer realizes `w`.

The failure clause is `i.o.`; the pinch clause is eventually-always;
nothing is quantified against merely-unbounded depths (no H2 overlap:
the instrument consumes no orbit hypothesis at all — it runs on the
designed word; the word's own H1 status, in TENDING form, is L614(b)'s,
cited read-only and not consumed by the kill).

Measured on the staircase at `c = 1/4` windows (anchors 6..65): (KC)
holds **0/60** — the instrument separates designed data at every
checked block, as at fixed `m` — and `ε_i` is even 29/60 (`≈ 1/2`,
fair-coin-like; kill-favorable but only heuristic).

### 1.5 Keying and legality (charge ii)

**Designed-word side: no new legality argument is needed.** The
composition is finitely many applications of L604's recurrence to
blocks the word supplies; `m(i)` is just a number. The only structural
constraint is **window existence** `m(i) ≤ i`, with exact onset on the
staircase: the least `i` with `⌈c(d_0 + i)⌉ ≤ i`, i.e.
`i₀(c, d_0) = ⌈c·d_0/(1−c)⌉ + O(1)` (at `c = 1/5`, `d_0 = 4`:
`i₀ = 1`). Note `c = 1` is illegal on the staircase at every `i`
(`d_i = d_0 + i > i`): full look-back is approached only as the
`c → 1⁻` limit — which is load-bearing for the tautology audit (§1.7).

**Orbit side: growing `m` DOES need a new keying argument, and it is
absent — stated exactly.** The route's anchor-keyed legality argument
does three jobs at fixed/anchor-keyed look-back: (1) L577(F) (pd-anchor
recurrence, tier 1) guarantees the previous pd anchor exists; (2) along
the H1 horn (TENDING form only) the previous pd depth tends to
infinity, keying `D ≥ d_prev-pd → ∞` to the horn's own quantity;
(3) pd-legality caps filler before an anchor at `≤ 1.5·L` letters, and
maximal filler drives the word super-critical, where THEOREM R2 kills
it. For a growing window spanning `⌈c·d_i⌉` anchors, (1) and (3) have
analogues, but (2) does not: H1's tending form bounds the depths of
**pd** anchors late in the orbit; the window crosses ALL intermediate
anchors, whose depths H1 does not floor above 1. The horn-supplied
guarantee is therefore only `D^{(m)} ≥ m = c·d_i` (each depth `≥ 1`) —
LINEAR, i.e. no better than what the fixed anchor-keyed window already
keys. The quadratic supply on the staircase is **word data**: read for
free on a designed word, unavailable as a horn-keyed guarantee on an
orbit without a new input — a lower bound on the trailing-window depth
SUM along H1 horns, which neither L577 nor H1's tending form supplies.
(Any attempt to key it to "depths seen so far" on an orbit with
merely-unbounded rather than tending depths would overlap H2 — flagged.)
The filler-cap analogue transfers as a dichotomy rather than a cap:
a trailing window that is gap-heavy (depth-sparse) pushes `δ̂` down
toward super-critical ground, which is THEOREM R2's territory; whether
the two prongs (depth-dense ⇒ pinch; gap-heavy ⇒ R2) CLOSE over all
`R → 1` schedules is exactly the front's successor-wall business and is
not asserted here (fence (b); §3 independence).

**What stays free (the ledger's legality half):** the window reads
already-fixed letters — past-determined data. No pd decision is
consumed, no look-ahead is scheduled, the horizon clause is never
invoked, and the pre-kill box's status is unchanged from fixed `m`: the
congruence alone is a cylinder-coordinate identity (satisfied by every
realizer — verified above on 78,000 realized windows at every legal
`m`); the exclusion content rides the size dichotomy (escape (i),
archimedean-vs-2-adic: `H_i ≥ 3^D` against the seed bracket) plus the
cross-segment mismatch, both untouched by the window's growth.

### 1.6 Cost ledger (charge iv)

Baseline for contrast — escape (a), verbatim from the route's closed
lanes: "escape (a)'s horizon accounting CLOSES (required/budget ≈
0.082) but its deliverable is family counting whose deficit term is the
scheduled singleton — a lawful uniformizer, structurally never the
kill, leaving (b) as the only self-sufficient escape of the ceiling
wall." (The 0.082 figure appears only there; no standalone print in
`math/` — grepped; cited as the route's record.) Look-AHEAD pays the
horizon's archimedean budget because pd/depth events are
future-determined at `O(log₂H_i)` reach; look-BACK pays no scheduling
budget at any `m ≤ i`.

**The growing-`m` ledger, explicitly:**

| item | fixed `m` | growing `m(i) = ⌈c·d_i⌉` |
|---|---|---|
| word-computability of `ε_i` | free | **free** (finite arithmetic on past letters; no future letter, no horizon, no archimedean budget) |
| congruence validity | every realizer, every window (identity) | unchanged — verified at all `m ≤ i` on realized orbits |
| pinch hypothesis | `δ̂_i ≥ 0` i.o. | unchanged in form; on the staircase holds **eventually** (onset `i = 4` at `d_0 = 4`) |
| window existence | `m ≤ i` (trivial for fixed `m`) | **paid**: onset `i₀(c,d_0) ≈ c·d_0/(1−c)`; `c < 1` strictly |
| orbit-side keying | previous-pd-anchor depth (L577 tier 1 + H1 TENDING) | **owed**: trailing depth-sum floor — absent (§1.5); designed words unaffected |
| (KC) demanded pattern | `g_i + d_{i+1} + 1` bits (forward letter) | **unchanged** — the demand never sees `m`; staircase: `d_i + 3` bits |
| minimal open quantum | `ε_i` EVEN i.o. — one bit per anchor | **survives, still one bit per anchor** (H odd vs ε even; §1.4) |
| adverse-event heuristic | `≈ d_i^{−7.2}` on `w*` (route's figure, cited) | staircase, full-(KC) reading: per-anchor `≈ 2^{−(d_i+2)}`, sum `= 2^{1−d_0}` — **geometric summability; improves**. Parity-only reading: per-anchor adverse `1/2`, but the kill needs only "even i.o.", which the fair-coin model grants a.s. |
| heuristic honesty | windows disjointish | **weaker independence model**: consecutive windows overlap in all but `O(1)` blocks, and `ε_{i+1}^{(m+1)} ≡ 2^{−A_i}(3^{d_i}ε_i^{(m)} + e_i) (mod 3^{D^{(m)}+d_i})` is a deterministic recursion — the parity of the LEAST representative is fresh each anchor (the modulus grows), but "fresh" is a model, labeled as such |

**One genuine change of quantum shape, flagged (also §3 O2):** the
growing-`m` parity bit is a **different bit** from the fixed-`m` parity
bit. By the nested-tower lemma `ε^{(m)} = ε^{(m')} + (multiple of
3^{D'})`, and the multiple's parity is unconstrained — parity is NOT
inherited under refinement. So "ε_i^{(2)} even i.o." and
"ε_i^{(⌈cd_i⌉)} even i.o." are independent one-bit demands; a prover of
the fixed-`m` lane does not automatically get the growing-`m` lane or
vice versa.

**Forward orientation at growing reach, for completeness (both
orientations priced, as the residual demands).** On the staircase the
forward window sum is `K_i^{(m)} = (m+1)(d_i+1) + (m+1)(m+2)/2`, so a
growing look-AHEAD `m ≈ c·d_i` gives `K ≈ c(1+c/2)d_i²` and clears the
ceiling (`K − 1 > δ_i`) iff `c² + 2c > α − 1`, i.e.
`c > √α − 1 = 0.2589528…`. But this purchase is dead twice over on the
door's own records: it consumes FUTURE letters at `Θ(d_i)` reach —
outside the horizon clause's log-depth exception, inside the recorded
dead-by-tautology (growing look-ahead scores are the signature of
non-realizability, never a finite proof) — and even where non-vacuous
the forward instrument still owes the saturation demand on `ρ_i`, which
the escape-(ii) pricing wall gates. The backward orientation at
`c > 1 − 1/√α` is legal, budget-free, and self-supplying (the size
dichotomy furnishes its own floor). The two thresholds satisfy the
identity `(1 + c*_fwd) = (1 − c*_bwd)^{−1} = √α`.

### 1.7 Tautology audit (charge iii) — verdict: no `c`-threshold in `(c*, 1)`; the line is `c = 1` and the quantifier shape

The recorded re-buy (route, verbatim): "Full look-back is the re-buy
((KC)-consistency at every scale is equivalent to the conclusion); the
look-back here is fixed or anchor-keyed, never unbounded."

**Fraction of history consumed.** On the staircase
`m(i) = ⌈c·d_i⌉ ≈ c·i`: a constant fraction `c` of all past anchors;
fraction of the total 3-adic depth-mass (modulus exponent)
`D^{(m(i))}/O_i → c(2−c)`; **withheld fraction `(1−c)² > 0`** for every
`c < 1`. The pinch needs `c(2−c) > 1 − 1/α` — i.e. the instrument works
exactly when the consumed depth-mass fraction exceeds
`1 − 1/α = 0.36907…`, while still withholding `(1−c)²` of it.

**The exclusion mechanism survives at constant-fraction history, for
every `c` with strictly-past windows.** Three separately checked
prongs:

1. **Cross-segment mismatch is `c`-independent.** The class
   `ε_i^{(m)} (mod 3^D)` is computed from blocks `i−m..i−1`; (KC)'s
   demanded value `g_i + d_{i+1}` reads the FORWARD letter — data not
   determined by the backward segment at ANY `m ≤ i`. Growing the
   window never consumes the letter being tested.
2. **Every check is finite-scale.** Each `(KC_i)` at window `m(i)` is
   one integer identity on a finite prefix; the kill quantifier is
   "fails i.o. against pinch clearing eventually" — never
   "(KC)-consistent at every scale", which is the conclusion-equivalent
   form. The `m → ∞`-at-fixed-`i` ladder (the forward wall's
   dead-by-tautology) cannot arise: `m` is capped at `i` structurally.
3. **The nested tower is consistent** (§1.1 lemma, verified): growing
   `m` strictly refines the fixed-`m` data — the family cannot
   manufacture a contradiction by internal inconsistency, so its
   exclusion content is genuinely the size dichotomy + (KC), same as
   fixed `m`.

**Where the line actually is.** Two boundaries, both explicit: (a)
`c = 1` (full look-back): the withheld fraction hits 0; on the
staircase this is simultaneously ILLEGAL (`m(i) > i`); at `m = i`
exactly (the `c → 1⁻` limit) the margin identity degenerates to
bookkeeping — `⌊O_iα⌋ − δ̂_i = t_i + d_i` identically, the pinch
"fires" on EVERY word, and the exact face becomes "the word's own
prediction reconstructs `H_i`": demanding (KC)-consistency there at
every scale is the recorded conclusion-equivalent. The audit therefore
prices the OPEN band `c ∈ (c*, 1)` and its endpoint behavior, and the
verdict is: **dead at `c = 1` (the recorded re-buy), alive on all of
`(c*, 1)`** — there is no interior `c`-threshold to name; (b) the
quantifier shape: any restatement of the kill as "(KC) holds at all
`i`" (instead of failure i.o.) re-buys the conclusion at every `c`.
The display to keep: kill = [pinch margin `→ ∞` eventually-always] ∧
[(KC) fails i.o.]; re-buy = [(KC) holds for all large `i` at exhausting
windows] ≡ conclusion.

### 1.8 Sign-site (the charge's mandatory question, answered)

**Where the `+1` enters, mechanism by mechanism:**

- **BW-1′ (the congruence):** every monomial of
  `E^{(m)} = Σ_k 3^{σ_k}2^{κ_k}e_{i−k}` carries exactly one carry
  `e_j = 2^{g_j} − 1`, and the carry IS the map's `+1` (run law:
  `T(x) + 1 = 3(x+1)/2` — the `+1` creates the even-step carry;
  L604 step (2)). Delete the `+1` and every `e_j = 0`, so
  `E^{(m)} ≡ 0` identically and the congruence degenerates to
  `3^D | H_i` — absurd for any fixed integer. Verified as a firing
  mutation (probe: `E == 0` identically under `e_j → 0`).
- **BW-2′ (the pinch):** the seed-side bracket's `+2^{t_i}` is the same
  `+1` transferred to the seed (L604 step (5) adds `2^t` to the
  cylinder identity). The `δ̂_i ≥ 0` step uses it only through
  `Λ_i = 3^{O_i} + C_{t_i}`.
- **BW-4′ ((KC)):** carries the current-gap carry `e_i` at L604's own
  site — the forward-letter side, untouched by the window parameter.

**Does the argument survive growing `m` (monomial count grows)?**
**Yes — because it rides only the BOTTOM carry's 3-adic unit-ness, at
every `m`.** The 3-valuations of the monomials are
`v₃(3^{σ_k}2^{κ_k}e_{i−k}) = σ_k + v₃(e_{i−k})` with `σ` strictly
increasing up the window (`σ_bottom = 0`, each step adds `d_j ≥ 1`).
On `g ≡ 1` ground (the staircase, and `w*`) every
`e_j = 2^1 − 1 = 1` — 2-adically the minimal toll, but 3-adically a
UNIT — so the valuation ladder is `0 < d_{bot} < d_{bot}+d_{bot+1} < …`,
strictly separated: by the ultrametric, `v₃(E^{(m)}) = 0` for EVERY
`m`, i.e. `ε_i^{(m)}` is a 3-adic unit — nonzero mod 3, let alone mod
`3^D`. The monomial count growing changes nothing: no two monomials
share a valuation, so no cancellation can occur at any window size.
Verified: `v₃(E) = 0` and `ε ≡ 2 (mod 3)` at all checked growing
windows (`i = 40, 120, 300`, `m = ⌈d/4⌉`). The backward window consumes
the `+1`'s additive PRESENCE (`E ≠ 0`, a unit), not its size —
confirmed at growing `m`. **General-word caveat, named exactly:** for
even gaps `v₃(e_j) = 1 + v₃(g_j/2)` (lifting the exponent — this is the
door's corrected 3-adic dictionary's `a`), and adjacent monomials can
collide exactly when `v₃(e_bot) ≥ d_{bot+1} + v₃(e_{bot+1})` — the
same `a = b` cancellation-face phenomenon the census dictionary
retains. On `g ≡ 1` families the face is empty; a growing-`m` mint for
general words must carry the face, as the dictionary does.

---

## 2. Applicability audit against the exact target

**Target:** the route's named residual — the arithmetic-staircase edge
`R → 1` (`d_{i+1} = d_i + 1`, `g ≡ 1`; L614's family), where
"accumulated deficit is QUADRATIC against LINEAR fixed-look-back supply
in both orientations."

- **Hypotheses matched:** the pinch bracket's `δ̂_i ≥ 0` holds
  eventually on the family (onset `i = 4` at `d_0 = 4`, exact
  quadratic display in general); windows legal from
  `i₀(c, d_0) = ⌈c·d_0/(1−c)⌉ + O(1)`; runs maximal by the word's
  form, so (KC)'s hypothesis (continuation `0^{g_i}1^{d_{i+1}}`) is the
  word's own next block. Nothing consumed beyond: L604's algebra
  (tier 0, candidate proof — carried disclosure), the deficit
  criterion's bracket (route material, tier 0), L577 only if the
  anchor-keyed reading is invoked (tier 1), and L614 cited READ-ONLY
  for the family's name and enemy status (its clauses are not consumed:
  the two facts used — every-anchor-pd and the quadratic deficit — are
  re-derived above from L577(A)/definitions).
- **Valuation normalizations:** `v₂`, `v₃` are the plain integer
  valuations; depth `d = v₂(x+1)` at run starts; `⌊xα⌋` exact via
  `bit_length(3^x) − 1`; all displays integer-exact with the stated
  `O(1)`/`O(d)` remainders explicit where they matter (the margin's
  `±2` bracket slack is inside the `O(d_i)`).
- **Quantifier audit (do-not-weaken):** kill = [(KC) fails at
  infinitely many runs] against [pinch margin → ∞ eventually-always] —
  the route's contrapositive shape preserved verbatim; the pinch's
  eventual-always is warranted by an explicit quadratic, not by an
  unbounded-depth premise; no clause anywhere quantifies against
  merely-unbounded depths (H2-overlap: none; the one place it could
  enter — orbit-side keying of `m(i)` to observed depths — is flagged
  in §1.5 and priced as an absent lemma).
- **Sign-site:** answered in §1.8 — each of BW-1′/2′/4′ sees the `+1`
  at a named site; the deletion mutation fires structurally at every
  window size; growing `m` preserves the unit-ladder argument on
  `g ≡ 1` ground and inherits the `a = b` cancellation face on general
  words.
- **Map placement (unchanged from the route):** designed-word /
  enemy-word territory, TIF* currency via L601. The clearance-rate
  map's rate-law gap (g1) demands realized orbits and **does not move
  on this pricing** — what moves is the residual-cell inventory: a
  landed growing-`m` kill of the staircase word would remove the named
  computable `C_res` enemy (the same word that kills `Ψ_desc` on the
  door's Ψ-ledger and anchors the lift-bit baseline), in L605's
  currency class but on ground L605's wedge provably cannot reach.
- **Successor-wall independence (fence (b), explicit):** the front's
  wall-to-draw reads "no fixed-look-back window instrument, any prime,
  any orientation, reaches schedules with
  `δ̂_i/max(d_{i−1}, d_{i+1}) → ∞`." The staircase has
  `δ̂_i/d_i ~ ((α−1)/2)d_i → ∞`, so it is in the wall's class; the
  instrument priced here is NOT fixed-look-back, so nothing here
  asserts, draws, weakens, or contradicts the wall — if the wall is
  drawn and this extension lands, the two are consistent and jointly
  locate the boundary at "fixed fails, growing-past-`c*` fires." This
  report's pricing stands independently of the wall's fate.

---

## 3. Priced bridge obligations (for anything proposed here)

- **O1 — the BW′ mint (NOT drafted here; fence (c) — and note the
  parent's named spawn material is the FIXED-m mint, a different
  object).** A growing-`m` claim card must verify: (i) the deficit
  expansion (§1.2, exact `O_i` identity + the `frac` bookkeeping);
  (ii) the supply sum (exact arithmetic-run identity + the `⌈cd⌉`
  remainders); (iii) the bracket's application (the `−2` slack, the
  `δ̂_i ≥ 0` onset); (iv) the legal band and the two endpoint
  behaviors (`i₀` onset; `c = 1` re-buy); (v) the exact certificates
  (`3^{16} > 2^{25}`, `3^9 < 2^{16}`, threshold irrational —
  `(1−c)² = 1/α` has no rational solution since `α` is irrational, so
  every rational `c` is decidable by one integer power comparison);
  (vi) the nested-tower lemma; (vii) mutation controls
  (`drop_sign_site`, wrong-carry — both prototyped). Prototype
  evidence: `tmp/survey_1304_04/probe.py`, `probe2.py` (green).
  Consumes L604 at tier 0 and the route's bracket at tier 0 — the mint
  says so.
- **O2 — the open input, growing-`m` form.** The one claim-sized
  input: `ε_i^{(⌈c·d_i⌉)}` EVEN at infinitely many `i` on the
  staircase word (one bit per anchor). Obligation flagged for the
  parent's digit-lane pose: the growing-`m` parity bit is NOT the
  fixed-`m` parity bit (nested refinement changes the least
  representative by multiples of `3^{D'}` of free parity — §1.6), so
  the pose must be parametrized by the window law, not inherited.
- **O3 — orbit-side keying lemma (only if the instrument is ever
  lifted from designed words to H1 horns).** Needed: a floor on the
  trailing-window depth sum `Σ_{j=i−m(i)}^{i−1} d_j` along H1 horns in
  the TENDING form. Absent from L577 and from H1 itself (which floors
  pd depths, not window sums); priced OPEN. Any merely-unbounded-depth
  substitute overlaps H2 — do not weaken.
- **O4 — interpolating-shape exactification.** §1.3's `θ`-law uses
  continuum sums; a claim-level version owes integer bracketing
  (Euler–Maclaurin-style two-sided sums for `i(d)`, `O(d)`, and the
  window bottom). Routine but not free; the staircase (`θ = 0`) and
  geometric cases need none of it (exact sums above).

---

## 4. Absence documentation

- **No prior pricing of growing look-back exists anywhere in the
  corpus.** Grep evidence: the flag sentence on the route page is the
  only occurrence of a growing-window backward toll in `math/`; the
  nearest prints are the door's fixed-look-AHEAD ceiling wall (with its
  two named escapes) and the route's fixed/anchor-keyed scope sentence.
  The exact gap this report fills: coverage law, threshold constant,
  legality statement, tautology line, and cost ledger for
  `m` growing with `d_i`.
- **The staircase deficit constant `(α−1)/2` is pinned nowhere in the
  corpus.** Nearest print: the door's size-argument-wall display
  `δ̂_i/d_i → (α−1−β)/(R−1) − 1` (geometric only; divergent at
  `R → 1`). The constant used here is DERIVED (§1.2) from the deficit
  criterion's definitions and the family's exact `O_i` identity, as the
  charge instructed be said.
- **Escape (a)'s `required/budget ≈ 0.082` accounting** exists only as
  the route page's closed-lane sentence (grep: single occurrence);
  no standalone derivation page found in `math/`. Cited as the route's
  record, transcribed exactly, and used only as contrast in the ledger.
- **The `d_i^{−7.2}` adverse-event figure** for fixed `m` on `w*` is
  the route page's own figure; no derivation print exists in `math/`
  (grep). Transcribed as the route's heuristic and replaced on the
  staircase by the derived geometric bound `2^{−(d_i+2)}` per anchor.
- **Web retrieval:** none consumed. The angle is internal composition
  of corpus algebra; no external theorem, bound, or constant enters any
  display (the only analytic constant is `log₂3`, consumed exclusively
  through exact `3^a` vs `2^b` integer certificates). No paywall
  interactions to document.

---

## 5. Deliverable and verdict

**The priced extension SURVIVES (i)–(iv) on the staircase** — the
growing look-back variant is not an obstruction report but a candidate
successor instrument, stated in lead language (tier 0, graded-lead
input only):

> **BW′ skeleton (growing look-back).** BW-1′: the seed-free congruence
> at `m(i) = ⌈c·d_i⌉ ∧ i`, with the nested-tower lemma. BW-2′: the
> pinch via the deficit criterion's bracket, margin
> `((1 − α(1−c)²)/2)d_i² + O(d_i)` on the staircase. BW-3′: the
> coverage law replacing `m*(R, β)`: fires iff
> `(1−c)^{(2−θ)/(1−θ)} < 1/α` — thresholds `c*(geom) = 0`,
> `c*(θ) = 1 − α^{−(1−θ)/(2−θ)}`, `c*(staircase) = 1 − α^{−1/2} =
> 0.2056891…`, legal band `(c*, 1)`, dead at `c = 1` by the recorded
> re-buy. BW-4′: (KC) unchanged; minimal open quantum unchanged at one
> bit per anchor (`ε_i` even i.o.), now on staircase ground where every
> fixed-`m` and anchor-keyed window provably starves. Cost: look-back
> stays budget-free; the two new payments are window existence
> (`i₀(c, d_0)`) and — for orbits only — an absent keying lemma (O3).

**Correction to the flag as written:** the flag's own figure
`m(i) ≈ 0.2·d_i` does NOT cover the staircase — `c = 1/5` fails by the
exact certificate `3^{16} > 2^{25}`, margin `−0.0071880·d_i²`, measured
sign flip at `d = 334`. The priced threshold is
`c* = 1 − 1/√(log₂3) = 1 − √(log₃2) = 0.2056891329…`, and any rational
`c` is decided by a single integer power comparison
(`c = 21/100` fires: `3^{6241} < 2^{10000}`; `c = 1/4` fires:
`3^9 < 2^{16}`).

**What it supplies:** not the demand-rate door's rate law (g1 demands
realized orbits; unchanged) — it supplies the TIF*/designed-word lane:
a named, constant-priced instrument on the exact residual family both
fixed-window orientations provably cannot reach, whose one open input
is a one-bit-per-anchor demand with geometrically summable adverse
heuristic; and it hands the front the exact boundary data for its
successor wall (independence stated in §2) plus a corrected figure for
the route page's flag.

---

## Strongest lead

Growing look-back prices out exactly: on the R→1 staircase the backward
pinch fires iff `c > 1 − 1/√(log₂3) = 0.20569` (the flag's 0.2 fails by
certificate `3^16 > 2^25`; `c = 1/4` fires by `3^9 < 2^16`), with
margin `((1 − α(1−c)²)/2)d²`, a consistent nested congruence tower, no
tautology re-buy below `c = 1`, budget-free look-back, and the same
one-bit-per-anchor open input — a candidate successor instrument whose
only new orbit-side debt is an absent window depth-sum keying lemma.
