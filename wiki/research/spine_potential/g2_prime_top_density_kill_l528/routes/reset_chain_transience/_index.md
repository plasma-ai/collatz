---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience
desc: |
  Open route (lead): the DIV-face kill in reset-chain coordinates.
  An exact pd reset law recasts H2 as non-escape of a one-dimensional
  chain of reset seeds read at pd times; the face kill becomes chain
  transience under Div and CT; the standing pose runs in these
  coordinates. Linear Lyapunov family dead (response-identity
  kill); seed-only excursion charges dead (L582 brick, obstruction iv);
  the missing object is a funding-stream-at-base-value liminf coupling.
tags: []
sources: []
status: open
created: 2026-07-29T15:40:00Z
updated: 2026-10-07T20:29:59Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/evidence/_index|evidence/]]: Machine evidence for the route's foundation: an independent exact
re-verification of the pd reset law on thousands of consecutive-pd
gaps at large scales, with full pd/fd classification of every sampled
prefix and a certified D3 horizon.

***

**Status: open** (the standing pose runs in these coordinates). Lead
language throughout — this route records navigation
and author-recorded derivations, never standing. It serves the live map
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill]]
at its entry 3 (the Psi bar object): it proposes the CANONICAL COORDINATES
for that object, and sharpens the gap's statement without shortening the
chain. On 2026-10-07 the response-identity kill's forced-density constant
was corrected from 0.6257 to 1/log2(124/41) ≈ 0.6263 (L241's delta*_41).

**The reset law (exact; the route's foundation).** For consecutive pd times
s < s' with gap L = s' − s: every strictly-between point is fd, and D3 steps
by exactly +2 along fd points (read from L241's W2i/OL0 legs), hence

    3 v2(x_{s'} + 1) = D3(x_{s+1}) + 2(L − 1),   exactly.

Machine evidence under
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/evidence/_index|evidence/]]:
an independent exact re-implementation (pd/fd classification from scratch,
certified D3 horizon, consecutiveness of each gap checked directly)
verifies the law on thousands of consecutive-pd gaps at values past
100 bits with zero failures; an earlier author-recorded check (386 gaps,
five orbits) agrees.
Corollaries. (i) *Anchor clustering*: a pd time of depth ≤ V ends an
fd-stretch of length ≤ 3V/2 + 1 with reset seed D3(x_{s+1}) ≤ 3V —
bounded-depth pd times are "recently reset" points. (ii) *H2 as chain
non-escape*: H2 holds iff liminf over pd times s of
[D3(x_{s+1}) + 2·(gap after s)] < ∞ — iff the sequence of reset seeds read
at pd times does not escape.

**Seam identity shared with the word-class dictionary.** The reset law is
the pd-time-scale trace of the two-line seam carried by
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/pd_word_class_dictionary/_index|pd_word_class_dictionary]]:
for odd x, T(x) + 1 = 3(x+1)/2, so depth is the parity word's
remaining-run-length functional — the fd stretch between consecutive pd
times is one word-run event, and reading its exact +2-per-step D3 rise at
the endpoints gives the law above. The two routes consume one identity at
two time scales (per-step word runs there, pd-to-pd resets here); any
lemma minted for one is the other's carrier — compose, never duplicate.

**Would-deliver.** {Div ∧ CT ∧ H2} = ∅, WITHOUT FLOOR: the face kill is
exactly "Div ∧ CT forces the reset chain transient". A shape argument makes
these coordinates the normal form, not one candidate among many: (S1) Div
makes every banked quantity (funding, mass, defect counts) monotonely
divergent, so no clause-(iii)-satisfier dominates a banked quantity — every
viable functional is renormalized or forward-looking at anchors; (S2) pd at
depth d ≤ V is exactly the whole-tail cone condition
3 v2(x_{s+m}+1) ≤ 3d + 2m for all m ≥ 0, and H2 constrains no other
coordinate — so every clause-(iii)-satisfier factors through the forward
depth profile relative to the budget cone, i.e. through the reset chain.

**The response-identity kill (recorded brick: the linear family is dead).**
Any functional affine in (log2 x, v, D3) read anchor-to-anchor dies: on a
span with both endpoints of depth ≤ V, the exact value ledger gives
increment = a·Δη̃ ± C where η̃ is the funding stream
(Σ log2(1 + 1/(3x_j)), positive increments exactly at c = +1) and the
window terms are bounded along tame returns. Funding is nonnegative, so no
negative drift exists anywhere on the cell: the resource that must force
the functional up in clause (ii) destroys every down-drift a
supermartingale pair needs. The best member of the family (the mixed-scale
functional on L241's legs) has forced-density constant
1/log2(124/41) ≈ 0.6263, strictly below criticality 1/log2 3 ≈ 0.6309 —
the window [0.6263, 0.6309) is the family's failure gap, and the increment
identity is exact, so no re-weighting closes it.

**Standing obstructions any candidate must survive (recorded bricks).**
(i) *The infinite-excursion loophole*: a per-excursion cap "funding per
excursion ≤ f(V)" is structurally insufficient — the enemy has infinite
time, so the coupling must be a liminf statement (large TOTAL funding
forces COFINAL seed growth), which is also exactly what non-finitarity
independently demands. (ii) *The clock-coupling gap*: the tame clock
(delta ≤ W) and the anchor clock (depth ≤ V, pd) are a priori disjoint —
word schedules under the anchor budget keep every bounded-depth pd time at
elevated delta, so no pigeonhole aligns the clocks and any renewal
accounting that assumes anchors are tame is unsound (the tame-time
pigeonhole fence in new coordinates). (iii) *One-center-thinness*: H2
constrains commitment to the single center −1 at anchor times; mechanisms
converting growth into generic supercritical commitment, word entropy,
occupancy, or equidistribution do not dock onto clause (iii).
(iv) *Transport depletion is dead as a seed-only mechanism*
(author-recorded; the brick is
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]] with
L260(T1), a theorem, not prose judgment). The first-increment test
below — whether following a period at bounded reset seed depletes
commitment faster than shallow funding rebuilds it — has a NEGATIVE
verdict with an exact witness: a staged binary schedule with cofinal pd
anchors of depth 0 and post-anchor reset seed 0, unbounded ordinary
depths and multiplier peaks, width-1 tame endpoints with L581's strict
mass S(N_m) > m/3, tail-relative escape from every fixed anchor
(S_{s_m}(N_n − s_m) > (n−m)/3 at relative multiplier < 1), and — by
L582 — a *convergent* positive-integer completion of every finite
prefix. Hence no charge assigning a summable total from the
bounded-seed transcript alone can exist: the same transcript occurs on
convergent orbits with arbitrarily large prior S, and a shape-dependent
charge growing on the deep spikes is not summable. The clock-coupling
gap (obstruction (ii)) is *realized* by the witness, not assumed away:
N_m is tame BEFORE the 1^{d_m} spike and s_m is shallow-pd AFTER it, at
multiplier > (3/2)^{d_m}. **Reopening condition:** a charge that reads
the funding stream at the germ's own base value (not the seed
transcript) AND is non-finitary in the sense of obstruction (i).
**Scope, loud:** the witness itself is excluded as a divergent-germ
tail at every base value, twice over — by the subunit-carry inequality
x_0 >= (1 − Γ(q_m))/A(q_m) >= 2^{d_m+2}, and independently by the door's
F-D depth-corridor screen. It fences proof mechanisms, not orbits.

**Recorded funding-side instruments (author-recorded; each mintable as a
one-page lemma with an evidence leg).** (i) *The sparse-clock law.* Along
Div ∧ CT the funding ledger prices every banked bit: an odd point at scale
e contributes rent at most 2^{−e}/3, and a divergent orbit's values are
pairwise distinct, so accumulated funding by orbit time t is O(log t) and
the mantissa at tame times obeys log2 x ≤ log2(time) + O(1) (via
Δlog2 x = Δη̃ ± 2W along tame returns) — the enemy's tame returns are
exponentially sparse: a tame return at mantissa m cannot occur before
orbit time 2^{m − O(1)}. Explicitly NOT a clause-(iii) candidate — H2
reads the anchor clock, never the tame clock (the clock-coupling gap
above, read in the other direction) — the law shapes coupling candidates
(any renewal accounting must survive exponentially sparse renewal times)
rather than deciding anything. Sign-site: the rent's side of zero
(funding increments positive exactly at c = +1; at c = −1 the CT cell is
empty and the law's forcing side is vacuous). (ii) *The depth-stratified
packing cap.* Pairwise-distinct odd values in B_j = [2^j, 2^{j+1}) with
depth ≥ D number at most 2^{j−D} + 1, so for any depth schedule D(j) with
Σ 2^{−D(j)} < ∞ the deep-stratum reciprocal mass along any orbit is
finite — funding is log-log-shallow on EVERY orbit, and clause-(ii)
growth can never be sourced from deep visits. Sign-blind by construction:
an instrument that shapes any funded pose — the coupling here and the
squeeze on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/occupancy_capacity_squeeze/_index|occupancy_capacity_squeeze]]
— never a decider. (iii) *The dwell-density corollary (CD).* From the
reset law plus the seam identity's prepayment: inside any dwell at value
≤ X, consecutive-pd gaps are ≤ 1 + (3/2)·log2(X+1) and anchor depths are
≤ log2(X+1) — log-shallow pd anchors are automatic in low-value terrain,
so no coupling candidate may source its forcing from the mere existence
of shallow anchors at bounded value. Mintable as a one-page lemma with a
~30-line deterministic evidence leg (re-run owed at minting). Sign-site:
the −1 pole of the seam identity (the prepayment is the +1 map's).
(iv) *The criticality guidance (design note, sign-blind — never a
decider).* The response-identity kill's forced-density constant 0.6263
sits strictly inside the critical window below 1/log2 3 ≈ 0.6309; in the
Lamperti classification of near-critical chains, no affine functional
decides in that window and the deciding objects are logarithmically
corrected scales with excursion-second-moment inputs — so the sought
liminf-form coupling should be posed at log-corrected functionals of the
reset seed (x·log x-scale in chain coordinates), not at re-weightings of
the dead affine family: the affine failure was forced by the window, not
by the coordinates. (v) *The funding/even-bank composition record (exact
change of variables).* The base-value funding stream IS the
anchor-coordinate even-bank ledger up to an exact convergent boundary
residual: summed between base r and stage N, the two ledgers differ by
exactly log2(1 + 1/x_r) − log2(1 + 1/x_{r+N}) (per-block reservoir
formula verified exact at recording). The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|reset_toll_ceiling]]'s
L577(C)-summed toll is NOT this object — the toll is the (d, g)-ledger
part, and the funding stream is exactly the slack that ceiling's
reduction discards — so a funded pose cannot cite the toll ceiling as a
funding cap, and conversely the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]]'s
bank coordinates transport to base-value funding statements at the cost
of the boundary residual only.

**Sign story.** Clause (ii)'s forcing input is the funding stream η̃, whose
increments are positive exactly because c = +1 (the sign datum read on
L146's P2 leg; the funding product's side of one per
[[theory/g2_divergence/L393_exact_factorization/_index|L393]]'s frame). On the
twin the funding is nonpositive and the CT cell is empty in one line — the
forcing fails vacuously at c = −1, as the lens requires.

**Kill battery (standing verdicts to re-run on any refinement).**
Convergent-realizer: every finite-window weakening of the coupling is
convergent-realized (the realizability brick of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction]]);
the liminf form passes non-finitarity vacuously and is exactly the unproved
content — finite numeric excursion probes are non-informative by the same
brick. Creature: the pure-coasting witness word-satisfies every reset-chain
demand (runs ≤ 2 force all depths ≤ 2 and bounded seeds), so any surviving
candidate must read funding, not seeds alone — which the response-identity
kill independently forces. Twin: vacuous pass (above).

**Reformulation contract.** Direction: equivalent to kill(FaceDIV) given
the face split (definitional unwinding of H2 through the reset law).
Bridge obligation: the liminf-form excursion inequality coupling banked
funding η̃ to reset seeds — nothing else.

**First increments.** (1) The reset-law lemma as its own claim page with an
exact evidence script (one page; the check is ~30 lines, deterministic) —
still open; it mints when a filing consumes it load-bearing.
(2) ANSWERED NEGATIVE (obstruction (iv) above): the transport-depletion
coupling was attacked, and the seed-only form is dead with
an exact witness — the surviving derivation target is the reopening
condition of (iv), a funding-stream-at-base-value charge, against the
thin-funding dichotomy recorded on the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/_index|mechanical_pad_z_exposure]]
lead (band-narrow enemies are mechanical and Theorem-Z-priced;
band-wide enemies pay the graded altitude budget).
(3) *The same-type anchor recurrence pose (SP2 — the strictly smaller
question inside the coupling).* H2 at depth V confines anchor data to the
finite alphabet (σ, ρ) ∈ {0..3V+2} × Z/2^{V+1}, so some anchor type recurs
cofinally (the constancy razor: any coupling proof must consume V's
constancy through exactly this pigeonhole, since the dwell-density
corollary (iii) makes shallow anchors automatic in low-value terrain and
strips them of forcing power). The pose: does same-type anchor recurrence
force growth of the recurring seed — the coupling restricted to one
pigeonhole class? Pre-registered battery: must fail on the creature's
rational realizer, fail on the mechanical word's per-prefix tower
(consuming the fixed integer realizer at unbounded precision), name its
+1 site at the negative supercritical integer centers {−1, −5, −7, −10},
and be liminf-form per the infinite-excursion brick. Binding clause
(adjudicated against obstruction (iv)): the L582 witness realizes
cofinal same-type recurrence (depth 0, seed 0) as a word, so no SP2
candidate reading only the pigeonhole class's transcript can force
seed growth — SP2's candidate space is confined to (iv)'s reopening
condition (funding-stream-at-base-value charges, liminf-form)
restricted to one class; the class restriction buys the constancy
razor (where V's constancy is consumed), never an escape from the
brick. The named wall it
attacks: no recorded instrument converts "pd and shallow" into value
data — the shallow-anchor blindness this route's coupling must break.
Two adjacent records in exactly these pigeonhole coordinates, composed
here rather than duplicated: the affine-return-map charge
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/phi_aff_critical_affine_charge/_index|phi_aff_critical_affine_charge]])
poses the coupling's payment profile on the same-type return recursion
x' = Ax + B, with its band-narrow stratum decided (a complete finite
certificate forces any surviving comparator to be band-adaptive — the
log-corrected scale instrument (iv) already prescribes); and the tame
same-type recurrence price (recorded as the supporting instrument on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/h2_conditioned_spray_dock/_index|h2_conditioned_spray_dock]]):
distinct values in one residue class mod 2^{V+1} make tame same-type
recurrence funding demand linear in the recurrence count and, with
L326, tame same-type anchors i^9-sparse — SP2's renewal accounting must
survive that sparsity, which shapes the pose without adding leverage.

**Adjacent quarry entry (recorded here, ledger-carried).** The S-adic
bad-approximation form: H2 at an anchor says the forward orbit's 2-adic
distance to −1 decays no faster than the (2/3)-power of the clock, so the
face kill is equivalently "no positive orbit is simultaneously divergent
with cofinal tame returns and (V, 2/3)-badly-approximable to −1 in Z_2
along a cofinal pd-anchor set". This names the shrinking-target/BAD_p
literature exactly and prices it: known outputs there are
measure/dimension-typed, and the ghost and almost-all/all bricks bar them
from closing an emptiness claim; the bridge that matters is an all-point
statement — clause (ii) again. Its worth is the docking spec and the
cleanest statement of why the +1 sign is load-bearing (the target −1 is
the +1-map's sign-repelled climb core; on the twin the core is inhabited
and the statement does not transport). Docking re-check, negative: the
cofinal-digit (H2-shaped) weakening of the bounded-digit reciprocal-sum
cap is FALSE already in its home field (the Kruse/BHV line caps require
ALL digits bounded; the almost-every-α failure of the cofinal version is
recorded in that literature), so no shrinking-target import upgrades this
entry — its residual worth is the docking spec and the sign statement
above, nothing more.
