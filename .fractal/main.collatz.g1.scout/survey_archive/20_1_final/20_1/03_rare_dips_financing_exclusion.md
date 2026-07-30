# Survey 20.1 / angle 03 — rare dips vs. financing: the in-corpus attack on the finitisation gap

Deep-survey report, G1 front scout, width-4 fan-out, angle
`03_rare_dips_financing_exclusion`. Tier-0 lead language throughout: every
result below is a lead for probing and grading, never a claim of record.
Date of record for status lines: 2026-07-30. All row citations read the
live ledger (`math/lemmas.md`): L577/L578/L579/L580/L597/L599/L600/L601
proved tier 0; L29/L305/L328/L378/L379/L381/L521 proved tier 1 (each fenced
on its card); L527/L529/L331/L426/L427/L428 open (L331 untiered, q=3
committed-domain and N≤45 census fences). No primary-source verdict is
asserted anywhere in this report; the single classical contact used
(Bernstein–Lagarias) is read from L601's card as recorded in-corpus, not
re-verified.

## 0. Verdict in one paragraph

The sharp question — can `Q ≤ V` dips and arbitrarily long `Q > V`
episodes coexist infinitely often on one positive T-orbit? — splits
exactly. At the **parity-word level the answer is YES**: an explicit,
fully computable word (the burst–cooldown word `w*`, §4) satisfies DIV\*,
has **every anchor pd**, has pd-anchor dips at `Q ∈ {1, 2}` infinitely
often, and has `Q > V` episodes of unbounded pd-length for every `V ≥ 2`
— while satisfying **every positional law the corpus owns** (L577(A)–(F),
the R-A pd-sparsity law, the record ledger, the dip ceiling, L599's
bookkeeping, L600 LEMMA A's bank direction), because those laws are
positional and `w*` is a word. Its 3-cycle prefix is realized by a genuine
1782-bit positive integer orbit that reaches 1, with all designed dips and
episode anchors surviving on the true orbit (machine face, §4.4). At the
**integer-orbit level** the question is exactly the finitisation step, and
the witness proves the step's precise obstruction: **no argument that
consumes only pd-anchor structure — the Q-recursion, the financing laws,
R-A, any positional functional — can close it; the only lawful residual
input is integrality of the 2-adic seed `ν(w)` (the tape).** The SUST
page's ruling ("must consume pd-anchor structure, never sequence
combinatorics") is thereby upgraded: pd-anchor structure is *necessary
but not sufficient*; the finitisation step is a second slice of the
Bernstein–Lagarias open half, on the `¬H1` word class, disjoint from
TIF\*'s slice. Consequence named, nothing claimed: if financing structure
had forbidden the coexistence, `(S)` would have followed from `(S_tail)`
per seed; financing-positional structure does **not** forbid it, so that
door is closed and the carrier of any future finitisation proof is
integrality alone.

## 1. Ground and vocabulary (consumed rows, cited at live tier)

- **L577 (tier 0)**: anchors = maximal-odd-run starts `ρ` of depth
  `d = v₂(x_ρ+1) ≥ 1`, exit `e = ρ + d`, gap `g ≥ 1`; score
  `B_k = 3a_k − 2k`; clearance `Q_ρ = D3(x_e)` with closed anchor form
  (clause B), one-block carry/reset recursion (C), pd positional along
  anchors (B), `H1 ⟺ Q → ∞` along pd anchors (E), pd-anchor recurrence
  (F). Run-law sign-site: `v₂(T(x)+1) = v₂(x+1) − 1` on odd `x`.
- **L578 (tier 0)**: `Q ≤ 5d` at pd anchors (a); financing caps (b)–(d)
  read on values (non-positional; scope (f): they cap nothing about
  `x_e`); canonical next-pd witness per-anchor (scope note on the card).
- **L599 (tier 0)**: the record-skeleton bookkeeping — decrement rate (a),
  financing horizon/first-attainer (b), carry tax with Mersenne sign-site
  (d), last-argmax-is-pd (e), tie-safe reset propagation (f), deferral
  inflation (g).
- **L600 (tier 0)**: post-tape universality — COROLLARY: no finite window
  of positional anchor-stream data forces a tape bit; surviving input
  classes: (i) the infinite tail, (ii) the seed's own bitlength, (iii)
  archimedean orbit-vs-seed (pre-killed through L326).
- **L601 (tier 0)**: `x_N = P_N(n + S_N)` exactly; DIV\* positional and
  equivalent to divergence per seed; H1/pd/Q positional; `ν(w) =
  −lim C_N 3^{−O_N}`; **L527 ⟺ TIF\***; `ν` is Bernstein's Φ per the
  machine-checked identification recorded on the card.
- **SUST lead (tier 0, open)**: `(S)`, the sandwich
  `L529 ⟹ (S) ⟹ (S_tail) ⟺ L527` (candidate proofs), the R-A pd-sparsity
  law with the record-ledger identity
  `Q_h = 2d_h + 3d_{h+1} − 2(ρ_{h+1} − ρ_h)` and the depth-supply cap
  `Σ_{h≤s} d_h ≤ Δρ + d_s`, the six kill tests, the dual H2-overlap
  witness, and the finitisation-seam ruling.
- **L29(i) (tier 1)**: divergence dichotomy — consumed exactly as L578(c)
  consumes it for T-orbits (values → ∞, pairwise distinct); the
  bounded ⟺ eventually-periodic face is used per-seed in §3.
- **Rank-1 door** (open): clause-2 discipline, the obstruction records,
  the near-critical staircase and its realized 369-bit witness, L597's
  saturated flat family, the fragment ledger F-1/F-2/F-3.

Fences carried: `(S)` is sufficient for L527, strictly stronger unless
finitised — never a reduction. L527's horn is the TENDING form; every
per-window size statement below rides an explicit H2 flag. The L34 ghost
is discriminated in §6. Walled lanes not re-walked.

## 2. (a) The exact bookkeeping across a dip — what IS forced

Configuration: consecutive **pd** anchors
`ρ₀ (dip, Q₀ ≤ V) < ρ₁ < … < ρ_s (episode, Q_i > V) < ρ* (next dip,
Q* ≤ V)`, intervening non-pd anchors allowed (SUST's own setting).
Depths `d_i`, exits `e_i = ρ_i + d_i`. Four exact displays, all integer
arithmetic, all candidate-proof rung (one to three lines each from L577;
display D2 may duplicate a reading of L577(C)'s carry branch — flagged,
not claimed novel):

**D1 (dip handoff in).** If `Q₀ > 0`, the clearance is attained at the
next pd anchor (L578's canonical-witness scope note), so
`Q₀ = 2d₀ + 3d₁ − 2(ρ₁ − ρ₀)`, hence

    2(ρ₁ − ρ₀) = 2d₀ + 3d₁ − Q₀ ≥ 2d₀ + 3d₁ − V.

If `Q₀ = 0`, the clip gives the stronger `3d₁ ≤ 2(ρ₁ − e₀)` directly. A
deep episode entry is forced **far** from the dip: entry gap
`≥ d₀ + (3d₁ − V)/2`.

**D2 (the dip ceiling — post-dip rebuild rate).** From L577(B)'s closed
form: `Q₀ ≤ V` means every later anchor `ρ` obeys
`3a_ρ − 2(ρ − e₀) ≤ V`. Reading any later pd anchor `ρ_i`'s own attainer
`ρ''` through the dip's ceiling
(`3a_{ρ''} − 2(ρ'' − e_i) = [3a_{ρ''} − 2(ρ'' − e₀)] + 2(e_i − e₀)`):

    Q_i ≤ V + 2(e_i − e₀)      for every pd anchor ρ_i after the dip.

Equivalently: iterate L577(C)'s carry branch `Q_r ≥ Q_{r'} − 2(d'+g)`.
**Clearance rebuilds at most 2 per elapsed clock step after a dip**;
reaching level `W > V` prepays `(W − V)/2` clock since the dip's exit.
This is the exact sense in which the dip anchor's low clearance caps what
the episode can draw — and the cap's currency is **clock**, nothing else.

**D3 (R-A inside the episode; H2 flag: a per-window size statement).**
The SUST page's law, cited not re-proved: `s·V < Σ_{h<s} Q_h =
5Σ_{h≤s} d_h − 3d₁ − 2d_s − 2Δρ ≤ 3Δρ + 3(d_s − d₁)`. Hence episode
clock span `Δρ > sV/3 − (d_s − d₁)` **and** episode depth mass
`Σ_{h≤s} d_h > sV/3 + d₁` (assemble the two faces). Long episodes consume
clock and odd-step mass linearly in `sV` — both supplied free by an
infinite divergent tail.

**D4 (dip handoff out).** `V < Q_s = 2d_s + 3d_* − 2(ρ_* − ρ_s)` gives

    ρ_* − ρ_s < d_s + (3d_* − V)/2 + d_s − d_s = (2d_s + 3d_* − V)/2 :

the next dip arrives **depth-bounded-close** to the episode's last
anchor. Dips are approached fast and left slowly (D1) — an exact
asymmetric profile geometry.

**Verdict on (a).** The record ledger plus the depth-supply cap force a
complete dip–episode–dip profile geometry (D1–D4, worked example §4.3),
and every forced quantity is clock or depth — spacing, not payment. There
is **no** prepayment inequality `s ≤ f(V, dip data)` in positional
currency: §4's word witness realizes unbounded `s` with dip data pinned at
`(d_dip, Q_dip) ∈ {(D_top, 1), (1, 2)}`. A bitlength-dependent
`s ≤ f(V, B)` (C-SUST shape) is not refuted — but §5 shows its proof
cannot be positional even with `B` as a parameter: the bitlength enters
only through `ν(w)`-integrality.

## 3. The exact splitting: (S) ⟺ (S_tail) ∧ RDX (candidate proof)

Define, per orbit:

> **(RDX)** For every divergent positive T-orbit on which infinitely many
> pd anchors have `Q ≤ V₁` for some `V₁` (i.e. `¬H1`, by L577(E)), there
> exists `V ≥ V₁` such that the maximal runs of consecutive pd anchors
> with `Q > V` are eventually of bounded length.

**Claim (candidate proof).** `(S) ⟺ (S_tail) ∧ RDX`. With the sandwich's
`(S_tail) ⟺ L527` (candidate proof on the SUST page), **the finitisation
step is exactly RDX**, and `(S) ⟺ L527 ∧ RDX`.

*Proof sketch.* (⟹) `(S) ⟹ (S_tail)` is the page's (b). `(S) ⟹ RDX`:
shift the divergent `¬H1` orbit to an odd seed `n < 2^B` (lawful, the
page's conditional step (1)); take `V` from (S) joined with `V₁`; past
the DIV\* onset for `V`, every run of `s` consecutive pd anchors with
`Q > V` is `(B,V)`-sustainable (the Δ-condition is free past onset), so
`s ≤ SUST_pd(B,V) < ∞`. (⟸) Fix `B`. Per odd seed `n < 2^B`: if the orbit
is bounded it is eventually periodic (determinism; the corpus's standing
consumption of L29(i) for T-orbits), and the page's (c) argument gives all
`Q ≤ 3A_n` — at `V ≥ 3A_n` the seed admits no `Q > V` pd anchor at all.
If divergent: H1 would make it an L527 counterexample, excluded by
`(S_tail) ⟺ L527`; so `¬H1`, and RDX gives `V_n` with late episode
lengths `≤ s_n`; any `V ≥ V_n`-sustainable interval is contained in [the
finitely many pd anchors before RDX's onset] ∪ [one late episode], so its
pd-length is `≤ K_n + s_n`. Take `V_B = max_n` of the per-seed thresholds
(monotonicity, the page's lemma) and `SUST_pd(B, V_B) ≤ max_n (K_n + s_n)
< ∞`. ∎

Three consequences, each named and priced:

1. **RDX is `¬H1`-class content — L528-side, never L527 progress.** Its
   hypothesis (`Q` unbounded along pd anchors via nonempty episodes at
   every `V`, yet dips i.o.) is exactly the H2∖H1 clearance shape. Filing
   discipline (door clause 2, the do-not-weaken wall): any RDX fragment
   must be filed as finitisation/H2-side content; registering it as L527
   progress would be the exact false-progress mode the wall forbids. The
   H2-overlap here is the content, not a bug — but the filing lane
   matters.
2. **The g1 tower's demand machinery is unavailable on RDX's class by
   hypothesis.** Everything the tower prices (L578(e)'s two-thirds-rate
   deep hits, the door's `φ(Q) → ∞` bar, the pd_pair route) consumes
   `Q → ∞` eventually-always. On the RDX class the dips recur — the
   demand side resets infinitely often. Whatever kills RDX is a genuinely
   different no-divergence argument.
3. **The sharp question's "consequence named":** if some orbit-side law
   forbade the coexistence, RDX would hold, and with `(S_tail)` the
   finitisation would close per seed and `(S)` would follow — making the
   SUST instrument a genuine reduction. §4 shows no positional law can be
   that law. Nothing is claimed.

## 4. The word witness w\*: word-level RDX is FALSE (the central artifact)

### 4.1 Construction (fully explicit)

Parameters: entry depth `20`; cooldown gap `29`; burst-length schedule
`L_j → ∞` (executed: `L_j = j + 3`). Cycle `j` of the parity word:

- **burst**: anchors of depths `d₀ = 20`, `d_{i+1} = ⌈d_i·log₂3⌉`
  (exactly: least `k` with `3^{d_i} ≤ 2^k`), `i = 0..L_j`, every gap 1 —
  blocks `[1^{d_i} 0]`;
- **cooldown**: one block `[1 0^{29}]` (a depth-1 anchor, gap 29), then
  the next cycle's entry anchor.

### 4.2 The word's exact anchor arithmetic (candidate proofs, uniform in the schedule)

Write `ΔB = 3d' − 5d − 2g` per consecutive-anchor hop.

- **In-burst**: `ΔB ≤ 3(d·L3 + 1) − 5d − 2 = 1 − c·d ≤ 1 − 20c < 0`
  (certificate `c = 5 − 3·L3 > 1/5` from `3^5 = 243 < 256 = 2^8`).
- **Top → cooldown**: `ΔB = 1 − 5·D_top < 0`.
- **Cooldown → entry**: `ΔB = 60 − 5 − 58 = −3 < 0` (exact integers; gap
  28 is the least admissible — at gap 27 the handoff is `+1` and the
  cooldown anchor loses pd, the mutation control that must fire; 29 is
  run with one unit of margin).

So **anchor scores strictly decrease along the whole word**, hence (by
L577(A), pd is an anchor-only record) **every anchor is pd**, and the max
in the closed clearance form is attained at the immediate next anchor
(`3a_j − 2(ρ_j − e_i) = B_j + 2e_i`, maximized at `j = i+1`). Therefore,
exactly:

- episode interiors: `Q_i = 3d_{i+1} − 2` (≥ `3·32 − 2 = 94` at entry,
  growing geometrically to `3D_top − 2`);
- burst top: `Q = 1` (**dip**); cooldown anchor: `Q = 2` (**dip**);
- `Q ≤ 5d` holds at every anchor (`3⌈dL3⌉ − 2 < 5d` at `d ≥ 20`; tops and
  cooldowns trivially).

For every `V ≥ 2`: dips i.o. (two per cycle, forever); maximal `Q > V`
episodes = burst interiors minus an `O_V(1)` prefix, pd-length
`≥ L_j − O_V(1) → ∞` **unbounded**. DIV\*: per-cycle
`log₂Δ` gain `= (L3−1)·Σd_i + L3 − L_j − 31 ≥ 149` at `L_j = 4`, growing
like `20(L3−1)·L3^{L_j}`; in-cycle drawdown ≤ 35 bits — so
`Δ = P_N(1+S_N) → ∞` with every level eventually cleared forever. The
depth-climb rate inside a burst is `< L3 − 1 ≈ 0.585` per clock step,
strictly below the dip ceiling's rebuild slope `2/3` (D2) — which is
**why** the construction closes: episodes ramp slower than the ceiling
allows, dips are re-manufactured by cooling the future, and the exact
margin `3 − 2·(climb clock)/(depth) ≤ 3 − 2/(L3−1) < 0` keeps every dip's
ceiling satisfied by all later bursts with room.

### 4.3 Machine face (executed; exact integers; script beside this report)

`rdx_word_witness.py` (this directory; run 2026-07-30, exit clean), 3
cycles (`L = 4, 5, 6`), 1782 letters, 21 anchors:

- W1 anchor scores strictly decreasing (all pd in-word): **True**.
- W2 interior `Q = 3d_{next} − 2 > 50` and `≤ 5d`: **True**; top `Q = 1`:
  **True**; cooldown `Q = 2`: **True**.
- W3 R-A record-ledger identity **exact** on each episode (cycle 1:
  `ΣQ = 871 = 5·313 − 3·20 − 2·129 − 2·188`), depth-supply cap
  `313 ≤ 188 + 129`, sparsity `s·V = 200 < 871`: **True** on all
  episodes.
- W4 DIV\* proxy `log₂Δ` at cycle ends: `161, 447, 876`; minimum over the
  last cycle `448` (monotone up to bounded drawdown).
- W5 the cylinder lift `R_N` (1782 bits) realizes all 1782 letters under
  T: **True**.
- W6 `ones(R_N) = 900`, density `0.5051` — the tape pays access at
  density ≈ 1/2, matching L601's table (0.493–0.561) exactly in kind.
- W7 the lift's true orbit reaches 1 in 14,374 shortcut steps; **all 20
  designed anchors are globally pd on the true orbit; all 5 dips survive
  (true `Q ≤ 50`); all 15 episode anchors survive (true `Q > 50`,
  `≥` word-Q)**; the bank **rises** at every burst-top crash (LEMMA A
  sign `2^{d'+g} < 3^d`), `[True, True, True]`.

So the 3-cycle prefix is not merely word-consistent: it is realized by a
genuine convergent positive integer orbit with the full designed
dip/episode structure intact under the **true** future — the same
evidentiary grade as the door's 369-bit staircase witness, now with dips.

### 4.4 What w\* proves, exactly (the lead's statement)

> **Word-level RDX is false.** There is an explicit parity word `w*` with
> (i) DIV\*(w\*); (ii) every anchor pd; (iii) pd-anchor dips `Q ≤ 2`
> infinitely often (so `¬H1(w*)`); (iv) for every `V ≥ 2`, maximal
> `Q > V` pd-episodes of unbounded length; (v) every positional corpus
> law holding verbatim (they are theorems about words); (vi) every finite
> prefix realized by a positive integer orbit (cylinder lift; machine
> face above). **Not asserted:** integral realizability of the infinite
> word — `ν(w*) ∈ Z_{>0}` would be a divergent `¬H1` integer orbit, i.e.
> `¬L529 ∧ ¬(S)` with L527 untouched; nothing here bears on that.

Fences: the witness is a word, not an orbit; prefix-lift pd/Q checks are
future-max quantities verified against the lift's true terminated orbit
(W7), with the standard caveat that other prefix lengths may need
re-lifting if a lift's tail busts a dip (none did here). H2 flag: item
(iv) is a per-window size statement about a `¬H1` object and is filed as
such.

### 4.5 Comparison with the standing dual witness

The SUST page's dual H2-overlap witness (`Q_i = 0` at powers of two,
`V+1` otherwise) is an abstract sequence, realizability "a prose
judgment". `w*` strictly dominates it on the Q-side: it realizes the
rare-dip shape **as a parity word carrying the true Q-recursion, clock,
R-A geometry, financing bookkeeping and bank signs**, with integer-orbit
realization of every finite prefix. The page's finitisation-seam ruling
("any proof must consume pd-anchor structure — the Q-recursion and
financing laws — not sequence combinatorics") is hereby **upgraded**:
consuming the full pd-anchor structure is still not enough, because `w*`
consumes all of it and survives. The only input not exhibited by `w*` is
integrality of `ν(w*)` — by L601's inventory the single non-positional
input in the problem.

**Proposed kill test 7** (for the SUST page's standing list, and for the
tape_path_map's GAP t2 wall): *any candidate finitisation fragment must
either fail on `w*` — i.e. its hypotheses must not be positional-only —
or name the non-positional input it consumes (L600 COROLLARY classes (i)
tail / (ii) own-bitlength; class (iii) is pre-killed through L326).*

## 5. (b) The monotone-quantity hunt — every candidate, its death, and the inversion

| candidate | monotone? | burned by episodes? | refilled by dips? | death |
|---|---|---|---|---|
| suffix-record score `S_n = 3δ_n − 2p_n` | yes, ↓ (L578(e): `S_n − S_{n+1} = 5δ_n − Q_n ≥ 0` at pd anchors) | not necessarily (flat hops burn 0) | n/a — burns at dips too | drop is universal and free on divergent orbits (the door's record_drop_is_free wall); no floor to exhaust |
| mantissa bank `log₂ m` | no | slowly (≤ ~2 bits/hop in-burst: `⌈dL3⌉ − dL3 + 1 − ε`) | **YES — inverted** (see below) | not monotone; the witness ratchets it upward |
| tape access `Σ η_k` | yes, ↑, capped by bitlength — the unique finite resource | **no positional law can charge it** | n/a | L600 THEOREM 2 verbatim: any finite dip–episode–dip window is realized post-tape with access 0 |
| clearance integrals `Σφ(Q)` over pd anchors | n/a | telescopes to depths/clock (record ledger) | — | R-A: spacing, not payment (D3); clock is free |
| any positional functional with the burn/no-refill property | — | — | — | **general death**: it would prove word-level RDX, which `w*` refutes |

**The refill inversion (finding, tier 0).** The hoped-for asymmetry
"episodes burn, dips cannot refill" is exactly backwards on the witness
family: the burst-top **dip is the refill site**. At the top→cooldown
hop, `2^{d'+g} = 4 < 3^{D_top}`, so the bank **rises** unconditionally
(L600 LEMMA A's rising direction), by `≈ L3·D_top − 2` bits — the crash
moves the `3^d`-mass into the mantissa. Episodes burn the bank at ≤ ~2
bits/hop; each dip-crash refills exponentially more than the following
burst burns. Any financing story for finitisation must charge the
**dips**, and the dips are where the orbit gets paid. Sign-sites named:
the refill magnitude `L3·d − d' − g` is carry-blind to leading order; the
strict positivity of the correction is the Mersenne carry `2^g − 1 > 0`
(L599(d)'s sign-site); the depth being `v₂(x+1)` is the carry-sign
site (L577's run law).

**Verdict on (b).** No positional monotone quantity exists (general death
row above — the one-line proof is the witness). By L600's COROLLARY the
surviving shapes are: consume the tail (RDX's own hypothesis class — but
then the statement is the problem restated), consume the seed's bitlength
per-orbit ineffectively (C-SUST shape — open, and now known to need tape
structure, not cardinality), or consume integrality (§7).

## 6. (c) Kill tests, run

Candidates carried forward from §2 (the only survivors): **FRAG-1** = the
dip ceiling D2; **FRAG-2** = the dip-to-dip ledger D1+D3+D4. Both exact,
both integer-computable, both candidate-proof rung.

1. **Near-critical staircase** — both survive honestly: the staircase's
   `Q` growth rate `3(L3−1)·d/(d+1) < 2` per clock step never violates
   the ceiling; the fragments make no local or B-uniform claim. (The
   staircase is in fact `w*`'s burst — the fragments are *satisfied with
   margin* on the very family that kills finitisation.)
2. **Saturated flat family (L597)** — survives honestly: single-hop
   family; the fragments say nothing per-hop.
3. **g = 1 escape template** — engages correctly: H1 word, no dips past
   start; FRAG-1's hypothesis eventually never fires — RDX-class
   instruments are silent on H1 words, as they must be.
4. **Record-margin forward template** — same: H1-holding, no late dips;
   silent.
5. **THEOREM 2 / finite-window kill** — passes: the fragments are
   positional clock/depth statements, true on post-tape windows, and
   infer no bit from any window.
6. **H2-overlap abstract witness** — the decisive one, and the honest
   outcome: the fragments **see the dips** (they consume the Q-recursion
   through the ledger and the carry branch — the pre-kill rule is
   satisfied), and applied to the abstract sequence-with-clock they are
   consistent with it (`V+1 ≤ V + 2·(elapsed) `always). They convert dips
   into ramp constraints priced in clock — and clock is free. So they
   survive as true statements and **fail as finitisers**, exactly the
   H1/H2-seam prediction.
7. **The new test (this survey): `w*`** — both fragments hold on `w*` by
   construction (W2/W3 verify their content numerically), and
   finitisation fails on `w*`. Therefore **no strengthening of the
   fragments inside positional vocabulary can close the gap** — the
   fragments are the end of the positional road, and the road ends short.

## 7. (d) The obstruction, in door-obstruction grammar

**Obstruction record — the rare-dips financing exclusion (the
finitisation step's positional face), dead; do not retry.** The posed
mechanism class — derive `(S_tail) ⟹ (S)` (equivalently RDX) from
pd-anchor structure: the Q-recursion (L577(B)/(C)), the record ledger and
R-A (SUST page), the financing caps (L578), the record skeleton (L599),
bank signs (L600 LEMMA A), or any monotone functional / prepayment
inequality of positional data, with or without the seed's bit-count as
cardinality — is **DEAD**, on one wall:

- *Walling brick:* the burst–cooldown word `w*` (§4) — DIV\*, all anchors
  pd, dips `Q ≤ 2` i.o., unbounded `Q > V` episodes for every `V ≥ 2`,
  every positional law satisfied, every finite prefix integer-realized
  (machine face executed, exit clean). Any positional derivation of RDX
  would prove word-level RDX, which `w*` refutes. Composed with **L600's
  COROLLARY** (tier 0): the surviving inputs are (i) the infinite tail
  itself, (ii) the seed's own bitlength consumed *structurally* (through
  `ν(w)`, not through cardinality — the SUST page's "only B input bits is
  NOT a proof" note, now theorem-backed on the Q-side), or (iii)
  archimedean orbit-vs-seed data, pre-killed through L326.
- *The bar shape any finitisation proof must satisfy (new, replacing
  "must consume pd-anchor structure"):* **it must consume the integrality
  of `ν(w)` — tape-finiteness — on the DIV\* ∧ ¬H1(episode-unbounded)
  word class.** Formally it must distinguish two words that share every
  positional invariant, which only `ν(w)`'s digit tail does (L601: the
  single non-positional input).
- *Reopening condition:* a non-integrality theorem for `ν` on any class
  containing `w*`-type words (§8's quarry), or an instrument reading
  non-positional residue data of the orbit — the one named crack is
  L331's COROLLARY TG rational-shift germs `v₂(4bx + a)`, which are not
  functions of the parity word (they read the seed's residue beyond the
  tape read-prefix); fences carried verbatim: L331 open/untiered, q=3
  committed domain, N≤45 census, FS/TG machine-run at the (19,30) ladder
  only, corridor object, transfer to divergent orbits unpriced.
- *Ghost comparison (fence 3, discharged):* RDX is no-divergence-flavored
  on the `¬H1` class; the input the genuine map has and the L34 ghost
  lacks is **integrality with a non-eventually-periodic word**. The
  ghost's constant itinerary is an eventually periodic word; an e.p. word
  realized by a positive integer forces a 2-adically periodic orbit — a
  cycle, bounded, contradicting DIV\* (elementary, via the affine
  fixed-point uniqueness of the cylinder residues); and RDX-enemy words
  are provably non-e.p. (e.p. words have eventually periodic, hence
  bounded, Q-streams — no unbounded episodes). So the ghost never enters
  the enemy class, and the discriminating input is named: integrality.

## 8. Reformulation quarry: RDX-TIF, the second Bernstein–Lagarias slice

> **(RDX-TIF)** For every parity word `w` with DIV\*(w), infinitely many
> pd-anchor dips `Q ≤ V₁` (some `V₁`), and `Q > V` pd-episodes of
> unbounded length for every `V ≥ V₁`: the 2-adic seed `ν(w)` has
> infinitely many nonzero binary digits.

- **Implication directions.** RDX-TIF ⟺ RDX (same proof shape as L601's
  PROPOSITION: positionality of DIV\*/pd/Q both ways, plus §3's per-seed
  dichotomy; bridge obligation: an adversarial walk of §3's splitting).
  With `(S_tail) ⟺ L527`: `TIF* ∧ RDX-TIF ⟺ (S)`. RDX-TIF's word class is
  **provably nonempty** (`w*`), unlike anything previously exhibited for
  TIF\*'s class-hardness comparisons.
- **Foreign-tool contact.** By the `ν = Φ` identification recorded on
  L601 (cited, not re-verified; standing embargo on novelty), RDX-TIF is
  a **second slice of the open half of the Bernstein–Lagarias Periodicity
  Conjecture** (non-e.p. word ⟹ Φ irrational ⟹ non-integral), disjoint
  from TIF\*'s slice: TIF\* lives on DIV\* ∧ H1 words, RDX-TIF on
  DIV\* ∧ ¬H1(episode-unbounded) words. The BL open half implies both
  (and L529 outright, since divergent integers force non-e.p. words —
  the ghost paragraph's elementary lemma). **Price of the bridge:** BL's
  open half is a published open conjecture; consuming it is an import of
  a full open problem — this prices `(S)` and marks the route a wall, not
  a lane.
- **The floor instance.** RDX ⟹ `ν(w*) ∉ Z_{>0}`. So the **first
  mandatory consequence of any finitisation proof is the non-integrality
  of one explicit 2-adic limit** `ν(w*) = −lim C_N 3^{−O_N}` over the
  burst–cooldown word. Far-reaching connection, flagged as speculative:
  `w*` is generated by an explicit deterministic schedule; fixed-`L`
  periodic-burst variants are e.p. (rational `ν`, and — self-check —
  bounded episodes: no enemy), while growing-`L` breaks automaticity in
  exactly the way Mahler-method/functional-equation non-integrality
  arguments would need to grip. No corpus tool touches this today; it is
  the smallest-looking genuinely new mathematics on this angle.

## 9. Map-lead (anatomy grammar; for the front to adopt, rank, or grade dead)

Navigation, never standing. Sign-site of the path: the `+1` in
`C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`, equal on the demand side to the
`x+1` depth shift.

1. **HELD — [[g1_tower/L601_tape_infinitude_form]] (tier 0, read live).**
   L527 ⟺ TIF\*; positionality inventory; `ν = Φ` contact recorded.
   Buys the vocabulary this map fights in.
2. **HELD — the SUST sandwich
   ([[spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap]],
   tier 0 lead, candidate proofs).** `L529 ⟹ (S) ⟹ (S_tail) ⟺ L527`;
   R-A; the six kill tests. Buys the exact pricing of the gap.
3. **NEW LEAD — the splitting `(S) ⟺ (S_tail) ∧ RDX` (§3; tier 0,
   candidate proof; owner: this survey's filing; gap: adversarial walk
   at the front).** Names the finitisation step as an orbit-side
   no-divergence statement on the `¬H1` class — L528-side content.
4. **NEW LEAD — word-level RDX is FALSE: the burst–cooldown witness `w*`
   (§4; tier 0, candidate proof + executed machine face; owner: this
   survey's filing; gap: EXPERIMENT extension per §10).** Upgrades the
   tape_path_map GAP t2 wall and the SUST finitisation-seam ruling:
   pd-anchor structure is insufficient; integrality is the only lawful
   carrier. Proposed as kill test 7 on both pages.
5. **QUARRY — RDX-TIF (§8; equivalence candidate; gap: the walk of §3 +
   L601-style positionality transfer; owner: whoever adopts the
   filing).** Opens the BL-slice reading; prices `(S)` at
   BL-open-half strength unless a bespoke non-integrality argument for
   the structured class appears.
6. **VERDICT for the helm (design guidance, no result):** `(S)`'s excess
   over L527 is exactly RDX — a second, disjoint, integrality-hard kill
   with **less** leverage than L527's own horn (the demand machinery
   resets at every dip). The finitisation gap should be treated as
   strength calibration and walled as a route; the kill effort stays on
   TIF\* proper (tape_path_map GAPs t1-as-TIF\*, clearance path), where
   H1 supplies the eventually-always structure RDX's class lacks. The
   one instrument-side crack worth keeping open on this angle is the
   L331-TG rational-shift re-denomination (fences verbatim), because
   rational-shift germs are non-positional — the only in-corpus reader
   of seed residue beyond the tape.

## 10. EXPERIMENT probe package (exact, runnable)

Script of record beside this report: `rdx_word_witness.py` (executed
2026-07-30; all checks green; outputs quoted in §4.3). Extensions, all
integer-exact:

1. **Longer prefixes**: `NCYC = 5, 6` (schedule `L_j = j + 3`) — verify
   dips/episodes survive on the lifts' true orbits; re-lift with one
   appended cooldown if any lift's tail busts a dip (none busted at 3
   cycles).
2. **Mutation controls (must fire):** (a) cooldown gap `29 → 27` — the
   cooldown anchor must lose pd (handoff `ΔB = +1`); (b) R-A coefficient
   `5 → 4` — the ledger identity must fail; (c) delete the cooldown
   block — the top's `Q` must jump above `V` (dips must vanish),
   reclassifying the word as a single H1-shaped staircase.
3. **The ν-digit census:** compute `η_N` for `w*` to `N ≈ 20,000` (five
   cycles); record ones-density and longest zero-run of `R_N`. Expected
   ≈ 1/2 density (measured 0.5051 at N = 1782); any drift toward eventual
   zeros would be a world-event (it would be constructing a divergent
   integer). This is the direct empirical face of §8's floor instance.
4. **Schedule robustness:** entry depths `{20, 50, 100}` × cooldown gaps
   `{29, 31, 41}` × schedules `{j+3, 2j, j²}` — confirm the §4.2
   inequalities are schedule-uniform as claimed.

## 11. Sign-site table (fence: every entry site named)

| term / display | site of the +1 | class |
|---|---|---|
| depth `d = v₂(x+1)`, clearance `Q`, `D3`, pd | the x+1 depth shift; run law `v₂(T(x)+1) = v₂(x+1) − 1` (L577) | carry-sign |
| clock terms `ρ, e, γ, Δρ, s` | none (pure counts) | carry-blind |
| D1/D3/D4 ledger displays | depth terms carry-sign; clock terms carry-blind | exact identities |
| D2 dip ceiling `Q_i ≤ Q₀ + 2(e_i − e₀)` | inherited from `Q` (carry-sign); slope 2 carry-blind | exact |
| bank `log₂ m`, `m = (x+1)/2^d` | shifted mantissa magnitude | carry-magnitude |
| crash refill `m'2^{d'+g} = 3^d m + (2^g − 1)` | Mersenne carry `2^g − 1 > 0` strictly (L599(d)); refill leading term `L3·d − d' − g` carry-blind; `ε` correction carry-magnitude | exact |
| tape bits `η_N`, seed `ν(w)` | `C_{N+1} = 3^{ω_N}C_N + ω_N 2^N` — the terminal sign-site; the η's are the binary digits of `ν(w)` | carry-sign (the bits ARE the carry residue) |

## 12. The honest line: smallest new mathematics that closes the gap

Floor: **prove `ν(w*) ∉ Z_{>0}` for the explicit burst–cooldown word** —
one 2-adic non-integrality instance for a deterministic, self-similar,
non-automatic word; no corpus tool applies; Mahler-flavored functional
equation methods are the nearest foreign genre (speculative). Even this
closes only the witness. Ceiling: RDX in full = non-integrality of `ν` on
the whole DIV\* ∧ ¬H1(episode-unbounded) word class — a proper slice of
the Bernstein–Lagarias open half, disjoint from and structurally poorer
than TIF\*'s slice (no eventually-always demand to leverage). In between
sits the only instrument-side crack: a rational-shift (L331-TG)
re-denominated horizon invariant, which reads non-positional seed residue
by construction — priced by its own fences and by the transfer-to-
divergent-orbits gap. Nothing smaller exists: §4's witness eliminates
every positional candidate at once, and L600 eliminates every
finite-window one.

## STRONGEST LEAD

**The burst–cooldown word witness `w*` + the splitting
`(S) ⟺ L527 ∧ RDX`** — packaged as: word-level RDX is FALSE (explicit
word: DIV\*, all anchors pd, dips `Q ≤ 2` i.o., unbounded `Q > V`
episodes for every `V`, all positional laws live, finite prefixes
integer-realized and machine-verified end-to-end including a 1782-bit
lift that keeps every designed dip and episode on its true orbit), so the
finitisation step is exactly a second Bernstein–Lagarias slice on the
`¬H1` word class and can only be closed by consuming integrality of
`ν(w)`; file as the upgraded wall on tape_path_map GAP t2 and the SUST
page (kill test 7), and de-prioritize `(S)` as a route to L527. **To test
it:** (1) an adversarial fresh-context walk of the two candidate proofs
(§3 splitting; §4.2 uniform anchor arithmetic — a page of elementary
integer inequalities); (2) EXPERIMENT re-run of `rdx_word_witness.py`
plus the three mutation controls and the 5–6-cycle extension (§10); (3)
the ν-digit census to `N ≈ 20,000`. Any failure mode would surface as a
busted dip on a longer lift or a broken inequality at some schedule — 
both integer-decidable.
