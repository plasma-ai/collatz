---
name: spine_potential/L528_g2_prime_top_density_kill/routes/tm_code_seed_transcendence
desc: |
  Kill the Thue-Morse member of the immune family by 2-adic
  irrationality of one Mahler value: n*(W_TM) = -287/115 +
  (4/27)F(128/243) exactly (machine-verified), so F_2(128/243) not in
  Q forces no realizer, hence Phi_j -> infinity on W_TM. The import is
  resolved two ways: Wang 2006 Thm 1 matches every hypothesis at the
  instance (primary read owed), and a denominator-collapse discovery
  makes the approximants Liouville-quality — a one-page mechanical
  candidate lemma. Non-promotable subclass ground.
status: open
created: 2026-08-01T04:27:20Z
updated: 2026-08-01T04:30:47Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/tm_code_seed_transcendence

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/tm_code_seed_transcendence/evidence/_index|evidence/]]: Exact drivers for the TM seed-transcendence route: main.py (the
16-check seed-identity driver: n*(W_TM) = -287/115 + (4/27)F(128/243)
at 2-adic precision 2^700 with mutation teeth) and
padic_mahler_instance.py (the [W1]-[W10] instance suite: Wang-2006
hypothesis legs, exact error valuation 7*2^k, denominator collapse,
Liouville margin; 26 exact checks). Both exit 0 at adoption.

***

A route to the first aperiodic kill inside the immune stratum's
non-archimedean cell: the Thue-Morse germ W_TM (depths from the
balanced 2-automatic code) admits no integer realizer — equivalently
Φ_j(W_TM) → ∞ — if one number is 2-adically irrational. Tier-0 lead
language throughout; every carrier is named at its live ledger tier.

## The kill chain

1. **The exact seed identity (machine-verified).** The canonical
   2-adic seed of W_TM satisfies
   `n*(W_TM) = -287/115 + (4/27)·F(128/243)`, where `F` is the Mahler
   series `F(z) = Σ z^{2^k}·Π_{i<k}(1 − z^{2^i})` with functional
   equation `F(z) = (1−z)·F(z²) + z`. Verified at 2-adic precision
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
     statement was obtained from Bundschuh's signed zbMATH review plus
     the journal abstract — the paper is paywalled and the
     PRIMARY-SOURCE READ IS OWED before this route consumes it. Shelf
     verdicts beside it: Nishioka LNM 1631 FAILS at completion
     (statements over C; its proof skeleton is the engine),
     Adamczewski–Faverjon/Philippon FAIL at completion as published
     (strongest future transport door), Fernandes FAILS at field
     (char-p function fields).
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
     obligation graded mechanical and every constant exact in the
     driver.

## Posed sub-problem

(g1) Write the candidate lemma page: obligations (O1)–(O5) with the
residue-pairing proof of the collapse law, `evidence/main.py` :=
`padic_mahler_instance.py` trimmed to (O1)–(O5). Death condition: an
arithmetic error in the general-k collapse proof (the k ≤ 10
verification bounds the risk); on that death the SAME gap re-fills by
the Wang 2006 import, at the price of the primary-source read plus a
proof audit of one 8-page paper (Molchanov 1983 and Xu–Wang 2004
behind it). (g2) Adversarially audit the composed chain as ONE
statement — links from three pens have never been audited together;
the weakest joint is the seed-object convention shift (n* vs
ν = n* − 1), a one-line off-by-one to pin first.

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

## First probe

Re-run both evidence drivers in one session and check the two
conventions' seed objects agree (the n* vs ν = n* − 1 shift): the
cheapest decisive test of gap g2's weakest joint. Then the corner
instance F(256/243) collapse check (the balanced-subclass extension's
first step; expected `13·(3^{5·2^{k−1}} + 2^{8·2^{k−1}})`-type
denominator by the same residue pairing).
