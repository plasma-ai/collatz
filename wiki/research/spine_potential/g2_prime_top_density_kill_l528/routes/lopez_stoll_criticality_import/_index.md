---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import
desc: |
  Dead route (GRAVED): audit-then-import on an unpublished claim —
  Lopez-Stoll Theorem 1 (divergent trajectories have ones-ratio
  liminf EXACTLY ln2/ln3); sound, it would kill the immune stratum
  at once (the immune words' ratio exceeds log_3 2). The audit IS
  the route, and it broke the proof: the R-to-2-adic bridge infers
  aperiodicity from irrationality, refuted by an explicit
  triple-witnessed countermodel. No import lands; Theorem 1 is NOT
  claimed false; reopening conditions in the grave section.
tags: []
sources: []
status: dead
created: 2026-08-01T06:58:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/evidence/_index|evidence/]]: Exact grounding suite for the criticality-import route:
ground_checks.py (six exact-integer legs: the zero-run law against
literal iteration, the steering family, the criticality inequality,
the Terras bijection, the band-criticality identity, the Rozier
Lemma 2.4 replication), plus the Lemma-24
adjudication legs — diagonal_unit_gap.py (the brick's five-witness
2-adic unit gap), prescribed_accumulation.py (distinct bounded
suffix values) and lemma24_statement_refutation.py (the
cycle-grafted hybrid witness). Exit 0 each.

***

**Status: dead — GRAVED.** The posed audit is complete and the source's
proof of Theorem 1 breaks at its R-to-2-adic bridge: verdict, brick, and
reopening conditions in the closing grave section. The quotation of
Theorem 1 below is corrected of record — the source states a liminf, not
a limit — and the route's kill logic survives that repair unchanged; what
dies is the import, on the broken bridge. On 2026-10-07 the Monks–Yazinski
Theorem 2.7(a) bracket below was corrected to the print's
`ln2/ln(3 + 1/m)` form, and the posed audit's arms and Lemma 23 were
restated with the lower limit the print uses.

An audit-then-import route: the strongest published-adjacent statement
the prior-art reading surfaced, whose soundness would collapse the
hardest named residual — and whose failure point would map where the
criticality route dies. Tier-0 lead language throughout; the external
claim is carried strictly at manuscript standing.

## The external claim and its chain

The ones-ratio constraint chain on divergent orbits, at three
strengths (h = ones among the first ℓ parity letters):

1. **Published, survey-level.** Lagarias 1985 (Amer. Math. Monthly
   92, relation (2.31), asserted on printed pages 15–16 with "it can
   be proved that" and no proof printed): a divergent INTEGER
   trajectory satisfies `lim inf h/ℓ ≥ log₃2`.
2. **Published, journal.** Monks–Yazinski, Discrete Math. 275 (2004),
   Theorem 2.7(b): the same lower bound for every divergent
   `x ∈ Q_odd`; Theorem 2.7(a) brackets the eventually-cyclic case by
   `ln2/ln(3 + 1/m) ≤ lim h/ℓ ≤ ln2/ln(3 + 1/M)` (m, M the extreme
   cycle elements).
3. **UNPUBLISHED manuscript.** López–Stoll, "The 3x+1 Periodicity
   Conjecture in R" (arXiv 2101.12747, v1 January 2021, no revisions,
   no journal reference as of this reading), Theorem 1 (carded at
   manuscript standing at
   [[../library/lopez_stoll_2021_divergent_rational_orbits/theorem_1|the card's Theorem 1 page]];
   statement and displays (12)–(16) checked against the arXiv print,
   proof not verified and the refutation below not adjudicated by the
   card): if the
   trajectory of `ζ ∈ Q_odd` is divergent then `liminf h/ℓ` EQUALS
   `ln2/ln3` — the limit symbol in the source's display (14) is
   underlined (`\underline{\lim}`, a liminf, in both the arXiv API
   abstract and page 6 of the held PDF), and the proof's trichotomy
   (`>`, `<`, "the only remaining possibility") is valid only for a
   quantity that always exists. The proof (§6, via Lemmas 18–26) runs
   through the conjugacy map `Φ` evaluated over Sturmian words in R —
   the same authors' published Integers 9 (2009) machinery.

## Why the strong form kills the immune stratum

Exact arithmetic, inline: a depth-2 block has parity word `(1,1,0)`
and block map `z ↦ (9z+5)/8`; a depth-3 block has parity word
`(1,1,1,0)` and block map `z ↦ (27z+19)/16`. So any orbit realizing an
infinite depth-{2,3} word has parity ones-ratio forever in
`[2/3, 3/4]` and grows by a factor `≥ 9/8` per block — a realizer of
an infinite germ is automatically a divergent orbit with
`lim inf h/ℓ ≥ 2/3 > log₃2` (exactly: `9 > 8`). Theorem 1, if sound,
forces every divergent rational orbit's liminf to the EXACT critical
ratio `log₃2 < 2/3` — contradiction; the liminf form carries the kill
as well as a limit form would. Hence NO `ζ ∈ Q_odd` (integers
included) realizes any infinite depth-{2,3} germ: the full binary P5
family dies germ-wise, at whatever standing the audited theorem
earns. This subsumes the single-germ kill of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/_index|tm_code_seed_transcendence]]
(W_TM is one inhabitant) and discharges the gap object of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/_index|fifth_wall_kick_forcing]]
on this family — which is precisely why suspicion is the correct
prior: a sound proof of this strength has sat unpublished and
apparently uncited since its January 2021 posting. Refutation-first is the required
posture.

## Posed sub-problem (the route IS the audit)

Fresh-context adversarial audit of López–Stoll Theorem 1, Lemmas
18–26 (Lemma 18 closes §5; Lemmas 19–26 are the §6 chain),
refutation-first. The named audit surfaces, in suspicion order: (a) the
upper-bound arm (`lim inf h/ℓ ≤ log₃2` for divergent rational orbits) —
the lower arm is the proof's `<` case, which cites Monks–Yazinski Theorem
2.7(b) and matches the published chain (Lemma 19 is the manuscript's own
convergence form of that bound), so any gap likely lives where equality
is forced; (b) Lemma 23 (existence of `Φ_R(v)` for
`lim inf h/ℓ > log₃2`) and Lemma 26 (accumulation points of
the orbit of `Φ_R(v)`) — whether "accumulation points" delivers
`∉ Q_odd` at the claimed generality; (c) the R-to-2-adic transport
steps (15)/(16). Fork, both arms priced: the proof SURVIVES → import
lands the P5-family kill at candidate standing (a breakthrough-grade
event for this ladder, subject to the wall pricing below); the proof
BREAKS → the located gap is a reusable death-map for every
Sturmian/criticality-shaped attack on the stratum, filed as the
obstruction.

**First probe.** Re-derive Lemma 19's lower-bound half exactly (cheap,
standard) and extract the manuscript's exact statement chain for
Lemmas 18–26 into a typed obligations list — the checklist the audit
consumes. The manuscript is public (arXiv 2101.12747) and carded at
[[../library/lopez_stoll_2021_divergent_rational_orbits/_index|López–Stoll (2021)]];
the corpus
library holds the adjacent published pieces (Bernstein–Lagarias 1996
conjugacy; the Monks–Yazinski statement is quoted with its theorem
number above).

## Wall pricing, sign-site, battery

Divergence-only and rational-scoped: twin-safe by scope (says nothing
about cycles). The ghost (L34, tier 1) does not inhabit this claim's
domain — the statement consumes the genuine map's arithmetic through
`Φ`'s series, where the `+1` enters as the sign-site (each parity-1
step contributes the `+1` that `Φ`'s summands carry; the
constant-stride ghost has no `Q_odd` seed coordinate) — but the audit
must confirm the proof actually consumes that input rather than only
Ax1–Ax3-style counting. No almost-all/all gap: the claim is
all-quantifier over `Q_odd`. Completion pair: Z₂ parity stream vs the
R-evaluated conjugacy series (the manuscript's own two completions).
An import that survives audit still lands as an external candidate
carrier — tiers are earned by this tree's own verification chain,
never assumed from a manuscript.

## Grave: verdict, brick, reopening conditions

**Verdict: GRAVE. Brick: a theorem-level defect in the source's proof —
not a refutation of its statement.** The source: arXiv 2101.12747v1, the
PDF held on
[[../library/lopez_stoll_2021_divergent_rational_orbits/_index|the López–Stoll card]],
whose reading records that the two quotations below match the print.

In the proof of Theorem 1 (page 29 of that PDF) the manuscript
argues: "…which implies `Φ_ℝ(v) ∉ Q_odd`. From (15) and (16) it follows
that the 2-adic `Φ(v)` is aperiodic." Its justification, given under
(15), is: "If `Φ_ℝ(v)` is an irrational number, then the inverse limit
`lim_← Φ_ℝ(v)` is a 2-adic integer which is aperiodic, because the
irrational `Φ_ℝ(v)` does not admit an eventually periodic 2-adic
expansion."

A real irrational has no 2-adic expansion at all. The object that does
is the diagonal `(Φ_ℝ(u^{(ℓ)}) mod 2^ℓ)_ℓ`, built from the *rational*
partial sums — a different number. Equations (15)–(16) establish neither
direction unconditionally: the diagonal is the 2-adic `Φ(v)` (relation
(16)), and it equals a real limit lying in `Q_odd` exactly when `v` is the
parity vector of that limit — the very bridge in dispute. The T15
witnesses show the forward direction failing too: for `ζ = −6 ∈ Q_odd`
the diagonal differs from `ζ` by a 2-adic unit at every `ℓ`, so the two
disagree already mod 2 (`Φ(v) ≡ v₀ = 1`, `ζ ≡ 0 (mod 2)`) — and the
converse the theorem needs is likewise false.
`evidence/diagonal_unit_gap.py` exits 0 on all five witnesses.

**Countermodel, of exactly the manuscript's shape.** For each `k` let
`q_k` be an odd power of three with `q_k > 2^{2k}` and let `p_k` be the
largest multiple of `2^k` below `√2·q_k`, raising the exponent until the
sequence increases. Then `p_k/q_k` is a monotone sequence of
odd-denominator rationals with `p_k/q_k → √2` in `ℝ` (error `< 2^{−k}`)
while `v₂(p_k/q_k) ≥ k`, so `p_k/q_k → 0` in `ℚ₂`; the tower
`p_k/q_k mod 2^k ≡ 0` is coherent and its diagonal is `0 ∈ Q_odd`, with
an eventually periodic expansion. Negating gives the manuscript's
monotone-decreasing negative orientation unchanged. So a sequence of the
declared shape has an irrational real limit and a `Q_odd` 2-adic
diagonal. The brick is triple-witnessed: the same construction runs
unchanged at denominator bases `5^h` (targeting `√2`) and `7^h`
(targeting `√5`).

**Second locus, witnessed (tier-0 candidate).**  The defect sits earlier in
the chain than (15)–(16), at a single quoted step.  Lemma 24's only working
citation is inside Lemma 26's proof, where it is applied to
suffix-`Φ_ℝ` values — the prescribed trajectory.  The proof of Theorem 1 then writes:
"the orbit of `Φ_ℝ(v)` has accumulation points by Lemma 26, which implies
`Φ_ℝ(v) ∉ Q_odd`", warranted by the page-3 appeal to Monks–Yazinski Lemma
3.2 — a statement about the *genuine* orbit of a rational.  The step swaps
the prescribed set for the genuine one.  Each T15 witness satisfies the
antecedent and violates the consequent: its suffix-`Φ_ℝ` values are
pairwise distinct (strictly increasing denominator 2-valuations) and lie in
the invariant interval `[−29/4, −5]`, so by Bolzano–Weierstrass the orbit
has accumulation points, while `Φ_ℝ(v)` is `−6`, `−44/7`, `−16/3`, `−34/5`,
`−62/11` — all in `Q_odd`.  No trajectory convention rescues this step:
Lemma 26's proof constructs the set whose accumulation points it takes, and
membership in `Q_odd` is unambiguous.  This neither refutes Theorem 1
(whose hypothesis, a divergent rational trajectory, no witness meets —
every witness's genuine orbit is finite) nor contradicts Monks–Yazinski
Lemma 3.2 (which says the genuine orbit of an `x ∈ Q_odd` meets every
bounded real interval in finitely many points; every witness's genuine
orbit is finite and satisfies it).  It witnesses the grave's verdict at a named line: a defect in the
proof, not in Theorem 1's statement.  The head-grafted witness of the
Lemma-24 adjudication below is a sixth instance: `ζ = −2660/473 ∈ Q_odd`
with the same invariant-interval accumulation structure beyond its head.
`evidence/prescribed_accumulation.py` exits 0.

**Route-local corroboration and extension (tier-0 candidate; T15).**  The
audit on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|gap_b_parity_bit_event]]
independently locates the earlier parity failure in López--Stoll Lemma 24:
from `Phi_R(v) in Q_odd` the manuscript treats the prescribed word `v` as
that rational's parity vector.  Exact threshold-coded gap-one low-lift
words refute that implication inside this door's residual grammar.  For
the five named values `-16/3,-34/5,-44/7,-62/11,-6`, the prescribed word
is aperiodic and strictly supercritical with that exact real Phi-value,
while its genuine T-orbit is finite.  More generally, for every
`delta>0`, T15-REACH constructs aperiodic words whose entire depth-2
block-density accumulation set lies in `(p*,p*+delta)`, where
`p*=(2-log2(3))/(log2(3)-1)`, and whose real
Phi-values contain dense subsets of both `Q_odd` and `Q\Q_odd`.  This
`Q_odd` subfamily is even-over-odd, so its prescribed initial `1` is already
a parity mismatch.  This corroborates and strengthens the grave's
real-to-2-adic completion brick;
it does not disprove Theorem 1.  No claim is made of realizing every exact
density in `(p*,1)`, of finiteness for every member of the dense rational
family, or that every Archimedean property is information-free.

**Lemma-24 statement adjudication (tier-0 candidate): not rescued, and
refuted under both printed conventions.**  A whole-manuscript scope read of
the held PDF (front matter, both introduction parts, the §2 model, the
§4–§6 leads and lemma chain, the §7 definition, the appendix) finds no
standing hypothesis, convention, or definition restricting Lemma 24's word
`v` beyond aperiodicity and existence of `Phi_R(v)`: `U` is all non-empty
finite binary words (p.5), the §5/§6 leads only fix the `u -> v` prefix
notation (p.23, p.26), and the manuscript's one Definition (p.31) is
section-local and later.  All T15 words meet the printed hypotheses.  The
conclusion's vocabulary carries two printed readings — `T(zeta)`
parity-driven on `Z_2` (p.2) or the suffix-`Phi_R` sequence (p.4) — and the
five named witnesses refute the first while satisfying the second.  The
refutation is nonetheless total: grafting a cycle head onto a threshold word
kills both readings with one witness.  For `u = 00111111` (`phi(u) = 2660`),
`zeta = C(u) = -2660/473 in Q_odd` is by the manuscript's own Lemma 12 a
purely cyclic point (genuine orbit of size 8, parity vector `u^infty`), and
`v = u u w` — `w` the threshold word for `y0 = 2660/473 in (5,7)` — is
aperiodic with `Phi_R(v) = zeta` exactly, by the `C(u)` fixed-point identity
`Phi_R(u) + (2^8/3^6) zeta = zeta` applied twice.  Under the genuine reading
the trajectory of `zeta` is purely cyclic and `O(zeta)` is finite; under the
prescribed reading `T_u(zeta) = T_{uu}(zeta) = zeta`, so the elements at
indices 0, 8, 16 coincide.  Lemma 24's printed hypotheses hold and its
printed conclusion fails either way.  Chain impact, scoped: Lemma 24's
single working citation (inside Lemma 26's proof, p.29) consumes only
prescribed distinctness, which the five threshold witnesses do satisfy — so
this refutation does not by itself break Lemma 26's conclusion; the
Theorem-1 chain's witnessed break is the accumulation-point step recorded
above, and Lemma 26's proof now also cites a refuted lemma.  This does not
disprove Theorem 1, and the manuscript's open problem (p.3) is untouched:
`v` is not the parity vector of `zeta` — the genuine parity vector rides
`u u` and departs at index 16, exactly where `w` begins.
`evidence/lemma24_statement_refutation.py` exits 0 with
`ALL LEMMA-24 REFUTATION CHECKS PASS`.

**Prior art for the head-graft witness (recorded).**  The technique is
novel-so-far; every ingredient is classical.  The cycle head's algebra is
the classical word-to-periodic-point correspondence — every finite 0-1
word has a unique `T`-periodic point in `Q_odd` with that parity sequence,
of exactly the `phi(u)/(2^n - 3^h)` denominator shape: Böhm–Sontacchi
(1978); Lagarias, *The set of rational cycles for the 3x+1 problem*, Acta
Arith. 56 (1990), p. 36 — which the manuscript's own Lemma 12 restates.
Word-parameterized rational cycles as deliberately constructed extremal
witnesses are Halbeisen–Hungerbühler, *Optimal bounds for the length of
rational Collatz cycles*, Acta Arith. 78 (1997) 227–239.  The composition
is unlocated: no instance in the swept record of an aperiodic word whose
convergent real `Phi`-series takes a rational — indeed purely cyclic —
value, nor of such a graft refuting a lemma under both of its printed
conventions.  Search scope: web and arXiv sweeps including the exact
value `2660/473`, the manuscript's citation record (zero indexed citing
works, so no published commentary or refutation of it exists to be
found), the rational-cycle catalogs (Böhm–Sontacchi; Lagarias 1990;
Halbeisen–Hungerbühler; Simons–de Weger), and the conjugacy-side
neighbors (Yazinski, arXiv:1102.5547; Rozier, arXiv:1805.00133);
MathSciNet is authentication-walled.  The absence of a prior refutation
is warranted by obscurity, not depth — the target manuscript is
unpublished and uncited — so the technique's external worth rides on the
standalone interest of the real-series non-injectivity across the
periodic/aperiodic divide, not on priority over the manuscript.

**Reopen only on** (1) a proof that `Φ_ℝ(v) ∈ Q_odd` forces `v` to be the
parity vector of `Φ_ℝ(v)` under hypotheses that exclude the T15 witness
family (the threshold words and their cycle-grafted extensions) — the
unrestricted form of this premise is refuted above, so a repair must
narrow the hypotheses rather than supply the missing step; or (2) a direct
`ℚ₂` proof of the liminf criticality statement that does not pass through
the real pseudo-orbit. (The previously recorded condition — that a
rational 2-adic `Φ(v)` forces `Φ_ℝ(v)` to equal that same rational — is
the converse premise; it remains open, and proving it would not by itself
repair the accumulation-point step.)

**Scope, stated hard.** This graves the *import route*. It does **not**
claim Theorem 1 false, and it does not touch Lagarias 1985 (2.31) or
Monks–Yazinski Theorem 2.7(b), which remain the route's published
lower-bound carriers. `evidence/ground_checks.py` still exits 0 with
`ALL GROUND CHECKS PASS`; it checks only downstream arithmetic fixtures
(`2/3 > log₃2` etc.) and gives the broken bridge no support.

**Open verification obligation — grave brick.** Independently audit
the grave brick filed on this page in fresh context, re-run
`ground_checks.py` (exit 0 required), and independently re-derive the
brick's exact-arithmetic legs. This obligation belongs with this
route and is separate from collision-face verification.
