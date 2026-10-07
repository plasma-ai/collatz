---
name: theory/g0_cycles/L531_deficit_ledger_trichotomy
desc: |
  L531 (deficit ledger + survivor trichotomy): the word-side
  determinant deficit at the corner is exactly 11255.667 bits at
  rung 92, +121.14 bits/rung in generation 1, quadratic envelope
  2·log2(log2 3)·m^2; procurement crossover m* = 102 as a
  calibrated-model verdict; and LEMMA T — every two-block translate
  family's mod-p survivor set is empty, everything, or one class mod
  ord_p(2/3) — with the all-survive branch realized at p = 7, p = 13,
  and the corner prime 17218217. Proved; map: Syr.
tags: []
sources: []
id: L531
statement: |
  On the corner ladder of upper best approximations p_n/q_n of
  log2 3 (cells (K, A) = (q_n, p_n) with Delta = 2^A - 3^K > 0; the
  level-43 corner cell is (205632218873398596256,
  325919355854421968365), whose determinant's only known prime is
  17218217 = 24.0374 bits), with
  W(m) = log2[C(K-1, m-1)·C(A-K-1, m-1)] the m-block word census at
  the rung-m corner cell and Def_word(m) = W(m) - (known ledger bits)
  the word-side determinant deficit, and with S(w) =
  sum_i 3^{K-1-i} 2^{c_i} the carry sum (x·Delta = S(w) on any cycle
  element): (i) Def_word(92) = 11255.667 bits at (corner, 92) — the
  three-decimal print of the exact big-integer census less the
  ledger (W(92) = 11279.7041, ledger 24.0374).
  (ii) W(93) - W(92) = 121.14 bits — the deficit grows +121.14
  bits/rung within generation 1. (iii) Quadratic envelope: under the
  pinned ceiling model, W(m) = 2·log2(log2 3)·m^2·(1 + o(1)) —
  the 1.3288·m^2 envelope as printed (truncation; the five-digit
  constant is 1.32890), measured 332284.1 at m = 500. (iv) Procurement crossover m* = 102, a calibrated-model
  VERDICT, not a bound: the level-45 corner
  (31150961018190238869556, 49373105075258054570781) enters at rung
  102 with threshold T = 3^K/Delta = 2.505629422e24 = 2^81.0514, and
  under the banded 2x/bit calibration anchored at the certified
  $7K/2^74 edge its floor price is $0.93M — 9.3x the $100K gate —
  permanent within the declared model (corner thresholds
  nondecreasing, verified per-rung 92..500); the certified floor is
  the $7K anchor alone. (v) LEMMA T (two-block translate rigidity):
  for any cell, any m-block skeleton, any transfer pair i < j, the
  translate family w_s (k_i + s, k_j - s) satisfies
  S(w_s) = C0 + C1·(2/3)^s exactly with s-free rationals C0, C1;
  corollary (survivor trichotomy): mod any prime p | Delta,
  p not in {2,3}, the survivor set of every two-block translate
  family is EMPTY, EVERYTHING, or exactly one class
  s == s* (mod ord_p(2/3)) — the per-family kill fraction
  (1 - 1/ord_p(2/3)) holds ONLY in the one-class branch. The
  all-survive branch (C0 == C1 == 0 mod p) is REALIZED: at p = 7 on
  cell (6,12) (five translates, S = 3619..889, all divisible by 7),
  at p = 13 | Delta_47 on the level-47 corner cell
  (1752190149218482586763461, 2777155680644301964114340) at rung 93,
  and at the corner prime 17218217 on the level-43 corner cell at
  rung 93 (million-member families, C0 == C1 == 0). The corner-prime
  flicker family (strata f: blocks (s, 2^{f-1}, rest; 1^f, slack),
  C0 = 3^K - 2^{K+f}, C1 = 3^{K+2}(1 - (8/9)^f)) realizes the
  one-class branch at generic strata and the empty branch at its
  degenerate strata f == 0 (mod ord_p(8/9) = 8609108), and its
  all-survive branch is provably empty at every stratum
  (3^K - 2^K == 10992628 != 0 mod p). [map: Syr]
status: proved
tier: 0
depends_on: [L371]
created: 2026-07-24T12:10:00Z
updated: 2026-10-07T20:13:12Z
---

# theory/g0_cycles/L531_deficit_ledger_trichotomy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L531_deficit_ledger_trichotomy/_proof|_proof]]: The complete derivations behind L531: the D1 block form of the
carry sum, Lemma T and the survivor trichotomy, the realized
all-survive certificates at p = 7, p = 13, and the corner prime
17218217, the flicker family's closed forms and the emptiness of
its all-survive branch, the exact deficit arithmetic, the
quadratic envelope, and the crossover model with its declared
calibration and honesty riders.

[[theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence/_index|evidence/]]: Machine evidence for L531, exact where the clause is exact: the
corner ladder re-derived from an exact log2 3 enclosure, the exact
binomial censuses behind Def_word(92) = 11255.667 and the +121.14
increment, the envelope constant and W(500), the crossover model's
entry rungs and per-rung threshold monotonicity, exact Lemma T
fits, the trichotomy scan, freshly constructed all-survive
families at p = 13 and 17218217 with perturbation controls, and
the flicker family's strata.

***

**Significance.** Two facts govern the congruence route at the corner:
what the determinant demands, and what the ledger can collect. This
claim prices both exactly. The demand side is the deficit: at the
rung-92 corner cell the word census is 11279.7041 bits against a
ledger of one 24-bit prime — Def_word(92) = 11255.667 bits, growing
+121.14 bits per rung while the corner cell holds and quadratically
(2·log2(log2 3)·m^2) across generations, against a supply of roughly
one bit per doubling of sweep spend. The economics side is the
crossover: under the declared calibration the first rung whose floor
price exceeds the whole $100K gate is m* = 102, the level-45
corner's entry rung — and the crossing is permanent within the model,
so procurement's total reach ends at the level-43 fan. The supply
side is LEMMA T: the exact rigidity S(w_s) = C0 + C1·(2/3)^s makes
every two-block translate family's mod-p survivor set a trichotomy —
empty, everything, or one class mod ord_p(2/3) — so a ledger prime's
kill fraction is per-family, NOT uniform: the all-survive branch is
realized in nature, at a tiny natural cell (p = 7), and at both
corner cells at the banked ledger primes themselves, at rung 93,
inside generation 1. Lemma T is the per-family refinement of the
residue-sieve constraint that
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0]] consumes at its (U7)
clause — the genuinely reusable piece: any classification of
bottom-slice words into two-block translate directions feeds the
survivor law as-is.

**What this claim replaces, and does not.** A deficit ledger stated
before this claim asserted the compression "each ledger prime kills
a (1 - 1/ord) fraction of every family at every rung"; that
statement is false (the all-survive branch above) and was refuted
as worded — see the disclosure in the
[[theory/g0_cycles/_index|chapter digest]]. This claim carries the surviving
arithmetic with the census law stated correctly, in trichotomy form,
and the price relabeled from an asserted bound to a calibrated-model
verdict. Nothing here restates the sub-threshold emptiness or strip
machinery: the threshold identities, strip closure, and corner
certificates live on [[theory/g0_cycles/L371_t_equals_f/_index|L371]]
(depended on for T = 3^K/Delta and as the strip-side companion; the
flicker analysis reuses L371's g = 0 certificate residue 10992628 in
its second role). The corner prime's kill-instrument role is L371's;
its conductor role is [[theory/g0_cycles/L372_area1_shell/_index|L372]]'s;
its ledger-pricing role lives here.

**Scope and honesty.** Clauses (i), (ii), and (v) are exact: integer
censuses, an exact rational rigidity identity, and machine-realized
branch certificates. Clause (iii) is an asymptotic law whose corner
selection consumes the pinned ceiling model. Clause (iv) is declared
in-statement as a calibrated-model verdict: the calibration bounds
cost growth from above, so no artifact certifies a growth lower
bound — the certified floor is the $7K anchor, and the crossover
survives as an economics estimate needing a true per-bit factor
>= 1.458 over the 7.05 bits from anchor to threshold. The trichotomy
weakens uniform ledger pricing in principle, not just at contrived
inputs: the random small-cell scan realizes all three branches. The
all-survive counterexample families are not flicker families; the
flicker family's own degenerate classification (empty, never
all-survive) is proved in [_proof.md](_proof.md) and both coexist.

**How to verify.** [_proof.md](_proof.md) derives everything from the
carry-sum definition: the D1 block identity, Lemma T and the
trichotomy, the construction recipe for all-survive families
(separator = ord_p(2) kills C1; one discrete log kills C0), the
flicker closed forms, the census formula, the envelope asymptotics,
and the crossover model with its riders. `evidence/main.py`
re-verifies every number from scratch — the corner ladder from an
exact log2 3 enclosure, exact binomial censuses, the ledger prime's
orders, entry rungs and per-rung threshold monotonicity, exact
Lemma T fits, the trichotomy scan, both corner-cell constructions
with perturbation controls, and the flicker strata. ~10 s in
`--quick`, ~1 min full.

**Standing.** Recorded by its author (tier 0): the derivations in
[_proof.md](_proof.md) and the evidence leg green in both modes,
awaiting an independent adversarial pass. The statement is designed
against the failure mode that killed its predecessor: every clause
that is a model statement says so in-statement, and the census law is
stated only in the form the mathematics supports. On 2026-10-07 the
statement's level-43 clause was corrected from "the single known
corner-ledger prime 17218217" to "whose determinant's only known
prime is 17218217", since 9343 | Delta_45 (L371) and 13 | Delta_47
(clause (v)) are known corner primes too (the proof's section 6).
On 2026-10-07 the proof's adjacent-pair closed form in Lemma T was
corrected from C1 = 3^{K - k_i} 2^{k_i} (2^{l_i} - 1), right only
for the pair (1, 2), to C1 = 3^{K_{>i}} 2^{A_{<i} + k_i} (2^{l_i} - 1);
section 4 uses the pair (1, 2), so its constructions are unchanged.

## Roadmap

- [x] Deficit arithmetic exact (11255.667 bits at rung 92, +121.14
  bits/rung, quadratic envelope); Lemma T and the survivor
  trichotomy proved, with the all-survive branch realized at p = 7,
  p = 13, and the corner prime.
- [x] The predecessor's false uniform-kill compression refuted as
  worded and replaced: model clauses declared in-statement, the
  census law stated only in trichotomy form.
- [x] Evidence green in both modes, every number re-verified from
  scratch.
- [ ] Independent fresh-context adversarial verification (tier
  0 -> 1).
- [ ] The crossover clause (iv) remains a calibrated-model verdict:
  a true per-bit cost growth factor >= 1.458 over the 7.05 bits from
  anchor to threshold would upgrade it from estimate toward bound —
  the certified floor is the $7K anchor alone.

**Next:**

1. The adversarial pass — the card's standing names it as the one
   step outstanding for the proved clauses.
2. Feed Lemma T its consumers: any classification of bottom-slice
   words into two-block translate directions applies the survivor
   law as-is (the per-family refinement RC-0's (U7) clause
   consumes).
3. Harden clause (iv)'s calibration if a growth lower bound is ever
   wanted; nothing in the current artifacts certifies one.

## Research

Approaches and exploratory work concerning L531 are collected in
[[research/g0_cycles/deficit_ledger_trichotomy_l531/_index|its research collection]].
