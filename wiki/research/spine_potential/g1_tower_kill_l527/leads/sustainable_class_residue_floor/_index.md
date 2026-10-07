---
name: research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor
desc: |
  The sustainable-class residue floor: ∃G_V ↑ ∞ bounding below the least
  odd seed realizing a V-sustainable pd-interval of clock length L — any
  growing G_V finitizes (S) with explicit F(B). The fixed-t rung is
  candidate-proved and extends Rozier's Lemma 6.1 (t = 1); the floor
  has no printed antecedent. Obstructions: (a) CLOSED by
  the relaxation wall; (b) closes as a question (the pin-floor transfer
  is an identity); the counting face must supply G_V, whose problem now
  sits at the dip-survival frontier; its rateless form is
  termination-strength.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T09:20:00Z
updated: 2026-10-07T20:37:44Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/evidence/_index|evidence/]]: The lead's machine faces: exact enumerators and certificates for the
fixed-t rung, the relaxation-wall witnesses, the defined-c prefix
floor, the ACCEPT census (bijection, semantics agreement, gauge and
ledger mutations), the ordered-minima scanner, and the
selection-price table with the r_V threshold checker. main.py runs
the bounded legs and exits 0 iff every decisive check is green.

***

**Status: open (tier 0, author-recorded). The floor statement is a
conjecture; the fixed-t rung is a candidate proof with an exhaustive
machine face; nothing is a claim of record.** On 2026-10-07 the printed
shelf was corrected to read Rozier's `I_0(j, q)` as all integers
`1 ≤ n ≤ 2^j`, not the odd seeds of the definition below.

## The floor statement (conjecture — the lead)

With `I_0(j, q)` the odd seeds `n < 2^j` whose first `j` shortcut-parity
letters contain exactly `q` ones (Terras bijection: one residue class
mod `2^j` per word):

> **(G_V floor.)** For every `V ≥ 1` there is `G_V(L) → ∞` such that any
> odd `n` whose orbit realizes a V-sustainable pd-interval of clock
> length `L` — with the prefix-through-window selection: the whole
> initial segment ending at the window — satisfies `n ≥ G_V(L)`.

Any growing `G_V` finitizes: `SUST_T(B, V) ≤ G_V^{-1}(2^B)` gives (S)
with an explicit `F(B)` — (S) being a sufficient condition for L527,
strictly stronger unless finitized, never a reduction. The floor is the
first candidate on this ladder strictly weaker than L529 (it does not
preclude divergence, only cheap divergence at every bitlength) yet
sufficient for the sandwich rung. It is bar-lawful against the
rank-1 door's obstruction record (consumes the seed's bitlength
structurally, through the cylinder residue `R_N` of L600/L601 — never as
cardinality) and against the
[[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/_index|w* wall]]
(an integer floor is not a universal implication from word-level laws:
the ghost has no integer residue, and the rare-dips witnesses cannot be
posed against it). Sign-site: the `x + 1` depth shift and the carry
inverses `2^{−l} mod 3^k` — the floor object is carry-determined. The
twin certificate makes the sign-consumption exact: under `3x − 1` the
3-bit seed 5 realizes `(110)^∞` forever (`5 → 7 → 10 → 5`), so the
`G_V` floor is FALSE on the twin — any proof of a growing floor is
sign-consuming through the positive Mersenne carry forcing the flat
family's `ν` negative (machine face: 3,000 exact minus-steps match the
3-cycle; the plus-sign mutation destroys it).

## The fixed-t rung (candidate proof; the solved base)

> **(Fixed-t prefix floor.)** If the first `j` shortcut-parity letters of
> a positive seed `n` contain exactly `t` zeros, then with
> `A_t = Σ_{r=0}^{t} (log₂3)^r`:
>
>     log₂(n + 1) ≥ (j − t)/A_t,   i.e.   n ≥ 2^{(j−t)/A_t} − 1.

*Proof sketch.* Split the one letters into at most `t + 1` maximal runs
of lengths `d_0, …, d_{r−1}`, `D_k = Σ_{i<k} d_i`. At odd steps
`T(x) + 1 = 3(x+1)/2`; at even steps `T(x) + 1 ≤ x + 1`; so the start
`y_k` of the `k`th run has `log₂(y_k + 1) ≤ B + (log₂3 − 1)·D_k` with
`B = log₂(n+1)`. A run of `d_k` consecutive odd letters requires
`2^{d_k} | y_k + 1`, so `d_k ≤ B + (log₂3 − 1)·D_k`, hence
`D_{k+1} ≤ B + log₂3·D_k`, and induction gives `q = D_r ≤ B·A_t`. No
termination, distinctness, pd, or future-orbit assumption is used;
leading/consecutive zeros only reduce the run count; a prefix-truncated
final run still forces its observed divisibility. The exact certificate
`log₂3 < 8/5` (from `3^5 < 2^8`) yields the rational form
`log₂(n+1) > 3·5^t·(j−t)/(8^{t+1} − 5^{t+1})`. At `t = 1` the shape
recovers Rozier's one-zero bound with `j − 1` in place of the sharper
printed `j` — a genuine generalization in `t`, not a reproof of the
endpoint constant.

Machine face (`evidence/`): two independent enumerators of
`min I_0(j, j−t)` agree on every row through `j = 24`; the exhaustive
exact enumeration through `j = 60`, `t ≤ 6` (56,048,997 zero-position
patterns) shows no finite-range collapse (minima at `j = 60` carry 47,
45, 44, 38, 37 bits for `t = 2..6`); all 280 enumerated minima pass the
rational certificate with minimum integer slack 162.

## The printed shelf (why this lead is the near-miss's missing face)

The literature's only proved seed floors stop at criticality: Rozier
2017 (arXiv 1510.01610) proves the entropy floor for ones-ratios
`r ≤ r_H ≈ 0.609` on distinct-term windows
([[../library/rozier_2017_lower_bound_hypothesis/theorem_2_6|Theorem 2.6]]),
the exact `min I_0(j,q) = 2^{j−2q}` at `r ≤ 1/2`
([[../library/rozier_2017_lower_bound_hypothesis/lemma_2_4|Lemma 2.4]];
Rozier's `I_0(j, q)` is every integer `1 ≤ n ≤ 2^j` with `q` odd terms
among its first `j` iterates, so its minimum may be even, unlike the odd
seeds of this page's `I_0`),
and — the one printed floor strictly inside the supercritical regime —
the one-even-letter closed form
`min I_0(j, j−1) ≥ 2^{j/(1+log₂3)} − 2`
([[../library/rozier_2017_lower_bound_hypothesis/lemma_6_1|Lemma 6.1]], by
inverse powers of 2 mod `3^k`); his Lower Bound Hypothesis
([[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.3]];
all ratios, polynomial correction) sits strictly above the whole
sandwich (LBH ⟹ full Collatz via his
[[../library/rozier_2017_lower_bound_hypothesis/lemma_3_1|Lemma 3.1]], whose
selection consumes the tail and the bitlength lawfully). The printed
floors (Theorem 2.6's (12) and (14), Lemmas 2.4 and 6.1), LBH and
Lemma 3.1 are carded at
[[../library/rozier_2017_lower_bound_hypothesis/_index|Rozier (2017)]] with
claims checked against the journal print and no proof verified.
Caution from the card: Theorem 2.6's (12) reaches `r ≤ log₃ 2` under
its distinct-terms hypothesis, and only its LBH form (14) stops at
`r_H ≈ 0.609`. Between the proved
stratum and the conjectural stratum (LBH; Rozier–Terracol Conjectures
6.1/6.2, each implying full Collatz) the shelf is empty: no printed
statement is equivalent to, implied by, or between (S_tail) and (S), and
the printed depth-demand shelf contains exactly the local 2-adic cap
`d ≤ log₂(x+1)` — the sustainable-horizon object has no printed
antecedent. The fixed-t rung above generalizes the Lemma 6.1 mechanism
from `t = 1` to every fixed `t`.

## The two named obstructions (obstruction (a) now CLOSED, not repaired)

1. **t grows on sustainable intervals — closed by the relaxation wall.**
   `A_t ≈ (log₂3)^t` degenerates exponentially; on a V-sustainable
   interval the zero count `t` is generally proportional to the clock
   length, so the fixed-t floor is vacuous there. The hoped-for repair
   (cap the effective `t` via R-A, or re-aggregate the run inequality)
   is DEAD as a size argument, by an explicit wall: the size-relaxed
   system — the positional laws (P), the real-orbit ledger (L), and the
   `m ≥ 1` shadows (I₀), with the congruence constraints dropped —
   admits for every `V` the flat witness `(1^{d_V}0)^∞`,
   `d_V = ⌊(V+2)/3⌋ + 1`, whose relaxed seed has `d_V` bits yet
   sustains EVERY window length (all anchors pd, `Q = 3d_V − 2 > V`,
   gauge `> V` past an `O(V)` warmup; exact Fraction arithmetic,
   `evidence/relaxation_probe.py`, the `d_V − 1` boundary mutation
   destroying `Q > V` on every row — the strict depth choice is
   load-bearing). Hence every size-aggregation floor derivable from
   (P) + (L) + (I₀) — fixed-t, R-A-capped, pd-anchor telescope,
   depth-weighted, two-scale, any reweighting — is capped at `d_V` bits
   uniformly in the window length. Truth on the integers is exponential
   on the SAME word: `ν((110)^∞) = −5` and `R_K = 2^K − 5` (verified
   `K = 3..120`) — the whole gap is the congruence phase the relaxation
   drops. Scope stated carefully: the wall's quantifier covers
   arguments consuming exactly the formalized (P) + (L) + (I₀)
   currency, never "every unnamed aggregation"; and it is sign-blind
   as a wall (method-class kill, not a kill leg) — the residual
   carrier is the sign and phase of the accumulated carry `C_N`, never
   its size. **Verdict: the counting face below must supply `G_V`.**
2. **The factor-vs-prefix bridge.** The floor charges the window's
   prefix; deep sustainable windows of a small seed are word-factors,
   and a residue floor for a factor constrains only `x_k mod 2^L` —
   content-free against a divergent value. The prefix-through-window
   selection avoids this only if the sustainable class is thin enough
   that prefix freedom is not free — the entropy estimate
   (`G_V(L) ≈ 2^{(1−H_V)L}`, the C-SUST linear-`F(B)` shape; observed
   SUST data run smaller) is heuristic, not proof. And the entropy
   route to thinness is itself DEAD: R-A's zero-density cap is
   `t < 3W/5` with `3/5 > 1/2`, so the binomial class count contains
   the whole lower half — `2^{W−1} ≤ Σ ≤ 2^W`, normalized exponent
   `→ 1` exactly (computed `0.9999999999998` at `W = 1000`): ZERO
   asymptotic entropy headroom. Any thinness bound must come from an
   ordered-residue mechanism, not letter counting.

   **The bridge closed as a question (reflexivity).** The pin-ledger
   telescope supplies no transfer to build here, because the transfer
   display is an identity. At every full run anchor `(r, d)` of any
   word, with `ℓ = r + d`, `M = 3^{O_r}`, the pin congruence makes
   `m ↦ n' = (2^ℓ·m − C_r − 2^r)/3^{O_r}` an increasing bijection
   between the positive members of the pin class and the integers
   `≡ R_ℓ (mod 2^ℓ)` above a fixed bound, with step `2^ℓ` in `n'`; the
   positive cylinder representative `R_ℓ` has a positive corresponding
   mantissa (its finite parity prefix is the given word), so **the
   exact per-anchor pin floor equals `R_ℓ`, at every anchor, with no
   late-anchor or `m < 3^O` hypothesis** (checked on every odd-starting
   word at every length 3–14 — 36,879 anchors, the dropped-`2^r` and
   flipped-carry mutations changing all of them; the early cases
   `m ≥ 3^O` are present and conform). Hence min-over-accepted-class of
   per-word pin floors IS min-over-class of `C` itself, reflexively;
   the enemy of the class minimum is not a designed word but the orbit
   word of `G*(N)` itself (at level `N` the least representative of a
   class is an odd integer whose word is its own orbit word — greedy
   low-chasing is bit-freezing the seed; measured frontier lineage at
   `V = 4, F = 5`: 239, 495, 2287, 4591, 84975, 192751, refining
   cylinder-wise, `2287 ≡ 239 (mod 2^{11})`). And the constraint
   system itself is congruence-free: dip-freeness is the archimedean
   carry floor `C_k > V·2^k − 3^{O_k}`, the interior window condition
   is identically `3d' − 2g > V` — a depth floor keyed to the gap with
   NO ceiling — so the admissible next-depth window at fixed `F` is
   unbounded above, and no single-hop or per-window exclusion of low
   pin visits is possible even in principle: the mechanism this face
   demands is multi-hop phase rigidity on a class STRICTLY CONTAINING
   the H1-window class of the pin route's posed gap
   ([[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/_index|pin_deficit_ledger]],
   the single-branch exit problem). Sustainability forces nothing
   about the deficit per-word — both deficit extremes are
   sustained-compatible, and the flat family `(1^{d_V}0)^∞` is
   alignment-rejected at `F = r_V` by the strict `p* > ld` inequality.

Calibration inherited verbatim from the SUST lead: every enumerated or
sampled seed terminates, so finiteness on searched domains is a
triviality — the machine faces measure shape only and are no evidence
for (S).

## The two conversion candidates (folded, with corrected constants)

**Candidate A (depth above gauge; exact, stalls alone).** For every
orbit time, `n ≥ x_k/Δ_n(k)` — algebra from
`(3^O n + C)/(3^O + C) ≤ n ⟺ n ≥ 1` with `C ≥ 0` — and at anchors
`n ≥ (2^d m − 1)/Δ`: the seed pays exactly for depth above gauge. This
is the counting face's conversion bridge (congruence-forced mantissa
growth → seed floor), and it stalls alone: inside the relaxation wall,
the flat family's stall exponent is a constant (`≈ 27` bits on w\*).
Machine face: 1,005,000 time checks and 428,400 anchor-form checks
green (odd `n < 10^4`, 200 steps); the no-carry gauge mutation fails
immediately. The `+1` enters through the gauge's carry and
`x + 1 = 2^d m`.

**Candidate B (the e.p. prefix floor; corrected constants only).** For
eventually periodic `w` with `ν(w) ∉ Z_{≥0}` and
`c(w) =` (digit preperiod) + (digit period) of `ν(w)`'s binary tail:
`R_K ≥ 2^{K − c(w)}` — two lines from L601's dictionary. This retires
every periodic counter-configuration and localizes the enemy class of
`G_V` to non-e.p. words; it is sign-consuming through `ν(w) ∉ Z_{≥0}`
(on the twin, `ν = +5` and the floor fails). **Correction of record:**
the order-only instantiation `c = ord_den(2)` is FALSE — smallest
counterexample `ν = −5` (preperiod 3, period 1, `c = 4` not `1`, and
`−5 mod 8 = 3 < 2^{3−1}`); the corrected exact constants for the flat
words `d = 2..8` are `c = 4, 14, 26, 184, 32, 1938, 1450`
(`evidence/candidate_b_probe.py`: defined-c lemma zero violations, `K`
through 7772; the order-only column violates at `d = 2`; `c − 1` also
passes on this table — the defined `c` is proved sufficient, not
tight). Any consumer quotes the defined-`c` form only.

## The counting face (the census surrogate and the growth signal)

The obstruction-(a) verdict routes all effort here. The outer
predicate `ACCEPT(C; N, V, F)` (read off the cylinder tree, carry
inverses `2^{−l} mod 3^k` building the branching — the `+1` site) with
the candidate proof that it OVER-counts (the safe direction): the
census minimum at level `N` is a certified lower bound on every
realizer of a V-sustainable pd-interval covering `[F, N]`, with no
equidistribution input. Machine faces, bounded legs re-run by
`evidence/main.py` (exit-determining), scale legs recorded from the
detached run: three semantics agree exhaustively at `N = 16` (32,768
words, residue bijection exact); direct and tree enumerators agree
through the complete `N = 28` census (counts 19,571,160 / 7,869,072 /
2,761,126 / 771,495 at `V = 1/2/4/8`; min `C = 27/27/27/703`); the
ordered scan of odd `C < 2^20` shows the exact minima GROW —
`N = 120`: 16,063 / 35,655 / 270,271 / 288,615; `N = 200`: 312,603 /
837,799 at `V = 1, 2` (`V = 4, 8` exceeded the scan: min `≥ 2^20`) —
the counting face's first empirical growth signal; the true-cover
search at `N = 16`, `n < 2^18` found 10,009 / 3,856 / 693 / 62
realizers with ZERO outer-property violations. Mutation honesty: the
census FEELS the carry (the gauge-no-carry mutation changes every
count; the ledger coefficient-2 mutation changes counts at `V ≥ 2`);
the inverse-only mutation `3^{−O} → 5^{−O}` leaves counts unchanged BY
CONSTRUCTION (it permutes residues and changes collisions only) and is
not an honest control. Honest separations, said loudly: count
depletion is NOT a least-element floor (the growth signal is data, not
mechanism), and the aggregation-vs-counting split is one problem in
coset coordinates — the exact residual of the analytic face is the
least positive representative of `−C_K·3^{−O_K} (mod 2^K)` minimized
over the class, the coset-minimum vocabulary of L596. Adjacency stated
(non-overlap): L612/L613 are orbit-side hop and pair censuses on
anchors consuming L580(b)'s bridge; this census is seed-side ACCEPT
counting on the cylinder tree — different object, no shared display.

**The selection price (the cover-start allowance F, measured and then
closed by an exact threshold).** Exhaustive exact tables over every
integer level `N = 16..28` at every `F` (268,402,688 class-level nodes;
independently re-validated against both corpus source semantics on all
32,768 odd residues at `N = 16` — 2,097,152 comparisons, zero
disagreements; extended to `N = 32`, 4,294,934,528 nodes, all overlap
cells byte-identical): at every tested level the first nonempty
allowance is CONSTANT in `N` — `F_min(V) = 3, 4, 5, 7` at
`V = 1, 2, 4, 8` — and a self-contained candidate argument
(`evidence/threshold_lemma.md`) gives the exact all-`N` nonemptiness
threshold `r_V = min{r ≥ 2 : 2·3^{r−1} − 2^{r−1} > V·2^r}`, necessity
from the all-ones-prefix gauge ceiling before the last V-dip,
sufficiency by the constructive word `1^{r_V−1}0 1^{N−r_V}` — checked
adversarially on every odd class at `N = 2..13`, every `V = 1..64`,
every `F` (6,264,870 predicate evaluations, zero failures; weakening
the strict inequality fires at `V = 1`). Consequence, stated as the
honest redirect: mere NONEMPTINESS has a constant explicit selection
price, so it cannot supply an ordered-residue floor — while the least
accepted residue keeps growing in the deepened box (at `F` fixed just
above threshold, `N = 16 → 32`: `V = 4`: 239 → 2287; `V = 8`:
959 → 6591; counts strictly increase, so depletion and least-element
growth stay cleanly separated). The ordered-residue problem therefore
lives at FIXED `F = r_V`: control the least numerical representative
there (or prove a realizability transfer from the outer surrogate to
true orbits). The gauge-no-carry mutation changes every `V`-row of the
table (the census feels the carry at every allowance); the
coefficient-2 ledger mutation fires on every `V ≥ 2` row at the smaller
populated allowances and can have slack at `F ≥ 14` — the two controls
separate the two load-bearing mechanisms without overclaiming
per-cell sensitivity.

## The frontier re-assessed (inertness, the dichotomy, and the loss column)

**Windows are inert at the minimum — and, where tested, everywhere.**
With `DIP(r)` = no V-dip in `(F, N]` and `ALIGN(r)` = a G-candidate pd
anchor starting in `(ld, F]` (or the truncated-run repair), the full
predicate satisfies `ACCEPT ≡ DIP ∧ ALIGN` exactly on all 32,768 odd
classes at `(V, F, N) = (4, 5, 16)` and on ALL odd classes at
`N = 20, 24` for `V ∈ {1, 2}` (exhaustive: accepted counts 13,624 and
171,442 at `V = 1`, 4,485 and 55,834 at `V = 2`, identical under both
predicates, minima 27 and 71 identical; the ledger-coefficient mutation
changes 59/789/64 decisions, so the window test is live, not omitted);
at `(8, 7, 16)` exactly 3 of 32,768 classes are window-decided, none
near the minimum, and the rejection census strictly below the minimum
carries zero window rows through `N = 64`. The problem of the
fixed-`F` ordered residue is therefore a DIP-SURVIVAL frontier with an
O(1) alignment overlay — one inequality family
`3^{O_k} + C_k > V·2^k` against the orbit itself — and any thinning
attempt expressed in window scores is measured against this inertness
face first.

**The dichotomy, in honest coordinates.** Dips are monotone (a V-dip
at `k_0 > F` rejects `r` at every `N ≥ k_0`), and dip-freeness past `F`
forever forces `x_k(r) > V` for all `k > F` (`Δ_k = x_k − (r−1)P_k`
with `P_k > 0`), so for `V ≥ 2` the orbit never reaches the `{1, 2}`
tail: **`G*(N)` bounded along a subsequence forces a non-terminating
odd integer**, and rateless growth is equivalent to "no odd integer is
dip-free past `F` forever" — the fixed-`F` class minimum IS (S)
anchored at `F`, in coset coordinates. Growth on searched domains
follows from pointwise termination with no rate (the recorded
calibration), and any PROOF of growth is termination-strength on the
sustained class. Enemy taxonomy narrowing the climber cell: eventually
periodic words with `ν(w) ∉ Z_{≥0}` carry the defined-`c` floor
`R_K ≥ 2^{K−c(w)}` and rigid gap-1 cells carry per-word exponential
certificate chains — both uniform-floor sub-classes with measured bite
at the minimum ZERO (the frontier words are neither) — so the class-min
enemy is fenced into the non-e.p., non-rigid climber cell: the
record-climbing integers. A band-dweller branch closes conditionally:
accepted `r` with gauge `Δ_k ≤ W` throughout `(F, N]` and
`N − F > W(1 + r)` has a repeated orbit value, hence a nontrivial cycle
below `W(1 + r)` with all values `> V` — impossible below the verified
cycle radius (consumed as a fence); the closure is quantitatively
vacuous at reachable scale (the bound is negative at every measured
minimum) and is sign-consuming exactly through the cycle exclusion
(under `3x − 1` the attractor `{5, 7, 10}` band-dwells forever at
`V ≤ 4` — machine-checked — while under `3x + 1` the attractor `{1, 2}`
sits below every `V ≥ 2` and forces the dip).

**The loss column (is the outer census the right instrument?).** The
outer ACCEPT minimum under-prices the least TRUE-orbit realizer, and at
`V = 8` the loss GROWS: `LOSS := true/outer` runs `≈ 196` at `N = 16`
(187,839 / 959), `583103/1471 ≈ 396` at `N = 20`, and
`851391/1471 ≈ 579` at `N = 24` (ascending scans certified complete
below `2^{20}`, no orbit-cap unknowns), while at `V = 4` the loss falls
to `4591/495 ≈ 9.3` and freezes (true minimum 4,591 stable through
`N = 24`) — no uniform monotone law, and the depth-shift echo (true
minimum at one level equal to the outer minimum at a deeper level) does
not replicate across `V`. Transfer-as-tightness is dead;
transfer-as-existence survived where probed (the outer minimum class
959 first realizes at lift `t = 741`, seed 48,563,135; no accepted
class without a realizer found). Measure arguments cannot produce the
lift (the a.e.-only fence, and integers are Haar-null in `Z_2`); if
`LOSS(·, 8)` diverges, the census growth signal is a strict
under-estimate of the mechanism's real strength.

## What would sharpen this

An adversarial walk of the fixed-t candidate proof and of the
relaxation wall's flat construction (each one page, elementary); the
`t = 2` closed-form parametrization through the Lemma 6.1 mechanism as
a sharper base; an adversarial walk of the nonemptiness-threshold
candidate argument (`evidence/threshold_lemma.md`, one page); and the
ordered-residue MECHANISM at fixed `F = r_V`, in its re-assessed form:
the dip-survival frontier's growth (windows inert; entropy at zero
headroom; the pin telescope reflexive — the mechanism must be
multi-hop phase rigidity on a class strictly containing the pin
route's posed gap, so whoever closes either closes at the shared
core); the inertness replay at higher `(N, V)` cells with a hunt for a
window-decided minimum (finding one kills the reduction); and the loss
columns `LOSS(N, 8)` beyond `N = 24` — divergence would mean the outer
census forfeits the mechanism's real strength.

## Assessment

**What the lead offers.** A growing `G_V`
would finitize (S) with an explicit `F(B)` — this is a real instrument
design on the counting face, with the fixed-t rung candidate-proved and
an exhaustive machine face. The two named obstructions (t growing
linearly on sustainable intervals; the factor-vs-prefix bridge) are the
lead's honest open content, and each is the size of a claim. Composes
with the relaxation-wall verdict (every size-aggregation floor caps at
`d_V` bits — the counting face must supply `G_V`, not a size floor).
