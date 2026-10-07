---
name: research/spine_potential/g1_tower_kill_l527/routes/envelope_adaptive_reach
desc: |
  Route, tier 0: the adaptive-envelope reach predicate A4 -- an
  envelope sitting liminf -infinity below 2^K at complexity index
  p_w(K) forces non-realization of aperiodic w (nu(w) not in
  Z>=0), discharging TIF* on every DIV*-and-H1 member covered.
  Unifies the four filed collision kill instances; residual = the
  {exp-or-worse envelope} x {at-or-above-firing complexity}
  quadrant. Posed: the six-line proof and per-family analytic
  bounds; an exact classifier validates the 3-vs-1 split.
tags: []
sources: []
status: open
created: 2026-07-31T00:30:00Z
updated: 2026-10-07T21:17:57Z
---

# research/spine_potential/g1_tower_kill_l527/routes/envelope_adaptive_reach

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Route, tier 0 (author-recorded).** Conventions as on
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (tier 0, read live):
`ν(w)` the 2-adic seed, `DIV*(w) :≡ P_N(1+S_N) → ∞`, `x_N = P_N(M + S_N)`
the orbit value of a realizer `M`, and the sandwich
`P_N(1+S_N) ≤ x_N ≤ M·P_N(1+S_N)` for `M ≥ 1`.

## The predicate

> **A4 (candidate).** For an aperiodic binary word `w`, write
> `E*_w(n) = max_{N ≤ n} P_N(1+S_N)` (the adaptive envelope). If
>
> `liminf_K ( log₂ E*_w(p_w(K)) − K ) = −∞`
>
> then no `M ∈ Z_{≥1}` realizes `w`; hence `ν(w) ∉ Z_{≥0}`, and TIF*'s
> obligation ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]:
> `L527 ⟺ TIF*`) is discharged for `w`.

**Mechanism (the six-line shape, posed as this route's sub-problem).**
Sufficiency is the collision pinch: length-`K` factors of `w` occurring
before the escape clock pin orbit values into one dyadic window
(`2^K | x_j − x_i` with `|x_j − x_i|` capped by the envelope through the
sandwich — the product formula on `x_j − x_i` is where the carry-built
`S_N` enters); when the envelope at complexity index `p_w(K)` sits
`−∞`-deep below `2^K` along a subsequence, the pigeonhole forces a
collision, and distinctness of divergent-orbit values
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i), tier 1)
kills the realizer; the word-to-residue rigidity is
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (tier 0).
Necessity direction: for a realized word the sandwich makes the envelope
track `x_N` within the factor `M`, so the predicate is the EXACT
positional reach boundary of the collision mechanism — not one more
sufficient condition.

**What it unifies.** The four filed kill instances are its cases: the
sub-`κ` stratum kill
([[research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/_index|sub_kappa_stratum_kill]],
universal envelope `U_0·2^{αn}`), the W★ kill (polynomial envelope), and
the greedy `c`-family and `θ`-bracket kills (corner instances, via the
dictionary below). The filed complement witness is L614's saturation
word: height reaching the complexity index only at `2^{Θ(K²)}` — the
predicate correctly refuses it. The residual after A4 is ONE quadrant —
{exp-or-worse envelope} × {at-or-above-firing complexity} — the
post-floor residual that the demand-law flank of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
(folded there from `height_complexity_collision`) aims at. That flank
withdrew its categorical residual fence: its corrected cap law only
localizes firing to finitely many `K` under memberwise exponential
hypotheses, so the quadrant is a shared aim, not a proved boundary.

## The two-clock dictionary (rides this route; anchor ↔ raw translator)

Every lane-4 transport of a criticality leg between the anchor clock and
the raw letter clock silently assumes this translator; it is stated here
once, exactly: `H_N = N_raw + d_N − d_0` and
`C_tape(N_raw) = 2^{d_0}·C_N + 3^{D_N} − 2^{N_raw}`, hence
`ν(w) = 2^{d_0}·m_* − 1` exactly in `Z_2`, so `ν(w) ∈ Z_{≥0}` iff
`m_* ∈ Z_{>0}` (odd-anchor opening; the initial-even fence is L577's).
Consumers translating collision statements between the two clocks cite
this display rather than re-deriving it.

## Classifier evidence (exact, finite; inlined)

An exact-integer classifier for the predicate's finite shadow —
`min_{1≤K≤512}(⌊log₂ E*_w(p_prefix(K))⌋ − K)` with `p_prefix` the
finite-prefix factor count (suffix automaton) and the envelope computed
by the exact identity `P_N(1+S_N) = (3^{O_N}+C_N)/2^N` — separates the
four named words as the predicate demands. Terminal `K = 512` margins at
a 200,000-letter prefix: near-critical greedy `−485`, W★ `−488`,
`θ = 1/4` bracket `−499`, L614 saturation `+37402`; the three negative
margins decrease along every dyadic checkpoint from `K = 16`, and the
split is stable across 30,000/60,000/120,000/200,000-letter prefixes
(W★'s count at 200,000 letters reaches the independently filed
250,000-prefix value `p(512) = 8005`). Runs are reproduction-checked
(byte-identical duplicate runs) with two mutation gates (aperiodicity
certificate dropped → classifier explicitly silent; one-letter W★
mutation → rejected by the exact generator). Scope, loud:
`p_prefix(K) ≤ p_w(K)`, so finite margins prove NO infinite liminf; the
classifier validates conventions and the three-versus-one separation,
nothing more.

## Posed sub-problem (what a sustained attack takes up)

1. Write the six-line proof of A4 (collision + necessity, exactly the
   mechanism above) at full rigor — every ingredient is held: L260(T1)
   tier 0 (kernel-held), L29(i) tier 1, finitary pigeonhole. This leg is
   KERNEL-FRIENDLY end to end.
2. Prove the analytic envelope/complexity bounds that feed the four
   instances (the W★ argument with letters; the greedy/bracket corner
   bounds via the dictionary), converting each filed instance into a
   corollary of A4.
3. Then attack the residual quadrant as its own object — the L528
   post-floor flank aims at the same quadrant, so one instrument
   addresses both shells' remainder.

## Lens

Sign-site: the `+1` enters at the collision pinch (the product formula
on `x_j − x_i`) and through the carry-built `S_N` in the envelope
identity. Ghost (L34, tier 1): the predicate consumes integer-valuedness
and pairwise distinctness of realized orbit values — the constant-stride
ghost has no integer values at the collision address; the classifier
legs are ghost-admitting classification ammunition BY DESIGN, tagged as
such. Twin: the conclusion is aperiodic-word non-realization,
divergence-only — the twin-transportability pre-kill does not fire (no
twin divergence countermodel); the exemption is honest and stated.

## What would sharpen this

(i) The six-line proof (sub-problem 1) — the route's whole first rung.
(ii) The infinite-word growth bounds per family (sub-problem 2).
(iii) Any instrument reaching into the residual quadrant — that is the
open frontier this route deliberately does not claim.

## Assessment

A4 is the right unifier for the collision mechanism's filed kill
instances, and its residual quadrant ({exp-or-worse envelope} ×
{at-or-above-firing complexity}) is a sharper statement of where
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|the fence]]
stops than any prior form. The posed six-line proof and the four
analytic bounds are claim-sized separable sub-problems; they rank
behind the lift-bit program's fragments, not ahead of them.
