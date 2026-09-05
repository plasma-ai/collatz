---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/corner_complexity_slope_kill
desc: |
  Open route (lead): the corner complexity-slope kill. Candidate
  statement: every infinite corner word with liminf p_w(K)/K below
  3/log2(9/8) = 17.6548 has no divergent positive-integer realizer at
  any seed — the firing condition composed with Theorem H's R-side
  height law, with a fully effective exclusion index (seed budget
  2^64 gives K = 74, exact integer comparison). Kills every Sturmian
  and low-linear-complexity reset stream; the shared-risk link is the
  firing-condition card.
tags: []
sources: []
status: open
created: 2026-07-31T23:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/corner_complexity_slope_kill

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/corner_complexity_slope_kill/evidence/_index|evidence/]]: Exact-arithmetic verification suite for the corner complexity-slope
kill: the shift display, the in-block peak bound (9X_k+5)/4, the
envelope law along a realized T-orbit chain, the effective
exclusion-index table (budgets 2^16/2^32/2^64/2^128 give
K = 21/39/74/145), Fibonacci-reset complexity p_w(K) = K+1, and the
periodic sign-contradiction. main.py re-runs the suite and asserts
the decisive markers; exit 0 is the pass.

***

**Status: open.** Lead language throughout — author-recorded candidate
serving the live map
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill]]
at its entry 4 (the post-FLOOR face), on the corner grammar of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]]
(Theorem H — the seed series read in both completions — is the
carrying frame; this page never edits that route).

**Candidate statement.** Let w be an infinite corner word (blocks
`110(10)^{r_k}`, any reset stream, any reset bound B including
unbounded), realized by a positive integer with a divergent (hence
corner-confined, pairwise-distinct-valued) T-orbit, seed z_0 at the
first return, carry limit `S_∞(w) = Σ_j (8/9)^j (4/3)^{R_j} < ∞` (the
R-evaluation of Theorem H's seed series). Then for every K ≥ 2, with
α = log2(9/8):

    p_w(K) ≥ (3/α) · ( K − log2( z_0 + S_∞(w) ) − 1.585 ).

**Contrapositive kill (the tail law).** Any corner word with
`liminf_K ( p_w(K) − (3/α) K ) = −∞` — in particular every corner word
with `liminf p_w(K)/K < 3/α = 17.6548…` — has no divergent
positive-integer realizer at any seed. This covers every corner word
whose reset stream is Sturmian (the Fibonacci-reset corner word has
p_w(K) = K + 1 exactly, machine-checked), every linearly-recurrent or
automatic reset stream with parity-complexity constant below 3/α, at
every reset bound — the first aperiodic-class corner exclusions beyond
the eventually periodic slate, roughly a tenfold widening of the
κ = 1.7095 complexity floor's kill zone on this class.

**Proof chain (four links; the only shared-risk link is 1).**

1. Firing condition (the demand-law flank carried on
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]];
   tier-0 candidate): `2^K + 2 ≤ Φ(p_w(K))` for every K — pigeonhole on
   p_w(K)+1 positions, schedule rigidity
   ([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 2 —
   ledger row), pairwise distinctness from divergence (L29(i), tier 1 —
   ledger row, as the
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]]
   lead already cites it).
2. Corner in-block peak (exact arithmetic): every value in return
   block k is ≤ (9 X_k + 5)/4; depth-1 runs descend. Machine-checked on
   all blocks of a realized chain (evidence leg).
3. Corner height law (riding Theorem D′/L683, tier 1 — ledger row):
   `z_k = 2^{Δ_k}(z_0 + S_k) ≤ (z_0 + S_∞) 2^{αk}` exactly; return k
   sits at parity position N_k ≥ 3k, so the running envelope obeys
   `Φ(n) ≤ (3/2)(z_0 + S_∞) 2^{(α/3)n} + 4` (machine-checked along the
   realized chain, evidence leg).
4. Combine: `2^K ≤ 3(z_0 + S_∞) 2^{(α/3) p_w(K)}` and rearrange.

**The index supply (the G-W1 shape, satisfied on this stratum).** For
an enemy class with a certified complexity upper bound (Sturmian
resets: `p_w(K) ≤ 5(⌈K/3⌉ + 3)`, a two-line block-coding bound) and any
seed budget `z_0 + S_∞ ≤ 2^B`, the excluding index is the first K with
`9^{p_w(K)} < 2^{3 p_w(K) + 3(K − B − 2)}` — an exact integer
comparison. Computed table (evidence leg): budget 2^16 → K = 21;
2^32 → 39; 2^64 → 74; 2^128 → 145 (linear in budget bits, slope
≈ 1.104). The seed-uniform kill needs no budget: liminf = −∞ beats
every constant. This is exactly the "memberwise complexity control
paired with a finite-prefix check" shape the post_floor_residual
lead's G-W1 demands — supplied on the low-slope corner stratum.

**Lens.** Completion pair: both completions of ONE rational series,
each doing one job — the R-evaluation S_∞ bounds the envelope constant
(Theorem H's R side made load-bearing: `z_0 2^{E_*} = z_0 + S_∞`
exactly), the 2-adic side is the cylinder congruence inside the firing
proof. Carriers: Theorem H (gap_a route), L260(T1) (tier 2), L29(i)
(tier 1). Sign-site: the +1 enters at the corner carry — the envelope
constant E_* is built from x+1 blocks; dropping the +1 collapses E_*
and the twin's flipped recurrence must survive (the registered
mutation tooth). Position consumption: p_w forgets positions; they are
consumed in the envelope leg — Φ(n) is indexed by absolute parity
position n, with the conversion k(n) ≤ n/3 and Δ_k read at the
absolute return clock.

**Battery.** Convergent-realizer: no finite prefix decides a liminf —
the defining condition is non-finitary; every finite transcript is
convergent-realizable and correctly NOT excluded (the L582 brick is
respected, not contradicted — exclusion fires only against the
infinite-word hypothesis). Twin: the mutation tooth above. Ghost: the
kill consumes the exact value envelope through the height law, not
word counts — an abstract parity system carries no such envelope.
Executable: the separation battery below.

**What would sharpen (the posed sub-problem; first probe).**
(i) The three-word separation battery: the L582-completion word fires
the slope condition AND is correctly convergent-realized (scope
honesty); the Fibonacci-reset corner word fires at the tabulated
indices; a positive-entropy schedule does not fire. Plus the mutation
tooth dropping the +1. (ii) The adversarial audit of link 1 — the
firing-condition card is the shared-risk link, and auditing this
route's use of it is simultaneously the cheapest adversarial pass over
that card. Scope honesty throughout: this is a subclass exclusion on
the corner grammar — the positive-entropy bulk is untouched by
construction, and the general PF-H2-minus face inherits only after the
corner grammar's reach is priced.

**Owning-front grading.** ADOPT AS FILED, conditional on its tier-0
firing card — a placement verdict, not a tier promotion; tier-0
throughout. Graded second among the surviving scout arc: a genuine
low-complexity corner-subclass route below a general seam, not a bulk
kill — the positive-entropy bulk is untouched by construction. Rung as
graded: conditional — given the firing-condition card and the corner
height law, the displayed algebra is coherent (the firing supplies 2^K
below the envelope, the absolute return clock supplies the factor 1/3,
and rearrangement yields the slope 3/α), and the exclusion is
seed-uniform exactly when the complexity deficit tends to −∞. What was
and wasn't checked, exactly: the grading re-ran the gate at all three
grading seats (`evidence/main.py` exit 0, marker
`corner_complexity_slope_kill evidence: all decisive markers present`;
the driver reproduces the envelope fixtures and the exclusion indices
21/39/74/145 at budgets 2^16/2^32/2^64/2^128) and audited the chain's
internal consistency and lens; the firing-condition card (link 1, the
shared-risk link) was NOT independently audited or proof-walked at any
seat — this placement verdict stands on that unwalked card and is
filed saying so. The battery above stands under the grading's scoping
run: the tail-law kill reads value data the ghost lacks and carries
the registered +1 mutation tooth (not twin-transportable as written);
the creature's non-integer rational center is outside the
integer-realizer conclusions; and finite convergent completions are
correctly not excluded (the L582 brick respected). Provenance:
scout-delivered route (155.1 drain grading); verdict produced at
ATTACK, held at CONVERGE, confirmed at RESOLVE — the scout's own
grades were attributed inputs, never conclusions.
