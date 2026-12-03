---
name: theory/g2_divergence/L13547_entropy_route_all_scale_count/evidence/verify/refutation_review/report
title: "Refutation review of L13547: all-scale predecessor count (entropy route)"
desc: |
  Refutation-charge whole-claim review of L13547 (the all-scale count
  of the entropy route), examined 2026-12-03 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: a sensitivity attack on the
  positive cylinder with the kernel bounds, the seed mass, the profile and
  the start-up sum recomputed by routes of the reviewer's own; the exact
  gates for every generation below 3000; the transport, terminal, census,
  clock and seed steps derived again; and the statements taken from Lau's
  preprint checked against the print, item by item and use by use.
  Findings: seven, none a defect of validity; three are gaps of
  presentation that the report repairs, and one shows that the hypotheses
  on Lau's preprint are stronger than the proof needs. Verdict:
  refutation-failed, on the reading that L13549 holds as stated.
tags: []
sources: []
created: 2026-12-03T04:24:25Z
updated: 2026-12-03T04:24:25Z
---

# Refutation review of L13547: all-scale predecessor count (entropy route)

***

**Verdict: refutation-failed.** The verdict reads L13549 and the cited statements of Lau's preprint as holding exactly as stated. Under the standing supplied for this review, L13549 is a tier-0 premise that the proof needs, so the audit in part (e) is not met until L13549 reaches tier 1 or higher (see (e)).

## Subject

- **Claim.** L13547, the all-scale predecessor count reached by the entropy route. Convention `[map: C and Syracuse S]`: `C(n) = n/2` for even n and `3n + 1` for odd n; on odd n, `S(n) = (3n+1)/2^(v_2(3n+1))`. Logarithms are natural.
- **Reviewer.** A fresh-context reviewer, not the author, given only this assignment. Model: Claude Opus 5.5. I had no part in building the claim or its proof.
- **Frozen subject.** Frozen 2026-12-03 at 02:44:42Z. Here `R` stands for `wiki/research/g2_divergence/positive_density_constant/entropy_route`. The paths are:
  - `wiki/theory/g2_divergence/L13547_entropy_route_all_scale_count/_index.md`: its `statement:` field and Statement section only.
  - `R/s02_offset_law_information.md`, `R/s03_real_distribution_bound.md`, `R/s04_adaptive_entropy_tail.md`, `R/s05_harmonic_recurrence.md`, `R/s06_continuous_reference.md`, `R/s07_inverse_words_transport.md`, `R/s08_fixed_length_prefixes.md`, `R/s10_terminal_crossing.md`, `R/s11_hellinger_census.md`, `R/s12_clocks.md`, `R/s13_all_scale_bound.md`.
  - `R/_index.md`: Section 1 up to the comparison with other constants, the section "How the argument runs", and the list of where each numbered item lives.
  - `R/evidence/`, whole.
  - `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`: its `statement:` field and Statement section only.
  - Pages 14, 15 and 61 of the held print of Lau's preprint (Hexagon 2610.00249 v2).

  I read all of these through the extraction `subject/` built for this review.

- **Scope.** The `statement:` field, the card's Statement section, and Theorem 1.1 of the index extract. Theorem 1.2 appears in the extract but is outside the claim, and its proof (Section 14) was not supplied.
- **Independent reasoning.**
  - I re-derived the proof of Sections 7, 8 and 10 to 13 in my own words, and checked Sections 2 to 6 line by line.
  - I wrote eight programs of my own, listed under "Programs" with their code, rerun commands and outputs. Where the author's evidence computes something, my programs take a structurally different route.
  - All programs run from the folder where they are filed, with the interpreter of the checkout at the frozen text (`<checkout>`; Python 3.14.6 with numpy and sympy): `nice -n 19 <checkout>/.venv/bin/python -I <file> [args]`.

## Independence

- **Separation from authorship.** My context was this assignment only. I took no part in writing the claim, its pages or its evidence, and I started no other agent.
- **Material read.** Everything in `subject/`:
  - `statement.md` and `route_index_extract.md`;
  - the eleven section pages;
  - `evidence/_index.md`, `evidence/main.py`, all ten files under `evidence/util/` (both C++ kernels included) and the two records under `evidence/assets/`;
  - `premises/L13549_statement.md` and `premises/lau_first_crossing_statements.md`;
  - the page images `p-14.png`, `p-15.png` and `p-61.png`, which I read directly.

  I also read `assignment.md` and `contract.md`.

- **Material not read.** I did not open the hand-off file, the folder `premises_lau`, any file of the checkout, or any other file on the machine. I did not search the web.
- **What I ran.**
  - The frozen evidence command, in both modes:
    - `--quick`: "ALL CHECKS PASS (14 checks)" in about 2 s.
    - Default: "ALL CHECKS PASS (15 checks)" in about 17 s.
  - My own programs, from a scratch folder, one at a time and at low priority.
- **Effects on the checkout.** By design, `main.py` writes the compiled kernels and fresh kernel records into `R/evidence/output/` of the checkout. I disclose this. I changed nothing else.
- **Frozen subject unchanged.** I assessed the frozen extraction. The evidence run reproduced the retained kernel records line for line and every figure quoted on the pages, which is consistent with the checkout standing at the frozen text.
- **Exposure.** There was no excluded communication or search. One indirect element: `main.py` imports `Checker` and `evidence_parser` from a repository module `tools` outside the evidence folder. It ran as part of the evidence command; I did not read it. It only records pass or fail and parses arguments.

## (a) Restatement

Fix the integers

- `K = 240000 * (2 * 3^327501 + 1)`, which is divisible by 10;
- `D_all = 2^(71 + 21K/10)`.

Assume Vandehey's Theorem 5.1 (which enters through L13549) and Lemmas 5.2 and 15.7 of Lau's preprint, as printed. Then the following hold.

1. `D_all < 2^(2^(2^19))`.
2. Take any real `X > 0` and any positive integer `t` with `3 ∤ t`; `t` may be even. Consider the odd positive integers `n < X` with both properties:
   - `C^j(n) = t` for some integer `0 ≤ j ≤ 10.46 log(n/t)`;
   - `S^i(n)` equals the odd part of `t` for some integer `0 ≤ i ≤ 3.4881 log(n/t)`.

   There are at least `floor(X / (t^(21/10) D_all))` such `n`.
3. For `t = 1` this reads: at least `floor(X / D_all)` odd `n < X` reach 1 within `floor(10.46 log n)` steps of C and `floor(3.4881 log n)` steps of S.
4. Item 2 also holds with `2^(2^(2^19))` in place of `D_all`.

The three surfaces say the same thing:

- **Integer step counts.** "Within `floor(c log(n/t))` steps" and "some `j ≤ c log(n/t)`" are equivalent, because step counts are integers.
- **Constants.** The `statement:` field, the Statement section and Theorem 1.1 carry the same K, D_all, exponent 21/10, clock constants 10.46 and 3.4881, and floors.
- **Quantifiers.** All three quantify over every real `X > 0` and every positive `t` prime to 3.
- **The `2^(2^(2^19))` form.** The Statement section states `D_all < 2^(2^(2^19))` but not the replacement sentence. That sentence follows at once, since a larger denominator gives a smaller floor.
- **"Reach t" against "reach the odd part of t".** All three use the two phrases the same way:
  - the C-clock is to reach `t` itself, which for even `t` means passing through `t`;
  - the S-clock is to reach the odd part of `t`;
  - both clocks are measured against `log(n/t)` with the full `t`.

Section 12 proves exactly this split.

## (b) Checklist verdicts

| Item | Verdict | Basis |
|---|---|---|
| "almost all" upgraded to "all" | **Not found.** | The positive floor (41) is proved pointwise for every positive odd `t` in the cylinder: (35) is a per-`t` inequality, and no average over `t` is taken. The count (62) holds for every `X ≥ 2^(2^100) t_1`. The case `X < D_all t` has floor 0. |
| Induction that presupposes termination | **Not found.** | The strong induction past `2^30` (Section 5) has a finite base and a coefficient-independent step. The backward induction on offsets (8.1) runs over finite suffixes. No Collatz termination is used. |
| Probabilistic or averaging heuristics as proofs | **Not found.** | Every "probability" is an exact mass of a word family under fair geometric letters. The Chernoff bounds are rigorous (`ψ(t) ≤ 3t^2` for `|t| ≤ 1/4`). The census counts distinct integers. |
| Circular use of a statement equivalent to the claim | **Not found.** | The only orbit facts used are the exact inverse-step identities (22) and (23), validity ⟺ congruence, and determinism of forward orbits. |
| Exceptional sets dropped from density arguments | **Not found.** | Every omitted set is paid for: window rejection ε (30), terminal omission ε_term (54) with mask failures, the periodic seed (excluded in Section 13), the small-X range (floor 0), and the rejection of the initial window (`2^-18`, (39)). |
| Finite verification cited as more than base-case coverage | **Not found.** | The finite certificates cover `h < 2^30` and `j < 320` or `j < 512`. Analytic tails cover the rest, and I re-derived them. I re-checked the gates exactly for every `j < 3000`. |
| Relaxed or averaged system standing in for the actual objects | **Not found.** | `Z_j(t)` and `Z^term` are weighted sums over actual integer sources. The 3-adic densities enter only through the exact transfer identity (Section 7: at a positive odd integer, `T_{w,Q} f` equals `wt(w) f(src(w,t))` or 0). |
| Repository addition: 2-adic conjugacy misuse | **Not found.** | Densities live on `Z/3^n`. Every transfer is evaluated at actual integers through validity `t ≡ off(w) (mod 3^d)`. The packing bound (34) counts actual integer sources in an actual real interval. |
| Model-class transport instead of entailment | **Inapplicable.** | No axiom systems or certificate classes appear. |
| Uniformity over an infinite family from finitely many instances | **Pass.** | `D_all`, 10.46 and 3.4881 do not depend on `t`, `X` or `j`. The cylinder `y` depends only on the startup. The bounds that depend on `j` are proved for all `j` by finite checks plus persistence arguments, which I re-derived (`(j+1)/j < h`, `S_j ≥ 9.99 δ_j` preserved, and so on). |
| Extremal claims in the claim's own units | **Pass, nearly inapplicable.** | The claim has no sharpness or attainment sentence. `D_all < 2^(2^(2^19))` was checked as an exact integer comparison of exponents (`scalar_gates.py`). |
| Consequence sentences are claim surfaces | **Pass.** | Attacked one by one; see the list after this table. |
| Carry hypotheses actually used | **Pass, with F4 and F5.** | Every hypothesis used is stated or arranged: L13549 (a) and (b); `t_1` not periodic, `t_1 ≥ 16^p` and `t_1 ≡ y (mod 3^q)` (arranged in Section 13); `X ≥ 2^(2^100) t_1`; reading the counted set as masked words (F5); the Lau items (F4). |
| A composition inherits its unproved premises | **Pass for the argument; (e) open.** | The unproved premises are L13549 (tier 0; it brings in Vandehey) and the Lau statements. The statement exposes Vandehey and Lau 5.2 and 15.7 as hypotheses. The uses of Lau reduce to elementary facts (F4). The page's appeal to L13549's *proof* reduces to its clause (a) *as stated* (F2). |
| Reproducibility notes are claims | **Pass, with notes in F6.** | I reran both modes verbatim. All figures on the pages and in the evidence index reproduce: 1760; 0.856833 at (100, 7); 1683 bins; 179748 and 1729349 rows; 0.810529; < 0.677; 3233.25; 887246 and 31390892; the numerator of η_22; the raw mass; mixing 1.263877624803113; total 1.299278715861067. The timing claims hold. |
| Verifier quotations are claims | **Inapplicable to the reviewer.** | Card standing text is excluded from the subject. |
| Verdict words spelled in full | **Complied.** | |
| Certified-bracket functions fail loudly | **Pass.** | `sqrt_upper` rounds up with no cap. The log bounds carry explicit remainders. `exp_negative_upper` returns `2^-64` only when `x ≥ 64·U2`, a valid bound rather than a cap artifact. Both kernels assert on overflow and refuse to compile with assertions off. I hand-derived instances analytically: `J_1 = 2/3` and `J_2 = 2/7`, matched exactly by my enclosure (width `6e-78`). |
| A harness leg with no failing input is decoration | **Pass.** | Every leg has a failing input. Example: with only the exact `J_1..J_9` and monotonicity (no kernel values for `h = 10..17`), the profile ratio becomes 1.747 > 1 and the sum (37) becomes 2.074 > 13/10, which fails legs (d) and (e) (`profile_and_startup.py MONOTONE`). Some `require` lines are fixed scalar facts that would fail only if a constant changed. That is acceptable. |
| A gate that reads caches instead of re-running | **Pass.** | The default run rebuilds and reruns both kernels and recomputes every profile and gate. `--quick` reads the retained level-17 record, as documented. |
| Discipline: correlated samples before inference | **Inapplicable.** | No statistical inference is made. My model tests are deterministic, exact checks. |
| Discipline: evidence coverage | **Reported.** | The evidence checks finite inequalities and enclosures only, as its "Limits" paragraph says. What each of my programs covers is listed with it. |

Consequence sentences attacked one by one:

- "Thus some unit residue y … greater than 4/3": holds, by averaging over the lifts of the unit residue r mod 3^22.
- "Hence src ≥ 16^δ_j": holds by (49); checked exactly for `j < 3000`, analytic beyond.
- "Thus every lower endpoint at generation j+1 is below every upper endpoint at generation j": checked exactly for `512 ≤ j < 3000`.
- "Thus n + m ≤ 3.4881 log(s/t)": holds with margin 1.7e-3.
- "the full ordinary path has at most 10.46 log(s/t) steps": holds with residual 2.0e-4.
- "In particular, for t = 1": holds.
- "The same holds with 2^(2^(2^19))": holds.
- The index sentences "Its odd starts alone have lower density at least `D_all^-1`" and "Disjoint dyadic dilations give `2 D_all^-1`" also hold. The second follows from `liminf_X X^-1 Σ_{k<k0} floor(X/(2^k D_all)) = (2 − 2^(1−k0))/D_all` for every `k0`.

## Coverage: what I derived, checked or only read

- **Derived again in my own words.**
  - Section 7: identities (22)–(25) and Lemma 7.1.
  - Section 8: offsets (31), packing (34), transport (35), initial mass (39), floor (41), and the late envelope (36).
  - Section 10: (46)–(48) from (22) and (5.2); global source height (49); the shift rule; overlap and onset (51)–(52); the mask failure bound; (54)–(56).
  - Section 11: the clipped density (57), including the large-deviation case the page leaves implicit; the last-letter reduction; (58)–(62) with every exponent.
  - Sections 12 and 13: (63)–(69), both clock residuals, the seed and its bounds, and the onset.
  - The translation from L13549(a) to routing words.
  - Lau's Lemma 5.1 (with the proof printed on p. 14), (5.2), Lemma 5.2 (1), (2), (4), and the first inequality of Lemma 15.7.
- **Read and checked line by line.**
  - Section 2: Lemma 2.1, (1), (2), (3).
  - Section 3: Lemma 3.1, (4), (5).
  - Section 4: the decoding identity and (8)–(10); the Chernoff rate.
  - Section 5: (12)–(16); `J_1`, `J_2`; the induction past `2^30`; Corollary 5.2.
  - Section 6: Lemma 6.1, Proposition 6.2, (18)–(20).
  - Evidence: `main.py`, the startup, terminal, continuous-reference and bootstrap modules, `startup_helpers.py`, and both kernels.
- **Only read.**
  - The finite certificate of Theorem 4.1, (6)–(7). It is not load-bearing here, because Sections 5 and 6 supersede it, but its rerun passes.
  - The two Korobov routing certificates. They concern the proof of L13549, which is outside this subject.
  - The statement of Theorem 1.2.

## (c) Weakest steps, re-derived

### 1. The positive cylinder (Section 8)

- **Packing bound (34).**
  - Fix a positive odd root `t` and a degree `a`. Every word `w ∈ Γ_j` of degree `a` has the same length `S_j` and weight `wt = 3^(S_j) 2^(-a)`.
  - Valid words give positive odd integer sources `s_w = (t − off(w))/wt`. Distinct words give distinct sources, because the forward S-orbit of `s_w` over `S_j` steps spells `w`.
  - By (31), `0 < off(w) ≤ 3/4 + 2^-8`, so these sources lie in an interval of length `(3/4 + 2^-8)/wt`. Each class mod `3^Q` holds at most `(3/4 + 2^-8)/(wt·3^Q) + 1` of them.
  - Multiplying by `wt` and summing over classes gives `K_j^{(a)} f ≤ (3/4 + 2^-8 + 3^Q wt) <f>_Q`. When `3^Q wt < 2^-8`, which (33) gives at `Q_j = δ_j + δ_{j+1}`, this is at most `(97/128) <f>_Q`.
  - There are at most `2V_j + 1` degrees, which gives (34).
- **Transport (35).**
  - Validity of `wv` at `t` is equivalent to validity of `w` at `t` together with validity of `v` at `s_w`. Hence `Z_{j+1} = K_j A_j` with `A_j = Σ_v T_{v,Q_j} ρ_{δ_{j+1}}`.
  - `A_j` is exactly the restriction of `ρ_{Q_j}` to the prefix events of the window family, because `Q_j − δ_j = δ_{j+1}`. So `0 ≤ A_j ≤ ρ_{Q_j}` with mean defect `ε(δ_j)`, and `H(A_j, ρ_{Q_j}) ≤ √ε`.
  - The KL chain gives `H(ρ_{Q_j}, B_j) ≤ √E(δ_j)`.
  - `K_j` is a positive linear functional, so `|√(K_j A) − √(K_j B)| ≤ √(K_j(√A − √B)^2) ≤ √H_j · H(A, B)`.
  - The result is pointwise in `t`.
- **Start (39).**
  - `Z_0` has period `3^q`.
  - Its mean over the lifts of `r` mod `3^22` equals `3^22 P(first p letters ∈ Γ_0, Y_22 ≡ r)`. That is at least `η_22` minus the window rejection, which costs at most `ρ_22(r)·2^-40 ≤ 2^22·2^-40`.
  - The shifted Chernoff exponent is `(w(p) − 22)^2/(12(p − 22)) ≈ 29.3 > 41 log 2`.
- **Floor (41).** For every positive odd `t ≡ y (mod 3^q)` and every `j`, `√Z_j(t) ≥ 4/3 − 1.29928 > 1/30`.
- **Independent numbers.**
  - `η_22 ≥ 1.790167580179134`, by an inverse-residue route.
  - `Σ = 1.299278715861067`, from my own implementation.
  - A different grid gives `Σ = 1.2727`.
- **Sensitivity.** This is the thinnest margin in the proof; see (d) and F1.

### 2. The terminal transfer and census (Sections 10.4 and 11)

- **Terminal transfer.**
  - At a reachable generation, each prefix `w` gets a least shift `u_w ∈ [1, 2r]`.
  - Partition the prefixes by shift. Lemma 7.1 gives `H(C_u, B) ≤ 2√E(k_j) + √ε_term` for each masked family.
  - The packing margin at the larger precision is `(497/20000 − 1/1000)δ_j > 8`.
  - The reverse triangle inequality in `⊕_u L²(K_{j,u})` gives (55) without any independence assumption.
  - The numbers give `|√Z^term − √Z_j| < 2^-43`, hence `√Z^term > 1/40`.
- **Last-letter reduction.**
  - Let `v` be a terminal word with overshoot `o`. Then `deg_{|v|-1} ≤ H(|v|−1) − 1` and `H(|v|) − H(|v|−1) ≥ 1`, so the last gap is at least `o + 2`.
  - Subtract `2i` with `i = floor(o/2)`. This keeps `2^g x ≡ 1 (mod 3)`, so the reduced word is valid with a positive, odd last step.
  - The reduced word has overshoot 0 or 1 and the same mask. The old source is `lift_i(s')`, and the map `v ↦ (v', i)` is injective.
  - Hence `Z^term ≤ T ρ_k`.
- **Census functional.**
  - `T` is positive with `T f ≤ 44 t_1 <f>_k`, for four reasons:
    - weights satisfy `υ_s ≤ t_1/X`, from `t_1 = wt·s + off` with `off > 0`;
    - each class holds at most `33X/3^k` points of `[X, 32X)`, since `X ≥ 3^k` by (52);
    - each lift permutes `G_k`;
    - `Σ_i 4^-i = 4/3`.
- **Clipped density (57).** The page proves it for itself. I re-checked its three losses:
  - The window loss is at most `n^-8`. When `ℓ ≤ 1.5m`, Chernoff gives `exp(−ℓ²/12m) ≤ n^-21`. When `ℓ > 1.5m`, use `t = 1/4`, which gives `exp(3m/16 − ℓ/4) ≤ exp(−ℓ/8) ≤ n^-8` because `ℓ ≥ 64 log n`; the lower tail is empty because `L_m ≥ m`.
  - The low-degree loss is below `8/B` (Markov's inequality, `E 2^(-L_m) = 3^-m`).
  - The offset loss is at most `28(2ℓ+1)/B`, from (5).
- **Count (59)–(62).** These follow with `n = ceil((2^160 t_1)^(1/6))` and `B = 2^32 t_1 √(n log n) < 2^52 t_1^(11/10)`, giving `#S > 2^-66 t_1^(-21/10) X`.

### 3. The seed from L13549 and the two clocks (Sections 12 and 13)

- **Seed from clause (a).** Clause (a) as stated suffices for the seed; the translation is in F2. The argument then runs as follows:
  - Distinct label words give distinct sources. The forward odd orbit of length `m` determines all valuations; the last one is reduced by `v_2(t)` for even `t`.
  - At most one source is S-periodic: on a cycle, the predecessor `m` steps before the odd part of `t` is unique.
  - More than `Λ^N 3^(-H) > 2` words therefore yield a non-periodic seed `t_1`.
  - `2^(K−2m) t ≤ t_1 < 2^K t`, since each legal inverse step gives `I_e(u) ≥ 2^(e−2) u` and the affine identity gives the upper bound.
- **Ordinary steps per odd step.** If `x ≥ 4096`, then `e log 2 = log(x/x') + log(3 + 1/x)`. Every point on the path from `s` to `t_1` other than `t_1` is at least `2^12`; see F3.
- **The clocks.**
  - Combining (64) with the mask bound (65) gives `c_gain(n+m) ≤ log(s/t) + 0.000729·T` after the seed reserve `(K − 2m) log 2 > (4p + m) log 2` absorbs `m·c_gain + (d/100) log 2`.
  - (67) gives `T < (100/27) log(s/t)`. So `n + m ≤ (1 + 0.0027)/c_gain · log(s/t) ≤ 3.486431 log(s/t)`.
  - The bridge gives `K log 2 ≤ log(t_1/t) + m log 4`, using `3u + 1 ≤ 4u`, also for even `t`.
  - Then `(n+m+A+K) log 2 ≤ log(s/t)(1 + 3.4881 log(6 + 1/2048)) + m·c_gain`, and `10.46 log 2 − 1 − 3.4881 log(6 + 1/2048) ≥ 1.995e-4 > 10^-4`.
  - Finally `m·c_gain < m < 10^-4 log(s/t)`, because `log(s/t) > (K − 2m) log 2 > 10^4 m`.

## (d) Strongest attack

**Attack.** Break the positive cylinder by attacking the computations it rests on.

The whole proof hangs on one strict inequality:

`√Z_0 − Σ_j √H_j (√E(δ_j) + √ε(δ_j)) > 31/1000`.

Its terms come from three sources:

- `Σ ≈ 1.29928` against the round bound 13/10, with only `4/3 − Σ = 0.0341` to spare;
- the profile of `J_h` up to `2^30`, generated by the harmonic recurrence from the seed values `J_1..J_17`;
- the depth-22 enumeration behind `√Z_0`.

A bug in the 48-bit fixed-point kernel, in its uniform error rule, in the residue test of the depth-22 walk, or in the profile recurrence could each break (41) and with it the whole count.

**What I did.**

1. **Seed values `J_1..J_17`, two independent routes.**
   - `J_1..J_9` exactly (`exact_digit_information.py`): closed-form periodic sums over one period `2·3^(n−1)` of 2 mod `3^n`, integer numerators over a common denominator, with `J_n` enclosed at `2^-256`. This confirms `J_1 = 2/3`, `J_2 = 2/7` and `p_3..p_9`.
   - `J_1..J_17` by a pull-back computation with a pointwise interval at each cell (`digit_information_enclosure.py`). The author's kernel pushes forward and carries one uniform error bound. All fifteen table bounds `J_h < 2/p_h` hold. The tightest is `p_15 J_15 ≤ 1.99369`. Every kernel upper bound is at or above my lower bound.
2. **Sensitivity.**
   - With exact `J_1..J_9` and only monotonicity for `h = 10..17`, the profile ratio is 1.747 > 1 and `Σ = 2.0745 > 4/3`. The floor (41) would then fail.
   - So the eight enclosures `J_10..J_17` carry the conclusion. Both routes confirm them.
3. **The profile.**
   - I reimplemented the profile from the page formulas (13)/(18), (15), (19), (20) and the sum (37), with different rounding: `2^-320` for E and `2^-100` for square roots.
   - It reproduces the author's figures exactly: 1729349 rows, ratio 0.676169 < 0.677, mixing 1.263877624803113, total 1.299278715861067.
   - On a second, finer grid (`x_{i+1} = ceil(1.005 x_i)`; 3222 points, 3366565 rows) it gives ratio 0.620352 and `Σ = 1.272727 < 13/10`.
4. **`η_22`.**
   - I generated the children directly from the inverse Syracuse residue (`x_{q+1} = (2^e x_q − 1)/3`), taking only gaps of the forced parity. The author's kernel instead tests forward offsets against a table of inverses of 2.
   - I used floor and ceiling at `2^-160`.
   - Result: the same 887246 leaves, the same raw mass `3073038432137824815/2^60` exactly, and `η_22 ∈ [1.79016758017913391, 1.79016758017913391] > 89/50`.

**Why the attack failed.** Every quantity agrees across structurally different routes, and the margins are positive:

- `4/3 − Σ = 0.034 > 31/1000`;
- `η_22 − 2^-18 − 16/9 = 0.0124`;
- `p_15 J_15 ≤ 1.99369`.

**Why the routes do not share bug classes.**

- For the seed values:
  - The author's route is push-forward, gaps truncated at 64, one uniform error `e_n`.
  - My first route is an exact closed form with no truncation.
  - My second route is pull-back with only admissible-parity gaps up to 54, pointwise floors and ceilings, and an explicit tail bound.
  - An error in the branch map, the parity bookkeeping or the error propagation cannot act the same way in all three.
- For `η_22`:
  - Generate-and-test with a table of inverses of 2 and generation by inverse residues fail differently under a residue error.
  - The rounding scales differ (`2^-48` against `2^-160`).
- For the profile, the shared element is the page's formulas themselves. I verified those mathematically, so a formula error would not be masked.

**Other attacks, all failed.**

| Attack | Outcome |
|---|---|
| The three surfaces disagree on a constant or quantifier; even `t`; "reach t" against "reach the odd part" | Consistent; see (a). |
| Inequality (2) or the convolution rule of Lemma 2.1 false | Analytic proof checked. Exact check on 1891 rational grid laws; equality at `(1/3,1/3,1/3)` and `(2/3,1/6,1/6)`. `χ²(p*q) = χ²(p)χ²(q)/2` holds exactly. |
| The subsolution G of Section 3 is not a subsolution | All three closed forms of `RG − G` were verified symbolically and are nonnegative. The maximum principle was checked. The moment `361π/(50√78) < 13/5` holds. |
| Recurrence of Section 4 / harmonic inequality of Section 5 misstated; induction past `2^30` dependent on the coefficient | (10), (12), (13), (14), (15), (19), (20) were re-derived. The induction holds for any coefficient: `8·6^8·363/(18·2^30) = 0.252 ≤ 1`, and `2·160000² ≤ 81·2^30`. |
| Reference law of Section 6 | Lemma 6.1 was verified symbolically. Proposition 6.2's decoding and the bound `a ≥ 3^s` were checked. |
| Transfer lemma 7.1 needs disjoint images | It does not: the pointwise Minkowski inequality handles overlaps. |
| Packing at the terminal precision, overlap of windows, onset, (52) | Verified exactly for `512 ≤ j < 3000`; analytic persistence re-derived. `δ_512 ≈ 2^88`; upper-endpoint height below `2^92 ≪ 2^(2^100)`. |
| Lau's 5.2 and 15.7 applied outside their hypotheses or with other definitions | Ranges hold (`δ_j ≥ 256`, `0 ≤ u_w ≤ 2r`, `R ≥ 0`, input `≥ 16^δ`). The definitions match. 70 actual first-crossing words at `δ = 256, 400, 1000` were checked exactly. F4 gives an elementary proof of the 15.7 inequality actually used. |
| Clocks fail for some counted source | Both inequalities hold for each counted source using only that source's own word: its mask and its own terminal bound. The residuals are rigorous (1.67e-3 and 2.0e-4). |
| `D_all < 2^(2^(2^19))` | Exact integer comparison: `log2 D_all` has 519097 bits, which is fewer than 524289. |

## (e) Dependencies

**Dependency reading used.** The standing supplied in the assignment. I could not consult the live ledger, which is outside the allowed material.

**L13549.** Proved, tier 0, recorded by its author and not reviewed. It is conditional on Vandehey's Theorem 5.1 (arXiv:1606.07911 v1), and its own review is commissioned separately. Which clause the proof uses, and where:

- **Clause (a), the count.** Used in Section 13, first paragraph. With `q = 3561250 ≤ 3570000` and `H = q + 480000`, it gives more than `Λ^N 3^(-H) > 2` label words carrying `t` into the favorable cylinder mod `3^q`. That yields at least three distinct routing sources, at most one of them periodic, and so a non-periodic seed `t_1`, which Section 11 needs.
  - The page invokes "Its Fourier-inversion proof". Only clause (a) *as stated* is needed; see F2.
- **Clause (b), the bridge, for its structural content.** Used in Section 12 (first paragraph, (63), the bridge clock `K log 2 ≤ log(t_1/t) + m log 4`) and in Section 13 (`I_e(u) ≥ 2^(e−2) u`; `2^(K−2m) t ≤ t_1 < 2^K t`; "reaches t in K + m ordinary steps and the odd part of t in m odd steps"). What is used:
  - valuations `e_i ∈ [1, L]` with sum `K`;
  - positive odd intermediate points prime to 3;
  - the C-orbit of `x_d` reaching `x` in exactly `K + d` steps;
  - `S^d(x_d)` equal to the odd part of `x`;
  - `K < 3^327513`, in the last display of Section 13, which I also checked exactly.

  The words supplied by clause (a) have all of these properties by the elementary argument in F2.

**Lau's preprint.** These are external statements, not ledger claims. They are exposed as explicit hypotheses in the statement. What the proof uses, and where:

- **Section 5.1 definitions** (`ℓ_δ`, `d^lo`, `d^hi`, `e_δ`, `B_0`, `r_δ`, `H_{δ,u}`, `FC_u(δ, R)`). Used in Section 10.1 and throughout 10.2–10.4, 11.2 and 12.
- **Lemma 5.1, both bounds, as (46).**
  - The upper bound `r ≤ 23δ/100` is used in (52) and in Section 12 ((67) and `s > t_1`).
  - The lower bound `229δ/1000 − 4 < r` is used in Section 10.3 (overlap, and non-empty windows `2r > 2V + 1`).
- **Display (5.2), in (46).** Used to derive (47) and (48).
- **Lemma 5.2, item by item.**
  - Item (1) is the weight bound in (47). Item (2) is the offset bound in (47).
  - Item (4) is (48). It is used in Section 10.2 to place sources in `[X, 32X)` and in Section 12 for the lower terminal source bound.
  - Item (3) is not used.
- **Lemma 15.7.**
  - The first inequality is used in (54), Section 10.4.
  - The second inequality, the mask at `δ/8`, is not used; the page proves its own mask bound at `δ/100`.

Each of these is in fact discharged by an elementary argument for the uses made (F4). The proof's validity therefore does not rest on any unproved statement of Lau.

**Vandehey's Theorem 5.1.** It enters only through L13549. It is an explicit hypothesis of the statement, assumed and not certified.

**No other premise** is consumed.

**Grading under each reading.**

- **Current standing (L13549 at tier 0).** The (e) requirement fails: a tier-0 citation the proof needs fails the audit. My verdict warrants the implication only. No tier-1 promotion follows until L13549 stands at tier 1 or higher with no stale mark.
- **Pending standing (L13549 passes its own review and is promoted first).** The (e) requirement is satisfied. The acyclic order is L13549, then L13547. The claim stays conditional on Vandehey's Theorem 5.1 and on the listed Lau statements, as its statement already says.

## Findings

### F1 — The positive cylinder depends on the kernel enclosures for J_10..J_17

*Not a defect; this records where the result is fragile.*

- **What happens without them.** With only exact `J_1..J_9` and monotonicity, `max 2x^7/(p·6·2^96) = 1.747 > 1` and `Σ = 2.0745 > 4/3`. Envelope (21) and floor (41) would both fail.
- **What the proof needs.** All of `p_10..p_17`, which the default evidence run takes from the C++ kernel.
- **Independent confirmation.** My pull-back interval enclosure confirms every `p_h` for `h ≤ 17`, and my exact computation confirms them for `h ≤ 9`.
- **Margins.** `p_15 J_15 ≤ 1.99369`, `p_16 J_16 ≤ 1.98923`, `p_17 J_17 ≤ 1.98588`. The startup margin is `4/3 − 1.299279 = 0.0341` against the required `31/1000`.

### F2 — The translation from L13549(a) to routing words is unstated (repaired here)

*Presentation gap.*

**What the page says.** Section 13 writes: "Its Fourier-inversion proof gives more than `3^-H` mass at every unit residue modulo `3^H`". That cites the *proof* of L13549 and does not spell out how its forward block-map count becomes integral inverse routes from `t` that land in the cylinder.

**What is actually needed** is clause (a) as stated, together with this translation:

- `F_word(z) = 3^d 2^(-K) z + c_word` with `c_word ∈ Z_3`. So `F_word(z_0) mod 3^H` depends only on `z_0 mod 3^q`.
- Fix a unit lift `z_0` of `y` and let `r = t mod 3^H`. If `F_word(z_0) ≡ t (mod 3^H)`, then `z = 2^K (t − c_word)/3^d ∈ Z_3` satisfies `F_word(z) = t` and `z ≡ y (mod 3^q)`.
- Every block value and middle value (`(3z_b + 1)/2^a`) is then a 3-adic integer in `Z[1/3]`, hence an integer.
- Intermediate points are positive and odd. Every point before the source is prime to 3, because the next step needs `2^e x ≡ 1 (mod 3)`. The source is `≡ y`, a unit, so it is prime to 3 as well.
- Each block contributes valuations `A − a` and `a`, both in `[1, L]`, with sum `A`.
- The converse also holds.

So the number of routing words from `t` into the cylinder is exactly the count in clause (a), which exceeds `Λ^N 3^(-H) > 2`. Nothing from the proof of L13549 is consumed.

### F3 — "as before" points outside the subject (repaired here)

*Presentation gap.*

Section 12 says: "The intermediate values on this word exceed 4096, as before". The referent is not in the subject. The fact is needed for (64). It follows from what the subject does contain:

- Every legal inverse step satisfies `I_e(u) ≥ 2^(e−2) u ≥ u/2`.
- Regular block `i` starts at `src(w_{<i}, t_1) ≥ 16^(δ_i)` by (49), which holds for every generation. So its intermediate points are at least `8^(δ_i)`.
- The initial block starts at `t_1 ≥ 16^p`, so its points are at least `8^p`.
- The terminal word starts at `s_w ≥ 16^(δ_j)` and has length at most `1.6δ_j`, so its points are at least `2^(2.4 δ_j)`.

The certificate line `require(F(12,5)*D > 12)` encodes the last of these.

### F4 — The Lau bookkeeping is stricter than needed

*Hypotheses over-stated; this is harmless.*

- **Lemma 5.1 and display (5.2)** are taken from Lau in (46) without being listed among the statement's hypotheses.
  - Both are elementary: `n log2 3 ≤ B_0(n) < n log2 3 + 1`, and Lemma 5.1's proof is printed on the supplied p. 14, which I checked.
  - I also verified Lemma 5.1 exactly for every `256 ≤ δ ≤ 10^6`.
- **Lemma 5.2 items (1), (2), (4)** are re-derived on the page from (22) and (5.2), and I derived them again. Item (4) needs only `s ≥ 2^(δ+1)`.
- **The first inequality of Lemma 15.7**, the only genuinely imported statement, has a short proof. Here is my own, for `δ ≥ 256` and `0 ≤ u ≤ 2r_δ`:
  - Use `r = 2ℓ − B_0(ℓ) − 2e`. Then `H(d^lo) ≥ 2d^lo + 2e` and `H(d^hi) ≤ 2d^hi − 2e`.
  - If no word of `FC_u(δ, R)` is a prefix, then one of three things happens:
    - `deg_{d^lo} ≥ H(d^lo)`; or
    - `deg_{d^hi} < H(d^hi)`; or
    - a crossing occurs with overshoot greater than `R`. By memorylessness this has conditional probability exactly `2^-(R+1)`, because the last gap is at least `c ≥ 2` and the overshoot is that gap minus `c`.
  - Chernoff, with `ψ ≤ 3t^2` and `t ≤ 1/4`, bounds the first two events by `2 exp(−(2e)²/(12 · 1.6δ)) ≤ 2 exp(−δ/48000)`.
  - Since `max_δ 2 e^(−δ/48000) δ^6 = 2 e^-6 (6·48000)^6 < 2^104`, we get `1 − mass(FC_u(δ, R)) ≤ 2^104 δ^-6 + 2^-(R+1)`. That is stronger than Lau's `2^116`.
  - The model in `first_crossing_model.py` confirms the endpoint inclusion exactly at `δ = 256` and `δ = 1024`. It also shows that at small `δ` the extreme shifts `u ∈ {0, 2r}` miss 22–40% of the mass. That is consistent with the lemma, whose bound is vacuous below `δ ≈ 2^19.3`; the margin at the extreme shifts is exactly `2e_δ`.
- **Mass.** The definition of "mass" is not printed on pp. 14, 15 and 61. The proof of Lemma 15.5 on p. 61 (`E y^(a_1 − 2) = 1/(y(2−y))`) fixes it as probability under fair geometric letters, which is the same as Section 7's `Σ 2^-deg`.
- **Finite, prefix-disjoint families.** Lau's Lemma 15.2 is cited only for this. It is elementary: a proper prefix of length `a > d^lo` would sit on or above the line at a length where the longer word must stay strictly below it.

Net effect: the proof needs only Lau's definitions, and the conditional statement is stronger than it has to be, not weaker.

### F5 — The counted set must be read as masked words

*Ambiguity.*

Section 11.2 defines `S` as "the distinct cap-one sources". Step (65) uses the terminal mask for every counted source. So `S` must be read as the sources of *masked* cap-one words, which are exactly the reductions of masked terminal words. Under that reading both (58) and (65) hold, and the count is unchanged.

### F6 — Notes on the evidence

*None affects validity.*

- `main.py` imports `tools`, which lives outside the frozen evidence folder.
- A run writes build products into `R/evidence/output/` of the checkout.
- The `main.py` label "(e) … root floor above 31/1000 on every lift of a cylinder" names the analytic conclusion; the leg itself checks its scalar inputs.
- The page prints the rejection upper bound as `0.035401088729648`, while the run prints the rational as `…647`. This is display rounding of an upper bound.
- The index's "How the argument runs" uses `2^96`, consistent with Section 6. Section 5's `2^97` and Section 4's `2^128` are superseded intermediate bounds, not inconsistencies.

### F7 — Thin but verified margins

*Not a defect.*

| Margin | Value |
|---|---|
| S-clock | needs 3.486431 ≤ 3.4881 (margin 1.67e-3) |
| Ordinary clock, rigorous form | residual 1.995e-4 > 1e-4 |
| Ordinary clock, author's looser form | `R_0 = 1.0878e-4` |
| Coefficient in (67) | `0.27155 > 0.27` |
| Terminal root error | < `2^-43` |
| Census | `7(2^-13 + 2^-9) = 119/8192 < 1/64` |

All were checked with my own rigorous logarithms.

## Standard facts used without proof

| Fact | Where used | Judgment |
|---|---|---|
| Joint convexity of χ² (perspective) | Lemma 2.1 | Standard; correctly stated. |
| On Z/3, `χ²(p) = 2|p̂(1)|²`, so `χ²(p*q) = χ²(p)χ²(q)/2` | Lemma 2.1 | Standard; checked exactly. |
| Gibbs' inequality | (8), Proposition 6.2 | Standard. |
| `h(L+U) = H(L)`; the Gaussian maximizes differential entropy at fixed variance | (9) | Standard; `2πe(2r + 1/12) ≤ 40r` for `r ≥ 1`. |
| Entropy chain rule; `KL ≤ χ²` | (10), Corollary 5.2 | Standard. |
| `H² ≤ KL` with `H² = <(√p − √q)²>` (no factor 1/2) | Corollary 5.2 | Standard; correct with this normalization. |
| Chernoff/Cramér bound for sums of geometric letters; rate `I(a)` | Sections 4, 5, 8, 10, 11 | Standard; rate formula and `I'' ≥ 1/2` re-derived. |
| `ψ(t) ≤ 3t²` for `|t| ≤ 1/4` | (30), (54), (57) | Elementary; `ψ'' ≤ 5.01` on the interval. |
| Minkowski and reverse triangle inequality for a positive linear functional | (26), (35), (55), (59) | Standard. |
| Monotone functions preserve stochastic order | Proposition 6.2 | Standard. |
| Markov's inequality; `e^-x ≤ k!/x^k`; `e^x ≥ x²/2`; atanh series with remainder; `∫ du/(au²+b) = π/(2√(ab))` | Various | Elementary or standard. |
| 2 is a primitive root mod `3^n` | Through L13549; my code | Standard. |
| Forward orbits are unique | (34), Sections 11 and 13 | Trivial. |

## References to pages not supplied

- **Section 9** (Theorem 9.1 in the index; "the routing theorem" in Sections 12 and 13). Needed only through L13549's statement. The phrase "Fourier-inversion proof" is not needed (F2).
- **Sections 14 and 15** (Theorem 1.2, index items 5 onward). Not needed for this claim.
- **"as before" in Section 12.** Needed; repaired in F3.
- **Citations given for attribution only.** In each case the pages give the argument themselves, and I checked that they do:
  - Lau's Lemma 6.13 (Section 11; the elementary form is proved there);
  - El Jaouhari, Sections 3–4 (Section 8);
  - Leen's entropy envelope (Section 2);
  - Lau's Lemma 15.2 (F4).

## What a finite failure would and would not show; which step fails

- **No computable test can refute the stated bound.** `D_all t > 2^(2^100)`, and the floor is 0 whenever `X < D_all t`.
- **The model tests are context, not a proof.**
  - On actual orbits of odd `n < 2·10^5`, the fraction meeting both clocks is 0.514 for `t = 1`, and between 0.13 and 0.48 for `t = 2, 5, 7, 10, 16`.
  - The clock constants sit just above the typical rates. Since `1/L = 3.4761` and the matching ordinary constant is 10.4282, the deadlines are achievable rather than vacuous.
  - A failure in such a model would not refute the theorem, which counts specific structured sources and only at `X ≥ D_all t`. A success does not verify it.
- **The finite certificates could fail, and none does.** These are the J enclosures, `η_22`, the profile and the gates; I reproduced them independently.
- **If the claim is false.** Given this review, the failing link would be the appeal to L13549 in Section 13. Either clause (a) fails (fewer than three routing words into the cylinder from some `t`, so there is no non-periodic seed and the distinct-source count of Section 11 breaks), or clause (b)'s structural content fails. Either way the cause would be Vandehey's Theorem 5.1 or L13549's own proof. Failing that, it would be an error I did not detect, most likely in the thin-margin computations of F1 and F7.

## Programs

Run all programs from the folder where they are filed, with `<checkout>` the checkout at the frozen text. Every run used `nice -n 19`, one program at a time. The frozen evidence was run with:

```
nice -n 19 uv run --no-sync --directory <checkout> python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py --quick
nice -n 19 uv run --no-sync --directory <checkout> python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py
```

Output relied on: every check `[ok]`.

- `--quick` ends with "ALL CHECKS PASS (14 checks)".
- The default run ends with "ALL CHECKS PASS (15 checks)".
- Both print: `mixing 1.263877624803113, rejection 0.035401088729647, late tail 2.328e-09, total 1.299278715861067, initial mass 1.7799961853`.

`exact_digit_information.py`

```python
"""Exact digit informations J_1..J_n of the stationary offset law (Sections 2 and 5).

Independent route.  The author's kernel truncates gaps at 64 and works in
48-bit fixed point with a propagated error bound.  Here the stationary
densities rho_n on Z/3^n are computed EXACTLY: the infinite gap sum is summed
in closed form over one period T = 2*3^(n-1) of 2 mod 3^n, so rho_n has the
common denominator D_n = prod_k (2^(T_k) - 1) and integer numerators.
J_n is then enclosed rigorously by integer floor/ceil at 2^-PREC.

  rho_n(y) = 3 * sum_{g>=1} 2^-g rho_{n-1}((2^g y - 1)/3 mod 3^(n-1))   [g of the admissible parity]
  J_n      = 3^-n sum_y rho_n(y)^2 / rho_{n-1}(y mod 3^(n-1)) - 1

Usage: python exact_digit_information.py [max_level]
"""

import sys
from fractions import Fraction

PREC = 256
MAX_LEVEL = int(sys.argv[1]) if len(sys.argv) > 1 else 8
# p_h of the table in Section 5 (J_h < 2/p_h claimed for 3 <= h <= 17).
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40,
         11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}

numerators = [1]          # rho_0 = 1 on the trivial group
denominator = 1
results = {}
for n in range(1, MAX_LEVEL + 1):
    modulus = 3 ** n
    coarse = 3 ** (n - 1)
    period = 2 * coarse   # order of 2 modulo 3^n
    new = [0] * modulus
    for y in range(modulus):
        if y % 3 == 0:
            continue
        accumulator = 0
        power = 1         # 2^g mod 3^n
        for g in range(1, period + 1):
            power = power * 2 % modulus
            accumulator <<= 1
            value = power * y - 1
            if value % 3 == 0:
                accumulator += numerators[(value // 3) % coarse]
        # sum_{g>=1} 2^-g f(g) over a period: 2^T/(2^T-1) * sum_{g=1}^T 2^-g f(g)
        new[y] = 3 * accumulator
    numerators = new
    denominator *= (1 << period) - 1
    # sanity: the mean of rho_n is one
    assert sum(numerators) == modulus * denominator, n
    # J_n = 3^-n sum_y (N_n(y)/D_n)^2 / (N_{n-1}(p)/D_{n-1}) - 1
    if n == 1:
        prev_n, prev_d = [1], 1
    else:
        prev_n, prev_d = results['prev']
    lower = upper = 0
    scale = 1 << PREC
    for y in range(modulus):
        if numerators[y] == 0:
            continue
        parent = prev_n[y % coarse]
        assert parent > 0
        top = numerators[y] ** 2 * prev_d * scale
        bottom = denominator ** 2 * parent
        q, rem = divmod(top, bottom)
        lower += q
        upper += q + (rem > 0)
    # J_n in [lower/(scale*3^n) - 1, upper/(scale*3^n) - 1]
    j_lo = Fraction(lower, scale * modulus) - 1
    j_hi = Fraction(upper, scale * modulus) - 1
    results['prev'] = (numerators, denominator)
    results[n] = (j_lo, j_hi)
    line = f'level={n} J in [{float(j_lo):.15f}, {float(j_hi):.15f}]'
    if n in TABLE:
        p = TABLE[n]
        ok = p * j_hi < 2
        line += f'  table p={p}: p*J_upper={float(p * j_hi):.6f} < 2 ? {ok}'
        assert ok, n
    print(line)

# Analytic values claimed on the page.
assert results[1][0] <= Fraction(2, 3) <= results[1][1]
assert results[2][0] <= Fraction(2, 7) <= results[2][1]
print('J_1 = 2/3 and J_2 = 2/7 confirmed by enclosure width',
      float(results[2][1] - results[2][0]))
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I exact_digit_information.py 9` (about 96 s). Output:

```
level=1 J in [0.666666666666667, 0.666666666666667]
level=2 J in [0.285714285714286, 0.285714285714286]
level=3 J in [0.206912049738293, 0.206912049738293]  table p=9: p*J_upper=1.862208 < 2 ? True
level=4 J in [0.155741379080693, 0.155741379080693]  table p=12: p*J_upper=1.868897 < 2 ? True
level=5 J in [0.121020566265224, 0.121020566265224]  table p=16: p*J_upper=1.936329 < 2 ? True
level=6 J in [0.097646371144783, 0.097646371144783]  table p=20: p*J_upper=1.952927 < 2 ? True
level=7 J in [0.080390581026887, 0.080390581026887]  table p=24: p*J_upper=1.929374 < 2 ? True
level=8 J in [0.067527596079492, 0.067527596079492]  table p=29: p*J_upper=1.958300 < 2 ? True
level=9 J in [0.057404452517555, 0.057404452517555]  table p=34: p*J_upper=1.951751 < 2 ? True
J_1 = 2/3 and J_2 = 2/7 confirmed by enclosure width 5.757445703396296e-78
```

`digit_information_enclosure.py`

```python
"""Independent enclosure of J_1..J_17 (the table p_h of Section 5).

Route, chosen to differ from the author's kernel:
  * the kernel PUSHES each coarse cell forward through 64 gaps and carries one
    UNIFORM error e_n = 2 e_(n-1) + 64 + tail;
  * this program PULLS each fine cell back, y -> x_g(y) = (2^g y - 1)/3 mod 3^(n-1),
    only over the gaps g of the parity forced by y mod 3, and carries a
    POINTWISE interval [lo_n(y), hi_n(y)] (floors for lo, ceilings for hi, and
    an explicit bound for the omitted gaps g > G), at scale 2^-SB.
  * J_n is bounded above by 3^-n sum_y hi_n(y)^2 / lo_(n-1)(parent) - 1, summed in
    float64 with an explicit relative slack far above the rounding error bound.
Usage: python digit_information_enclosure.py [max_level]
"""

import sys
import time

import numpy as np

MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 17
SB = 48
G = 54
S = 1 << SB
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40,
         11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
KERNEL = {10: (820111763609092131, 16620815899787526144),
          11: (2129014714554585924, 49862447699362578432),
          12: (5561627158041583320, 149587343098087735296),
          13: (14598342848427841193, 448762029294263205888),
          14: (38496256609490621131, 1346286087882789617664),
          15: (101923101138673044162, 4038858263648368852992),
          16: (270804108711791536535, 12116574790945106558976),
          17: (721826295116164556505, 36349724372835319676928)}
SLACK = 1e-6          # relative; the float64 summation error is below 2e-8 here
CHUNK = 3 ** 13

lo = np.array([S], dtype=np.int64)
hi = np.array([S], dtype=np.int64)
start_time = time.time()
for n in range(1, MAX + 1):
    mod = 3 ** n
    coarse = 3 ** (n - 1)
    pow2 = [pow(2, g, mod) for g in range(G + 1)]
    max_hi = int(hi.max())
    assert 3 * max_hi < (1 << 62)
    tail = -(-3 * max_hi // (1 << G))             # >= 3 * sup rho * sum_{g>G} 2^-g, in units
    keep = n < MAX
    if keep:
        new_lo = np.zeros(mod, dtype=np.int64)
        new_hi = np.zeros(mod, dtype=np.int64)
    info_sum = 0.0
    info_low = 0.0
    for start in range(0, mod, CHUNK):
        y = np.arange(start, min(mod, start + CHUNK), dtype=np.int64)
        c_lo = np.zeros(len(y), dtype=np.int64)
        c_hi = np.zeros(len(y), dtype=np.int64)
        for cls, first in ((1, 2), (2, 1)):          # y = 1 mod 3: even g; y = 2 mod 3: odd g
            sel = np.nonzero(y % 3 == cls)[0]
            ys = y[sel]
            acc_lo = np.zeros(len(ys), dtype=np.int64)
            acc_hi = np.zeros(len(ys), dtype=np.int64)
            for g in range(first, G + 1, 2):
                x = ((ys * pow2[g]) % mod - 1) // 3
                if n > 1:
                    x %= coarse
                else:
                    x[:] = 0
                acc_lo += (3 * lo[x]) >> g
                acc_hi += (3 * hi[x] + ((1 << g) - 1)) >> g
            c_lo[sel] = acc_lo
            c_hi[sel] = acc_hi + tail
        # y = 0 mod 3 has rho_n(y) = 0 exactly (Y is a 3-adic unit).
        # int64 -> float64 rounds to nearest (relative error <= 2^-53): inside SLACK.
        assert 3 * int(c_hi.max()) + (1 << G) < (1 << 63)
        parent = y % coarse
        unit = (y % 3 != 0)
        plo = lo[parent[unit]].astype(np.float64)
        phi = hi[parent[unit]].astype(np.float64)
        assert plo.min() > 0
        h_f = c_hi[unit].astype(np.float64)
        l_f = c_lo[unit].astype(np.float64)
        info_sum += float(np.sum(h_f * h_f / plo)) / S
        info_low += float(np.sum(l_f * l_f / phi)) / S
        if keep:
            new_lo[start:start + len(y)] = c_lo
            new_hi[start:start + len(y)] = c_hi
    j_up = info_sum * (1 + SLACK) / mod - 1
    j_lo = info_low * (1 - SLACK) / mod - 1
    line = f'level={n:2d} J in [{j_lo:.9f}, {j_up:.9f}] sup rho_(n-1) <= {max_hi / S:.1f}'
    if n in TABLE:
        ok = TABLE[n] * j_up < 2
        line += f'  p={TABLE[n]}: p*J_up={TABLE[n] * j_up:.6f} <2 ? {ok}'
        assert ok, n
    if n in KERNEL:
        kj = KERNEL[n][0] / KERNEL[n][1]
        line += f'  kernel J_up={kj:.9f} (>= our lower? {kj >= j_lo})'
        assert kj >= j_lo
    print(line + f'  [{time.time() - start_time:.0f}s]', flush=True)
    if keep:
        lo, hi = new_lo, new_hi
        # sanity: the true mean of rho_n is one (float sums, diagnostic only)
        assert lo.sum(dtype=np.float64) <= mod * float(S) * (1 + 1e-12)
        assert hi.sum(dtype=np.float64) >= mod * float(S) * (1 - 1e-12)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I digit_information_enclosure.py 17` (about 55–70 s). Output:

```
level= 1 J in [0.666665000, 0.666668333] sup rho_(n-1) <= 1.0  [0s]
level= 2 J in [0.285713000, 0.285715571] sup rho_(n-1) <= 2.0  [0s]
level= 3 J in [0.206910843, 0.206913257] sup rho_(n-1) <= 3.1  p=9: p*J_up=1.862219 <2 ? True  [0s]
level= 4 J in [0.155740223, 0.155742535] sup rho_(n-1) <= 4.8  p=12: p*J_up=1.868910 <2 ? True  [0s]
level= 5 J in [0.121019445, 0.121021687] sup rho_(n-1) <= 7.3  p=16: p*J_up=1.936347 <2 ? True  [0s]
level= 6 J in [0.097645273, 0.097647469] sup rho_(n-1) <= 11.0  p=20: p*J_up=1.952949 <2 ? True  [0s]
level= 7 J in [0.080389501, 0.080391661] sup rho_(n-1) <= 16.5  p=24: p*J_up=1.929400 <2 ? True  [0s]
level= 8 J in [0.067526529, 0.067528664] sup rho_(n-1) <= 24.8  p=29: p*J_up=1.958331 <2 ? True  [0s]
level= 9 J in [0.057403395, 0.057405510] sup rho_(n-1) <= 37.3  p=34: p*J_up=1.951787 <2 ? True  [0s]
level=10 J in [0.049341400, 0.049343498] sup rho_(n-1) <= 56.1  p=40: p*J_up=1.973740 <2 ? True  kernel J_up=0.049342449 (>= our lower? True)  [0s]
level=11 J in [0.042696714, 0.042698800] sup rho_(n-1) <= 84.2  p=46: p*J_up=1.964145 <2 ? True  kernel J_up=0.042697758 (>= our lower? True)  [0s]
level=12 J in [0.037178759, 0.037180834] sup rho_(n-1) <= 126.3  p=53: p*J_up=1.970584 <2 ? True  kernel J_up=0.037179798 (>= our lower? True)  [0s]
level=13 J in [0.032529219, 0.032531284] sup rho_(n-1) <= 189.6  p=61: p*J_up=1.984408 <2 ? True  kernel J_up=0.032530254 (>= our lower? True)  [0s]
level=14 J in [0.028593377, 0.028595434] sup rho_(n-1) <= 284.5  p=69: p*J_up=1.973085 <2 ? True  kernel J_up=0.028594410 (>= our lower? True)  [1s]
level=15 J in [0.025234587, 0.025236637] sup rho_(n-1) <= 426.8  p=79: p*J_up=1.993694 <2 ? True  kernel J_up=0.025235622 (>= our lower? True)  [5s]
level=16 J in [0.022348847, 0.022350892] sup rho_(n-1) <= 640.2  p=89: p*J_up=1.989229 <2 ? True  kernel J_up=0.022349890 (>= our lower? True)  [16s]
level=17 J in [0.019856760, 0.019858800] sup rho_(n-1) <= 960.3  p=100: p*J_up=1.985880 <2 ? True  kernel J_up=0.019857820 (>= our lower? True)  [53s]
```

`profile_and_startup.py`

```python
"""Reviewer's own recomputation of the entropy profile (Sections 5, 6) and the
startup propagation sum (37) of Section 8, with exact rational arithmetic.

Written from the page formulas only (harmonic inequality (13)/(18), numerator
bounds (15), (19), (20)), not from the author's code.  Differences of route:
  * seed values J_1..J_9 come from the reviewer's exact computation
    (exact_digit_information.py) and J_10..J_17 from the reviewer's pull-back
    enclosure (digit_information_enclosure.py), which confirm the page's p_h;
  * two variants: KERNEL uses p_h for all h <= 17 (as confirmed above);
    MONOTONE uses only J_h <= J_9 for 10 <= h <= 17, to measure how much the
    conclusion depends on those eight enclosures;
  * each row bound B is an exact integer ratio and p = floor(S/B) exactly;
  * E(m) is summed with every bin rounded up at 2^-320 (author: 2^-256),
    square roots are bounded above with isqrt at 2^-100 (author: 2^-80);
  * an optional finer grid x_(i+1) = ceil(grid * x_i) regenerates the profile
    at different points.
Usage: python profile_and_startup.py KERNEL|MONOTONE [grid_num grid_den]
"""

import sys
import time
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'KERNEL'
GRID = F(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else F(101, 100)
HORIZON = 1 << 30
A96 = 6 * (1 << 96)

# Reviewer's exact enclosures give these p with J_h < 2/p (h = 3..9).
SEED = {1: 3, 2: 7, 3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34}
TABLE = {10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
if VARIANT == 'KERNEL':
    SEED.update(TABLE)
elif VARIANT != 'MONOTONE':
    raise SystemExit('variant must be KERNEL or MONOTONE')


def ceil_log2(h):
    return (h - 1).bit_length()


POW3 = [3 ** s for s in range(9)]
MIN_R = [(POW3[s] - 1).bit_length() for s in range(9)]     # least r with 2^r >= 3^s
assert all(2 ** MIN_R[s] >= POW3[s] > 2 ** (MIN_R[s] - 1) or s == 0 for s in range(9))


def row_bounds(h, r, c):
    """Numerator bounds B = num/den of the harmonic inequality available at (h, r)."""
    out = []
    m = h - r
    # (budget_num, budget_den, z) for the Section 5 row and the Section 6 rows s = 0..8
    rows = [(7 * c + 128, 18, 400 * r - 317 * h)]
    for s in range(9):
        if r < MIN_R[s]:
            continue
        rows.append(((350 * c + 4739) * 19 * POW3[s] + 12000, 900 * 19 * POW3[s],
                     400 * r - 317 * (h + s)))
    for bn, bd, z in rows:
        if z <= 0:
            continue
        b = min(128, z * z // (112000 * r))
        tn, td = 317 * z + 80000 * r, 317 * z          # 1 + 80000 r/(317 z)
        if tn >= m * td:
            tn, td = m, 1
        # B = bn/bd + tn/(td 2^b)
        out.append((bn * td * (1 << b) + bd * tn, bd * td * (1 << b)))
    return out


START = time.process_time()
xs, ps, prefix = [1, 2], [SEED[1], SEED[2]], [0, SEED[1]]
h = 3
rows = 0
worst, worst_at = F(0), None
while h < HORIZON:
    c = ceil_log2(h)
    best = max(ps[-1], SEED.get(h, 0))
    for a in range(793, 901):
        r = a * h // 1000
        if not 0 < r < h:
            continue
        assert 10 * r <= 9 * h
        m = h - r
        i = bisect_right(xs, m) - 1
        S = prefix[i] + (m - xs[i] + 1) * ps[i]          # = 2 sum_{s<=m} 1/U_s
        for bnum, bden in row_bounds(h, r, c):
            rows += 1
            p = S * bden // bnum
            if p > best:
                best = p
    prefix.append(prefix[-1] + (h - xs[-1]) * ps[-1])
    xs.append(h)
    ps.append(best)
    nxt = min(HORIZON, -(-(GRID.numerator * h) // GRID.denominator))
    if nxt <= h:
        nxt = h + 1
    ratio = F(2 * nxt ** 7, best * A96)
    if ratio > worst:
        worst, worst_at = ratio, (h, nxt)
    h = nxt
print(f'[profile built in {time.process_time() - START:.1f}s cpu]')
print(f'variant {VARIANT}, grid {GRID}: {len(xs)} grid points, {rows} rows, '
      f'max 2x_(i+1)^7/(p_i 6 2^96) = {float(worst):.6f} at bin {worst_at} (<1 needed for (21))')
# The induction past 2^30 is coefficient-independent: J_h <= c A96 h^-7 with
# c = max(1, worst) for every h, hence a tail 2^96 c (H-1)^-6.
COEF = max(F(1), worst)

# E(m) = sum_{s>=m+1} J_s <= bins + 2^96 c (H-1)^-6, every term rounded UP at 2^-320.
ES = 1 << 320


def up(fr):
    return -(-fr.numerator * ES // fr.denominator)


ends = xs[1:] + [HORIZON]
bin_tail = [0] * (len(xs) + 1)
bin_tail[-1] = up(COEF * F(1 << 96, (HORIZON - 1) ** 6))
for i in range(len(xs) - 1, -1, -1):
    bin_tail[i] = bin_tail[i + 1] + -(-2 * (ends[i] - xs[i]) * ES // ps[i])


def E(m):
    if m + 1 >= HORIZON:
        return F(up(COEF * F(1 << 96, m ** 6)), ES)
    i = bisect_right(xs, m + 1) - 1
    return F(bin_tail[i + 1] + -(-2 * (ends[i] - (m + 1)) * ES // ps[i]), ES)


def sqrt_up(x, bits=100):
    n = x.numerator << (2 * bits)
    d = x.denominator
    v = -(-n // d)
    s = isqrt(v)
    if s * s < v:
        s += 1
    return F(s, 1 << bits)


def width(z):
    n = 16 * z * ceil_log2(z)
    s = isqrt(n)
    return s + (s * s < n)


def eps(z):
    # (30): 2 * 2^-floor(40 ceil(log2 z)/21)
    return F(2, 1 << (40 * ceil_log2(z) // 21))


d = 385000
p = 33 * d // 4
delta, S_j, V_j = d, p, width(p)
mix = rej = F(0)
least_gap = None
for j in range(320):
    nd = delta + -(-delta // 10)
    gap = F(83, 200) * S_j - V_j - F(317, 200) * (delta + nd)
    assert gap > 8
    least_gap = gap if least_gap is None else min(least_gap, gap)
    Hj = F(97, 128) * (2 * V_j + 1)
    mix += sqrt_up(Hj * E(delta))
    rej += sqrt_up(Hj * eps(delta))
    S_j += delta
    V_j += width(delta)
    delta = nd
late = sqrt_up(COEF) * F(5, 1 << 106) + F(20, 1 << 33)
total = mix + rej + late
print(f'mixing {float(mix):.15f}  rejection {float(rej):.15f}  total {float(total):.15f}')
print(f'least packing margin (33) for j<320: {least_gap} = {float(least_gap)}')
print('total < 13/10 ?', total < F(13, 10))
seed_root_lower = F(4, 3)
print('4/3 - total =', float(seed_root_lower - total), '; > 31/1000 ?', seed_root_lower - total > F(31, 1000))
```

Commands, each a few seconds:

- `nice -n 19 <checkout>/.venv/bin/python -I profile_and_startup.py KERNEL`
- `nice -n 19 <checkout>/.venv/bin/python -I profile_and_startup.py MONOTONE`
- `nice -n 19 <checkout>/.venv/bin/python -I profile_and_startup.py KERNEL 201 200`

Output:

```
[profile built in 0.9s cpu]
variant KERNEL, grid 101/100: 1685 grid points, 1729349 rows, max 2x_(i+1)^7/(p_i 6 2^96) = 0.676169 at bin (13333993, 13467333) (<1 needed for (21))
mixing 1.263877624803113  rejection 0.035401088729647  total 1.299278715861067
least packing margin (33) for j<320: 12933/4 = 3233.25
total < 13/10 ? True
4/3 - total = 0.034054617472266825 ; > 31/1000 ? True
[profile built in 0.9s cpu]
variant MONOTONE, grid 101/100: 1685 grid points, 1729349 rows, max 2x_(i+1)^7/(p_i 6 2^96) = 1.747083 at bin (13333993, 13467333) (<1 needed for (21))
mixing 2.039065726092312  rejection 0.035401088729647  total 2.074466817150265
least packing margin (33) for j<320: 12933/4 = 3233.25
total < 13/10 ? False
4/3 - total = -0.7411334838169318 ; > 31/1000 ? False
[profile built in 1.8s cpu]
variant KERNEL, grid 201/200: 3222 grid points, 3366565 rows, max 2x_(i+1)^7/(p_i 6 2^96) = 0.620352 at bin (13227531, 13293669) (<1 needed for (21))
mixing 1.237325464628462  rejection 0.035401088729647  total 1.272726555686416
least packing margin (33) for j<320: 12933/4 = 3233.25
total < 13/10 ? True
4/3 - total = 0.060606777646917354 ; > 31/1000 ? True
```

`joint_mass_inverse_tree.py`

```python
"""Depth-22 initial mass eta_22 of Section 8.4 by a different generation route.

The author's kernel walks forward offsets b = 2^a off(prefix) and TESTS each
child against the residue r with a table of inverses of 2 (generate-and-test),
rounding each CDF term down at 2^-48.  Here the children are GENERATED from
the inverse Syracuse residue: x_0 = r, x_{q+1} = (2^e x_q - 1)/3 mod 3^(21-q),
and only gaps e of the parity forced by x_q mod 3 are produced (x_q = 0 mod 3
is a dead end).  This is exactly the condition off(prefix) = r (mod 3^q),
derived from r = off(prefix) + wt(prefix) x_q.  The real offset is tracked as
an exact integer numerator and each CDF term is bounded below and above at
2^-160, so the result is a rigorous enclosure of the page's lower bound

  eta_22 >= 3^22 sum_{u in U} 2^-A G((3/4 - beta_u)/omega_u).
"""

import sys

sys.setrecursionlimit(100)
DEPTH, MAX_TOTAL, R = 22, 60, 27758094806
P3 = [3 ** k for k in range(DEPTH + 1)]
SCALE_BITS = 160
assert R % 3 != 0

lower_sum = 0      # sum of floor(2^SCALE * 3^22 2^-A G)
upper_sum = 0      # sum of ceil(...)
raw = 0            # 2^60 * 3^22 * sum 2^-A   (prefix mass without the CDF factor)
leaves = 0
nodes = 0


def leaf(a, b):
    """Add 3^22 2^-a G(x), x = (3 2^a - 4 b)/(4 3^22), as floor/ceil at 2^-SCALE."""
    global lower_sum, upper_sum, raw, leaves
    num = 3 * (1 << a) - 4 * b          # > 0 by pruning
    den = 4 * P3[DEPTH]
    if num <= den:                      # G = 6x/25 on [0, 1]
        g_num, g_den = 6 * num, 25 * den
    else:                               # G = (150x - 36)/(150x + 325)
        g_num, g_den = 150 * num - 36 * den, 150 * num + 325 * den
    top = P3[DEPTH] * g_num << SCALE_BITS
    bottom = g_den << a
    q, rem = divmod(top, bottom)
    lower_sum += q
    upper_sum += q + (rem > 0)
    raw += P3[DEPTH] << (MAX_TOTAL - a)
    leaves += 1


def walk(q, a, b, x):
    """q letters chosen, total a, offset numerator b (offset = b/2^a), inverse residue x mod 3^(22-q)."""
    global nodes
    nodes += 1
    if q == DEPTH:
        leaf(a, b)
        return
    digit = x % 3
    if digit == 0:
        return
    # 2^e x = 1 (mod 3): e even if x = 1, e odd if x = 2 (mod 3).
    e = 2 if digit == 1 else 1
    budget = MAX_TOTAL - a - (DEPTH - q - 1)
    modulus = P3[DEPTH - q - 1]
    while e <= budget:
        nb = (b << e) + P3[q]
        na = a + e
        if 4 * nb >= 3 << na:          # offset >= 3/4 here and in every extension;
            # a larger gap e adds a smaller term, so keep scanning larger e
            e += 2
            continue
        nx = (((x << e) - 1) // 3) % modulus
        walk(q + 1, na, nb, nx)
        e += 2


walk(0, 0, 0, R % P3[DEPTH])
den = 1 << SCALE_BITS
print(f'leaves (positive contributions) {leaves}, tree nodes {nodes}')
print(f'eta_22 lower bound in [{lower_sum / den:.17f}, {upper_sum / den:.17f}]')
print('lower bound > 89/50 ?', 50 * lower_sum > 89 * den)
print(f'raw prefix mass 3^22 sum 2^-A = {raw}/2^60 = {raw / 2**60:.12f}')
print('author raw numerator 3073038432137824815 equal ?', raw == 3073038432137824815)
author = 580942593925936926324790140478170 / 2 ** 108
print(f'author (2^-48 floors) {author:.17f}; reviewer lower - author = {lower_sum / den - author:.3e}')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I joint_mass_inverse_tree.py` (about 3 s). Output:

```
leaves (positive contributions) 887246, tree nodes 10463869
eta_22 lower bound in [1.79016758017913391, 1.79016758017913391]
lower bound > 89/50 ? True
raw prefix mass 3^22 sum 2^-A = 3073038432137824815/2^60 = 2.665435955404
author raw numerator 3073038432137824815 equal ? True
author (2^-48 floors) 1.79016758017912991; reviewer lower - author = 3.997e-15
```

`scalar_gates.py`

```python
"""Reviewer's exact re-check of the scalar gates of Sections 8 and 10 to 13.

Written from the page text.  Logarithms come from the reviewer's own atanh
series with explicit remainders (not the author's 0.7 / 287682e-6 bounds),
so the clock residuals are checked in their own form.  The schedule gates are
evaluated exactly for every generation j < 3000 (the author's code stops at
320 or 512 and argues analytically beyond).
"""

from fractions import Fraction as F
from math import isqrt


def atanh(z, terms=400):
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return s, s + rem


def log_ratio(num, den, terms=60):
    """Rigorous bounds for log(num/den), num/den in [1, 2]: log x = 2 atanh((x-1)/(x+1))."""
    x = F(num, den)
    lo, hi = atanh((x - 1) / (x + 1), terms)
    return 2 * lo, 2 * hi


a, b = atanh(F(1, 3))
c, d_ = atanh(F(1, 5))
LN2 = (2 * a, 2 * b)
LN3 = (2 * a + 2 * c, 2 * b + 2 * d_)
LOG2_3 = (LN3[0] / LN2[1], LN3[1] / LN2[0])
SHIFT = 1400
L23_LO = LOG2_3[0].numerator * (1 << SHIFT) // LOG2_3[0].denominator
L23_HI = -(-LOG2_3[1].numerator * (1 << SHIFT) // LOG2_3[1].denominator)


def B0(n):
    if n == 0:
        return 0
    lo, hi = (n * L23_LO) >> SHIFT, (n * L23_HI) >> SHIFT
    assert lo == hi, n
    return lo + 1


def width(z):
    n = 16 * z * (z - 1).bit_length()
    s = isqrt(n)
    return s + (s * s < n)


def radius(z):
    ell = 3 * z // 5
    return 2 * ell - B0(ell) - 2 * (-(-z // 100))


# ---------------------------------------------------------------- constants
d, p = 385000, 3176250
q = p + d
b_br, N_br = 327500, 240000
Lam = 2 * 3 ** (b_br + 1)
m = 2 * N_br
K = N_br * (Lam + 1)
H = q + m
assert 4 * p == 33 * d and q == 3561250 and q <= 3570000
assert K < 3 ** 327513 and K > 2 ** 100
assert K > 4 * p + 3 * m and K > 20002 * m
assert K - 2 * m > 4 * p + m
# Lambda^N 3^-H > 2:  Lambda^N = 2^N 3^(N(b+1)), and N(b+1) - H > 0.
assert N_br * (b_br + 1) - H > 1
assert K % 10 == 0
E_all = 71 + 21 * K // 10                      # D_all = 2^E_all
assert E_all > 5 + 2 ** 100 + K                 # onset of Section 13
assert E_all < 3 * K < 3 ** 327514
assert E_all < 2 ** (2 ** 19)                   # D_all < 2^(2^(2^19)), exact integer comparison
print('constants: K has', K.bit_length(), 'bits; log2 D_all has', E_all.bit_length(),
      'bits < 2^19 + 1 = 524289 bits; all scalar seed and tower gates hold')

# ---------------------------------------------------------------- clocks
L = log_ratio(4, 3)
cstep = (LN3[0] + log_ratio(12289, 12288)[0], LN3[1] + log_ratio(12289, 12288)[1])
cgain = (2 * LN2[0] - cstep[1], 2 * LN2[1] - cstep[0])
# (67): coefficient of T in log(s/t), with log 2 itself instead of 7/10.
coef67 = L[0] - LN2[1] / 25000 - F(23, 1000) * LN2[1] - F(23, 100) * LN2[1] / d
assert coef67 > F(27, 100)
# s > t1: (L - log2/25000 - 0.23 log2) T - 3 log 2 > 0 with T >= d.
assert (L[0] - LN2[1] / 25000 - F(23, 100) * LN2[1]) * d > 3 * LN2[1]
# (68): extra coefficient (log2/25000 + log2/1000) T + (j/100) log2, j <= T/d.
kappa = LN2[1] / 25000 + LN2[1] / 1000 + LN2[1] / (100 * d)
assert kappa < F(729, 10 ** 6)
# Accelerated clock: n+m <= (1 + kappa*100/27) log(s/t) / c_gain <= 3.4881 log(s/t).
acc_needed = (1 + F(729, 10 ** 6) * F(100, 27)) / cgain[0]
assert acc_needed < F(34881, 10000)
# Ordinary clock: (n+m+A+K) log2 <= log(s/t)(1 + 3.4881(log2 + c_step)) + m c_gain,
# and m c_gain < 1e-4 log(s/t) because log(s/t) > (K-2m) log 2 > 10^4 m.
residual = F(1046, 100) * LN2[0] - 1 - F(34881, 10000) * (LN2[1] + cstep[1])
assert residual > F(1, 10000)
assert (K - 2 * m) * LN2[0] > 10000 * m and cgain[1] < 1
print(f'clocks: accelerated needs {float(acc_needed):.6f} <= 3.4881 '
      f'(margin {float(F(34881, 10000) - acc_needed):.2e}); ordinary residual '
      f'{float(residual):.3e} > 1e-4')
# For comparison: the bare asymptotic constants 1/L and 3/L.
print(f'  1/L = {float(1 / L[0]):.6f}, 3/L-type ordinary constant 1/log2 + (1/L)(1+log2(3)) '
      f'= {float(1 / LN2[0] + (1 / L[0]) * (1 + LOG2_3[1])):.6f}')

# ---------------------------------------------------------------- census (11.2)
assert 7 * (F(1, 2 ** 13) + F(1, 2 ** 9)) == F(119, 8192) < F(1, 64)
assert F(1, 40) - F(1, 64) > F(1, 128)
assert F(3, 2) * F(1, 128) ** 2 > F(1, 2 ** 14)
assert 44 * 1 < 49                                   # sqrt(44) < 7
# (61): B = 2^32 t1 sqrt(n log n) < 2^52 t1^(11/10), checked on t1 = 2^k (k <= 4000)
import math


def iroot_ceil(a, k):
    """Least integer n with n^k >= a (a >= 1), by bisection."""
    lo, hi = 1, 1 << (a.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k >= a:
            hi = mid
        else:
            lo = mid + 1
    return lo

worst = -1e9
for k in range(0, 4001, 7):
    # n = ceil((2^160 2^k)^(1/6)) = ceil(2^((160+k)/6))
    e = 160 + k
    n = iroot_ceil(1 << e, 6)
    assert n ** 6 >= (1 << e) > (n - 1) ** 6
    log2B = 32 + k + 0.5 * (math.log2(n) + math.log2(math.log(n)))
    worst = max(worst, log2B - (52 + 1.1 * k))
assert worst < -3
print(f'census: (60) and the B envelope (61) hold; max log2(B / 2^52 t1^1.1) on samples = {worst:.2f}')

# ---------------------------------------------------------------- schedule gates
delta, S, V = d, p, width(p)
assert F(83, 200) * p - width(p) - d - 1 > 8          # initial block suppresses the suffix
least33 = None
for j in range(3000):
    nd = delta + -(-delta // 10)
    g33 = F(83, 200) * S - V - F(317, 200) * (delta + nd)
    assert g33 > 8, j
    least33 = g33 if least33 is None else min(least33, g33)
    # (49): global source height 4p + (83/200) S_j - V_j - 1 >= 4 delta_j
    assert 4 * p + F(83, 200) * S - V - 1 >= 4 * delta, j
    # w(z) <= z/25 for the regular scale
    assert 25 * width(delta) <= delta
    if j >= 320:
        assert V ** 2 <= 34001 ** 2 * j * F(11, 10) ** j, j            # (36)
        assert S >= F(999, 100) * delta and 10 * V <= delta
    if j >= 512:
        r0, r1 = radius(delta), radius(nd)
        assert S >= F(999, 100) * delta and 1000 * V <= delta and 25000 * V <= delta  # (50)
        # Integer forms with log2 3 in [L23_LO, L23_HI] / 2^SHIFT.
        one = 1 << SHIFT
        # overlap: r_j + r_{j+1} - delta_{j+1} log2(4/3) > w(delta_j) + 2 V_j + 1
        assert (r0 + r1) * one - nd * (2 * one - L23_LO) > (width(delta) + 2 * V + 1) * one, j
        assert 2 * r0 > 2 * V + 1                                        # nonempty window
        # terminal packing at Q = d+ + k_j: Q log2 3 - S log2(4/3) + V < -8
        Q = delta + 3 * delta // 5 + delta
        assert Q * L23_HI - S * (2 * one - L23_HI) + V * one < -8 * one, j
        # mask: R_j + 1 <= delta/200
        assert 200 * (80 + j // 4 + 1) <= delta
        # (52): X > 3^delta from log2 X > (4 + 83/200 - 23/100) delta - 2
        assert ((800 + 83 - 46) * delta - 400) * one > 200 * delta * L23_HI
    if j == 512:
        # upper endpoint height at J: log2(4/3)(S+delta) + V + r < 5 delta < 2^97
        one = 1 << SHIFT
        assert (S + delta) * (2 * one - L23_LO) + (V + radius(delta)) * one < 5 * delta * one
        assert 5 * delta < 2 ** 97
        print(f'J=512: delta_J ~ 2^{delta.bit_length() - 1}, upper-endpoint height < 2^{(5 * delta).bit_length()}')
    S += delta
    V += width(delta)
    delta = nd
print(f'schedule gates (33), (49), (36), (50), overlap, terminal packing, mask and (52) hold for every j < 3000;'
      f' least packing margin {least33} = {float(least33)}')
# w(z) <= z/25 on [d, 4d] exhaustively (the analytic argument covers the rest)
assert all(25 * width(z) <= z for z in range(d, 4 * d))
print('w(z) <= z/25 for every d <= z < 4d')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I scalar_gates.py` (under 1 s). Output:

```
constants: K has 519096 bits; log2 D_all has 519097 bits < 2^19 + 1 = 524289 bits; all scalar seed and tower gates hold
clocks: accelerated needs 3.486431 <= 3.4881 (margin 1.67e-03); ordinary residual 1.995e-04 > 1e-4
  1/L = 3.476059, 3/L-type ordinary constant 1/log2 + (1/L)(1+log2(3)) = 10.428178
census: (60) and the B envelope (61) hold; max log2(B / 2^52 t1^1.1) on samples = -4.56
J=512: delta_J ~ 2^88, upper-endpoint height < 2^92
schedule gates (33), (49), (36), (50), overlap, terminal packing, mask and (52) hold for every j < 3000; least packing margin 12933/4 = 3233.25
w(z) <= z/25 for every d <= z < 4d
```

`first_crossing_model.py`

```python
"""Small-scale model of the terminal first-crossing families (Section 10, Lau 5.1-5.2, 15.7).

(A) Lemma 5.1 and display (5.2) exactly for every scale 256 <= delta <= 10^6,
    with B_0(n) = ceil(n log2 3) from a rigorous rational enclosure of log2 3.
(B) Valid inverse paths from actual integers s >= 16^delta (delta = 256, 400,
    1000): every word of FC_u(delta, R) found is checked exactly against
    (47) [Lau 5.2(1),(2)], (48) [Lau 5.2(4)], Lau 5.2(3) when u = r, the
    shift rule of 10.2 (source in [X, 32X) for R = 1), and the last-letter
    reduction of 11.2 (new gap >= 2, overshoot 0 or 1, lift formula, weight
    ratio 4^-i, prefix inequalities and mask unchanged).
(C) Exact first-crossing mass at delta = 256 and 1024 by an integer dynamic
    programme: the omitted mass splits as P(no crossing in the window) plus
    exactly 2^-(R+1) of the crossing mass.  Compared with Lau 15.7's bound
    (vacuous at these scales; shown for shape only).
(D) The reviewer's endpoint bound: P(no crossing) <= P(deg_dlo >= H(dlo)) +
    P(deg_dhi < H(dhi)) <= exp(-(2e)^2/(12 dlo)) + exp(-(2e)^2/(12 dhi)), checked
    exactly against (C), and the scalar fact that turns it into Lau 15.7's form.
"""

import random
from fractions import Fraction as F

random.seed(20261203)


def atanh_bounds(z, terms=80):
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return s, s + rem


a2, b2 = atanh_bounds(F(1, 3))
a5, b5 = atanh_bounds(F(1, 5))
LN2 = (2 * a2, 2 * b2)
LN3 = (2 * a2 + 2 * a5, 2 * b2 + 2 * b5)     # 3 = 2 * (1+1/5)/(1-1/5)
LOG2_3 = (LN3[0] / LN2[1], LN3[1] / LN2[0])
SH = 1 << 200
L23_LO = LOG2_3[0].numerator * SH // LOG2_3[0].denominator
L23_HI = -(-LOG2_3[1].numerator * SH // LOG2_3[1].denominator)


def B0(n):
    if n == 0:
        return 0
    lo, hi = (n * L23_LO) >> 200, (n * L23_HI) >> 200
    if lo == hi:
        return lo + 1        # n log2 3 is irrational for n >= 1
    return (3 ** n).bit_length()


def scale_data(z):
    ell = 3 * z // 5
    e = -(-z // 100)
    r = 2 * ell - B0(ell) - 2 * e
    return ell, z - ell, z + ell, e, r


def line(z, u, a, r):
    return 2 * z + B0(max(a - z, 0)) - B0(max(z - a, 0)) + u - r


# (A) Lemma 5.1 and (5.2) on an exact range of scales.
for z in range(256, 1_000_001):
    ell, dlo, dhi, e, r = scale_data(z)
    assert F(229, 1000) * z - 4 < r <= F(23, 100) * z, z
print('(A) Lemma 5.1 holds for every 256 <= delta <= 10^6')
for n in list(range(0, 5000)) + random.sample(range(5000, 10 ** 7), 3000):
    b = B0(n)
    assert n * LOG2_3[1] - 1 < b and (n == 0 or b > n * LOG2_3[0])
    if 0 < n < 4000:
        assert b == (3 ** n).bit_length()
print('(A) n log2 3 <= B_0(n) < n log2 3 + 1 (hence (5.2)) on 8000 values; B_0 = bitlen(3^n) checked to n < 4000')


# (B) Exact checks on valid inverse paths.
def random_gap(parity_odd):
    # geometric 2^-e restricted to the forced parity
    e = 1 if parity_odd else 2
    while random.random() < 0.25:
        e += 2
    return e


def walk(s, gaps):
    xs = [s]
    for g in gaps:
        v = (1 << g) * xs[-1] - 1
        assert v % 3 == 0
        xs.append(v // 3)
    return xs


def wt_off(gaps):
    deg = 0
    off = F(0)
    for i, g in enumerate(gaps, 1):
        deg += g
        off += F(3 ** (i - 1), 1 << deg)
    return F(3 ** len(gaps), 1 << deg), off, deg


checked = reduced = shifted = 0
for z in (256, 400, 1000):
    ell, dlo, dhi, e, r = scale_data(z)
    for trial in range(60):
        s = (1 << (4 * z)) + random.randrange(1 << 64)
        s |= 1
        while s % 3 == 0:
            s += 2
        u = random.choice([0, r, 2 * r, random.randrange(0, 2 * r + 1)])
        R = random.choice([0, 1, 3, 80])
        gaps, x, deg = [], s, 0
        word = None
        for length in range(1, dhi + 1):
            while True:
                # gap of the parity forced by x mod 3; resample if the next
                # point would be a multiple of 3 (which has no inverse step)
                g = random_gap(x % 3 == 2)
                nxt = ((1 << g) * x - 1) // 3
                if nxt % 3:
                    break
            gaps.append(g)
            deg += g
            x = nxt
            H = line(z, u, length, r)
            if length < dlo:
                continue
            if length == dlo:
                if deg >= H:
                    break
                continue
            if deg >= H:
                if deg <= H + R:
                    word = list(gaps)
                break
        if word is None:
            continue
        wt, off, dg = wt_off(word)
        xs = walk(s, word)
        src = xs[-1]
        assert all(v > 0 and v % 2 == 1 for v in xs[1:])
        assert s == wt * src + off                                   # (22)
        lo_w = F(2) ** (-R - 1 + r - u) * F(3, 4) ** z
        hi_w = F(2) ** (1 + r - u) * F(3, 4) ** z
        assert lo_w < wt < hi_w                                      # (47) / 5.2(1)
        assert 0 < off < 2 ** z                                      # (47) / 5.2(2)
        if u == r:
            assert 16 ** e * wt < F(1, 2)                            # 5.2(3)
        assert F(2) ** (u - r - 2) * F(4, 3) ** z * s < src          # (48) / 5.2(4)
        assert src < F(2) ** (R + 1 + u - r) * F(4, 3) ** z * s
        checked += 1
        # Shift rule of 10.2 for a cap-one word at this source.
        if R <= 1:
            Xm = F(1, 4) * F(2) ** (-r) * F(4, 3) ** z * s
            if u >= 1:
                # any X with 2^(u-1) Xm < X <= 2^u Xm has least shift u
                X = F(2) ** (u - 1) * Xm * (1 + F(random.randrange(1, 1000), 1000))
                assert X <= F(2) ** u * Xm < 2 * X
                assert X <= src < 32 * X
                shifted += 1
        # Last-letter reduction of 11.2.
        o = dg - line(z, u, len(word), r)
        i = o // 2
        new = word[:-1] + [word[-1] - 2 * i]
        assert new[-1] >= 2 or i == 0
        assert new[-1] >= 1
        xs2 = walk(s, new)
        s2 = xs2[-1]
        assert s2 > 0 and s2 % 2 == 1
        assert src == 4 ** i * s2 + (4 ** i - 1) // 3                # lift_i
        wt2, off2, dg2 = wt_off(new)
        assert wt == wt2 / 4 ** i
        assert 0 <= dg2 - line(z, u, len(new), r) <= 1
        reduced += 1
print(f'(B) {checked} first-crossing words checked exactly against (47), (48), 5.2(3); '
      f'{shifted} shift-rule checks; {reduced} last-letter reductions')


# (C) Exact omitted mass of FC_u(delta, R).
def omitted(z, u):
    ell, dlo, dhi, e, r = scale_data(z)
    # N_i(k) = 2^k P(L_i = k) for the walk constrained below the line from dlo on.
    # Before dlo the law of L_dlo is negative binomial: N(k) = C(k-1, dlo-1).
    from math import comb
    Hd = line(z, u, dlo, r)
    N = {k: comb(k - 1, dlo - 1) for k in range(dlo, Hd)}       # deg_dlo < H(dlo)
    stay = sum(F(v, 1 << k) for k, v in N.items())
    p_fail_start = 1 - stay
    cross = F(0)
    for length in range(dlo + 1, dhi + 1):
        H = line(z, u, length, r)
        # Crossing now: P(deg >= H) = sum_k (N(k)/2^k) 2^-(H-1-k) = (sum N)/2^(H-1),
        # because every surviving state k is below H(length-1) < H.
        assert not N or max(N) < H
        cross += F(sum(N.values()), 1 << (H - 1))
        newN = {}
        run = 0
        keys = sorted(N)
        idx = 0
        for k in range(min(keys) + 1 if keys else H, H):
            while idx < len(keys) and keys[idx] < k:
                run += N[keys[idx]]
                idx += 1
            if run:
                newN[k] = run
        N = newN
    no_cross = 1 - cross
    return float(p_fail_start), float(no_cross), float(cross)


def cdf_le(n, m):
    """Exact P(L_n <= m) for a sum of n fair geometric letters."""
    from math import comb
    if m < n:
        return F(0)
    return sum((F(comb(k - 1, n - 1), 1 << k) for k in range(n, m + 1)), F(0))


import math
for z in (256, 1024):
    ell, dlo, dhi, e, r = scale_data(z)
    for u in (0, r, 2 * r):
        fail_start, no_cross, cross = omitted(z, u)
        # (D) the two coarse endpoints: no crossing implies deg_dlo >= H(dlo) or deg_dhi < H(dhi)
        start = 1 - cdf_le(dlo, line(z, u, dlo, r) - 1)
        end = cdf_le(dhi, line(z, u, dhi, r) - 1)
        assert no_cross <= float(start + end) + 1e-12
        # line(dlo) >= 2 dlo + 2e and line(dhi) <= 2 dhi - 2e for 0 <= u <= 2r
        assert line(z, u, dlo, r) >= 2 * dlo + 2 * e and line(z, u, dhi, r) <= 2 * dhi - 2 * e
        chern = math.exp(-(2 * e) ** 2 / (12 * dlo)) + math.exp(-(2 * e) ** 2 / (12 * dhi))
        assert float(start + end) <= chern
        for R in (0, 1):
            om = no_cross + 2.0 ** -(R + 1) * cross
            print(f'(C) delta={z} u={u} R={R}: 1-mass = {om:.6f} = P(no crossing) {no_cross:.3e} '
                  f'+ 2^-(R+1)*P(cross); endpoints {float(start + end):.3e} <= Chernoff {chern:.3e}; '
                  f'Lau 15.7 bound {2.0 ** 116 * z ** -6 + 2.0 ** -(R + 1):.3e}')
# (D) analytic: for every delta >= 256, 2 exp(-delta/48000) <= 2^104 delta^-6 (max of
# 2 e^(-x) x^6 48000^6 at x = 6), so the endpoint bound implies Lau 15.7's first inequality.
assert 2 * math.exp(-6) * 6 ** 6 * 48000 ** 6 < 2 ** 104
print('(D) endpoint Chernoff bound 2 exp(-delta/48000) + 2^-(R+1) <= 2^104 delta^-6 + 2^-(R+1) for all delta')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I first_crossing_model.py` (about 4 s). In part (C), the split into "P(no crossing) + 2^-(R+1) P(cross)" applies the memorylessness argument of F4; the program computes the crossing mass exactly and does not test that split independently. Output:

```
(A) Lemma 5.1 holds for every 256 <= delta <= 10^6
(A) n log2 3 <= B_0(n) < n log2 3 + 1 (hence (5.2)) on 8000 values; B_0 = bitlen(3^n) checked to n < 4000
(B) 70 first-crossing words checked exactly against (47), (48), 5.2(3); 29 shift-rule checks; 70 last-letter reductions
(C) delta=256 u=0 R=0: 1-mass = 0.669917 = P(no crossing) 3.398e-01 + 2^-(R+1)*P(cross); endpoints 3.398e-01 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=256 u=0 R=1: 1-mass = 0.504875 = P(no crossing) 3.398e-01 + 2^-(R+1)*P(cross); endpoints 3.398e-01 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=256 u=57 R=0: 1-mass = 0.504593 = P(no crossing) 9.186e-03 + 2^-(R+1)*P(cross); endpoints 1.091e-02 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=256 u=57 R=1: 1-mass = 0.256890 = P(no crossing) 9.186e-03 + 2^-(R+1)*P(cross); endpoints 1.091e-02 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=256 u=114 R=0: 1-mass = 0.699622 = P(no crossing) 3.992e-01 + 2^-(R+1)*P(cross); endpoints 4.166e-01 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=256 u=114 R=1: 1-mass = 0.549433 = P(no crossing) 3.992e-01 + 2^-(R+1)*P(cross); endpoints 4.166e-01 <= Chernoff 1.964e+00; Lau 15.7 bound 2.951e+20
(C) delta=1024 u=0 R=0: 1-mass = 0.612025 = P(no crossing) 2.240e-01 + 2^-(R+1)*P(cross); endpoints 2.240e-01 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(C) delta=1024 u=0 R=1: 1-mass = 0.418037 = P(no crossing) 2.240e-01 + 2^-(R+1)*P(cross); endpoints 2.240e-01 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(C) delta=1024 u=232 R=0: 1-mass = 0.500001 = P(no crossing) 1.568e-06 + 2^-(R+1)*P(cross); endpoints 1.884e-06 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(C) delta=1024 u=232 R=1: 1-mass = 0.250001 = P(no crossing) 1.568e-06 + 2^-(R+1)*P(cross); endpoints 1.884e-06 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(C) delta=1024 u=464 R=0: 1-mass = 0.669996 = P(no crossing) 3.400e-01 + 2^-(R+1)*P(cross); endpoints 3.499e-01 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(C) delta=1024 u=464 R=1: 1-mass = 0.504994 = P(no crossing) 3.400e-01 + 2^-(R+1)*P(cross); endpoints 3.499e-01 <= Chernoff 1.882e+00; Lau 15.7 bound 7.206e+16
(D) endpoint Chernoff bound 2 exp(-delta/48000) + 2^-(R+1) <= 2^104 delta^-6 + 2^-(R+1) for all delta
```

`orbits_and_clocks.py`

```python
"""Clocks and counts on actual orbits (model tests for Sections 12 and 13).

(1) The two per-step inequalities the clocks rest on, on every odd step of the
    orbits of all odd n < 2*10^5: e log2 <= log(x/S(x)) + log(3 + 1/x) and
    3x + 1 <= 4x (exact integer forms), and the bridge bound I_e(u) >= 2^(e-2) u
    on every legal inverse step from every u < 3*10^4, e <= 40.
(2) For targets t in {1, 2, 5, 7, 10, 16}, the number of odd
    n < X = 2*10^5 that reach t within floor(10.46 log(n/t)) steps of C and reach
    the odd part of t within floor(3.4881 log(n/t)) steps of S, against the
    theorem's floor(X / (t^2.1 D_all)), which is 0 at every computable X.
"""

import math

# (1) per-step inequalities, exact integer forms
steps = 0
for n in range(3, 200001, 2):
    x = n
    while x != 1:
        y = 3 * x + 1
        e = (y & -y).bit_length() - 1
        nxt = y >> e
        # 2^e nxt = 3x + 1 <= 4x  and  2^e nxt = x (3 + 1/x)
        assert (nxt << e) == 3 * x + 1 <= 4 * x
        steps += 1
        x = nxt
legal = 0
for u in range(1, 30000):
    for e in range(1, 41):
        v = (1 << e) * u - 1
        if v % 3 == 0:
            # I_e(u) = v/3 >= 2^(e-2) u  <=>  4v >= 3 * 2^e u
            assert 4 * v >= 3 * (1 << e) * u, (u, e)
            legal += 1
print(f'(1) {steps} odd steps satisfy 3x+1 <= 4x exactly; {legal} legal inverse steps satisfy I_e(u) >= 2^(e-2) u')

# (2) counts of n < X meeting both clocks
X = 2 * 10 ** 5
targets = [1, 2, 5, 7, 10, 16]
for t in targets:
    todd = t
    while todd % 2 == 0:
        todd //= 2
    hit = both = 0
    for n in range(1, X, 2):
        if n <= t:
            continue
        lt = math.log(n / t)
        c_dead = math.floor(10.46 * lt)
        s_dead = math.floor(3.4881 * lt)
        # C-steps to first reach t
        x, k, reach_c = n, 0, None
        while k <= c_dead:
            if x == t:
                reach_c = k
                break
            if x == 1 and t != 1:
                break
            x = x // 2 if x % 2 == 0 else 3 * x + 1
            k += 1
        if reach_c is None:
            continue
        hit += 1
        # S-steps to reach the odd part of t
        x, k, ok = n, 0, False
        while k <= s_dead:
            if x == todd:
                ok = True
                break
            y = 3 * x + 1
            x = y >> ((y & -y).bit_length() - 1)
            k += 1
        both += ok
    print(f'(2) t={t:2d}: odd n<2*10^5 reaching t within the C-clock: {hit:6d}; also within the S-clock: {both:6d}'
          f'  (= {both / (X / 2):.4f} of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I orbits_and_clocks.py` (about 6 s). Output:

```
(1) 4041077 odd steps satisfy 3x+1 <= 4x exactly; 400000 legal inverse steps satisfy I_e(u) >= 2^(e-2) u
(2) t= 1: odd n<2*10^5 reaching t within the C-clock:  51394; also within the S-clock:  51394  (= 0.5139 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
(2) t= 2: odd n<2*10^5 reaching t within the C-clock:  47936; also within the S-clock:  47936  (= 0.4794 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
(2) t= 5: odd n<2*10^5 reaching t within the C-clock:  38664; also within the S-clock:  38664  (= 0.3866 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
(2) t= 7: odd n<2*10^5 reaching t within the C-clock:  12881; also within the S-clock:  12881  (= 0.1288 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
(2) t=10: odd n<2*10^5 reaching t within the C-clock:  35095; also within the S-clock:  35095  (= 0.3509 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
(2) t=16: odd n<2*10^5 reaching t within the C-clock:  35673; also within the S-clock:  35673  (= 0.3567 of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0
```

`sections_2_3_6_identities.py`

```python
"""Symbolic and exact re-checks of the closed forms of Sections 2, 3 and 6.

(1) Section 3: (RG - G)(x) on [1/2,1], [1,2], [2,oo) equals the printed rational
    functions, each is >= 0 there, RG - G = 0 on (0, 1/2], the middle numerator
    identity in y = x - 1 holds, and the rational tail (5) and the moment bound.
(2) Section 2, inequality (2): H(p) <= log 3 - (2/3) log 2 * chi^2(p), on a fine
    exact-rational grid of the simplex with interval logarithms, plus the
    equality points (1/3,1/3,1/3) and (2/3,1/6,1/6); and the convolution
    identity chi^2(p*q) = chi^2(p) chi^2(q)/2 on random rational laws.
(3) Section 2, (1): E sqrt(Y) <= 1/(2 sqrt 2 - 1 - sqrt 3) < 11.
(4) Section 6, Lemma 6.1: g is a density, -log g has Lipschitz constant 12/19,
    and E[-log g(M)] = log(25/6) + 38/25.
"""

import random
from fractions import Fraction as F

import sympy as sp

x, y, t = sp.symbols('x y t', positive=True)
G0 = 6 * x / 25
G1 = (150 * x - 36) / (150 * x + 325)


def G(expr, piece):
    return (G0 if piece == 0 else G1).subs(x, expr)


# RG(x) = G((2x-1)/3)/2 + G(2x)/2.  On [1/2,1]: (2x-1)/3 in [0,1/3], 2x in [1,2].
rg_a = G((2 * x - 1) / 3, 0) / 2 + G(2 * x, 1) / 2 - G0
rg_b = G((2 * x - 1) / 3, 0) / 2 + G(2 * x, 1) / 2 - G1        # x in [1,2]: (2x-1)/3 in [1/3,1]
rg_c = G((2 * x - 1) / 3, 1) / 2 + G(2 * x, 1) / 2 - G1        # x >= 2: (2x-1)/3 >= 1
rg_0 = G((2 * x - 1) / 3, 0) / 2 * 0 + G(2 * x, 0) / 2 - G0    # x in (0,1/2]: (2x-1)/3 <= 0 so G = 0
printed_a = -(2 * x - 1) * (24 * x - 31) / (25 * (12 * x + 13))
printed_b = (144 * x ** 3 - 504 * x ** 2 + 428 * x + 65) / (25 * (6 * x + 13) * (12 * x + 13))
printed_c = 361 * (8 * x - 13) / (25 * (4 * x + 11) * (6 * x + 13) * (12 * x + 13))
assert sp.simplify(rg_a - printed_a) == 0
assert sp.simplify(rg_b - printed_b) == 0
assert sp.simplify(rg_c - printed_c) == 0
assert sp.simplify(rg_0) == 0
assert sp.expand(sp.expand((144 * x ** 3 - 504 * x ** 2 + 428 * x + 65).subs(x, 1 + y))
                 - sp.expand(133 * (1 - y) ** 3 + 251 * y * (1 - y) ** 2 + 31 * y ** 2 * (1 - y) + 57 * y ** 3)) == 0
# signs: [1/2,1]: (2x-1)>=0, (24x-31)<0; [1,2]: Bernstein form positive; x>=2: 8x-13>0
assert sp.Poly(-(24 * x - 31)).eval(1) > 0
# G1 and G0 agree in value and slope at 1; G is continuous at 0
assert G1.subs(x, 1) == G0.subs(x, 1) and sp.diff(G1, x).subs(x, 1) == sp.diff(G0, x).subs(x, 1)
# (5): 1 - G1 = 361/(150x+325); rational G1 <= linear G0 on [0,1] (concave below its tangent)
assert sp.simplify(1 - G1 - 361 / (150 * x + 325)) == 0
assert sp.simplify(sp.diff(G1, x, 2)) .subs(x, sp.Rational(1, 2)) < 0
moment = sp.integrate(361 / (150 * t ** 2 + 325), (t, 0, sp.oo))
assert sp.simplify(moment - 361 * sp.pi / (50 * sp.sqrt(78))) == 0
assert F(361) * F(22, 7) / (50 * F(44, 5)) < F(13, 5) and F(44, 5) ** 2 < 78
print('(1) Section 3 closed forms, signs, tail (5) and moment 361 pi/(50 sqrt 78) < 13/5: verified')


# (2) inequality (2) on a rational grid with rigorous logarithm intervals
def log_interval(q, terms=40):
    """Rigorous [lo, hi] for log(q), q > 0 rational."""
    if q == 1:
        return F(0), F(0)
    k = 0
    while q > 2:
        q /= 2
        k += 1
    while q < 1:
        q *= 2
        k -= 1
    z = (q - 1) / (q + 1)
    s = sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    l2 = (2 * sum((F(1, 3) ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0)))
    l2h = l2 + 2 * F(1, 3) ** (2 * terms + 1) / ((2 * terms + 1) * (1 - F(1, 9)))
    lo = 2 * s + (k * l2 if k >= 0 else k * l2h)
    hi = 2 * s + 2 * rem + (k * l2h if k >= 0 else k * l2)
    return lo, hi


LN2 = log_interval(F(2))
LN3 = log_interval(F(3))
N = 60
worst = None
for i in range(N + 1):
    for j in range(N + 1 - i):
        p = (F(i, N), F(j, N), F(N - i - j, N))
        # f(p) = sum p log(3p) - (2/3) log2 (3 sum p^2 - 1) must be >= 0
        chi = 3 * sum(v * v for v in p) - 1
        lo = F(0)
        for v in p:
            if v:
                lo += v * log_interval(3 * v)[0]
        lo -= F(2, 3) * LN2[1] * chi
        if worst is None or lo < worst[0]:
            worst = (lo, p)
        assert lo > -F(1, 10 ** 12), (p, float(lo))
print(f'(2) H(p) <= log3 - (2/3)log2 chi^2(p) on {(N + 1) * (N + 2) // 2} grid laws; '
      f'min lower bound of the gap {float(worst[0]):.3e} at {tuple(map(str, worst[1]))}')
random.seed(7)
for _ in range(200):
    a = [random.randrange(1, 50) for _ in range(3)]
    b = [random.randrange(1, 50) for _ in range(3)]
    pa = [F(v, sum(a)) for v in a]
    pb = [F(v, sum(b)) for v in b]
    conv = [sum(pa[i] * pb[(k - i) % 3] for i in range(3)) for k in range(3)]
    chi = lambda q: 3 * sum(v * v for v in q) - 1
    assert chi(conv) == chi(pa) * chi(pb) / 2
print('(2) chi^2(p*q) = chi^2(p) chi^2(q)/2 on Z/3: exact on 200 random rational pairs')

# (3) E sqrt(Y) bound (1)
s2, s3 = sp.sqrt(2), sp.sqrt(3)
val = 1 / (2 * s2 - 1 - s3)
assert sp.N(val, 50) < 11 and (2 * s2 - 1 - s3) > 0
# E 2^(-g/2) = sum 2^-e 2^-e/2 = 1/(2 sqrt2 - 1)
e = sp.symbols('e', integer=True, positive=True)
assert sp.simplify(sp.summation(2 ** (-sp.Rational(3, 2) * e), (e, 1, sp.oo)) - 1 / (2 * s2 - 1)) == 0
print(f'(3) E sqrt(Y_inf) <= {sp.N(val, 12)} < 11')

# (4) Lemma 6.1
g1 = sp.Rational(54150) / (150 * x + 325) ** 2
assert sp.integrate(sp.Rational(6, 25), (x, 0, 1)) + sp.integrate(g1, (x, 1, sp.oo)) == 1
assert sp.simplify(sp.diff(-sp.log(g1), x) - 300 / (150 * x + 325)) == 0
assert sp.Rational(300, 475) == sp.Rational(12, 19)
ent = sp.Rational(6, 25) * (-sp.log(sp.Rational(6, 25))) + sp.integrate(g1 * (-sp.log(g1)), (x, 1, sp.oo))
assert sp.simplify(ent - (sp.log(sp.Rational(25, 6)) + sp.Rational(38, 25))) == 0
print('(4) Lemma 6.1: density, Lipschitz 12/19 and entropy log(25/6) + 38/25 verified')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I sections_2_3_6_identities.py` (about 2 s). The grid check of inequality (2) is a sanity check only; the proof of (2) is the page's analytic argument, which I checked. Output:

```
(1) Section 3 closed forms, signs, tail (5) and moment 361 pi/(50 sqrt 78) < 13/5: verified
(2) H(p) <= log3 - (2/3)log2 chi^2(p) on 1891 grid laws; min lower bound of the gap -4.176e-41 at ('1/6', '1/6', '2/3')
(2) chi^2(p*q) = chi^2(p) chi^2(q)/2 on Z/3: exact on 200 random rational pairs
(3) E sqrt(Y_inf) <= 10.3759930789 < 11
(4) Lemma 6.1: density, Lipschitz 12/19 and entropy log(25/6) + 38/25 verified
```

## Verdict

**refutation-failed.**

**Basis.** The attacks above failed. These include:

- the sensitivity attack on the positive cylinder, with independent reproduction of the `J_h` enclosures, of `η_22`, and of the profile and sum (37);
- the exact gate checks for `j < 3000`;
- the re-derivation of the transport, terminal, census, clock and seed steps;
- the checks of the Lau premises against their definitions and items.

Findings F1–F7 contain no defect of validity. F2, F3 and F5 are gaps or ambiguities of presentation, repaired in this report. F4 shows the hypotheses are stronger than needed.

**Conditions.** The verdict reads L13549's clauses (a) and (b) as holding exactly as stated; through L13549 the claim depends on Vandehey's Theorem 5.1. The cited Lau statements are also read as holding as stated, although the proof does not need them beyond Lau's definitions.

**Standing.** Under the supplied standing, L13549 is a tier-0 premise the proof needs, so the requirement of part (e) is not met. A tier-1 promotion is warranted only after L13549 reaches tier 1 or higher with no stale mark, in the order L13549 first, then L13547.
