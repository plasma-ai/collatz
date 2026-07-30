---
name: spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer
desc: |
  Open route (tier-0 lead material): the center gate reduced to
  per-rung arc repulsion by an exact zero-loss descent equivalence —
  rung-k anchored windowed coset minima equal rung-(k-1) minima of the
  semiconvergent-error coset on an explicit arc, no discrete log — with
  three per-rung mechanism candidates (monomial-window floor, ESS
  rung-finiteness, two-log anchored base floor) feeding the
  rung-transfer induction toward (RES) on h2_cap_div. Probes
  pre-registered, not yet run.
tags: []
sources: []
status: open
created: 2026-07-30T04:05:00Z
updated: 2026-07-30T04:05:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/center_gate_descent_transfer

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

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
   check: the congruence chain holds at every offset t ∈ [0,8) at all
   seven computable consecutive spine pairs (5,3)→(8,5) through
   (84,53)→(149,94), both landings, with four mutation controls
   breaking as required and a six-decimal normalized-minima invariance
   exhibit at (27,17)→(19,12). Fence carried with it: descent to ONE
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
   principal-collapse pin rather than merely respecting it. What it
   does not give: the mid-range (position-aware) regime and the
   germ-side dock — named gaps below.
3. **Mechanism B — rung-finiteness by coefficient-uniform S-unit
   finiteness (posed lemma with proof skeleton; verification docket
   owed).** An anchored smallness event at rung k (0 < y ≤ C in the
   transported coset, window 3^b·2^i ∈ [D_k/2^w, 2^w·D_k]) unfolds
   exactly into a five-monomial vanishing S-unit combination with
   coefficients bounded by (C, w) in the rank-2 group ⟨2,3⟩;
   Evertse–Schlickewei–Schmidt (Ann. of Math. 155 (2002)) bounds
   nondegenerate solutions uniformly over coefficients and rungs;
   distinct rungs give distinct solutions; vanishing proper subsums die
   elementarily at large k (A_k − A_{k−1} ≥ A_{k−2} → ∞, gcd(D,6) = 1).
   Posed conclusion: for every (C,w), only finitely many rungs admit an
   anchored smallness event. Ineffective in which rungs (ESS) —
   soundness of the in-reductio use is exactly what independent
   verification must decide; effective in the per-tuple count.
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

**Gaps, named with owners.** (i) The uniform-cap forcing joint — what
the escaping germ forces about window budgets per rung — is the
captain's rung-transfer program interface (the door's way-in (e); the
front composes, never duplicates). (ii) The mid-range position-aware
regime between the monomial floor's window and the two-log floor's
anchor is open mathematics — any unbounded rate suffices; owner: this
route's next survey pass. (iii) The verification docket on mechanism B's
unfolding and degeneracy enumeration, and on the in-reductio use of
ineffective finiteness; owner: the front's verify pool at adoption.
(iv) The dock's two-clock alignment (pd clock vs tame clock) — the
door's bar clause 3; owner: the dock poser with the captain's program.

**First probes (pre-registered, not yet run; the route's evidence legs
land here when they run).** (P-descent) Nine computable spine rungs
through (149,94), both signs, T ∈ {16, 64, 256}: the displayed descent
identities at scale; arc-vs-family normalized minima agreement within
2^T/(D·D′); arc minima against the Poisson null and the recorded
windowed table; the depth-budget law. Identity controls: t = 0 cells
reproduce the recorded nine-rung anchor minima; self-welding steps show
closure 1. Mutation controls: displayed-form breakers, random-arc
position teeth, loss-factor removal must overpredict. (P-floor) The
monomial-window floor identity with mutations at rungs (19,12),
(65,41), (84,53), plus the dock death test (docked carry classes
against the polylog census, shuffled-word and twin-map controls,
decision rule pre-committed). (P-finiteness) The nine-rung enumeration
of all anchored smallness events at (C,w) = (10³, 10), degeneracy
classified by exact subsum tests, with the mutation control at random
odd conductors of matched size and both-signs symmetry check.

**What landing buys.** The center gate stops being a family of unposed
window statements at every rung and becomes: one finite factoring-free
base computation plus one per-rung arc-repulsion statement — the exact
shape the rung-transfer induction consumes, with the (RES) crossing
localized to the dock. A kill at any probe is equally the product: each
probe carries a pre-committed death reading.
