---
name: spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer
desc: |
  Open route (tier-0 lead material): the center gate reduced to
  per-rung arc repulsion by an exact zero-loss descent equivalence (no
  discrete log), with three mechanism candidates feeding the
  rung-transfer induction toward (RES) on h2_cap_div. All three probes
  run: the descent law survives on its admissible domain, the floor
  survives with its D2 dock dead as posed, and rung-finiteness survives
  with a rank-8 candidate criterion awaiting independent audit; the
  open joints are the forcing side.
tags: []
sources: []
status: open
created: 2026-07-30T04:05:00Z
updated: 2026-07-30T06:03:36Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer/evidence/_index|evidence/]]: Machine evidence for the route's three pre-registered probes: the
admissible-window descent-law leg (identities, mutation and position
teeth on every guard-satisfying cell), the monomial-window floor leg
with its D2 dock-death audit (the dock's carry classes saturate — dead
as posed), and the exhaustive anchored-smallness enumeration with exact
degeneracy classification (zero events at every rung past (19,12)).

***

**Status: open. Tier-0 lead material throughout — posed statements and
recorded exact checks, no claim of record. One route, three mechanism
candidates: they pose the same per-rung object and are recorded together
so the sharpest survivor absorbs the rest.**

**The reduction this route rides.** The center gate — windowed
⟨2⟩-coset minima at the
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] S-unit rung
conductors, in the fixed-realizer-at-unbounded-precision shape the
[[g2_divergence/div/L581_supercritical_count_escape/doors/h2_cap_div/_index|h2_cap_div]]
door's (RES) obligation demands — reduces by an exact one-step descent
to a per-rung statement at one explicit arc per rung:

1. **The zero-loss descent equivalence (the route's spine; posed, with
   an exact finite check recorded).** For the transported coset at rung
   k with anchored window [0,T): the descent integer
   S_t = (y_t·D_{k−1} − 2^t)/e_k is a nonzero integer, and multiplying
   by the semiconvergent error e′_k — never inverting it — and
   converting the 3-power by the receiving rung's own S-unit relation
   3^{K_{k−1}} ≡ 2^{A_{k−1}} (mod e_{k−1}) yields
   e′_k·S_t ≡ −2^{t−A_{k−1}} (mod D_{k−1}): the normalized unordered
   windowed minimum is a one-rung invariant, both directions, additive
   fuzz 2^T/(D_k·D_{k−1}). Rung-k anchored repulsion at threshold v IS
   rung-(k−1) repulsion of the coset −(e′_k)^{−1}⟨2⟩ on the explicit
   arc −A_{k−1}+[0,T), at threshold v. No discrete log is taken
   anywhere — the transport dlog re-anchoring and its closure
   obligation dissolve; steps with e′_k = ±e_{k−2} are self-welds
   (family → family with zero twist), which is exactly why
   [[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|ladder_step_closure]]'s
   computed closure quantity is literally 1 at (149,94). Recorded exact
   checks: the congruence chain holds at every offset t ∈ [0,8) at all
   seven computable consecutive spine pairs (5,3)→(8,5) through
   (84,53)→(149,94), both landings, with four mutation controls
   breaking as required and a six-decimal normalized-minima invariance
   exhibit at (27,17)→(19,12); and at scale (both signs, the 3-index
   split carried at (149,94)) the law passes at every offset for
   T ∈ {16,64,256} with the depth-budget law exact at T = 2^16 and the
   loss-model mutation convicted, while an independent implementation
   of the transport convention reproduces the recorded 18/18 windowed
   table including the tight 549 row. **The admissibility guard is part
   of the statement:** the arc-position content is carried by the
   tolerance 3^b·2^T/(D_k·D_{k−1}), which is vacuous unless
   2^T < D_{k−1} — on the unguarded grid the position teeth cannot bite
   at 16 large-T cells, and that unguarded instantiation is dead as
   posed. On the guarded domain (46 admissible cells, T ∈ {4..64}) the
   law survives whole with zero failures and a random-arc escape in
   every cell (position-aware, never vacuous); the arc minima show no
   one-sided planted-smallness signal against the Poisson null. Posed
   next increment: mint the descent equivalence as a claim-grade lemma
   ON THE GUARDED FORM, with the admissible-window leg in `evidence/` as
   its evidence seed. Fence carried with it: descent to ONE
   fixed base rung is dead exactly — the per-step loss
   3^{c_{i−1}}·|e′_i| (computed spine table, 1.58 to 77.56 bits per
   step) lets a Poisson-scale smallness event survive at most one
   family-landing step past (8,5); two-rung locality is all there is,
   and it is enough.
2. **Mechanism A — the monomial-window floor (posed lemma, unconditional;
   an exact instance recorded).** Every member of ±3^b(D_{k−1})^{−1}⟨2⟩
   mod D_k with monomial window 3^b·2^i ≤ D_k/2 is ≥ D_k/(2·D_{k−1}),
   from the ladder's own gcd structure (gcd(D_{k−1},6) = 1 kills the
   m = 0 case); floor bits ≥ A_{k−2} − O(log q′), unbounded along the
   ladder, no hypothesis on the continued fraction of log2 3. Exact
   instance at rung (19,12): windowed minimum 361 against unwindowed
   collapse to 1 and floor 26 — the floor explains the recorded
   principal-collapse pin rather than merely respecting it. Recorded
   exact check: at (19,12), (65,41), (84,53), both signs, labels
   u ∈ {D_{k−1}, |e′_k|}, every representative satisfies the stronger
   per-cell form z·|u| ≥ D_k − 3^b·2^i, with the smooth-label mutation
   exhibiting m = 0 exactly and the twin 17-cycle inhabiting its family
   at c_w = 139m — the floor stands, mint-ready. **The D2 dock is dead
   as posed:** docked carry classes at the (W, bounded-depth horizon,
   folded monomial address) granularity fill ALL 7,153 classes of the
   (19,12) conductor over the full odd-seed census below 2^22
   (2,799,430 deduped events, 1,675,895 reduced configurations against
   the declared polylog census 169), match the shuffled-word control
   (exact sample TV 85450/1000000 ≤ 1/5), and saturate the twin map
   identically — the compression carries no information
   (word-statistics-saturated and twin-blind). Any replacement dock
   must condition on data strictly stronger than that state AND price
   the identical twin saturation — a sign-sensitive state, per the
   sign-site. What the floor does not give: the mid-range
   (position-aware) regime and the germ-side dock — named gaps below.
3. **Mechanism B — rung-finiteness by coefficient-uniform S-unit
   finiteness (candidate criterion with a written proof argument;
   independent audit owed).** An anchored smallness event at rung k
   (0 < y ≤ C in the transported coset, window
   3^b·2^i ∈ [D_k/2^w, 2^w·D_k]) unfolds exactly into a five-monomial
   vanishing S-unit combination with coefficients bounded by (C, w);
   after normalization the safe ambient group is ⟨2,3⟩⁴ of rank 8 (the
   rank-2 reading is false — the repair changes only the numerical
   solution count, exp(24¹²·9) via Evertse–Schlickewei–Schmidt, Ann. of
   Math. 155 (2002), Thm 1.1), one solution encodes at most one rung
   (2-/3-adic valuations on the fourth coordinate), and every
   degenerate identity contains a vanishing two-term subsum (the
   complement of a vanishing proper subsum also vanishes), so ten
   unordered pairs exhaust degeneracy — each pair eventually impossible
   by nonzero conductors, D_k∤y-type divisibilities, divergent exponent
   gaps, or prime-adic valuation; t = 0 forces D_{k−1} = 1 (a finite
   initial exception). The needed conductor asymptotics (D_k → ∞,
   D_{k−1}/D_k → 0, divergent gaps) hold on every cofinal increasing
   subsequence of expanded principal/intermediate convergents from the
   Farey-interval bound plus the held effective irrationality measure
   [[g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1 per
   the ledger) alone.
   Candidate conclusion (general form): any integer-pair ladder with
   divergent exponents and exponent gaps, D_k → ∞, and
   D_{k−1}/D_k = O(1) admits anchored (C,w) events at only finitely
   many rungs. The ineffectivity worry dissolves at quantifier level —
   only finiteness is consumed, no cutoff extracted, so the in-reductio
   use is sound as written. Exhaustive finite check at (C,w) = (10³,10):
   34,183 events all at (5,3)/(8,5)/(19,12), ZERO at every rung from
   (27,17) through (149,94) and six further rungs through (1054,665);
   no coefficient tuple recurs across all nontrivial rungs; the (19,12)
   principal small element's thirteen y = 1 hits all fail the window
   clause. Named remaining dependency: the route's infinite spine is
   not yet pinned as a cofinal expanded-convergent subsequence (or the
   three growth hypotheses verified directly on the intended domain) —
   the earliest unresolved formal joint in the route application.
4. **Mechanism C — the two-log anchored base floor (theorem-level
   source; the base-case feed).** Bugeaud–Laurent (1996), Cor. 1, at
   (p; α1, α2) = (3; 2, m): ν_3(m·2^s ∓ 1) ≤ 49.44·B²·log 3·max{log m,
   log 3}, with the log B sharpening of Chim (J. Number Theory 266
   (2025)) — a pointwise repulsion-direction floor at anchored windows,
   covering the f = 1 stratum of L557's factored representatives
   verbatim (L557 tier 1 per the ledger), reaching exp(cn/log S) past
   the Korobov equidistribution ceiling; one fresh two-term S-unit per
   rung through the step identity, so composition pays two-log prices
   per rung, never n-log per reset. The isolated remainder: the Λ = 0
   branch lands in
   [[g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]'s
   dead terrain (tier 0 per the ledger); the band-wide many-term branch
   is the (RES) obligation restated as a p-adic many-log problem whose
   missing ingredient is a constant polynomial in the reset count.
5. **The dock (the germ side; the induction's consumer).** The per-rung
   arc statement composes up the ladder by the step identity (carried
   by ladder_step_closure) toward the (RES) contradiction on
   h2_cap_div: least representatives of the orbit-forced nested
   cylinders driven to infinity against the H2 depth cap, meeting the
   bar through [[g2_divergence/div/L581_supercritical_count_escape/_index|L581]]
   (tier 0 per the ledger). The fixed-realizer crossing (the door's bar,
   clause 2) lives here: the cut family of windows is the one the fixed
   escaping integer itself forces, which no finite prefix determines —
   the value-side consumption the wall demands (L34's ghost carries no
   mantissa stream; the twin mirror is the negated coset, and the
   forcing's sign asymmetry lives upstream of the sign-symmetric
   equation level).

**Gaps, named with owners — the route's open content is now the forcing
side.** (i) The uniform-cap forcing joint (α) — what the escaping germ
forces about anchored events and window budgets per rung — is the
captain's rung-transfer program interface (the door's way-in (e); the
front composes, never duplicates); this is where the sign-site lives:
the equation level is sign-symmetric, and the ghost, carrying no
conductor/coset event stream, must be excluded here, never by mechanism
B. (ii) The window-budget joint (β) and the mid-range position-aware
regime between the monomial floor's window and the two-log floor's
anchor — any unbounded rate suffices; owner: this route's next survey
pass. (iii) The independent audit of mechanism B's candidate criterion
(rank-8 normalization, ten-pair degeneracy table, L328-only
asymptotics) and the infinite-spine pin it consumes; owner: the front's
verify pool at adoption. (iv) The dock's two-clock alignment (pd clock
vs tame clock) — the door's bar clause 3; owner: the dock poser with
the captain's program. (v) The replacement for the dead D2 dock — a
sign-sensitive state strictly stronger than (W, depth horizon, folded
monomial address), priced against the twin saturation; owner: this
route's next survey pass, after (α)/(β) sharpen what the dock must
carry.

**Probes (all three run; outcomes folded into the mechanism blocks
above, decisive legs in `evidence/`, bare run exit 0).** (P-descent)
survived on the admissible domain with the guard 2^T < D_{k−1} adopted
into the statement; the unguarded large-T instantiation is dead as
posed (vacuous tolerance — position teeth cannot bite there); the
recorded windowed table independently reproduced 18/18. (P-floor)
survived (stronger per-cell form z·|u| ≥ D_k − 3^b·2^i); its D2 dock
died as posed on the pre-committed decision rule — census and the
replacement-dock condition recorded in the mechanism-A block and gap
(v). (P-finiteness) survived exhaustively (zero events past (19,12)
through (1054,665); the known small element excluded by the window
clause exactly as required), and its deepening produced the mechanism-B
candidate criterion now awaiting the gap-(iii) audit.

**What landing buys.** The center gate stops being a family of unposed
window statements at every rung and becomes: one finite factoring-free
base computation plus one per-rung arc-repulsion statement — the exact
shape the rung-transfer induction consumes, with the (RES) crossing
localized to the dock. A kill at any probe is equally the product: each
probe carries a pre-committed death reading.
