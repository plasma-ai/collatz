---
name: theory/g2_divergence/L13547_entropy_route_all_scale_count/evidence/verify/refutation_review/grade
title: "Grade: refutation review of L13547 (entropy route, all-scale predecessor count)"
desc: |
  Grade of the refutation-charge review of L13547, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the proof section by section, a reading of
  the three page images of Lau's print, reruns of the frozen evidence and
  of the reviewer's eight programs from copies shown identical to the
  report's, an exact model of the passage from L13549's clause (a) to
  routing words, the scalar constants recomputed at 60 decimal digits,
  rulings on seven findings with three remarks on the report, and six
  corrections to pages word for word with one added certificate line,
  none of them in the statement field and none required. It names five
  defects of the assignment, each immaterial, and one disclosure of its
  own, with no exposure. Grade pass; accepted verdict refutation-failed;
  tier 1 asserted as of 2026-12-03 for the implication from the imported
  statements to the statement, on the seven conditions it lists, the
  first that L13549 stands at tier 1.
tags: []
sources: []
created: 2026-12-03T04:24:25Z
updated: 2026-12-03T04:24:25Z
---

# Grade: refutation review of L13547 (entropy route, all-scale predecessor count)

***

**Grade: pass.** **Accepted verdict: refutation-failed.**

**Tier.** The tier depends on which standing of L13549 applies:

- **The ledger as filed today (L13549 at tier 0).** The record warrants no tier for L13547.
- **The standing that L13549's own pass grade asserts (tier 1 as of 2026-12-03).** I assert tier 1 for L13547 as of 2026-12-03, on the conditions in section 6.

The grade does not depend on any change to the frozen text. Every correction in section 4 is optional.

## Grader, independence and material

- **Role.** I am a fresh-context grader. I am not the author of L13547 and not its reviewer. I had no part in building the claim, its proof, its evidence or the report. I was given only this grading assignment. Model: Claude Opus 5.5. Graded 2026-12-03 (UTC).
- **Read.** In the review folder I read:
  - `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md` and `handoff_reviewer.md.txt`;
  - everything in `subject/`, including the page images `p-14.png`, `p-15.png` and `p-61.png`, which I read directly.
- **Not read.** I did not open `handoff_grader.md.txt`, the folder `premises_lau/`, any file of the frozen checkout or any other file. I did not search the web.
- **Disclosure.** One directory listing of the review folder, with byte counts, showed the names and sizes of every file in it, including the two items I was told not to open. None of their content reached me.
- **Ran.** Every run used `nice -n 19`, one program at a time, with the frozen checkout's interpreter. Code, commands and outputs are at the end.
  - The frozen evidence in the frozen checkout, with and without `--quick`.
  - All eight programs of the report. I copied them into the grader's scratch folder, and `compare_transcriptions.py` confirms that each copy is byte-identical to its block in `report.md`.
  - Two programs of my own: `routing_translation_model.py` and `constants_check.py`.
- **Effects.** By design, the evidence entry point writes its compiled kernels and fresh kernel records into `R/evidence/output/` of the frozen checkout. These are untracked build products. I changed nothing else outside the grader's scratch folder.

Below, `R` stands for `wiki/research/g2_divergence/positive_density_constant/entropy_route`.

## 1. Assignment check against `independence.md`

**Ruling: the assignment meets `independence.md`. Every defect I found is immaterial.**

1. **Refutation charge.** Present (§1), with the required wording.
2. **Claim, convention and consumed ledger rows.** The `statement:` field and the Statement section are at the head of `subject/statement.md`, and the convention is given in §2 and in the field itself.
   - **Consumed rows.** The list is right: one row, L13549. A search of the whole extraction finds no other claim id. The proof's appeals to "the fixed-total routing theorem" (Section 13) and "the routing theorem" (Section 12) point to Section 9, which is the proof of L13549.
   - **Published inputs.** Vandehey's Theorem 5.1 enters only through L13549. Lau's Section 5.1 definitions and the statements of Lemmas 5.1, 5.2 and 15.7 are supplied with the governing page images. I compared the rendering with the images, and it is faithful.
   - **Standing.** The standing rows of the premises are supplied.
   - **A1.** The supplied pages do not print the definitions of offset, degree, partial degree and mass that Lau's statements use; those live in sections of the print that were not supplied. The rendering pins only `wt(w) = 3^|w| 2^-deg(w)` and `wt(w) src(w,n) = n - off(w)`, from the printed proof. *Immaterial:* every use of Lau reduces to an elementary argument with the route's own Section 7 definitions (F4, re-derived below), so no step depends on a definition the reviewer could not see.
   - **A2.** Section 10.1 uses the fact that `FC_u(z,R)` is finite and prefix-disjoint (Lau's Lemma 15.2) without listing it. *Immaterial:* the fact is elementary, and F4 and I both prove it.
3. **Exact subject and cut.** Paths and freeze time (2026-12-03, 02:44:42Z) are given. The cut is right:
   - the claim's `statement:` field and Statement section;
   - the proof sections, with Section 9 (the proof of L13549) correctly left out, and Sections 14 and 15 left out because they prove other statements;
   - the lead page's Section 1, its roadmap and its item list. These are a proof sketch, which the cut admits;
   - `R/evidence/` whole, which contains no `evidence/verify/` material and no sentence recounting an earlier review;
   - the premise statements and standing rows.

   The card's standing, tier and roadmap are excluded. Three defects:

   - **A3.** No revision identifier is named. The assignment pins the subject by its paths, the freeze time and the frozen checkout, citing repository convention. My folder does not say whether this is a private commission. *Immaterial:* the reviewer's runs and mine reproduce the retained records and every figure the pages quote.
   - **A4.** From my folder I cannot tell whether the card has Conventions or Scope paragraphs apart from its `statement:` field, or an `evidence/` folder apart from `verify/`. The extraction carries neither. *Immaterial:* the `statement:` field states the convention and the scope in full.
   - **A5.** `main.py` imports a repository module `tools` that is outside the extraction. *Immaterial:* the module only frames the run, and every figure the verdict rests on was recomputed outside it by the reviewer and by me.
4. **Contract and checklist.** `contract.md` holds the report contract, the rules for independent routes, the grading rules and the full checklist with this repository's addition. Its links to other pages (the tier law, the evidence contract, the vetting page) are not supplied. Immaterial for the review.
5. **Durable home and preservation.** Present (§5).
6. **Dependency standing.** §2 and §6 give the frozen standing and ask for the clause-by-clause use. The assignment does not itself say "report both readings", but contract part (e) does, and the report gave both. Immaterial.
7. **Batch and cycle.** A single claim in its first cycle. No batch leg is required.

**Exclusions.** Neither the assignment nor the hand-off supplied plans, advocacy, explanations of why the claim should be true, sibling verdicts or unrelated approach information.

- The assignment's list of attack targets suggests no outcomes.
- The hand-off message contains only operating rules.
- Saying that a review of L13549 had been commissioned is not a verdict.

**The three facts for this check.**

- **`premises_lau/`.** It held only copies of files that are in `subject/premises/`. The report says the reviewer did not open it, and nothing excluded was in it anyway.
- **The hand-off file.** It is the hand-off message itself.
- **The concurrent reviews.** They shared only the checkout for running programs. The report says no checkout file was opened, and every statement in it traces to the subject or to the reviewer's own runs.
- **Concurrent evidence runs.** These could interfere only by causing a failure, never a false pass, because each run compares the kernel's fresh output, held in memory, with the retained record. All results reproduced in my runs.

There was no exposure, so no materiality ruling is needed. The report was filed unchanged.

## 2. Contract check of the report

**Every part is present. The report is not void.**

| Part | Present | Note |
|---|---|---|
| Subject block | Yes | It gives the role, the independence facts and the model; the frozen paths and time; the scope and convention; and where the code is and how to rerun it. |
| Independence section | Yes | It covers separation from authorship, the material allowed and read, what was not read, what was run, the effects on the checkout, consistency with the frozen text, and exposure (none; the `tools` import is disclosed). |
| (a) Restatement | Yes | I checked it against all three surfaces, and it is correct. That includes even `t`, and "reach `t`" against "reach the odd part of `t`". |
| (b) Checklist | Yes | It covers all seven canonical modes, the repository addition, all twelve named patterns and both disciplines. Inapplicable items are marked as such. |
| (c) Weakest steps | Yes | Three are re-derived: the cylinder, the terminal transfer with the census, and the seed with the clocks. |
| (d) Strongest attack | Yes | It is a sensitivity attack on the positive cylinder, with independent reproduction, plus a table of nine further attacks. |
| (e) Dependencies | Yes | It names the dependency reading used, gives each clause of L13549 and each item of Lau's lemmas with the site where it is used, and reports both readings. |
| Findings, verdict | Yes | Findings F1 to F7 with witnesses. The verdict is spelled in full. |
| Code | Yes | Eight programs in fenced blocks, with commands and outputs. All eight reproduce line for line; only the elapsed-time figures differ. |

The report also states its coverage, lists the standard facts it uses, says which references point to pages not supplied, and says what a finite failure would and would not show.

Three remarks, none of which affects validity:

- **R1. One check uses floating point.** `digit_information_enclosure.py` does its final sum in float64 with a relative slack of 10^-6. That is not exact arithmetic. For at most 3^17 nonnegative terms, the standard bound on rounding error is about `n·2^-53 < 1.5·10^-8` relative, which is far inside the slack. The thinnest table margin is about 3·10^-3 relative (`p_15 J_15 ≤ 1.99369`). So the cross-check stands. The certificate of record for `J_10..J_17` is still the author's exact kernel, whose error rule I re-derived (section 3).
- **R2. A wrong lemma number.** F4 places the identity `E y^(a_1-2) = 1/(y(2-y))` in the proof of Lemma 15.5. On p. 61 it is in the proof at the top of the page, of the preceding lemma, which the proof of Lemma 15.5 cites as Lemma 15.4. What F4 concludes from it is unaffected.
- **R3. An inference, not a reading.** The report says `tools` "only records pass or fail and parses arguments". That is inferred from how `main.py` uses it; the reviewer did not read the module. It is immaterial for the reason given under A5.

## 3. My own checks

### 3.1 Reruns

- **Frozen evidence.**
  - `--quick`: "ALL CHECKS PASS (14 checks)".
  - Default run: "ALL CHECKS PASS (15 checks)" in 17.0 s.
  - Both print `mixing 1.263877624803113, rejection 0.035401088729647, late tail 2.328e-09, total 1.299278715861067, initial mass 1.7799961853`. These match the pages and the report.
- **The reviewer's eight programs.** Each output is identical to the one printed in the report.
  - `exact_digit_information.py 9` took 101 s.
  - `digit_information_enclosure.py 17` took 55 s.
  - The other programs took at most 6 s each.

### 3.2 What I derived again, checked line by line, or only read

**Derived again in my own words.**

- **Section 2.**
  - Lemma 2.1: convexity, unit invariance, and the identity `χ²(p*q) = ½χ²(p)χ²(q)` on Z/3 with its averaging step.
  - Monotonicity of `J_h`, through the Markov operator and convexity.
  - Inequality (2). I also checked why the reduction to the curve `(x, (1-x)/2, (1-x)/2)` with `x ≥ 1/3` is complete: if all three coordinates are at most `1/(6c)`, the multiplier equation forces the uniform point.
  - (3).
- **Section 3.** (4); the three closed forms of `RG - G` and their signs; the maximum principle; (5).
- **Sections 4 and 5.**
  - The decoding identity, (8), (9), (10), and the deficit bound obtained from (2) and (3).
  - (12), (13), the rate `I(a)` with `I'' ≥ 1/2`, (14) and (15).
  - The induction past 2^30, which does not depend on the coefficient (`8·6^8·363/(18·2^30) = 0.252`).
  - Corollary 5.2.
- **Section 6.**
  - Lemma 6.1.
  - Proposition 6.2: `a ≥ 3^s`, the exact identity `N log 3 + log a = L log 2`, the Gibbs step and stochastic domination.
  - (18) to (20), including `N < ℓ ⇒ L < (ℓ+s) log2 3`, and the constant (19).
- **The level-17 kernel.** Its error rule (16): a factor 2 for propagation, at most 32 retained branches per cell, and the tail `3·2^(48+n-1-64)`. Also its upper-bound formula for `J_n`, which skips zero-mass parents.
- **Section 7.** (22) to (25), Lemma 7.1 including overlapping images, and (26).
- **Section 8.**
  - (29), (30), (31), packing (34) and transport (35).
  - (39), with the shifted Chernoff exponent `(w(p)-22)²/(12(p-22)) = 29.30 > 41 log 2`.
  - (41), the late tails of (37), and the persistence of (36) for `j ≥ 320`. That persistence needs `3000·sqrt(21+j/7) + 1 ≤ 34001(√h - 1)·sqrt(j)·h^(j/2)` and holds because `34001·0.0488 = 1659 > 1501`.
- **Section 10.**
  - (46) to (48), from (22), (5.2) and the printed proof of Lemma 5.1.
  - (49); the source spread and `N_j ≤ 2V_j + 2`; the shift rule, which gives `u_w ≥ 1` and sources in `[X, 32X)`.
  - Overlap and the onset (51), and (52).
  - The mask-failure bound (54). It needs `R_j + 1 ≤ δ_j/200`. The page's rate `δ/2560000` is weaker than the `δ/256000` that its own tail bound gives, so it is safe.
  - (55) and (56).
- **Section 11.**
  - (57), with all three losses. The low-degree loss is `8/B` because the total valuation is an integer.
  - The last-letter reduction, including that the last gap is at least `o + 2`, the lift formula and the weight factor `4^-i`.
  - (58) and (59) to (62), with every exponent.
- **Sections 12 and 13.**
  - (64) to (68), both clock residuals and the bridge inequality.
  - The seed: distinct sources, at most one S-periodic source, and `2^(K-2m) t ≤ t_1 < 2^K 3^-m t`.
  - The onset `X ≥ D_all t`, the case below it, and `D_all < 2^(2^(2^19))`.
- **The report's repairs.** The translation in F2 and the elementary proofs in F4: the finite, prefix-disjoint fact; Lemma 5.2 items (1), (2) and (4); and the first inequality of Lemma 15.7, with bound `2 e^(-δ/48000) ≤ 2^104 δ^-6`.

**Read and checked line by line.**

- `main.py`, `startup_helpers.py`, and the startup, terminal, continuous-reference and bootstrap modules.
- Both C++ kernels.
- The eight programs of the report.

**Only read.**

- The finite certificate of Theorem 4.1, (6) and (7). The later sections supersede it, and nothing after it uses it.
- The two Korobov modules, which serve L13549.
- Theorem 1.2 and the density sentences of the index.
- The narrative remarks of Sections 4 to 8.

### 3.3 Computations of my own

- **`routing_translation_model.py` (finding F2).** It uses small analogues of L13549's parameters: `b ∈ {0, 1}`, `N ∈ {2, 3, 4}`, `q ∈ {1, 2}`, with `L`, `A`, `d`, `K` and `H` defined as in L13549. For every unit residue `y`, every target `t ≤ 80` prime to 3 (even `t` included) and every label word, it checks exactly the equivalence of two conditions:
  - **(C1)** the composite block map sends a lift of `y` to `t` mod `3^H`, the condition counted by clause (a);
  - **(C2)** the inverse route from `t` is integral and ends at a source `≡ y` (mod `3^q`).

  For each route satisfying (C2) it also checks every property that Sections 12 and 13 use. The result: (C1) ⟺ (C2) in every case, and 916 routes checked. The model tests the translation only. At these small parameters, clause (a)'s count itself does not hold; that count is the content of L13549.

- **`constants_check.py`.** It computes logarithms in decimal arithmetic at 60 digits, a route different from both the reviewer's and the author's. It confirms:
  - the S-clock needs 3.486431067 against 3.4881;
  - the ordinary-clock residual is `1.99453e-4`;
  - the page's `R_0 = 43510569153/(4·10^14)` is a valid lower bound of that residual, because `10.46 - 3.4881(1 + 317/200) = 2886523/2000000` exactly (see G3);
  - the coefficient in (67) is `0.27155`;
  - the census constants;
  - the endpoint bound behind F4;
  - the late tail of (37) is `1.4·10^-10 < 2^-28`;
  - the persistence constants of (36);
  - the bit length of `log2 D_all` is 519097, at most `2^19`;
  - the exact rejection sum is `0.03540108872964734506`.

## 4. Rulings on the findings

All corrections below lie in route pages or evidence, outside the `statement:` field. The old text is quoted from the frozen extraction; the integrator applies each change to the same text in the repository file. **My grade depends on none of them.** The accepted proof is the frozen text, read with the repairs of F2 and F3 and with the reading of F5. If any correction is made, it must be made exactly as given here and disclosed on the card as the place where the current text differs from the reviewed text.

**F1: the cylinder depends on the kernel enclosures for `J_10..J_17`. Accepted, as an observation; it is not a defect.** My rerun of the MONOTONE variant reproduces 1.747 and 2.0745. The enclosures are certified by the author's exact kernel, whose error rule I re-derived. The reviewer's exact route (levels 1 to 9) and pull-back route (levels 1 to 17) corroborate them; on the second route see R1. No correction.

**F2: the translation from L13549(a) to routing words is not stated. Accepted, as a presentation gap that the report repairs.** Section 13 cites L13549's "Fourier-inversion proof". What it uses is clause (a) as stated, plus a few lines of 3-adic algebra. I re-derived that algebra, and my model confirms it exactly. Nothing from L13549's proof is consumed. Optional correction, in `R/s13_all_scale_bound.md`:

Old:
```
Apply the fixed-total routing theorem to
this cylinder and to the target $t$. Its Fourier-inversion proof gives more than
$3^{-H}$ mass at every unit residue modulo $3^H$, where $H=q+m$. Since each of
the $\Lambda^{N_{\rm br}}$ label words has the same probability, there are more
than
```
New:
```
Apply clause (a) of L13549 with this
$q$, with $H=q+m$, with $z$ a unit lift of the favorable residue to modulo
$3^H$, and with $r\equiv t\pmod{3^H}$. It gives more than
$\Lambda^{N_{\rm br}}3^{-H}$ label words with
$F_{a_{N_{\rm br}}}\circ\dots\circ F_{a_1}(z)\equiv t\pmod{3^H}$. Each is a
routing word into the cylinder. The composite map is $x\mapsto3^m2^{-K}x+c$
with $c\in\mathbb Z_3$, so the inverse route from $t$ through the blocks
$a_{N_{\rm br}},\dots,a_1$, each the step $I_{\Lambda+1-a}$ followed by the
step $I_a$, ends at $2^K(t-c)3^{-m}\equiv z\pmod{3^q}$. Its points lie in
$\mathbb Z_3\cap\mathbb Z[1/3]=\mathbb Z$; they are positive and odd, those
after $t$ are prime to 3, and its valuations lie in $[1,\Lambda]$ and sum to
$K$. Thus there are more
than
```

**F3: "as before" points outside the subject. Accepted, as a presentation gap that the report repairs.** I re-derived the bound. Optional correction, in `R/s12_clocks.md`:

Old:
```
The intermediate values on this word exceed $4096$, as before. Consequently
```
New:
```
The intermediate values on this word exceed $4096$. Each block of the word,
the terminal block included, starts at a point at least $16^z$ and has at most
$8z/5$ letters, where $z=p$ for the initial block, since $t_1\ge16^p$, and $z$
is the block's scale otherwise, by (49); every legal inverse step has
$I_e(u)\ge2^{e-2}u\ge u/2$ (Section 13), so the block's points are at least
$2^{12z/5}>4096$. Consequently
```

**F4: the Lau bookkeeping is stricter than needed. Accepted.**

- Lemma 5.1 has its proof printed on p. 14, and I checked that proof.
- (5.2) follows from `n log2 3 ≤ B_0(n) < n log2 3 + 1`.
- Lemma 5.2 items (1), (2) and (4) follow from (22) and (5.2).
- The reviewer's proof of the first inequality of Lemma 15.7 is correct. It uses `H(d^lo) = 2d^lo + u + 2e` and `H(d^hi) = 2d^hi - 2e - (2r - u)`, memorylessness for the overshoot, and two endpoint Chernoff bounds, and gives `2^104 δ^-6 + 2^-(R+1)`.

So the proof's validity does not rest on any unproved statement of Lau. The statement still lists Lemmas 5.2 and 15.7 as hypotheses, which is harmless. A version of the statement without them would be a new claim with its own review. See also R2. No correction.

**F5: the counted set must be read as the sources of masked words. Accepted.** The reading matters:

- Without the mask, a counted word's degree can fall short of `2n` by about `0.48 δ_j`.
- That shortfall would break (65) and the S-clock, whose margin is only `1.67·10^-3`.
- With the masked reading, (58) still holds, because every masked terminal word reduces to a masked cap-one word, and the census is unchanged.

The text of Section 11.2 sets up exactly this reading: it reduces masked terminal words and notes that "the mask ... is retained". I adopt that reading as part of the accepted proof. Recommended, optional correction, in `R/s11_hellinger_census.md`:

Old:
```
Let $\mathcal S\subset[X,32X)$ be the distinct cap-one sources,
```
New:
```
Let $\mathcal S\subset[X,32X)$ be the distinct sources of the masked cap-one words appended at the shifts $u_w$, which are the reductions of the masked terminal words,
```

**F6: notes on the evidence. Accepted.**

- The `tools` import and the writes to `output/` are as stated.
- The label of leg (e) names the analytic conclusion, while the leg itself checks scalar inputs.
- The exact rejection sum is `0.03540108872964734506`. The page's `…648` rounds it up and the run's `…647` rounds it to nearest, so both are correct displays of an upper bound.
- The figures `2^96`, `2^97` and `2^128` are successive bounds, not inconsistencies.

See R3 on the `tools` sentence. No correction.

**F7: thin but verified margins. Accepted.** My decimal route confirms them: S-clock 3.486431067 ≤ 3.4881; ordinary residual 1.9945e-4 > 1e-4; page form `R_0 = 1.0878e-4`; coefficient 0.27155 > 0.27; census `119/8192 < 1/64`. No correction.

**Additional observations of my own.** All optional; none affects validity.

- **G1.** `R/s10_terminal_crossing.md` uses Lau's notation `L_j(t_1)`, which the route never defines.
  - Old: `\operatorname{src}(w,t_1)\ge16^{\delta_j}\qquad(w\in L_j(t_1)).`
  - New: `\operatorname{src}(w,t_1)\ge16^{\delta_j}\qquad(w\in\Gamma_j\text{ valid at }t_1).`
- **G2.** In the same file, the print says "strictly below".
  - Old: `$d_z^-<|v|\le d_z^+$, partial degrees below the line at lengths`
  - New: `$d_z^-<|v|\le d_z^+$, partial degrees strictly below the line at lengths`
- **G3.** In `R/s12_clocks.md`, the constant `2886523/2000000` in `R_0` is unexplained. The certificate checks the inequality `R_0 > 10^-4` but not where the constant comes from. I verified that the constant is correct.
  - Old: `The residual in the original ordinary-clock comparison is at least`
  - New: `Since $\log_23<317/200$, $\log(1+1/12288)<1/12288$ and $\log2>0.69314718$, the residual $10.46\log2-1-3.4881\log(6+1/2048)$ of the original ordinary-clock comparison is at least`
  - Program change, in `R/evidence/util/certify_fixed_length_terminal_19.py`: after the line `require(ordinary_residual > 0)`, add `require(F(1046, 100) - accelerated - accelerated * F(317, 200) == F(2886523, 2000000))`. It prints nothing. It makes the leg fail unless the constant equals `10.46 - 3.4881(1 + 317/200)`.

## 5. Grade and verdict

**Pass.** The assignment is sound. The report meets the whole contract. Its attacks are serious and are retained with rerunnable code. Every finding holds. My own re-derivation of the weakest steps found no gap beyond the presentation gaps already repaired in F2, F3 and F5.

**Accepted verdict: refutation-failed.** This reads L13549's clause (a), as stated, as holding. The verdict warrants the implication; the antecedent remains unresolved.

## 6. Tier

**Under the ledger as filed today (L13549 at tier 0).** Part (e) fails: L13549 is a tier-0 premise that the proof needs. The record warrants this pass grade and the verdict refutation-failed for the implication only. L13547 stays at tier 0, author-recorded, with this review on record.

**Under the standing that L13549's own pass grade asserts.** I assert tier 1 for L13547 as of 2026-12-03, on all of these conditions:

1. **L13549 is filed first.** L13549's record (pass grade, verdict refutation-failed, tier 1) is filed before this one. At the filing of this record, the live ledger shows L13549 at tier 1 or higher with no `standing: stale` mark, and both cards record the order L13549, then L13547. This condition is read at filing. Until it holds, the assertion has no effect and the first reading applies.
2. **L13549's own conditions hold.**
   - Its `statement:` field stays as frozen.
   - The library's page for Vandehey's Theorem 5.1 matches the paper in everything L13549's proof uses.
   - Its exposure, and the ruling that the exposure is immaterial, are stated on its record.
   - The other requirements of the tier law are met for it.
3. **L13549's statement stays as reviewed here.** Its `statement:` field must read as in `subject/premises/L13549_statement.md`. This claim consumes clause (a), with `q = 3561250 ≤ 3570000` and `H = q + 480000`; the definitions of `I_e` and `F_a`; and the constant `K`. If that field changes, this acceptance no longer applies, and L13547 is reassessed as a consumer.
4. **L13547's statement stays as frozen.** Its `statement:` field must stay byte for byte as frozen. Any change makes a new subject with no tier.
5. **The published hypotheses are assumed, not certified.** Vandehey's Theorem 5.1 (arXiv:1606.07911, version 1), as the library's page states it, and Lemmas 5.2 and 15.7 of Lau's preprint (Hexagon 2610.00249, version 2), as printed, are explicit hypotheses of the statement. The tier certifies none of them.
6. **The verification record is complete.** It cites the frozen subject (its paths and the freeze time 2026-12-03, 02:44:42Z), the report with its eight programs, and this grade with its three programs. The card names the reviewer and the grader by role and model. The tier law's other requirements, including its clean-checkout gate, are met at filing. The tier law is not in my folder. My default run from the frozen checkout passes all 15 checks. This review had no exposure.
7. **The accepted proof is the one stated in section 4.** It is the frozen text, read with F2, F3 and the F5 reading. Any correction is made only as specified in section 4.

**What this tier covers.** It covers the implication from those hypotheses to the frozen `statement:` field of L13547, with Vandehey's theorem entering only through L13549's clause (a). The `statement:` field says:

- `D_all < 2^(2^(2^19))`;
- for every real `X > 0` and every positive integer `t` prime to 3, at least `floor(X/(t^(21/10) D_all))` odd `n < X` reach `t` within `floor(10.46 log(n/t))` steps of C and reach the odd part of `t` within `floor(3.4881 log(n/t))` steps of S;
- the case `t = 1`;
- the same with `2^(2^(2^19))` in place of `D_all`.

It also covers the fact that the finite certificates this proof relies on reproduce.

**What this tier does not cover.**

- The truth or the proofs of Vandehey's theorem and Lau's lemmas.
- The proof of L13549 beyond what L13549's own tier covers.
- Any unconditional reading of the claim.
- A stronger statement without the Lau hypotheses, which would be a new claim.
- Theorem 1.2, Section 14 and the density sentences of the route index.
- The Section 9 certificates in the evidence, which belong to L13549.
- The card's prose, standing and roadmap.
- Tier 2, since there is no formal proof.

## Grader's programs

All three are in the grader's scratch folder. Each run from the repository root uses this command:

```
nice -n 19 <frozen checkout>/.venv/bin/python -I <grader's scratch folder>/<file> [args]
```

The frozen evidence was run with the command line of `subject/evidence/_index.md`, under `nice -n 19` in the frozen checkout, with and without `--quick`.

`compare_transcriptions.py`

```python
"""Compare the grader's transcribed copies of the reviewer's programs with report.md.

Each program in report.md is a ```python block under a line holding its file
name in backticks.  This prints, for every such block, whether the copy in
this folder is byte-identical (after the block's own trailing newline).
Usage: python compare_transcriptions.py <report.md> <folder>
"""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text().splitlines()
folder = Path(sys.argv[2])
i = 0
found = 0
while i < len(report):
    line = report[i].strip()
    if line.startswith('`') and line.endswith('.py`') and i + 2 < len(report) and report[i + 2] == '```python':
        name = line.strip('`')
        j = i + 3
        body = []
        while report[j] != '```':
            body.append(report[j])
            j += 1
        text = '\n'.join(body) + '\n'
        copy = (folder / name).read_text()
        print(f'{name}: {len(body)} lines; identical: {copy == text}')
        found += 1
        i = j
    i += 1
print(f'{found} programs compared')
```

Arguments: the path of `report.md` and the grader's scratch folder. Output relied on:

```
exact_digit_information.py: 84 lines; identical: True
digit_information_enclosure.py: 103 lines; identical: True
profile_and_startup.py: 175 lines; identical: True
joint_mass_inverse_tree.py: 83 lines; identical: True
scalar_gates.py: 180 lines; identical: True
first_crossing_model.py: 240 lines; identical: True
orbits_and_clocks.py: 75 lines; identical: True
sections_2_3_6_identities.py: 124 lines; identical: True
8 programs compared
```

`routing_translation_model.py`

```python
"""Grader's exact model check of finding F2: L13549 clause (a) as stated yields routing words.

Small parameters stand in for b = 327500, N = 240000: L = 2*3^(b+1), A = L + 1,
d = 2N, K = N*A, H = q + d, F_a(z) = (9z + 2^a + 3)/2^A, I_e(x) = (2^e x - 1)/3.
For every unit residue y mod 3^q, every target t prime to 3 with t <= T_MAX (even t
included) and every label word (a_1, ..., a_N) in [1, L]^N it checks exactly that

  (C1) F_(a_N)(...F_(a_1)(z)...) = t (mod 3^H), computed in Z/3^H, for the lifts
       z = y and z = y + 3^q of y,

holds if and only if

  (C2) the inverse route from t (blocks a_N first, a_1 last; block a applies
       I_(A-a), then I_a) consists of integers and ends at a source = y (mod 3^q).

Every route with (C2) is then checked for what Sections 12 and 13 use: the points
after t are positive, odd and prime to 3; the valuations lie in [1, L] and sum to
K; C^(K+d)(source) = t and S^d(source) = odd part of t; 2^(K-2d) t <= source and
3^d source < 2^K t; distinct words have distinct sources; at most one source is
S-periodic.  Exact integer and Fraction arithmetic throughout; any failed check
raises.  Usage: python routing_translation_model.py
"""

from fractions import Fraction

T_MAX = 80


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def syracuse(n):
    n = 3 * n + 1
    while n % 2 == 0:
        n //= 2
    return n


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def s_periodic(n, cap=10_000):
    seen = set()
    x = n
    for _ in range(cap):
        if x in seen:
            return x == n
        seen.add(x)
        x = syracuse(x)
    raise RuntimeError(f'S-orbit of {n} not resolved within {cap} steps')


def check(b, N, q):
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d = 2 * N
    K = N * A
    H = q + d
    mod_h = 3 ** H
    mod_q = 3 ** q
    inv_two_a = pow(2, -A, mod_h)

    def forward(word, z):
        for a in word:
            z = (9 * z + 2 ** a + 3) * inv_two_a % mod_h
        return z

    def route(word, t):
        points, gaps = [Fraction(t)], []
        for a in reversed(word):
            for e in (A - a, a):
                points.append((2 ** e * points[-1] - 1) / 3)
                gaps.append(e)
        return points, gaps

    # F_a inverts the two inverse steps I_a after I_(A-a), as rational maps.
    for a in range(1, L + 1):
        for x in (Fraction(7), Fraction(-5, 9), Fraction(22, 3)):
            inner = (2 ** (A - a) * x - 1) / 3
            outer = (2 ** a * inner - 1) / 3
            assert (9 * outer + 2 ** a + 3) / 2 ** A == x, (a, x)

    words = [()]
    for _ in range(N):
        words = [w + (a,) for w in words for a in range(1, L + 1)]
    units = [y for y in range(1, mod_q) if y % 3]
    targets = [t for t in range(1, T_MAX + 1) if t % 3]
    routed = 0
    smallest = None
    for y in units:
        for t in targets:
            sources = []
            for word in words:
                c1 = all(forward(word, z) == t % mod_h for z in (y, y + mod_q))
                points, gaps = route(word, t)
                integral = all(p.denominator == 1 for p in points)
                c2 = integral and int(points[-1]) % mod_q == y
                assert c1 == c2, (b, N, q, y, t, word)
                if not c2:
                    continue
                xs = [int(p) for p in points]
                source = xs[-1]
                assert all(x > 0 and x % 2 == 1 and x % 3 != 0 for x in xs[1:])
                assert all(1 <= e <= L for e in gaps) and sum(gaps) == K
                z = source
                for _ in range(K + d):
                    z = collatz(z)
                assert z == t
                z = source
                for _ in range(d):
                    z = syracuse(z)
                assert z == odd_part(t)
                assert 2 ** (K - 2 * d) * t <= source and 3 ** d * source < 2 ** K * t
                sources.append(source)
            assert len(set(sources)) == len(sources)
            assert sum(s_periodic(s) for s in sources) <= 1
            routed += len(sources)
            smallest = len(sources) if smallest is None else min(smallest, len(sources))
    print(f'b={b} N={N} q={q} (L={L}, A={A}, d={d}, K={K}, H={H}): {len(words)} words x '
          f'{len(units)} cylinders x {len(targets)} targets; (C1) <=> (C2) everywhere; '
          f'{routed} routes checked; fewest routes for one (y, t): {smallest}')


check(0, 3, 1)
check(0, 3, 2)
check(1, 2, 2)
check(1, 2, 1)
check(0, 4, 1)
check(1, 3, 1)
print('all checks pass')
```

Output relied on (8 s). The minimum of 0 routes shows only that clause (a)'s count does not hold at these small parameters; the model tests the translation, not the count.

```
b=0 N=3 q=1 (L=6, A=7, d=6, K=21, H=7): 216 words x 2 cylinders x 54 targets; (C1) <=> (C2) everywhere; 19 routes checked; fewest routes for one (y, t): 0
b=0 N=3 q=2 (L=6, A=7, d=6, K=21, H=8): 216 words x 6 cylinders x 54 targets; (C1) <=> (C2) everywhere; 19 routes checked; fewest routes for one (y, t): 0
b=1 N=2 q=2 (L=18, A=19, d=4, K=38, H=6): 324 words x 6 cylinders x 54 targets; (C1) <=> (C2) everywhere; 216 routes checked; fewest routes for one (y, t): 0
b=1 N=2 q=1 (L=18, A=19, d=4, K=38, H=5): 324 words x 2 cylinders x 54 targets; (C1) <=> (C2) everywhere; 216 routes checked; fewest routes for one (y, t): 2
b=0 N=4 q=1 (L=6, A=7, d=8, K=28, H=9): 1296 words x 2 cylinders x 54 targets; (C1) <=> (C2) everywhere; 14 routes checked; fewest routes for one (y, t): 0
b=1 N=3 q=1 (L=18, A=19, d=6, K=57, H=7): 5832 words x 2 cylinders x 54 targets; (C1) <=> (C2) everywhere; 432 routes checked; fewest routes for one (y, t): 4
all checks pass
```

`constants_check.py`

```python
"""Grader's check of the scalar constants of Sections 8 and 10 to 13 by a second route.

Logarithms and exponentials come from Python's decimal module at 60 digits
(ln and exp are correctly rounded there), and every comparison keeps a margin
of 10^-40 against rounding; integer facts are exact.  This differs from the
reviewer's atanh-series bounds and from the author's 7/10 and 287682/10^6
bounds.  It checks: the two clock residuals and the derivation of the page's
constants 2886523/2000000 and R_0; the coefficients 27/100 and 729/10^6; the
census constants (60) and (61); the elementary proof of Lau's Lemma 15.7 first
inequality (finding F4) and the mask bound (54); the late tails of (37); the
persistence of the width envelope (36); the seed margin (39); the constants K and
D_all; and the decimal rendering of the rejection sum (finding F6).
Usage: python constants_check.py
"""

from decimal import Decimal as Dec, getcontext
from fractions import Fraction as F
from math import factorial, isqrt

getcontext().prec = 60
EPS = Dec(10) ** -40


def dec(x):
    return Dec(x.numerator) / Dec(x.denominator) if isinstance(x, F) else Dec(x)


def ln(x):
    return dec(x).ln()


def check(label, value, bound):
    """Require value > bound + EPS (both Decimal) and print the margin."""
    assert value > bound + EPS, (label, value, bound)
    print(f'{label}: {float(value):.10g} > {float(bound):.10g}  (margin {float(value - bound):.4g})')


LN2, LN3 = ln(2), ln(3)
LOG2_3 = LN3 / LN2

# ---- clocks (Section 12)
L = ln(F(4, 3))
c_step = ln(3 + F(1, 4096))
c_gain = 2 * LN2 - c_step
needed_s = (1 + dec(F(729, 10 ** 6)) * dec(F(100, 27))) / c_gain
check('S-clock: 3.4881 against the needed (1 + 0.0027)/c_gain', Dec('3.4881'), needed_s)
residual = Dec('10.46') * LN2 - 1 - Dec('3.4881') * ln(6 + F(1, 2048))
check('ordinary clock residual 10.46 log2 - 1 - 3.4881 log(6 + 1/2048) against 10^-4', residual, Dec('0.0001'))
assert F(1046, 100) - F(34881, 10000) - F(34881, 10000) * F(317, 200) == F(2886523, 2000000)
R0 = F(693147180, 10 ** 9) * F(2886523, 2000000) - F(34881, 10000) / 12288 - 1
assert R0 == F(43510569153, 400000000000000) and R0 > F(1, 10000)
check('page form R_0 is a lower bound of the residual', residual, dec(R0))
check('log2 3 < 317/200', dec(F(317, 200)), LOG2_3)
check('log(1 + 1/12288) < 1/12288', dec(F(1, 12288)), ln(1 + F(1, 12288)))
check('log(4/3) > 287682/10^6', L, dec(F(287682, 10 ** 6)))
coef67 = F(287682, 10 ** 6) - F(7, 10) / 25000 - F(23, 1000) * F(7, 10) - F(23, 100) * F(7, 10) / 385000
check('(67) coefficient on T', dec(coef67), dec(F(27, 100)))
assert F(7, 10) / 25000 + F(7, 10) / 1000 + F(1, 10 ** 6) == F(729, 10 ** 6)
check('(67) s > t_1 at T = d', dec((F(287682, 10 ** 6) - F(7, 10) / 25000 - F(23, 100) * F(7, 10)) * 385000),
      dec(3 * F(7, 10)))
check('log 2 < 7/10', dec(F(7, 10)), LN2)

# ---- census (Section 11)
assert 7 * (F(1, 2 ** 13) + F(1, 2 ** 9)) == F(119, 8192) < F(1, 64)
assert 44 < 49 and F(1, 40) - F(1, 64) > F(1, 128) and F(3, 32768) > F(1, 2 ** 14)
# (61): n <= (2^160 t)^(1/6) + 1 < 2^28 t^(1/6); log n < 20(1 + log t);
# sqrt(n log n) < 2^14 sqrt(20) t^(1/12) sqrt(f); f <= 30 t^(1/30); 1/12 + 1/60 = 1/10.
check('2^(160/6) + 1 < 2^28', Dec(2) ** 28, Dec(2) ** (Dec(160) / 6) + 1)
check('28 log 2 < 20', Dec(20), 28 * LN2)
assert F(1, 12) + F(1, 60) == F(1, 10)
check('(61) constant 2^(32+14) sqrt(20) sqrt(30) < 2^52', Dec(2) ** 52, Dec(2) ** 46 * Dec(20).sqrt() * Dec(30).sqrt())

# ---- F4: Lau 15.7 first inequality from the two endpoints, and the mask bound (54)
assert (F(1, 50)) ** 2 / (12 * F(8, 5)) == F(1, 48000)
check('max_delta 2 exp(-delta/48000) delta^6 < 2^104', Dec(2) ** 104, 2 * Dec(-6).exp() * Dec(6 * 48000) ** 6)
assert 2 ** 104 < 2 ** 116
assert F(1, 200) ** 2 / (4 * F(8, 5)) == F(1, 256000) and F(1, 256000) > F(1, 2560000)
assert 4 * factorial(7) * 2560000 ** 7 < 2 ** 164 and 2 ** 116 + 2 ** 164 < 2 ** 165

# ---- late tails of (37), j >= 320, d = 385000, h = 11/10
d = 385000
h = F(11, 10)
assert d ** 3 > 2 ** 55 and d ** 19 > 2 ** 340
mix_first = 2 * Dec(320) ** Dec('0.25') * dec(h) ** -880
mix_ratio = (Dec(321) / 320) ** Dec('0.25') * dec(h) ** Dec('-2.75')
rej_first = Dec(2) ** -8 * Dec(320) ** Dec('0.25') * dec(h) ** -224
rej_ratio = (Dec(321) / 320) ** Dec('0.25') * dec(h) ** Dec('-0.7')
late = mix_first / (1 - mix_ratio) + rej_first / (1 - rej_ratio)
check('late tail of (37) below 2^-28', Dec(2) ** -28, late)

# ---- persistence of (36): V_(j+1) <= 34001 sqrt(j+1) h^((j+1)/2) for j >= 320
check('sqrt(11/10) > 1.0488', dec(h).sqrt(), Dec('1.0488'))
check('34001 * 0.0488 > 1501', Dec(34001) * Dec('0.0488'), Dec(1501))
check('ceil(log2 delta_j) <= 21 + j/7: log2(750^2) + 1 < 21', Dec(21), Dec(750 ** 2).ln() / LN2 + 1)
assert h ** 7 < 2 and 21 + F(320, 7) < F(320, 4) and d + 10 < 750 ** 2

# ---- seed (39)
assert F(89, 50) - F(1, 2 ** 18) > F(16, 9) and F(580942593925936926324790140478170, 2 ** 108) > F(89, 50)
print(f'(39) margin eta_22 - 2^-18 - 16/9 >= {float(F(89, 50) - F(1, 2 ** 18) - F(16, 9)):.6f}; '
      f'4/3 - 13/10 = {F(4, 3) - F(13, 10)} > 31/1000')

# ---- K and D_all (Section 13)
b, N, qmax = 327500, 240000, 3570000
m = 2 * N
K = N * (2 * 3 ** (b + 1) + 1)
E_all = 71 + 21 * K // 10
assert K % 10 == 0 and K < 3 ** 327513 and K > 2 ** 100
assert K - 2 * m > 4 * 3176250 + m and K > 20002 * m
assert E_all - 5 > 2 ** 100 + K
assert N * (b + 1) - (qmax + m) > 1
assert E_all.bit_length() <= 2 ** 19
print(f'K has {K.bit_length()} bits, log2 D_all = {E_all.bit_length()}-bit integer <= 2^19 bits, '
      f'so D_all < 2^(2^(2^19)); onset, seed and count gates hold')

# ---- F6: the rejection sum of Section 8 with the author's rounding rule
SQ = 1 << 80


def width(z):
    n = 16 * z * (z - 1).bit_length()
    r = isqrt(n)
    return r + (r * r < n)


def sqrt_up(x):
    n = -(-x.numerator * SQ * SQ // x.denominator)
    r = isqrt(n)
    return F(r + (r * r < n), SQ)


delta, V, rej = d, width(33 * d // 4), F(0)
for j in range(320):
    rej += sqrt_up(F(97, 128) * (2 * V + 1) * F(2, 1 << (40 * (delta - 1).bit_length() // 21)))
    V += width(delta)
    delta += -(-delta // 10)
print(f'rejection sum (Section 8, j < 320) = {dec(rej):.20f}')
print('all checks pass')
```

Output relied on (under 1 s):

```
S-clock: 3.4881 against the needed (1 + 0.0027)/c_gain: 3.4881 > 3.486431067  (margin 0.001669)
ordinary clock residual 10.46 log2 - 1 - 3.4881 log(6 + 1/2048) against 10^-4: 0.0001994532877 > 0.0001  (margin 9.945e-05)
page form R_0 is a lower bound of the residual: 0.0001994532877 > 0.0001087764229  (margin 9.068e-05)
log2 3 < 317/200: 1.585 > 1.584962501  (margin 3.75e-05)
log(1 + 1/12288) < 1/12288: 8.138020833e-05 > 8.137689714e-05  (margin 3.311e-09)
log(4/3) > 287682/10^6: 0.2876820725 > 0.287682  (margin 7.245e-08)
(67) coefficient on T: 0.2715535818 > 0.27  (margin 0.001554)
(67) s > t_1 at T = d: 48761.79 > 2.1  (margin 4.876e+04)
log 2 < 7/10: 0.7 > 0.6931471806  (margin 0.006853)
2^(160/6) + 1 < 2^28: 268435456 > 106528682.3  (margin 1.619e+08)
28 log 2 < 20: 20 > 19.40812106  (margin 0.5919)
(61) constant 2^(32+14) sqrt(20) sqrt(30) < 2^52: 4.503599627e+15 > 1.723675171e+15  (margin 2.78e+15)
max_delta 2 exp(-delta/48000) delta^6 < 2^104: 2.02824096e+31 > 2.828902834e+30  (margin 1.745e+31)
late tail of (37) below 2^-28: 3.725290298e-09 > 1.384189777e-10  (margin 3.587e-09)
sqrt(11/10) > 1.0488: 1.048808848 > 1.0488  (margin 8.848e-06)
34001 * 0.0488 > 1501: 1659.2488 > 1501  (margin 158.2)
ceil(log2 delta_j) <= 21 + j/7: log2(750^2) + 1 < 21: 21 > 20.10149357  (margin 0.8985)
(39) margin eta_22 - 2^-18 - 16/9 >= 0.002218; 4/3 - 13/10 = 1/30 > 31/1000
K has 519096 bits, log2 D_all = 519097-bit integer <= 2^19 bits, so D_all < 2^(2^(2^19)); onset, seed and count gates hold
rejection sum (Section 8, j < 320) = 0.03540108872964734506
all checks pass
```
