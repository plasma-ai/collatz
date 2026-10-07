---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence
desc: |
  Kill the Thue-Morse member of the immune family by 2-adic
  irrationality of one Mahler value: n*(W_TM) = -287/115 +
  (4/27)F(128/243) exactly, so F_2(128/243) not in Q forces no
  realizer, hence Phi_j -> infinity on W_TM. Import resolved two ways
  (Wang 2006 Theorem 1 match, statement read, proof audit owed;
  in-corpus Liouville-quality collapse). Convention joint PINNED
  (nu = n* at 2^700); corner F(256/243) FIRES k <= 10; a
  same-function criterion 2^(2r) > 3^s is candidate-proved.
  Non-promotable subclass ground.
tags: []
sources: []
status: open
created: 2026-08-01T04:27:20Z
updated: 2026-10-07T21:04:19Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/_index|evidence/]]: Exact drivers for the TM seed-transcendence route: main.py (the
16-check seed-identity driver at 2^700 with mutation teeth),
padic_mahler_instance.py (the [W1]-[W10] instance suite, 26 exact
checks), the retained probe legs (seed-convention bridge, corner
collapse, series-definition witness, two finite-shadow audits), the
all-k corner proof and same-function criterion memos (byte-exact),
and run_suite.py — the byte-stable re-run of the five probe legs.
Exit 0 on every driver is the pass.

***

A route to the first aperiodic kill inside the immune stratum's
non-archimedean cell: the Thue-Morse germ W_TM (depths from the
balanced 2-automatic code) admits no integer realizer — equivalently
Φ_j(W_TM) → ∞ — if one number is 2-adically irrational. Tier-0 lead
language throughout; every carrier is named at its live ledger tier.

## The kill chain

1. **The exact seed identity (machine-verified).** The canonical
   2-adic seed of W_TM satisfies
   `n*(W_TM) = -287/115 + (4/27)·F(128/243)`, where `F` is the 0/1
   Thue–Morse Mahler series `F(z) = Σ_{n≥0} t_n zⁿ` (`t_n` the 0/1
   Thue–Morse sequence) with functional equation
   `F(z) = (1−z)·F(z²) + z/(1−z²)` — the object both evidence drivers
   compute. (The product-form series `G(z) = Σ z^{2^k}·Π_{i<k}(1 −
   z^{2^i})`, satisfying `G = z + (1−z)·G(z²)`, is a DIFFERENT series:
   `G = 2F − z/(1−z)`, already differing at degree 3 — exact witness
   `evidence/series_definition_check.py`; an earlier display here
   conflated the two.) Verified at 2-adic precision
   2^700 against the true 220-block cylinder, with symbolic
   pair-coefficient re-derivation and three mutation teeth
   (`evidence/main.py`, 16 exact checks, exit 0). Frame carrier:
   L10(a′)/L115(i) (MASTER/cylinder bijection) at their live ledger
   tiers — cite-check owed at any consumption.
2. **Irrationality forces the kill.** `F₂(128/243) ∉ Q ⟹ n* ∉ Q ⟹`
   no integer realizer (infinite binary support) `⟹ Φ_j(W_TM) → ∞`,
   carried by `confinement_digit_ledger` THEOREM D(5) at its recorded
   tier-0 candidate standing (unconditional on unit-gap depth ≥ 2
   words — W_TM's d_j ∈ {2,3} included; no L647 import). Alternative
   carrier at the same standing: `steady_drift_return_residual`
   (P5.9)–(P5.10).
3. **The import, resolved two independent ways.**
   - **Off-shelf: Wang 2006 MATCH.** Wang Tianqin, Acta Math. Sin.
     Engl. Ser. 22 (2006) no. 1, 187–194 (Zbl 1110.11022), Theorem 1 —
     the one retrievable published p-adic Mahler-value theorem —
     matches every named hypothesis at (F, λ = 128/243, p = 2):
     functional-equation shape, ρ² > n₀²·max{ρ, m₀} at (ρ, n₀, m₀) =
     (2, 1, 1), |λ|₂ = 2⁻⁷ < min{1, R}, eliminant nonvanishing along
     λ^{2^k}, transcendence of F over C₂(z). CAVEAT, stated hard: the
     match was first made from Bundschuh's signed zbMATH review plus
     the journal abstract; the paper is held, and its Theorem 1
     (p. 188) is transcribed on
     [[../library/wang_2006_padic_transcendence_mahler_values/_index|the Wang 2006 card]]
     (claims checked, author-recorded) with exactly the hypotheses
     listed here, but its proof is unverified — it rests on Lemma 1.5.4
     of Nishioka's LNM 1631 (p. 188) and on Molchanov 1983 — and that
     PROOF AUDIT IS OWED before this route consumes it. Shelf
     verdicts beside it:
     [[../library/nishioka_1996_lnm1631/_index|Nishioka LNM 1631]] FAILS at
     completion (statements over C; its proof skeleton is the engine),
     Adamczewski–Faverjon/Philippon FAIL at completion as published
     (strongest future transport door), Fernandes FAILS at field
     (char-p function fields). FLAG from the Nishioka card (unread beyond
     Springer's two-page preview of chapter 5): the evidence script
     `evidence/padic_mahler_instance.py` (lines 22, 30, 200) checks a
     hypothesis labeled "Nishioka 1.5.1: m n^2 < rho^2" — a chapter 1
     statement no card carries and the card could not read; the label and
     the inequality are unverified.
   - **In-corpus: the denominator collapse (Liouville dissolution).**
     Iterating the functional equation gives approximants
     `B_k(λ) → F₂(λ)` with (all exact, `evidence/
     padic_mahler_instance.py`, [W1]–[W10], 26 checks, exit 0):
     `v₂(F₂(λ) − B_k(λ)) = 7·2^k` exactly; reduced denominator
     `den(B_k(λ)) = 115·(3^{5·2^{k−1}} + 2^{7·2^{k−1}})` EXACTLY
     (verified k ≤ 10; residue-pairing proof at candidate standing:
     the pole structure collapses exactly one binary level) — HALF the
     naive height bound; `|B_k(λ)| ≤ 2` as exact rationals. Hence the
     2-adic approximation exponent is `7/((5/2)·log₂3) = 1.7667… > 1`
     with margin `2^14 > 3^5`: Liouville-quality. "F₂(128/243) ∉ Q"
     is therefore a one-page five-obligation candidate lemma — no
     auxiliary polynomial, no transcendence import — with every
     obligation judged mechanical and every constant exact in the
     driver.

## Posed sub-problem

(g1) Write the candidate lemma page: obligations (O1)–(O5) with the
residue-pairing proof of the collapse law, `evidence/main.py` :=
`padic_mahler_instance.py` trimmed to (O1)–(O5). Death condition: an
arithmetic error in the general-k collapse proof (the k ≤ 10
verification bounds the risk); on that death the SAME gap re-fills by
the Wang 2006 import, at the price of a proof audit of one 8-page
paper (Nishioka's LNM 1631 Lemma 1.5.4 and Molchanov 1983 behind it,
per its pages 188 and 194). (g2) Adversarially audit the composed
chain as ONE statement — links from three pens have never been
audited together.
The joint once named weakest is now PINNED by exact computation
(`evidence/seed_convention_probe.py`, 220 blocks, modulus `2^700`):
the TM driver's `n*`, the confinement ledger's `ν`, an independent
parity-step cylinder, and the displayed Mahler expression are all
EQUAL as original-`x` residues — the typed identity is
`ν = n* = −287/115 + (4/27)·F₂(128/243)`, with the −1 shift living
only in the `z`-coordinate (`z* = n* + 1`, `ν = z* − 1`). The literal
phrase "ν = n* − 1" read against the driver's `n*` is FALSE (exact
residue gap 1); any consumer composing through that sentence composes
through a falsified display.

## Scope, wall pricing, battery

NON-PROMOTABLE to the adaptive quantifier — subclass ground (the
route's own fence; gap_a scoping verbatim). Sign-site: the deposit
`2^{N_i}(3^d − 2^d)` in the seed series — flipping it negates the
seed (twin transport); the conclusion is divergence-only and
wall-scoped. Battery: (a) tail condition PASS; (b) twin-safe by
scope, sign leg explicit; (c) the ghost exits at the first transition
— letters ARE v₂(x+1) demands; (d) executable = the two evidence
drivers. What landing buys: the first aperiodic inhabitant of the
immune stratum's kill cell (the exact cell the deficit-partition
RULING charges with the non-archimedean obligation), the worked
p-adic bridge `mahler_holonomic_pincer` owes itself, and a
calibration witness for any future Φ-rate instrument.

## Probe record and the corner extension

Both first probes are executed and green (drivers re-run exit 0 via
`evidence/run_suite.py`):

- **Convention check:** the seed conventions agree at the typed
  identity above; the literal off-by-one is falsified exactly (gap 1
  mod `2^700`). Gap g2's audit obligation stands, minus that joint.
- **Corner instance F(256/243) — the collapse FIRES:** at
  `μ = 2⁸/3⁵`, `den(B_k(μ)) = 13·(3^{5·2^{k−1}} + 2^{8·2^{k−1}})`
  exactly for all `1 ≤ k ≤ 10`, with one-level polynomial collapse,
  exact error valuation `v₂(F₂(μ) − B_k(μ)) = 8·2^k`, and strict
  height margins (integer margin `8·2^k − bitlen(H(B_k))` = 0, 8, 24,
  56, 120, 248, 505, 1017, 2041, 4089); the point margin `2^16 > 3^5`
  is exact (`evidence/corner_collapse.py`). The balanced-subclass
  extension's first step is taken.
- **All-k candidate proof (author-produced, audit owed):**
  `evidence/corner_deepening_proof.txt` closes the corner instance
  for every `k` (TM prefix-polynomial identification, prime-by-prime
  coprimality, alternating-summand bound `|B_k(256/243)| < 10`,
  rationality contradiction); finite shadows independently re-checked
  through `k = 12` (`evidence/deepening_audit.py`).
- **Same-function point criterion (author-produced, audit owed):**
  `evidence/same_function_generalization.txt` — for the standard TM
  series and `α = 2^r/3^s`, `2^{2r} > 3^s` forces `F₂(α) ∉ Q`, by the
  same reduced denominator `|3^s − 2^r|·((3^s)^m + (2^r)^m)` and
  valuation `2rm` grammar. Includes the flagship `(r,s) = (7,5)`
  (margin `2^14 > 3^5`) and the corner `(8,5)`. Finite shadows pass
  on four above-threshold points; two below-threshold controls
  develop negative height margins as expected
  (`evidence/generalization_audit.py`). Scope honesty: one function's
  point family — it does NOT supply other balanced codes' Mahler
  systems (those still require per-code identity work).

**Next probe.** The composed-chain audit (g2) in fresh context —
the convention joint is discharged; the remaining audit surface is
the three-pen composition itself plus the all-k collapse and
same-function candidate proofs above.

## Standing

**Verdict: both author-candidate memos HOLD** — a placement verdict,
not a tier promotion; both remain tier-0 candidate proofs. The
line-by-line audit ran in all three review passes: walked line by
line in the first pass (the Mahler collapse
`B_k = D_k/((1−z)(1+z^m))`, the all-prime denominator reduction, the
exact Q2 error valuation `2r·2^{k−1}`, uniform rational-approximant
bounds in both real regimes, the cross-numerator rate contradiction
exactly when `2^{2r} > 3^s`); independently re-walked in the second
pass (all four coprimality legs and the alternating-ratio bound
re-derived, the corner constants exact); machine-witnessed and
confirmed in the third pass (error valuation `r·2^k` and exact denominators
`δ·(3^{5m} + 2^{rm})` at `(7,5)` and `(8,5)` for `k ≤ 4`).

**Dependency correction, binding on any consumer.** The
same-function memo is the theorem — irrationality at every
`α = 2^r/3^s` with `2^{2r} > 3^s` — and the corner memo is its
`(r,s) = (8,5)` worked specialization sharing the same formal
collapse: a theorem and its worked specialization, never two
independent proofs, and never citable as independent support.

**No novelty language.** The Wang 2006 record above stands — a
published match at the flagship point whose statement is read and
whose proof audit is owed. Neither memo files with novelty language.
Read against Theorem 1 as printed (p. 188), the hypotheses depend on
the point only through `0 < |α|₂ < 1` and `g(α^{2^k}) ≠ 0`, with
`g = Q_0 = (1−z)(1−z²)` here; both hold at every `α = 2^r/3^s` with
`r ≥ 1`, so Theorem 1, if it holds, gives `F₂(α)` transcendental at
every such point, the general `2^{2r} > 3^s` criterion included.
On 2026-10-07 this record was brought to the Wang 2006 card and the
print: the primary-source read of the statement is done, the proof
audit is what stays owed, and the paper's reference list names
Molchanov 1983 but no Xu–Wang 2004 paper. The
series-definition correction recorded above (G vs F) was
independently confirmed: the two series are affinely related over Q,
so irrationality at a point transfers between them — the defect was
presentational, never mathematical.

**Scope of the audit.** The audits cover the two memos only — a
point-family irrationality calibration for one function. The seed
identity and the seed-to-`Φ` implication remain separate tier-0
carriers, and the composed-chain audit (g2) stays the posed next
probe.

**Evidence rerun.** The route's gate (`evidence/run_suite.py`, the
five-leg byte-stable suite) re-ran exit 0 with its marker
`TM EVIDENCE SUITE PASS` in each of the three review passes.

**Provenance.** The verdicts above were produced in a first review
pass, held in an independent second pass, and confirmed in a third;
the route author's own assessments were inputs to the review, never
conclusions.
