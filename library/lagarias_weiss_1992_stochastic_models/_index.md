---
name: lagarias_weiss_1992_stochastic_models
title: "Lagarias–Weiss (1992): two stochastic models"
desc: |
  Original probabilistic-model source for trajectory heuristics; no deterministic theorem imported.
tags: []
sources: []
license: unstated
created: 2026-09-05T00:00:00Z
updated: 2026-10-13T05:32:04Z
---

# Lagarias–Weiss (1992): two stochastic models

[[_index|..]]

***

Jeffrey C. Lagarias and Alan Weiss, *The 3x+1 Problem: Two Stochastic Models*, The Annals of Applied Probability **2**(1) (February 1992), 229–261. The [author's publication list](https://websites.umich.edu/~lagarias/PUBLICATIONS/papers.html) identifies the article; the [journal issue record](https://www.jstor.org/stable/i348835) identifies the issue. Deposit or revision dates are not asserted without verified primary metadata; the DOI below is Project Euclid's record.

**Read status: claims checked** for Theorems 2.1–2.4 (printed pp. 234, 237, 238
and 240) with the random-walk model's definitions and its stopping and excursion
functionals (pp. 233–234), the moment generating function (2.12) and the rate
function of Lemma 2.2 (pp. 235–236) and the unnumbered two-segment passage (p.
239), for Theorem 3.1 (p. 243) with the tree and pruning definitions and Lemma
3.1 (pp. 240–242), and for the Section 1 definitions (1.1)–(1.3) and ρ, the
bounds (1.4)–(1.6) with δ ≤ log 2 and σ∞(n) ≥ log n/log 2, the O(log n)
heuristic sentence, the identity (1.7), Conjectures 1–3 and the disclaimer
quoted below (pp. 229–232). Everything was read on page images rendered from the
scan, which has no text layer; file page = printed page − 228. No proof was
verified: the proofs of Theorems 2.1 and 2.2 (pp. 234–237) were paged through
only to locate their Chernoff and Borel–Cantelli steps, the print gives Theorem
2.3 a sketch and omits Theorem 2.4's proof. Theorems 3.2–3.4, Corollary 3.1,
Theorems 4.1, 4.2 and 6.1, the numerical tables and the Section 5 comparison
with computed records were paged through to frame this digest, not checked
clause by clause; no consumer relies on them and they stand unread in the
anatomy's grades. Nothing is imported into theory; every constant below is
either a model constant or a deterministic bound about the shortcut map, as
marked.

**What the paper does.** The map is the shortcut function T of display (1.1), p. 229: n/2 at even n and (3n+1)/2 at odd n, on the positive integers. The total stopping time σ∞(n) is the least k ≥ 0 with T^(k)(n) = 1, infinite when there is none, and the maximum excursion t(n) is the largest iterate, infinite for an unbounded trajectory. Logarithms carry no base in the print; the printed decimals are those of the natural logarithm. Three deterministic constants organize the paper (p. 230): the stopping constant γ, the upper limit of σ∞(n)/log n over the n with finite stopping time (1.2); the growth constant δ, the upper limit of (log N_k)/k where N_k counts the n with σ∞(n) = k (1.3); and the maximum excursion constant ρ, the upper limit of log t(n)/log n, finite only if no trajectory diverges. The paper's rigorous statements about the map itself are few: γ ≥ (log 2 + log 3)/(log 2)^2 ≐ 3.72931 (1.4) and ρ ≥ log 3/log 2 ≐ 1.58496 (1.5) from the trajectories of 2^k − 1, δ ≤ log 2 from the two-preimage bound, and ¼ log 2 ≤ δ ≤ ½ log 3 ((1.6), proved as (3.7) on p. 243); the Terras–Everett parity-vector periodicity (Proposition 2.1, p. 233); Lemma 3.1 (p. 242) comparing the pruned and unpruned backward trees; and the exact leaf count of Theorem 3.1 (p. 243). Everything else is a theorem about one of two stochastic processes: independent random walks imitating T modulo powers of 2 (Section 2), and multitype branching random walks imitating the inverse map modulo powers of 3 (Section 3). Section 4 proves that the two models share their stopping constant, γ_RW = γ_BP ≐ 41.677647 ((1.7), p. 231; Theorem 4.1, p. 251). The paper's own conjectures for the map are Conjecture 1, γ = γ_RW = γ_BP (p. 231); Conjecture 2, (log N_k)/k → log(4/3) (p. 232); and Conjecture 3, ρ = 2 (p. 232). The print says of its models that they "prove nothing about the behavior of iterates of the 3x + 1 function" (p. 231); the corpus reads every model law below under that sentence. Section 5 (pp. 253–256) compares the predictions with the record tables of Leavens (1989) for n ≤ 10^11, and Section 6 (pp. 256–260) studies greedy backward searches for large σ∞(n)/log n together with their branching-process models.

**The random walk model (Section 2).** For each n ≥ 1 an independent walk Z*(n, ·) starts at log n and at every step moves by −log 2 or by +log(3/2), each with probability ½ (p. 233); the analysis uses Z(n,k) = log n − Z*(n,k), a sum of k independent steps X taking the values log 2 and log(2/3) with probability ½ each, with drift E[X] = ½ log(4/3). The model's stopping time σ∞(ω_n) is the first k ≥ 1 with Z(n,k) ≥ log n and its excursion t(ω_n) is the supremum of exp Z*(n,k) over k ≥ 0, both set to +∞ where undefined and both finite almost surely (p. 234); the expected crossing time is (½ log 4/3)^{-1} log n ≐ 6.95212 log n ((2.2), p. 233), the print's heuristic for a typical σ∞. The rate function is g(a) = sup over real θ of aθ − log M(θ), with M(θ) = ½(2^θ + (2/3)^θ) ((2.5) and (2.12)); Lemma 2.2 (p. 236) shows g finite, nonnegative and strictly convex on log(2/3) < a < log 2 with g(½ log 4/3) = 0, and Chernoff's bound (2.9) prices Prob[S_m ≥ ma] ≤ exp(−g(a)m) for a ≥ E[X], with the reverse inequality only at exponent g(a) + ε ((2.10), (2.11)).

- *Theorem 2.1* (p. 234): almost surely the upper limit of σ∞(ω_n)/log n is γ_RW, the unique γ > (½ log 4/3)^{-1} with γ g(1/γ) = 1; numerically 41.677647. Proof pp. 234–237 by Chernoff bounds, the ballot-theorem sharpening Lemma 2.1 and Borel–Cantelli.
- *Theorem 2.2* (p. 237): for (½ log 4/3)^{-1} < α < γ_RW the expected number of n ≤ x with σ∞(ω_n)/log n ≥ α is at most (1 − αg(1/α))^{-1} x^{1 − αg(1/α)} (2.18), and for every ε > 0 at least x^{1 − αg(1/α) − ε} once x ≥ x_0(ε) (2.19). Table 1 (p. 238) tabulates αg(1/α) from 0 at α = 6.952119 to 1 at α = 41.677647, beside the density ratio r(α), the fraction of odd iterates in a trajectory with σ∞ = α log n, which the print defines as the share of log(2/3) steps in a walk stopping after α log n steps and writes as (1/α + log 2)/log 3; the column's values (0.500000 at α = 6.952119, 0.609090 at α = 41.677647) and that definition fit (log 2 − 1/α)/log 3, while the printed formula gives 0.7619 and 0.6528 there. The formula is recorded as the print's and not corrected.
- *Theorem 2.3* (p. 238): almost surely the upper limit of log t(ω_n)/log n equals ρ_RW = 2. The print only sketches how the constant arises (pp. 238–239): the cheapest climb to a given height has constant slope a* = ¾ log 3 − log 2 ≐ 0.1308.
- *The two-segment passage* (p. 239, unnumbered, opened by "It can be shown that" and given no proof): nearly all walks with t(ω_n) > n^{2−ε} climb at slope β_1 = ¾ log 3 − log 2 ≐ 0.1308 for about β_1^{-1} log n ≐ 7.6445 log n steps before descending at a slope printed as β_2 = (½ log ¾)^{-1} ≐ −0.1453, with scaled total length β_1^{-1} + β_2^{-1} ≐ 21.5487; Table 3's model row (p. 254) prints 2.000, 7.645 and 21.55, and the text there predicts σ∞(n) ~ 21.55 log n for the n with t(n) = n^{2+o(1)}. The corpus's arithmetic check of the printed passage: ½ log(3/4) is −0.1438 and its reciprocal is −6.952; only the slope −0.1438, the walk's mean drift, gives a descent of 2 log n/0.1438 ≐ 13.904 log n steps and the printed total 21.5487 ≐ 7.6445 + 13.904, while the decimal −0.1453 gives 21.41 and the printed step count β_1^{-1}(2 log n) gives 15.29 log n. The passage is read here as slopes 0.1308 and −0.1438 with vertices (7.6445, 2) and (21.5487, 0); the printed decimal −0.1453 and the exponent −1 on the second slope are recorded as the print's and not corrected.
- *Theorem 2.4* (p. 240): the expected number of n ≤ x with log t(ω_n)/log n ≥ 2 − α equals x^{α(1+o(1))} as x → ∞. The range 0 ≤ α < 1 is fixed by the sentence introducing the theorem (p. 239), the print attaches "almost surely" to this expectation, and the proof is omitted as similar to Theorem 2.2's.

**The branching model and the duality (Sections 3–4).** The backward tree of T from 1 has the n with σ∞(n) = k at level k; N(k) counts that level, H(k) is its least label, and γ equals the upper limit of k/log H(k) ((3.1), p. 240). Removing every label divisible by 3 gives the pruned tree, generated from 4 by the inverse map (3.2) on residues modulo 9 (p. 241); Lemma 3.1 (p. 242) gives, for every k ≥ 1, N(k)/k ≤ N*(k) ≤ N(k) and H(k) ≤ H*(k) ≤ 4H(k), so γ can be computed from the pruned tree (3.5). Theorem 3.1 (p. 243, display (3.8)) is an exact deterministic count: over the residue classes m modulo 3^{k+1} not divisible by 3, the depth-k pruned trees have 2 · 4^k leaves in total, so a class drawn uniformly has (4/3)^k expected leaves; the unpruned analogue, 4^k leaves over all classes modulo 3^k, is stated on p. 244 without proof. The model processes B[3^j] (p. 245) are multitype branching random walks on 2 · 3^{j−1} types; B[1] has one type, whose individual has one child displaced by log 2 with probability 2/3 and two children displaced by log 2 and log(2/3) with probability 1/3. Read for framing only: Theorem 3.2 and Corollary 3.1 (pp. 246–248) give (4/3)^k growth of the generation counts and δ_BP = log(4/3); Theorem 3.3 (p. 248) gives E[N_k] = (4/3)^k for B[1]; Theorem 3.4 (p. 249) gives the asymptotic first birth β_BP ≐ 0.02399, the positive root of the rate function (3.15), and γ_BP = 1/β_BP; Theorem 4.1 (p. 251) proves γ_RW = γ_BP from the duality M_BP(θ) = M_RW(−θ − 1) (4.3); Theorem 4.2 (p. 252) counts the B[1] progeny of size at most t as t^{1+o(1)}; Theorem 6.1 (pp. 256–257) gives the greedy algorithm's limiting constants β(d), tending to β_BP.

**Consumers and the print.** The hooks below name every page outside this folder that uses the paper. The navigation pages [[collatz_stochastic_models|the stochastic-models shelf]] and [[reading_routes|the reading routes]], [[../wiki/research/g2_divergence/b1/_index|the b1 program index]] with [[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/_index|L192's approach page]] and [[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/_index|its leads index]], and [[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/adverse_selection_wald_mechanism/_index|L526's Wald-mechanism lead]] name the paper as literature context and transcribe no statement; the last describes it as estimating stopping times of random inputs, which fits Section 2.

- [[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|L192's rrw_extremal_shapes lead]] cites Theorem 2.3 for the maximum-excursion law and takes the stratum law and the two-segment shape from the Kontorovich–Lagarias restatement. The print agrees: the excursion law is Theorem 2.3 alone (Theorems 2.1 and 2.2 concern the stopping time), t(ω_n) is the walk's maximum as the lead says, and the lead quotes the shape's printed numbers (0.1308, 7.645, −0.1453, 21.55), records the printed descent slope −0.1453 as a misprint and reads the descent at −0.1438 = ½ log(3/4), the reading this card takes above. One record differs in form only: the lead's stratum law reads x^{α(1−o(1))} where Theorem 2.4 prints x^{α(1+o(1))}, the same statement since o(1) carries no sign. The lead's closing hook carries this card's read status.
- [[../wiki/research/wall/wallb/d1/bs4_corridor_bar_l225/leads/rrw_band_pricing/_index|L225's rrw_band_pricing lead]] prices the corridor band with Theorem 2.2 through the survey's Theorem 4.2, written as a two-sided count x^{1 − αg(1/α) + o(1)} on the range (½ log 4/3)^{-1} < α < γ_RW, with g and M as in (2.5) and (2.12). The print agrees on range, rate function and moment generating function; the o(1) compresses (2.18)'s constant factor (1 − αg(1/α))^{-1} and (2.19)'s x^{−ε} for x ≥ x_0(ε). Its per-seed window cost e^{−g(a)L} is Chernoff's bound (2.9), valid for a ≥ ½ log(4/3), with the reverse inequality only at exponent g(a) + ε.
- [[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]] names the believed stopping-time witness as of order log n and takes its page pins from this card: the O(log n) heuristic in an averaged sense (p. 230), the deterministic floor σ∞(n) ≥ log n/log 2 (p. 230), Conjecture 1 with γ_RW ≐ 41.677647 ((1.7), p. 231; Theorem 2.1, p. 234), and the maximum excursion t(n) as a quantity distinct from the stopping time, whose model law is the power n^2 (Theorem 2.3, p. 238; Conjecture 3, p. 232). The print agrees with each pin and states no Θ(log n); its expected crossing 6.95212 log n (2.2) is the model's heuristic for a typical σ∞, not a statement about the map.
- [[applegate_lagarias_1995_tree_distribution/theorem_6_1|The Applegate–Lagarias Theorem 6.1 page]] credits its unconditional mean identity to this paper; that identity is Theorem 3.1 in the form (4/3)^k per residue class, and the two records agree.
- [[kontorovich_lagarias_2009_stochastic_models/rrw_statement_locators|The Kontorovich–Lagarias statement locators]] record the survey's attribution of its Theorems 4.1–4.4 to this paper's Theorems 2.1–2.4. The correspondence holds statement by statement, with three differences of form: the survey's Theorem 4.3 includes the almost-sure finiteness of every t(n; ω), which the print states on p. 234 outside Theorem 2.3; its Theorem 4.4 has 0 < α < 1 and x^{α(1−o(1))} where the print has 0 ≤ α < 1 and x^{α(1+o(1))}; and its two-segment slopes and vertices reproduce the print's decimals, tension included. The [[kontorovich_lagarias_2009_stochastic_models/_index|survey card's read status]] records this paper as claims checked on this card.
- [[barina_2025_improved_verification_limit/_index|Barina's 2025 report]] cites the paper for the prediction that the peak of a path-record trajectory grows like n^2; that is Theorem 2.3 read through Conjecture 3, and Table 3 (p. 254) is the paper's own comparison with the records then known.

This original model paper belongs beside the later surveys of probabilistic Collatz heuristics. Its value is in locating which predictions come from specified random processes, allowing a reader to distinguish the modeling assumptions from properties of the actual integer map. It also provides the historical source cited for path-record heuristics in [[barina_2025_improved_verification_limit/_index|Barina's 2025 computational report]]. Agreement with a finite list of records is evidence about that comparison, not proof that the random process represents every trajectory.

Before consuming a model theorem, identify the underlying distribution, independence assumptions, stopping convention, and whether its conclusion is almost sure, in expectation, or an asymptotic probability estimate. A theorem for random walks or random trees does not automatically transfer to deterministic Collatz iterates. Any such transfer requires an explicit argument with its own standing.

**Unread.** The proofs of every theorem; Theorems 3.2–3.4, Corollary 3.1, Theorems 4.1, 4.2 and 6.1 beyond the framing above; the r(d) recursion (6.5)–(6.6) with its subadditivity (6.7), and Tables 2 and 5–8; Figures 1–3; the empirical comparisons of Section 5 beyond the model rows of Table 3 (p. 254) and Table 4 (p. 255, model row 41.68); and the cited sources Biggins (1976, 1977), Chernoff (1952) and Leavens (1989), none held. Vyssotsky (1987), also cited, is a private communication (p. 261) with no document to hold.

Project Euclid serves the article under DOI
[10.1214/aoap/1177005779](https://doi.org/10.1214/aoap/1177005779); its file is
the IMS/JSTOR digitization scan, fetched 2026-09-21 from
`https://projecteuclid.org/journalArticle/Download?urlid=10.1214%2Faoap%2F1177005779`:
33 PDF pages carrying the printed pages 229–261, with JSTOR's digitization
notice at the foot of the first page and no text layer on the scanned pages. No
explicit redistribution grant was verified. The copy read was
`lagarias_weiss_1992_stochastic_models.pdf`
(2,518,409 bytes). The publisher's edition prints no notice, the Crossref record
carries no license field, and the publisher's page could not be read on
2026-10-02 (DOI 10.1214/aoap/1177005779); the term is unstated. The scan is
the copy read for this card, on page images rendered from it. An
[author-uploaded full-text
location](https://www.researchgate.net/profile/Jeffrey-Lagarias/publication/265672392_The_3x_1_Problem_Two_Stochastic_Models/links/554a229a0cf29752ee7b4b9a/The-3x-1-Problem-Two-Stochastic-Models.pdf)
remains a second reading lead.


No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
