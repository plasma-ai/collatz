---
name: spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch
desc: |
  The quantitative re-anchor/realizer pinch: what H1 costs on the integer
  slice, and why its two constants are already optimal. THEOREM P (Candidate
  proof, own chain): for a positive-integer shortcut orbit satisfying strong
  H1 with threshold K(V), after every zero n >= K(V) the tail-maximum pd
  re-anchor t > n satisfies L = d_t > V and 3L > 2s (s = t - n); the height
  floor x_n+1 >= 2^L(2/3)^q > mu^L with mu = sqrt(32/27); the clock bound
  s < log2(x_n+1)/(2/3 - log2(3/2)); the L-bit carry alignment 3^{O_t}m +
  C_t + 2^t = 0 mod 2^{t+L}; the uniform floor x_j+1 > 2^{V/15} at every
  j >= K; the localized virtual-lock demand m >= (2^L-1)/xhat_t; and the
  realizer-dependent linear speed limit on K(V). Composition-essential:
  both named mutation controls (drop H1 on the integral 1<->2 orbit, drop
  integrality on the formal desert word) fail the named predicate.
  LEMMA L1, LEMMA L2 (Candidate proof, elementary): t is necessarily a run
  start, and every run start in [n,t) has depth <= (3L-2)/5. THEOREM L3
  (Candidate proof): mu is SHARP -- an explicit run cascade attains
  q/L -> 3/2 with 3L - 2q = 2 + 2r + sigma, r = O(log L), so no argument
  using only 3L > 2s and the window's run structure beats mu. LEMMA L4
  (Candidate proof): c_* = (log3 2)(log2 mu) is exactly the max-min balance
  point of the odd-state passage, so (5)'s constant is likewise not
  improvable by rebalancing. THEOREM T (Candidate proof): the cascade
  tower -- an explicit single infinite word w* gluing kappa-slackened
  extremal windows -- satisfies strong H1 with explicit thresholds and
  DIV*, THEOREM P's selection returns exactly its anchors with q/L -> 3/2
  (the height floor asymptotically sharp on one word, cofinally), and the
  localized lock is vacuous on it (the margin log2 xhat_t - L strictly
  increases to infinity); a kappa-deleted mutant fails the named
  depth-floor predicate. LEMMA R (Candidate proof, three lines): on any
  realized word xhat_N >= (2^{d_N}-1)/m, so a uniform xhat upper estimate
  at re-anchors over a class IS the exclusion for that class -- and by
  THEOREM T it is FALSE class-wide on H1 AND DIV*: lock-based exclusion is
  intrinsically family-bound, and the successor demand collapses to the
  2-adic digit-forcing branch (or a genuinely third input).
  Computational evidence: on the extremal
  cascade the least integer realizer sits at nearly the full cylinder scale
  2^{N-1}, N ~ 2.5L, against the ~0.123L bits the height floor extracts --
  integrality charges ~20x more in the exponent, locating the one remaining
  gap; on the tower the same full-scale phenomenon recurs at every block
  end of a single word (beta(N)/N essentially 1 through N = 40,302).
  Statements are about words, realizers, and explicitly computed
  integers only; L601's equivalence is not consumed; nothing here closes
  L527 or yields a dimension saving.
status: open
created: 2026-07-31T13:20:00Z
updated: 2026-07-31T13:33:49Z
---

# spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/_index|evidence/]]: Exact stdlib-only drivers for the re-anchor/realizer pinch package.
composition_driver.py is THEOREM P's seam battery (44,131 cylinder
identities, 44,131 alignment congruences, 515,085 pointwise height/carry
checks, 515,085 localized virtual-lock checks over seeds 1..1023, all
sign decisions integer power comparisons) with both
composition-essentiality mutations rebuilt and failing named predicates.
mu_sharpness_driver.py builds the greedy cascade per L (up to 100,000),
recomputes depths/scores/pd from the word, and certifies the exact
telescoping identity and q/L -> 3/2 (THEOREM L3). c_star_balance.py
certifies the 40-digit balance identity log3(mu) = c_* (LEMMA L4).
least_realizer_driver.py computes least prefix-realizers of the cascade
exactly and audits each by running T forward with parity-word match.
tower_driver.py builds the 9-block cascade tower w* (word length
40,302), verifies the pd inventory positionwise by suffix maxima from
the word itself, the H1 depth floors, the strictly diverging lock
margins, the block-end prefix-realizers, and the kappa-deleted mutant
failing the named depth-floor predicate with an explicit witness
(THEOREM T). Each driver takes its output-report path as argument and
is exit-determining in the content sense.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: THEOREM P, LEMMA L1,
LEMMA L2, THEOREM L3, LEMMA L4, THEOREM T and LEMMA R are *Candidate proof*
awaiting adversarial audit (own chain); the least-realizer tables (cascade and
tower) are *Computational evidence* only.
No clause is asserted at any verification tier, and no clause is promoted by
its author.

**Fence.** Every statement below is about words `w ∈ {0,1}^ℕ`, their pd scores,
and their realizers, or about explicitly computed integers. The cylinder ledger
`O_{N+1} = O_N + w_N`, `C_{N+1} = 3^{w_N}C_N + w_N 2^N`, the realizer identity
`2^N x_N = 3^{O_N}m + C_N`, and the 2-adic seed are used **definitionally** and
re-derived in place; L601's equivalence theorem is never consumed, and no clause
here implies L527 or the Collatz conjecture.

## Notation

`T(x) = x/2` for even `x`, `(3x+1)/2` for odd; `x_k = T^k(m)`, `m ∈ Z_{>0}`;
`w_k = x_k mod 2`; `d_k` the length of the run of ones starting at `k` (zero at a
zero); `a_k = 3d_k − 2k`. A time `k` is **pd** when `a_k ≥ a_j` for every
`j ≥ k`. Strong H1:

    ∀V ∈ Z≥0 ∃K(V) ∀k ≥ K(V):  k pd ⟹ d_k > V.

Write `μ = 2(2/3)^{3/2} = √(32/27) > 1` and `c_* = (log₃2)(log₂μ)`.

## THEOREM P (the pinch)

Let `x_k` be a positive-integer shortcut orbit satisfying strong H1, `V ≥ 1`, and
`K = K(V)`. For every zero time `n ≥ K` there is a pd time `t > n`; with
`s = t−n`, `L = d_t`, `q = Σ_{j=n}^{t−1} w_j`:

1. `L > V` and `3L > 2s`.
2. `x_n + 1 ≥ 2^L(2/3)^q ≥ 2^L(2/3)^s > μ^L`.
3. `s < log₂(x_n+1) / (2/3 − log₂(3/2))`, the denominator positive by `3³ < 2⁵`.
4. `(3^{O_n}m + C_n + 2^n)3^q ≥ 2^{n+L+q}`, and at the re-anchor the `+1` forces
   the `L`-bit alignment `3^{O_t}m + C_t + 2^t ≡ 0 (mod 2^{t+L})`, i.e.
   `m ≡ −(C_t + 2^t)3^{−O_t} (mod 2^{t+L})` — a window H1 makes unbounded and
   cofinal.
5. `x_j + 1 > μ^{(log₃2)V} = 2^{c_*V} > 2^{V/15}` for **every** `j ≥ K`.
6. `m ≥ (2^L − 1)/x̂_t`, where `x̂_t = (3^{O_t} + C_t)/2^t`.
7. `K(V) > (c_*V − log₂(m+1)) / log₂(3/2)`.

The proof runs through `d_k = v₂(x_k+1)`; the envelope `x_k+1 ≤ (3/2)^k(m+1)`,
which makes `a_k → −∞` (coefficient `3log₂(3/2) − 2 < 0` by `3³ < 2⁵`) so every
tail score attains a maximum; selection of `t` as that maximum, which is pd and
satisfies `a_t > a_n` strictly because a zero beyond the threshold is not pd; the
divisibility floor `2^L | x_t+1` against `x_t+1 ≤ (3/2)^q(x_n+1)`; and, for (5),
the odd-to-zero passage `x_j+1 = 2^r u ≥ (x_e+1)^{log₃2}` at `e = j + d_j`. Every
numerical sign reduces to `3³ < 2⁵`, `3⁵ < 2⁸`, `3²⁷ < 2⁴³`.

**Consequence worth stating plainly.** (5) quantified over all `V` says a
positive-integer orbit satisfying strong H1 has `x_j → ∞`. H1 is therefore a
divergence-forcing hypothesis on the integer slice, and THEOREM P is a
conditional law about a class whose non-emptiness is what the campaign is
attacking. Nothing here asserts that class is inhabited.

**Composition-essentiality.** The named predicate is not the tautological
conjunction of its hypotheses: one and the same future index must be both a deep
H1-selected re-anchor and pay the integer height/carry floor. Both controls
rebuild their object and fail a named predicate:

- *Drop H1, keep integrality.* The orbit `1 ↔ 2` has all pd depths exactly 1
  (even times are pd, odd times are not), so H1 fails at every `V ≥ 1`, and
  `min(x_j+1) = 2 < 4 = 2^{30/15}` fails (5) at `V = 30`.
- *Drop integrality, keep H1.* The formal desert word `d₀ = 3`, `d_{i+1} = d_i²`,
  `g_i = (3d_{i+1} − 5d_i + 2)/2` has run-start scores descending by exactly 2 and
  pd depths tending to infinity, but its formal height obeys
  `y_{n_i}+1 ≤ 2(3/2)^{d_i}`, while (2) would need
  `y_{n_i}+1 ≥ 2^L(2/3)^{g_i}`; since `log₂(3/2) < 3/5`, the required logarithm
  exceeds `(d_i² + 15d_i − 6)/10 > 1 + (3/5)d_i`, so the exact height predicate
  fails whenever `d_i² + 9d_i > 16`, i.e. always.

## LEMMA L1

In every admissible pinch configuration, `w_{t−1} = 0`: the re-anchor is a run
start. *Proof.* `t−1 ≥ n`; if `w_{t−1} = 1` then `a_{t−1} = a_t + 5 > a_t`,
contradicting maximality. ∎

## LEMMA L2

Every run start `p ∈ [n,t)` has `d_p ≤ (3L−2)/5`. *Proof.* `a_p ≤ a_t` gives
`3d_p ≤ 3L − 2(t−p)`; by L1 the run ends at or before `t−1`, so `t−p ≥ d_p+1`,
whence `5d_p ≤ 3L−2`. ∎

So the window's odd steps must be split across at least `5q/(3L−2)` runs, each
costing a zero. L3 shows this is not enough to improve (2).

## THEOREM L3 (`μ` is sharp)

There is an explicit family of admissible pinch configurations, one per large
`L`, with

    3L − 2q = 2 + 2r + σ,     r = O(log L),   σ ∈ [1,4],

hence `q/L → 3/2` and `2^L(2/3)^q = μ^L·(3/2)^{1+r+σ/2} = μ^L·L^{O(1)}`, so
`(2^L(2/3)^q)^{1/L} → μ`. **No argument using only `3L > 2s` and the run
structure of `[n,t)` can improve the constant `μ`.**

*Construction.* Pack the window as tightly as the score constraint allows,
backward from `t`, one zero after each run, `n` immediately before the first run.
With `σ_k` the slack after placing run `k`,

    D_k = ⌊σ_k/5⌋,   σ_{k+1} = σ_k − 2⌊σ_k/5⌋ − 2,   σ_1 = 3L−2,

stopping when `σ_{r+1} ≤ 4`. *Asymptotics.* Telescoping
`σ_{k+1} = σ_k − 2D_k − 2` gives `σ_{r+1} = (3L−2) − 2q − 2r`, the displayed
identity. From `σ_{k+1} ≤ (3/5)σ_k` we get `σ_k ≤ (3/5)^{k−1}(3L−2)`, so
`r ≤ 1 + log(3L/4)/log(5/3) = O(log L)`, and `(3/2)^{O(log L)}` is polynomial. ∎

## LEMMA L4 (`c_*` is the balance point)

At an odd `j ≥ K` of depth `d` with first following zero `e = j+d`, both
`x_j+1 ≥ 2^d` and `x_j+1 > μ^V(2/3)^d` hold, so
`x_j+1 ≥ max(2^d, μ^V(2/3)^d)`. The branches cross at `3^d = μ^V`, i.e.
`d = V log₃μ`, with common value `2^{V log₃μ}`; and
`log₃μ = log₂μ/log₂3 = (log₃2)(log₂μ) = c_*`. So (5)'s constant is exactly the
max-min optimum of its route; only the rational simplifications
`c_* > 5/72 > 1/15` are lossy. ∎

## Computational evidence: the size of the one remaining gap

Every finite word of length `N` is the parity word of exactly one residue class
mod `2^N`, so the least nonnegative realizer of the L3 cascade prefix is
`m_0 = (−C_N 3^{−O_N}) mod 2^N`, computable exactly and audited by running `T`
forward from `m_0` and comparing parity words (all rows pass).

| `L` | `N` | `q` | `⌊log₂(m_0+1)⌋` | `⌊log₂ 2^L(2/3)^q⌋` | slack | `log₂(m_0)/N` |
|---|---|---|---|---|---|---|
| 10 | 23 | 9 | 22 | 5 | 17 | 22/23 |
| 30 | 73 | 37 | 71 | 9 | 62 | 71/73 |
| 100 | 248 | 140 | 247 | 19 | 228 | 247/248 |
| 300 | 749 | 438 | 748 | 44 | 704 | 748/749 |
| 1000 | 2498 | 1485 | 2496 | 132 | 2364 | 1248/1249 |
| 3000 | 7498 | 4483 | 7497 | 378 | 7119 | 7497/7498 |

On the words that make (2) tight, the least integer realizer sits at nearly the
full cylinder scale `2^{N−1}` with `N ≈ 2.5L`, against the `≈ 0.123L` bits (2)
extracts: integrality charges roughly twenty times more in the exponent. This is
a finite-prefix measurement and is *Computational evidence* only — `m_0` realizes
a prefix, not an infinite H1 word.

## THEOREM T (the cascade tower: sharpness on a single H1 word)

L3 produces one admissible configuration per `L`, each inside a different word.
The tower glues them into **one** infinite word carrying the extremal pinch
geometry cofinally, at the price of an `O(log L)` slack — and that word
satisfies strong H1 with explicit thresholds. This settles affirmatively the
question L3 left open (whether the cascade extends to an infinite H1 word).

**The `κ`-window `W(L,κ)`** (`κ ≥ 8`, `3L > κ`): set `u_0 = 3L` and, while
`u_{k−1} > κ`, put `D_k = ⌊(u_{k−1}−3)/5⌋`, `u_k = u_{k−1} − 2D_k − 2`;
stop at the first `r` with `u_r ≤ κ`. The window is the pattern
`0 1^{D_r} 0 1^{D_{r−1}} 0 … 1^{D_1} 0` placed immediately before an anchor run
`1^L`. Writing `τ_k` for the distance from run `k`'s start to the anchor `t`,
induction gives `u_k = 3L − 2τ_k` exactly, so the greedy choice
`5D_k ≤ u_{k−1} − 3` is precisely the **strict** headroom
`a_{p_k} ≤ a_t − 1` (W5); telescoping gives `3L − 2q = u_r + 2r` with
`q = Σ D_k` (W1); `u_k ≥ (3/5)u_{k−1} − 4/5` gives `u_r > (3κ−5)/5` (W2);
`u_k ≤ (3u_{k−1}+6)/5` gives `r ≤ log_{5/3}(3L/κ) + 2` (W3); and the span
`s = t − n` obeys `3L − 2s = u_r − 2 ≥ 1` (W4).

**The tower** `w*`: blocks `i = 1, 2, …`, block `i` = `W(L_i, κ_i)` followed by
`1^{L_i}`, glued with no padding (`n_{i+1} = t_i + L_i`). Standing verified
instance: `L_i = 2^{i+4}`, `κ_i = 25(i+1)`. Write `M_i = 3L_i − 2t_i` and
`u^{(i)}` for window `i`'s terminal headroom.

**T1 (pd inventory).** Every score at position `≥ n_i` is `≤ M_i`, attained
uniquely at `t_i` (window run starts sit at `≤ M − 1` by W5, run interiors
lower, window zeros at `−2z < M` by W4, anchor tails at `M − 5ℓ`, and
`M_i − M_{i+1} = 5L_i + 2 − u^{(i+1)} > 0` descends). Consequently the pd times
of `w*` are **exactly** the anchors `t_i` (depth `L_i`) and the anchor-tail
positions of depth `f ≥ ⌈(u^{(i+1)} − 2)/5⌉`: a tail position of depth `f` has
score `M_i − 5(L_i − f)`, and its future supremum is `M_{i+1}`, so it is pd iff
`5(L_i − f) ≤ M_i − M_{i+1}` iff `5f ≥ u^{(i+1)} − 2`. Verified position by
position (from the word, pd by suffix maxima, nothing trusted from the
construction) on the 9-block instance, word length 40,302.

**T2 (strong H1, explicit).** By T1 and W2, every pd time in block `i` has
depth `≥ min(L_i, ⌈(3κ_{i+1} − 15)/25⌉)`; for the standing parameters this is
`≥ 3i + 6`, so strong H1 holds with the explicit threshold
`K(V) = n_{max(1, ⌈V/3⌉)}`.

**T3 (DIV\*).** `log₂(P_N(1+S_N)) ≥ O_N log₂3 − N ≥ N(log₂3 − 1) − Z_N log₂3`
with `Z_N` (the zero count) `= O(log²N)` by W3, so `P_N(1+S_N) → ∞` — the
DIV\* property as carried definitionally on L601's row.

**T4 (tight anchors).** From any zero in window `i` the tail maximum is
attained uniquely at `t_i` — so THEOREM P's selection, run on `w*`, returns
exactly the anchors — and at the window start `n_i`,
`3L_i − 2q_i = u^{(i)} + 2r_i ≤ κ_i + 2r_i = O(log L_i)`, hence
`2^{L_i}(2/3)^{q_i} = μ^{L_i}(3/2)^{(u^{(i)}+2r_i)/2} = μ^{L_i(1+o(1))}`: the
height floor (2) is asymptotically sharp in the exponent along `w*`'s own
selected re-anchors. L3's sharpness is realized cofinally on a single H1 word.

**T5 (lock vacuity).** The lock margin `⌊log₂ x̂_{t_i}⌋ − L_i` is strictly
increasing and tends to infinity: analytically
`log₂ x̂_{t_i} ≥ (log₂3 − 1)t_i − Z log₂3` with `t_i ≥ 4L_i − O(i²)`, so the
margin is `≥ (4/3)L_i − O(i²)` (integer certificates `3¹² > 2¹⁹` for
`log₂3 − 1 > 7/12` and `3⁵ < 2⁸` for `log₂3 < 8/5`). Measured margins over the
nine blocks: −17, 1, 57, 192, 491, 1125, 2435, 5105, 10505 (the last exceeding
`L_9 = 8192`). So (6)'s demand at the selected re-anchors is
`m ≥ (2^{L_i}−1)/x̂_{t_i} < 2^{1−margin_i} → 0`: **the localized lock prices
nothing on `w*`.**

**Mutation control (named predicate).** `Q`: "every pd time at position
`≥ n_2` has depth `≥ 3`." `Q` holds on `w*` (T2 floors). Rebuilding the same
tower with `κ_i ≡ 8` (the slack deleted) makes `Q` **fail** with an explicit
witness — a pd time of depth 2 at position 233 in the verified instance. The
`κ`-slack is load-bearing: without it the anchor-tail floors collapse to
`⌈(u−2)/5⌉ ≤ 2` and H1 fails at `V = 2`.

**What T does not say.** That H1 ∧ DIV\* words exist is not new; the content is
the extremal pinch geometry, the explicit floors, and T5's margin divergence on
one word. `w*` is a single word (any metric/dimension supply question stays
with the corridor packages), its one-density tends to 1 (the degenerate edge of
every measured density window), and **no claim is made that `w*` is or is not
realized** — that question is exactly the open kill-shaped question, now
concentrated on one explicit word.

## LEMMA R (the realized floor: the `x̂` branch is not a lemma but the kill)

If `w` has a realizer `m ≥ 1` (the orbit `x_k = T^k(m)` has parity word `w`),
then for every `N`

    x̂_N ≥ x_N/m ≥ (2^{d_N} − 1)/m,

since `2^N x_N = 3^{O_N}m + C_N ≤ m(3^{O_N} + C_N)` for `m ≥ 1, C_N ≥ 0`, and
`x_N + 1 ≥ 2^{d_N}`. ∎

Two consequences, and they re-aim the successor pose:

- **(R1)** For any class `X` of words, "`x̂_t = o(2^{d_t})` uniformly at the
  selected re-anchors of every `w ∈ X`" already implies "no `w ∈ X` is
  realized". The `x̂` estimate is not an intermediate lemma toward the
  exclusion; it **is** the exclusion. Hunting it as a standalone estimate is
  hunting the kill under another name.
- **(R2)** On the full class H1 ∧ DIV\* the estimate is **false**: `w*` is in
  the class and T5 gives `x̂_{t_i}/2^{L_i} → ∞`. So no class-wide upper
  estimate for `x̂` at H1-selected re-anchors exists, and lock-based exclusion
  is intrinsically family-bound — usable exactly where `x̂` is independently
  controlled (the wide-gap kill's pattern), never as the class-level closer.

## Computational evidence: the tower's least prefix-realizers

At every block end `N_i = t_i + L_i` of the verified instance, the least
nonnegative prefix-realizer `m_0 = (−C_N 3^{−O_N}) mod 2^N` was computed
exactly and audited by running `T` forward from `m_0` (all parity words match).
Top-bit index `β(N) = ⌊log₂ m_0⌋`:

| block | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| `N` | 64 | 190 | 470 | 1061 | 2282 | 4772 | 9807 | 19945 | 40302 |
| `β(N)` | 63 | 189 | 464 | 1058 | 2281 | 4771 | 9806 | 19943 | 40300 |

`β(N)/N` sits at essentially 1 at every scale — on a single word, cofinally:
every `m < 2^{β(N)}` is refuted as a realizer of `w*` at scale `N`, and `β`
strictly increases block over block. This is the digit-growth shadow of
"`ν(w*) ∉ Z_{≥0}`", which remains open. *Computational evidence* only: a
finite-prefix measurement; nothing here proves `w*` unrealized.

## Remaining gap and the successor pose (as the tower re-aims it)

THEOREM P does not exclude any realized H1 word. L3 and L4 close its two
constants, so the gap is not in the combinatorics; and LEMMA R + THEOREM T
close the first branch of the old successor demand — a uniform `x̂` estimate at
the selected re-anchors is equivalent to the kill and is false class-wide
(R2). What remains at ledger level is exactly the **2-adic branch**: prove
that H1's cofinal alignment windows (clause 4) force 1-digits of `ν(w)`
unboundedly high for every `w` in a stated sub-class — digit-forcing,
contradicting `ν(w) = m` — or find a genuinely third input beyond re-anchor
structure and integrality. The measured shadow of digit-forcing, on the finite
cascades and now on the tower, is `β(N)/N → 1`. No Hausdorff-dimension saving
follows from any clause above.

## Owner's adoption + independent reproduction of the β table (3.17, the owning front's pen)

**Adoption grade (owner):** ADOPTED as filed — candidate-rung clauses
(THEOREM P, L1–L4, T, LEMMA R) with the successor re-aim (the 2-adic
digit-forcing branch) taken as this front's pose ground at 3.17. The
digit-forcing branch's first construction step is executed: the
carry-seed alignment recurrence is exact and total on
[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]],
and its raw counting reading is DEAD (the forced windows are nested
parity cylinders of one object; the wall and the sharpened successor
demand are on
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]'s
bar block). LEMMA R's re-aim survives unchanged; clause-4's alignment
window is exactly the recurrence's window law.

**Independent reproduction of THEOREM T's β table (Computational
evidence, no extrapolation).** The nine-block standing instance
(`L_i = 2^{i+4}`, `κ_i = 25(i+1)`) was rebuilt twice independently of
the tracked evidence driver — once at ATTACK 3.17 (two residue
algorithms) and once at CONVERGE 3.17 from a fresh transcription of
`W(L,κ)`'s displayed text, with the least representative certified by
ORBIT REPLAY (iterate `T` from the candidate and match all parities —
no `C_N`, no modular inverse). All routes agree exactly: word length
40,302; block endpoints 64, 190, 470, 1061, 2282, 4772, 9807, 19945,
40302; `β(N) = 63, 189, 464, 1058, 2281, 4771, 9806, 19943, 40300`;
the nine selected anchors are maximal odd runs of the built word.

**Fences on this note.** (i) NO β-growth theorem: the nine values are
finite data; compatibility permits arbitrarily long zero-bit stretches
between checkpoints, and `β(N) → ∞` on `w*` IS the open statement that
`w*`'s seed is not a nonnegative integer — extrapolation forbidden.
(ii) **Finite-prefix pd caveat, load-bearing:** with the word cut at
40,302 (inside `1^{8192}`), the final positions become vacuous
suffix-maxima and block 9 reports minimum pd depth 1, against
14…50 in blocks 1–8 — a finite run corroborates T1's selected-anchor
pd-ness but verifies NO T1/T2 depth floor in the last block; any future
finite check must pad past the block or argue the tail analytically.
(iii) The 3.17 recurrence holds on the eight consecutive
selected-anchor transfers of `w*` (verified) — a consistency check on
the construction, not evidence about realizability.
