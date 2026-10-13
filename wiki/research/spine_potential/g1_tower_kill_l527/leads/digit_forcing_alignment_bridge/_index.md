---
name: research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge
desc: |
  The bridge between the digit-forcing demand and the alignment
  recurrence, and the ruling it forces (all candidate proof, tier 0;
  nothing closes L527). THEOREM A: digit packet and carry-seed
  residue class are the same wound, with alignment index exactly 2^D
  and no forcing in the bridge itself. With zero-lift B, block
  decomposition C, a separation witness, two-channel forcing N1/N1',
  run-coordinate toll N2 and endpoint-wedge R2, the branch stays
  open on the sub-critical region, w* inside.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-31T17:21:44Z
updated: 2026-10-08T01:55:49Z
---

# research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/_index|evidence/]]: Exact stdlib-only drivers for the digit-forcing/alignment bridge
package. Two mutually independent engines — bridge_driver.py (the
primary dictionary battery, 15 checks) and
dictionary_deficit_driver.py (rebuilds w* from THEOREM T's own rule,
32 checks) — plus r2_wedge_driver.py (THEOREM R2's battery, 20
checks), all exit-determining, zero failures. deficit_trend.py walks
the deficit to block 20 but is display-only (no failure gate; its
repair is the standing OPEN ITEM).

***

Every statement on this page is **Candidate proof** (tier 0, own chain) unless
it is labeled *Computational evidence*, in which case it holds at its displayed
finite range only. An independent verification cycle, recorded with its keeper
legs at `evidence/verify/`, returned refutation-failed on THEOREM A, COROLLARY
B with the `M = 1` witness, THEOREM N2 and the package-head equivalence, and
refuted-as-stated on THEOREM N1 with COROLLARY N1′ and on THEOREM R2, their
core surviving; the two-channel form of N1′ and R2's scoped wedge below are
the repairs. The record asserts no tier. Nothing here closes L527.

The pose this page answers: the successor demand of
`leads/reanchor_realizer_pinch` (prove that H1's cofinal alignment windows force
1-digits of `ν(w)` unboundedly high on a stated sub-class) and the single open
leg of `routes/fixed_point_return_composition` (link 5) are the same wound in two
coordinate systems. This page derives the dictionary between them, and rules on
what the dictionary can and cannot deliver.

## Setting

`T(x) = (3x+1)/2` on odd, `x/2` on even. For a word `w`, put `O_n = Σ_{j<n}w_j`,
`C_0 = 0`, `C_{n+1} = 3^{w_n}C_n + w_n2^n`, so that

    2^n T^n(m) = 3^{O_n} m + C_n                                          (1)

whenever `m` has prefix word `w[0,n)`. The prefix cylinder is one class mod
`2^n`; its least nonnegative representative and that representative's endpoint
are

    R_n = (−C_n 3^{−O_n}) mod 2^n ,    y_n = (3^{O_n}R_n + C_n)/2^n = T^n(R_n) . (2)

Prefix compatibility gives `R_{n+1} = R_n + ε_n2^n` with `ε_n ∈ {0,1}`, and the
`ε_n` are the binary digits of the 2-adic seed `ν(w)`; `β(N) = ⌊log₂R_N⌋` is the
top-bit index of `reanchor_realizer_pinch`'s table.

## THEOREM A (the exact two-coordinate dictionary)

Let `D ≥ 1` and `w_t = … = w_{t+D−1} = 1`. Define `F_{t,D} ∈ [0,2^D)` by
`R_{t+D} = R_t + 2^tF_{t,D}`. Then

    F_{t,D} ≡ −(y_t+1)3^{−O_t}   (mod 2^D)                                (6)
    R_{t+D} ≡ −(C_t+2^t)3^{−O_t} (mod 2^{t+D})                            (7)

and the `D` binary digits of `F_{t,D}`, low to high, are exactly
`ε_t, …, ε_{t+D−1}`. So (6) is the digit packet and (7) the carry-seed residue
class: **the two demands are equivalent as coordinates**, and forcing a *new 1*
is the strictly additional assertion `F_{t,D} ≠ 0`.

*Proof.* Iterating the carry recurrence through the `D` ones,
`C_{t+D} = 3^DC_t + Σ_{j<D}3^{D−1−j}2^{t+j}` and `O_{t+D} = O_t + D`. Since
`Σ_{j<D}2^j3^{−j−1} = 1 − (2/3)^D`, substituting into (2) gives
`R_{t+D} ≡ −C_t3^{−O_t} − 2^t3^{−O_t} + 2^{t+D}3^{−(O_t+D)}`, whose last term
vanishes mod `2^{t+D}` — that is (7). Substituting `R_{t+D} = R_t + 2^tF`,
multiplying by `3^{O_t}`, using `3^{O_t}R_t + C_t = 2^ty_t` and dividing the
congruence by `2^t` gives `y_t + 1 + 3^{O_t}F ≡ 0 (mod 2^D)`; the oddness of
`3^{O_t}` makes the solution unique, which is (6). The digit reading is the
definition of `F`. ∎

**The advertised triple is insufficient.** At `(t,D,O_t) = (2,1,1)` the strict
pasts `10` and `01`, each continued by the window `10`, give
`(C_t,y_t,F) = (1,1,0)` and `(2,2,1)` respectively. Both four-letter words are
realized by honest integers (`1` realizes `1010`, `6` realizes `0110`), so this
is not a grammar artifact: **no function of `(t,D,O_t)` alone gives the forced
data** — the strict-past datum `C_t`, equivalently `(R_t,y_t)`, is
indispensable, and even the predicate "the packet contains a 1" is not
determined by the triple.

**The exact index.** Among the `2^D` lifts `R_t + 2^th (mod 2^{t+D})`,
`0 ≤ h < 2^D`, exactly one tracks the next `D` one-steps, namely `h = F_{t,D}`;
with the exit zero, exactly one of `2^{D+1}` tracks `1^D0`. So the alignment
class has index **exactly `2^D`** and the hidden `O(1)` in `2^{D−O(1)}` is
**zero**. The index is a count across free completions, not a pointwise
obstruction on the one completion the word selects — this distinction is
load-bearing for everything below.

**Which windows recur.** The algebra is window-local and needs no H1 hypothesis.
L577 (tier 1, consumed for its schedule statement only) supplies a cofinal
anchor sequence `(t_i,D_i)` with both parameters tending to infinity; it controls
locations and lengths and says nothing about whether the packets vanish.

## COROLLARY B (zero lifts) and THEOREM C (the block decomposition)

**B.** The following are equivalent: `F_{t,D} = 0`; `R_{t+D} = R_t`;
`2^D | y_t+1`; the least prefix representative `R_t` already tracks the `D`
one-steps. (Immediate from the definition of `F`, (6) and the run law
`T(x)+1 = (3/2)(x+1)`.) In particular, if `M ≥ 1` realizes the whole infinite
word and `t > ⌊log₂M⌋`, then `R_t = M` and **every later all-one window has
`F = 0`**: a finite seed pays all sufficiently late alignment tolls without a
single new seed digit.

**C.** For a cofinal partition `B_{i−1} ≤ t_i < N_i = B_i` into a pre-anchor part
and an all-one anchor window, with
`A_i = (R_{t_i}−R_{B_{i−1}})/2^{B_{i−1}}` and `F_i = (R_{N_i}−R_{t_i})/2^{t_i}`,

    R_{N_i} = R_{B_{i−1}} + 2^{B_{i−1}}A_i + 2^{t_i}F_i ,                (16)

and `β(N_i) → ∞` **iff** `(A_i,F_i) ≠ (0,0)` for infinitely many `i`. (Integrality
and ranges from the digit recursion; (16) telescopes; the equivalence uses the
monotonicity of `R_n` to upgrade a subsequence to the full limit.)

**Separation witness.** `M = 1`, word `(10)^∞`: at every even `t ≥ 2` there is a
depth-one return, the class (7) recurs at unbounded positions, and `F_{t,1} = 0`.
So recurrence of forced residue classes does not imply recurrence of new
1-digits, and multiplying window indices as if successive windows chose
independently is invalid — the cylinders are nested and always contain the single
2-adic point `ν(w)`.

**The obstruction is insufficient input, not a wall.** The witness has bounded
depth and is not H1 — and an H1 integer witness would itself be a divergent
orbit: if an integer `M ≥ 1` had an orbit word with pd anchor depths
`L_i → ∞`, then `v₂(T^{t_i}(M)+1) ≥ L_i` forces `T^{t_i}(M) ≥ 2^{L_i}−1 → ∞`.
That is exactly the object G1 denies, so "no H1 witness exists" is the open
no-divergence question itself, never a free premise: what is proved here is
only the conditional (H1 witness ⟹ divergent orbit). Unconditionally, the
amortization obstruction records that the alignment congruences alone are too
weak; it does **not** wall the digit-forcing route, and must not be read as
doing so.

## THEOREM N1 (the archimedean deficit, in two scalars — see COROLLARY N1′)

For a word `w` and an all-one window `[t,t+L)`, put `Λ_t = 3^{O_t}+C_t` (so the
height ratio of LEMMA R is `x̂_t = Λ_t/2^t`),

    δ̂(t,L) = ⌊O_t log₂3⌋ − t − L ,      δ(t,L) = ⌊log₂Λ_t⌋ − t − L ≥ δ̂(t,L) .

1. **Unconditional bound.** `R_{t+L} ≥ (2^{t+L} − 2^t − C_t)/3^{O_t}`.
   (`R_{t+L}` realizes the window, so its time-`t` value `x` has `v₂(x+1) ≥ L`,
   hence `x ≥ 2^L−1`; apply (1).)
2. **Forcing.** If `L ≥ 2` and `δ(t,L) ≤ −2` then `β(t+L) ≥ −δ(t,L) − 3`.
   On `0^t1^L`, `R_{t+L} = 2^t(2^L−1)` exactly, `δ = −(t+L)`, and
   `β = t+L−1 = −δ−1` — the witness attains `−δ−1`, so the `−3` constant is
   NOT witnessed sharp; whether `β ≥ −δ−1` holds in general is OPEN — an
   exhaustive branch-state attack found no counterexample in 33,493,498
   eligible windows, finite evidence only, deciding nothing.
3. **Vacuity.** If `δ̂(t,L) ≥ 1` the bound of (1) is below 2 — not one digit is
   forced.
4. **One lane, not two.** If the window is a maximal run flanked by zeros, then
   with `z_J = t−1`, `z_{J+1} = t+L`, `k_J = O_t`, the lacunary
   product-formula gap is `z_{J+1} − ⌊k_J log₂3⌋ = −δ̂(t,L)`, **exactly**.
5. **On `w*`.** `δ(t_i,L_i) = −17, 1, 57, 192, 491, 1125, 2435, 5105, 10505` —
   identically THEOREM T's T5 lock margins, since
   `⌊log₂x̂_{t_i}⌋ − L_i = ⌊log₂Λ_{t_i}⌋ − t_i − L_i`. Extended to block 20,
   `t_i/L_i → 4`, `O_{t_i}/t_i → 1` (the zeros are `O(log² t)`-sparse), hence
   `δ̂/L_i → 4log₂3 − 5 = 1.33985…` exactly (1.33974 measured at block 20,
   through the rational landmark `4/3` at block 13; `4/3` is not the limit).

**COROLLARY N1′ (the two-channel form; a one-scalar ruling is
refuted-as-stated).** There are TWO
deficit scalars, not one: the exact carry-aware `δ(t,L) = ⌊log₂Λ_t⌋ − t − L`
(N1(2)'s channel, and THEOREM R2's partition scalar) and the lower form
`δ̂(t,L) = ⌊O_t log₂3⌋ − t − L` (N1(3)'s vacuity region and N1(4)'s lacunary
gap). `δ ≥ δ̂` always, and the difference is UNBOUNDED with SIGN CHANGE on
N1(4)'s own maximal zero-flanked domain: for the strict past `0^{t−8}1^7 0`
followed by the maximal window `11` and exit `0`, `O_t = 7`,
`C_t = 2059·2^{t−8}`, so `δ(t,2) = 1` while `δ̂(t,2) = 9 − t` — opposite
signs, gap `t − 8 → ∞` (reproduced by
`evidence/verify/theorem_n1_reproduce.py`, `OPPOSITE_SIGN_BAD=0`).
Consequently no class-wide "every archimedean argument reduces to the sign of
one scalar" ruling holds, and ANY transfer between the two channels requires
an explicit hypothesis bounding `δ − δ̂`. What SURVIVES at full strength: by
(3) the δ̂-channel is vacuous wherever `δ̂ ≥ 1`; on single-zero geometric
schedules the zero sparsity bounds the carry sum, so `δ − δ̂ = O(1)` there;
and by (5) BOTH scalars diverge on `w*` (`δ` = THEOREM T's T5 lock margins
bit for bit; `δ̂/L_i → 4log₂3 − 5`) — so on `w*`, and on every schedule with
`δ − δ̂ = O(1)`, the height-lock lane and the sparse-zeros irrationality lane
do close together. This closes the lane on that class, stated with its
control hypothesis; it does not wall the kill, and it is not a statement
about every archimedean argument. Untouched: forcing `F ≠ 0` from the
residue's arithmetic (Corollary B's `2^L ∤ y_t+1`), from THEOREM N2's toll
congruence, or from a genuinely 2-adic finiteness principle.

**Resistance, named so a schedule can be tested.** A window resists the
δ̂-channel exactly when its growth surplus `⌊O_t log₂3⌋ − t` covers its depth
rent `L` (the δ-channel's surplus is `⌊log₂Λ_t⌋ − t`; COROLLARY N1′). This is
checkable on a schedule without computing the packet, which the zero-lift
criterion of Corollary B is not.

## THEOREM N2 (the run coordinate: the toll is explicit)

Write `w = 1^{d_1}0^{g_1}1^{d_2}0^{g_2}…` by maximal runs, let `p_i` start the
`i`-th one-run, and for a realizer `m` put `z_i = T^{p_i}(m)+1`. Then
`v₂(z_i) = d_i` exactly; with `a_i = z_i/2^{d_i}` (odd),

    a_i ≡ 3^{−d_i}(1 − 2^{g_i})            (mod 2^{g_i+d_{i+1}})
    a_{i+1} = (3^{d_i}a_i − 1 + 2^{g_i}) / 2^{g_i+d_{i+1}} .

(In the `z = x+1` coordinate an odd step is `z ↦ (3/2)z` and an even step is
`z ↦ (z+1)/2`; a maximal one-run of length `d` forces `v₂(z) = d`, a maximal
zero-run of length `g` forces `v₂(3^{d}a − 1) = g`.)

The link-5 currency `C_t + 2^t ≡ −3^{O_t}M (mod 2^{t+D})` is self-referential in
the unknown `M`. In the run coordinate the same toll has a right-hand side
depending on `(d_i,g_i)` **alone**. The self-reference is not removed from the
problem — it moves into the state `a_i`, propagated by the affine recursion. So
the pair of results is sharp in both directions: THEOREM A shows no function of
`(t,D,O_t)` gives the forced data; N2 exhibits the coordinate in which the forced
data *is* an explicit function of the local schedule, at the price of carrying
`a_i`.

**Index and the ledger.** The toll's index is exactly `2^{g_i+d_{i+1}}` — a
second, independent pinning of `2^{D−O(1)}`. Back-solving the recursion
determines `a_1`, hence `ν(w)`, modulo `2^{K_i}` with
`K_i = Σ_{j≤i}(g_j+d_{j+1}) → ∞`. **There is therefore no residual seed supply to
price against the per-window demand**: the schedule determines the seed. A
supply/demand ledger over words is a measure statement, and a measure statement
cannot exclude one point.

## THEOREM R2 (the super-critical wedge is dead ground, and the class meets it)

The deficit of THEOREM N1 does not merely price a lane — inside `H1 ∧ DIV*` it
**kills real ground**. Call a word *super-critical* when
`limsup_i −δ(t_i,L_i) = +∞` over its all-one windows — the depth rent `L`
out-runs the growth surplus `⌊log₂Λ_t⌋ − t` along some window subsequence
(the full limit `δ → −∞`, as on `w**` below, is the clean special case; the
limsup form is the exact kill predicate, since N1(2) fires on a subsequence
and `β` is nondecreasing). Any super-critical word has
`β(t_i+L_i) ≥ −δ(t_i,L_i) − 3 → ∞` along that subsequence, hence
`ν(w) ∉ Z_{≥0}`: **it is realized by no nonnegative integer.** Conversely a
word with `limsup −δ < ∞` gets only a bounded `β` floor from the archimedean
bound — nothing asymptotic. The content of
this section is that the class `H1 ∧ DIV*` (with THEOREM E's re-anchor law)
*contains* super-critical words, in quantity, and that the boundary is exactly
N1's critical surface in the limsup reading.

**The endpoint family (proved here, whole).** Fix `A = 64` and set
`w** =` prefix `1^{A−1}0`, then block `i` = `1^{L_i}0` with `t_1 = A`,
`L_i = ⌈5t_i/8⌉`, `t_{i+1} = t_i + L_i + 1` (anchor `i` occupies
`[t_i, N_i)`, `N_i = t_i + L_i`). Then:

1. **Forcing (candidate proof, own chain, elementary).** Every `m ∈ Z_{≥0}`
   whose parity word matches `w**` through `N_i` satisfies
   `(m+1)·3^{O_{t_i}} ≥ 2^{L_i + O_{t_i}}`, hence
   `log₂(m+1) ≥ L_i − O_{t_i}(log₂3−1) ≥ t_i/26 > (N_i−1)/43`
   (integer certificate `3^{104} < 2^{165}` for `13/8 − log₂3 > 1/26`).
   *Proof.* Matching through `N_i` makes positions `t_i … N_i−1` odd, so
   `x := T^{t_i}(m)` performs `L_i` consecutive odd steps; the run law in the
   `z = x+1` coordinate (`z ↦ (3/2)z` on odd steps, exactly) forces
   `v₂(x+1) ≥ L_i`, so `x+1 ≥ 2^{L_i}`. The envelope `x_k+1 ≤ (3/2)^{O_k}(m+1)`
   (odd steps exact, even steps `(x+2)/2 ≤ x+1`) gives
   `2^{L_i} ≤ (3/2)^{O_{t_i}}(m+1)`. Rearrange; then `O_{t_i} ≤ t_i`,
   `L_i ≥ 5t_i/8`, and `N_i ≤ 13t_i/8 + 1`. ∎
   Consequently `β(N_i) > (N_i−1)/43 − 1`, `β` nondecreasing (digit recursion),
   so `β(N) → ∞` **linearly** and `ν(w**) ∉ Z_{≥0}`. The `+1` is spent twice
   and both times exactly: as the valuation site (`v₂(x+1) ≥ L`) and as the
   multiplicativity of odd steps on `z = x+1`; demanding `v₂(x_t) ≥ L` instead
   (the `+1` deleted) fails at every anchor — `x_t` is odd.
2. **Genuinely in the class (candidate proof, own chain).** The pd inventory of
   `w**`, computed positionwise from the word: anchor scores
   `a_{t_i} = 3L_i − 2t_i` **strictly descend**
   (`a_{t_{i+1}} − a_{t_i} ≤ −5t_i/64 + 19/4 < 0` for `t_i ≥ 61`); no zero and
   no filler position is ever pd; the pd times are exactly the anchor starts,
   the anchor tails `t_i+j` with `5j ≤ a_{t_i} − a_{t_{i+1}}`
   (`≤ 5t_i/64 + 13/4`, so every block-`i` pd depth is `≥ 39t_i/64 − 2`), and
   an initial segment of the prefix run. Hence **strong H1 holds with a
   LINEAR threshold** `K(V) ≤ 8(V+1)/3 + 2` — against `w*`'s
   `K(V) = n_{⌈V/3⌉}` (exponential): the family also witnesses that H1's
   threshold can be linear, comfortably clearing THEOREM P(7)'s speed limit.
   `DIV*`: the zero count through `N` is `O(log N)`, so
   `O_N log₂3 − N ≥ N(log₂3−1) − O(log N) → ∞` and `P_N(1+S_N) ≥ P_N → ∞`.
   THEOREM E's re-anchor law holds trivially (from every zero the next anchor
   is at distance 1). Aperiodic (`L_i` strictly increases). Its deficit:
   `δ̂(t_i,L_i)/t_i → log₂3 − 13/8 < 0` — super-critical, with
   `−δ̂ ≥ (t_i − 52)/26`.
3. **The wedge, in the dead corridor's coordinates.** For geometric-type
   schedules `1^{d_i}0^{g_i}` with `d_{i+1}/d_i → R`, `g_i/d_i → β`, the
   deficit slope is `δ̂/A_i → log₂3 − R − β` (`A_i = Σ_{h<i}d_h`, Stolz–Cesàro
   `d_i/A_i → R−1`). The wedge
   `{R + β > log₂3} ∩ {3R − 5 − 2β < 0} ∩ {β < log₂3 − 1}`
   has δ̂-super-critical slope, score-descending anchors (the H1 side), and
   sits above `DIV*`'s density floor. SCOPE: the kill is PROVED on exactly TWO cells — the corridor's
   `R > 5/3` slice (`leads/wide_gap_ratio_corridor`'s obstruction record,
   by the block-height and LOCK instruments, whose sign `R + β − log₂3` is
   `−δ̂`-slope — the δ̂ CHANNEL, distinct from N1(2)'s exact-δ channel) and
   the `β = 0` endpoint edge `w**` (this theorem, by N1(2)'s δ-channel;
   `R = 13/8 < 5/3`, the cell the corridor's parametrization cannot reach —
   its H1 constraint `R < (5+2β)/3` forces `β > 0` there). The WEDGE-WIDE
   kill needs, beyond this theorem's two cells, (i) the general interior
   pd inventory (the named gap — the suffix-maximum pattern is expected
   to carry but is unproved there) and (ii) a `δ − δ̂` control on
   interior schedules (for `β > 0` the envelope alone is lossy by the
   zero count and the carry sum is required). Obligation (ii) is
   discharged and the kill side of the entire open wedge interior is
   closed (`ν ∉ Q`, strictly stronger than R2's predicate) at tier-0
   composition, attained limits only, on
   [[research/spine_potential/g1_tower_kill_l527/leads/wedge_interior_height_kill/_index|wedge_interior_height_kill]];
   obligation (i) alone remains, for the class-meeting/pd-inventory
   side. The two proved cells already witness the class meeting.
4. **The partition (repaired — the exact-δ partition, two channels named).**
   The partition scalar is the exact carry-aware `δ`: a word is
   super-critical when `limsup_i[−δ(t_i,L_i)] = +∞`, and there N1(2)'s
   δ-channel makes the seed's top bit unbounded — it kills exactly the
   super-critical part of `H1 ∧ DIV*`. On the complement the δ-channel
   supplies only a BOUNDED top-bit floor — "supplies no unbounded floor",
   never "is empty": N1(3)'s literal vacuity is a δ̂-statement covering only
   `δ̂ ≥ 1`, and the two scalars separate unboundedly (COROLLARY N1′'s
   exhibit). `w*` sits deep in the immune region (slope `L_i/t_i → 1/4`
   against critical slope `log₂3 − 1 ≈ 0.585`; margin `+(4log₂3−5)L_i` in
   the δ̂ reading, and the T5 margins in the exact-δ reading — on `w*`'s
   single-zero geometry the two channels agree to `O(1)`). So N1(2) is
   **not** a bound the class never meets — it prunes real class ground —
   and what remains for the digit-forcing branch is exactly the
   **sub-critical region**: words whose growth surplus covers their depth rent
   cofinally, `w*` and every rent-compatible schedule among them.
5. **Calibration on `w_R` (computational evidence, blocks 1–44).** The literal
   rent schedule's deficit is `≤ 0` through block 9 and positive, strictly
   increasing, from block 10 on, with `δ̂_i/d_i → 5log₂3 − 15/2 ≈ 0.42481`
   (measured 0.42258 at block 44). So `w_R`'s first nine anchors are
   (partially) archimedean-accounted, and its nonzero packets from block 10
   on are **not** — they measure whatever genuinely 2-adic forcing is at
   work. Schedule-only arithmetic: this is N1's "checkable against a schedule
   without computing the packet" criterion in actual use.

## Failed approaches and their obstructions

- **Independent multiplication of window prices.** Nested cylinders, one 2-adic
  point in the intersection; a finite-support realizer satisfies every congruence
  with all late packets zero. (Corollary B + the `M=1` witness.)
- **Archimedean height at an anchor / sparse-zeros irrationality.** The first
  reads the sign of `δ`, the second the sign of `δ̂` (COROLLARY N1′); on `w*`
  both scalars diverge upward — `δ` through THEOREM T's T5 lock margins, `δ̂`
  with margin `≍ (4log₂3−5)L_i` — so neither lane forces a digit there.
  (THEOREM N1.)
- **Measure → pointwise upgrade.** Closed by N2's index paragraph.
- **The 3-adic channel.** Reading (1) 3-adically gives `v₃(T^n(m)) = v₃(C_n)`,
  a realizer-independent constraint that is automatically satisfied
  (`C_n ≡ 2^j ≢ 0 mod 3`, `j` the last odd position, once any odd step has
  occurred). Carries no information about
  the seed.

## What remains

`β(N) → ∞` on `w*` — equivalently, that the forecast parity `y_n mod 2` disagrees
with `w_n` infinitely often — is open, and after N1′ the demand is sharper: **the
third input must be non-archimedean.** After THEOREM R2 the geography is sharper
still: the super-critical part of `H1 ∧ DIV*` is dead ground (this page's channel
kills it), so the digit-forcing branch of the L527 kill is open on **exactly the
sub-critical region** — words whose growth surplus `⌊log₂Λ_t⌋ − t` covers their
depth rent cofinally (THEOREM R2(4)'s exact-δ partition) — with `w*` and every
rent-compatible schedule inside it. There the δ-channel N1(2) supplies only a
bounded top-bit floor, and the δ̂-channel instruments are vacuous only where
`δ̂ ≥ 1` (N1(3)); the two channels agree to `O(1)` on `w*`'s single-zero
geometry but separate unboundedly in general (COROLLARY N1′), so no class-wide
"every archimedean instrument is empty" ruling is claimed. The two live shapes are a finiteness/rationality
principle applied to the explicit lacunary series for `ν(w*)`, and nonvanishing
forced from the arithmetic of the toll congruence. Neither is attempted here.

## Prior art

The cylinder arithmetic, the least-prefix-representative residue, the isometry of
the conjugacy, and the closed-form series `ν(w) = −Σ_{w_j=1}2^j3^{−O_{j+1}}` are
classical — the Bernstein (1994) / Bernstein–Lagarias (1996) line, with the
attribution set recorded on `routes/tracking_dictionary_excess_census`. **No new
conjugacy is claimed.** The bespoke content of this page is: the exact index, the
same-triple insufficiency witness, the zero-lift criterion, the block criterion,
the deficit identity N1 with its two-lane fusion, and the run-coordinate toll
N2. The run-length coordinate itself is classical (Terras/Everett lineage); the
novelty status of N2's explicit toll congruence is **an open question, not a
claim** — no literature search has been run against it.
