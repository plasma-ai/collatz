---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/rereview
title: Blind re-review record
desc: Independent fresh-context re-review, charged to refute, of the band-to-digit transfer lead from a blind extraction frozen on 2026-10-02; per-statement verdicts, the lead's evidence rerun, required and suggested corrections.
tags: []
sources: []
created: 2026-10-02T20:20:58Z
updated: 2026-10-02T20:20:58Z
---

# Blind re-review record

***

## Subject and independence

- **Paths and date.** The subject is the tree as it stood on 2026-10-02.
  The two files read as the subject are a blind extraction kept outside the
  repository: its `lead.md`, derived from the lead page
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index.md` with
  the review-status fields, the review-reporting sections and the
  review-report sentences removed; and its `evidence_index.md`, derived from
  the evidence index
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/_index.md` with
  the review-report sentences cut. Both were read in full.
- **Reviewer.** Independent reviewer in a fresh context, model Claude
  Fable 5.1, given only the commission text; not an author of the lead, of
  its evidence or of any page it cites, and with no prior exposure to the
  lead or its reviews.
- **Also read from the tree of that date (mathematics only).** In full:
  the lead's evidence programs and specification under
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/`
  outside `verify/` (`TRANSFER_SPEC.md`, `transfer_common.py`,
  `resolve_common.py`, `main.py`, all nineteen drivers, and
  `demand_law_flank/_index.md`, `demand_law_flank/main.py`, the driver
  `demand_law_flank/middle_row_checks.py` and the controls in
  `demand_law_flank/mutation_controls.py`); `wiki/verification.md`,
  `wiki/evidence.md`, `wiki/research.md`, `wiki/approach_vetting.md`,
  `wiki/math_authoring.md`. The `statement:` frontmatter field only, no
  other frontmatter and no body, of the claim index pages of L568, L582,
  L596, L557, L268, L440, L683, L325, L260, L545, L34, L32, L528 and L529.
  Through a filter that dropped every section whose heading names review,
  standing, verification, verdicts, tiers, status, debt, assessment or
  audit, and blanked every remaining line carrying tier or verdict words:
  the collection index
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/_index.md` and,
  under the same collection, `leads/_index.md`,
  `doors/stabilization_bridge/_index.md`, the route
  `routes/face_freeze_anchor_form/_index.md`, the leads
  `leads/floor_forced_word_law/_index.md`, `leads/post_floor_counting_fence/_index.md`,
  `leads/repetition_length_rigidity/_index.md`, `leads/escape_time_complexity_floor/_index.md`,
  the route `routes/parity_quota_extinction/_index.md`, the stub
  `leads/height_complexity_collision/_index.md`; the two L529 leads
  `collatz/research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/_index.md` and
  the lead `collatz/research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index.md`;
  and the "G2 prime: no bounded-depth horn" section of
  `collatz/research/frontiers.md`. Of the record
  `collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/report.md` only
  the frontmatter, the heading list and the first six lines of its
  header block were read, for the record's shape; no verdict of it was
  read.
- **Not opened.** The live lead page; any `verification_record.md`,
  `audit.md` or `assessment.md`; any file under any `evidence/verify/`
  folder other than the shape read above; the generated claim views; the
  extraction log. A text search for the lead's folder name under
  `collatz/theory/` hit only two files inside `evidence/verify/` folders of
  L571 and L302, which were not opened; no claim card's statement, proof
  or dependency list names this lead.
- **Exposures (standing or verdict text met and skipped).** The
  extraction itself keeps "Tier 0" in its `desc:` and tier words beside
  the rows it cites (L596 "tier 0", L582 "tier 2", L683 "tier 2", L325(e)
  "tier 1", L260 "tier 0"); these were treated as the lead's own
  dependency claims, not verified, and no ledger standing was read. The
  body paragraph headed "Standing, with a fence" at the top of
  `floor_forced_word_law/_index.md` passed the filter in part (its
  surviving sentences were mathematical); its closing paragraph describes
  this lead's branch criterion as "mod 8 on the corner". The sentence of
  `all_low_endpoint_transport/_index.md` naming a witness from that page's
  own second-cycle record (`d = (1,2)`, `g = (1)`, `N = 1`), and its
  Corollary 5 recording that this lead's high-lift branch is empty inside
  the lead's scope, were read as mathematics of that page; the finding
  below on the lift branch was derived here before that page was opened
  and rests on the constant word alone. The counting fence page's sentence
  that its `V_j <= 47` cap is false with exact maximum 48 was read; the
  line after it was blanked. The door page's "Status: OPEN" line and the
  route page's "Status: open." line were seen. The lead's section (F)
  points to another page's verification record; it was not opened.
- **Independence of the checks.** Every verdict below was derived by hand
  from the extraction's displayed definitions and then tested with
  exact-integer code written here from those definitions and sharing no
  code with the lead's evidence; the lead's own programs were additionally
  rerun on a copy of the evidence folder outside the repository, with
  their outputs directed there, so that nothing was written under the
  tree. The checker code written here was not retained in the tree (the
  commission permits no write other than this record); every refutation
  below carries its witness as explicit integers so it can be recomputed
  by hand or by a few lines.
- **History.** This record is from a blind extraction of the lead page
  frozen on 2026-10-02 and kept outside the repository; the earlier review
  records under this folder were not read.

## Verdicts

Verdict words: refutation-failed (the statement survived attack);
refuted-as-stated (an exact witness defeats the sentence as written);
proof defective; statement unresolved (the supplied argument or
computation does not establish the sentence and no disproof is given);
not a mathematical claim.

### Conventions

- **S1. Hop law and closed form.** `2^{g+d'} m' = 3^d m + (2^g − 1)` and
  `2^{H_N} m_N = 3^{D_N} m_0 + C_N` with the displayed recurrences.
  Refutation-failed. Re-derived: `d` odd steps send `2^d m − 1` to
  `3^d m − 1`, and `g` halvings give the display; induction on `N` gives
  the closed form.

### (A) Digit extraction

- **S2. Telescope and exact tail valuation.**
  `S_N = Σ_{k<N} 2^{H_k}(2^{g_k}−1)/3^{D_{k+1}}`, `v_2(S_2 − S_N) = H_N`,
  the two seed congruences. Refutation-failed. The first omitted term has
  valuation exactly `H_N` and every later term valuation `>= H_{N+1}`, so
  the normalized tail is odd; the mod-`2^{H_N+1}` display follows since
  `3^{−D_N}` is odd. Checked exhaustively on all `(d,g) ∈ {1,2,3}` words
  with three hops. Note: the stated reason "`H_{k+1} − H_k >= 2`" is more
  than needed; `>= 1` already makes the normalized tail odd (see the
  suggested corrections).

### (B) The lifted zero-run/coset weld

- **S3. Digit identity, state congruence, zero-run biconditional.**
  Refutation-failed. `s_{i+1} = (s_i + ε_i P)/2` is the standard digit
  recursion of `−C/P` since `P` is odd; `s_{i+1} >= s_i/2` with equality
  iff `ε_i = 0` needs only `P > 0`, so the biconditional holds for a
  signed numerator `C`.
- **S4. Strip clause and coset hugging with `C > 0`.** Refutation-failed.
  A state in `(0, P)` stays in `(0, P)`; a run of length `ℓ` from a strip
  state ends at the least positive residue of `C 2^{−(i+ℓ)}`, below
  `P 2^{−ℓ}`, and conversely. This matches L568's zero-run dictionary as
  its statement field words it (runs of `−b/D` read on the `+b` coset).
- **S5. Scope: the coset object needs `g_{N−1}` odd.** Refutation-failed.
  `C_N ≡ 2^{H_{N−1}}(2^{g_{N−1}} − 1) (mod 3)`; the quoted witness
  `d = [1,1,1,1,1]`, `g = [1,1,1,2]` gives `C_4 = 303 = 3·101`, recomputed.

### (C) The transfer identity and its lift dichotomy

- **S6. `r̄_N = Q_N a_N/P_N − S_N`, the high- and low-lift implications,
  the best exponent and the bit-length consequence.** Refutation-failed.
  All four displays are rearrangements of `Q_N a_N = P_N r̄_N + C_N`;
  with `F_N >= 1` and `2^{F_N} >= 2B`, `r̄_N >= 2^{F_N} − B >= 2^{F_N−1}`.
- **S7. `B = sup_N S_N` finite.** Not established here: a premise of the
  class (real convergence of the carry series), cited by the lead from
  `floor_forced_word_law`; on the greedy witness it follows from the band
  (S27), and on the `{P,Q}` family from the per-macroletter certificate
  `3^53 > 2^84` (equivalently `16 log_2 3 − 25 >= 19/53`), both
  recomputed. Treated as an explicit hypothesis of (C) and (D).
- **S8. "Every observed hop is LOW lift; the high-lift branch is
  exercised only on synthetic affine cases."** Refutation-failed, and
  sharpened: high lift at index `N` is `Q_N − r̄_N <= S_N`, so it needs
  `S_N >= 1`; the exhaustive gap-one depth-`{1,2}` census to length 12
  (8,188 hops) has no high lift, and in the `(d,g) ∈ {1,2,3}` census the
  only high lifts are boundary cases `a_1 = P_1` with `g_0` even, outside
  the scope `g_{N−1}` odd of (B) and (E). The 9,992 high lifts of
  `quantitative_criterion.py` are affine triples `(P, C, H)`, not words.
- **S9. Cross-cite to `all_low_endpoint_transport` and L582(ii).**
  Refutation-failed as a description: L582's statement field says `2` is
  a primitive root modulo `3^O`, and the cited page's confinement of the
  high branch to `a_N = P_N` with `g_{N−1}` even is consistent with S8.

### (D) The interface identity

- **S10. `2^{F_N} <= r̄_N + S_N < 2^{F_N+1}` on the low branch, hence
  `F_N = ⌊log_2(r̄_N + S_N)⌋`; the high branch gives the same
  localization eventually.** Refutation-failed. Multiply the minimality
  bracket `2^{L_N−1} a_N < P_N <= 2^{L_N} a_N` by `Q_N/P_N`. The
  high-branch clause is vacuous past `Q_N > B` by S8.
- **S11. `F_N → ∞ ⟺ r̄_N → ∞ ⟺ no positive-integer realization`, and
  `F_N = ⌊log_2(m_0 + S_N)⌋` on a realized word.** Refutation-failed
  under S7. `(r̄_N)` is nondecreasing (nested cylinders), bounded iff
  eventually constant iff `m_* ∈ Z_{>0}` (`m_*` is odd and nonzero); a
  positive realizer equals `m_*` because the word fixes `m_0` modulo
  every `2^{H_N+1}`.
- **S12. Minimality is load-bearing; the `(1,1,2)` example.**
  Refutation-failed. `r̄_1 = 5`, `S_1 = 1/3`, `a_1 = 2`, `L_1 = 1`,
  `F_1 = 2 = ⌊log_2(16/3)⌋`; `L_1 = 4` gives `F_1 = −1`.
- **S13. "Proving the anchored floor on a class IS proving the kill on
  that class; no arithmetic engine blind to realizability can supply it."**
  The first clause is S11; the second is a judgment about possible proofs:
  not a mathematical claim beyond S11.
- **S14. "L582(ii) makes `2` primitive modulo every `3^{D_N}`, so the
  full-coset minimum is identically `1`."** Refutation-failed: a unit
  coset of a cyclic group generated by `2` is the whole unit group, which
  contains `1`.
- **S15. Adaptive rider (1,123-bit representative at `H = 1123`, floor
  flat at 75/403 hops; the unguarded minimizer collapses onto the trivial
  cycle's word).** Refutation-failed as computational evidence: the
  lead's `r3_criterion_stress.py` rerun prints `rbar_bits=1123 H=1123`
  and `t0/t+ = 75/328` for `macro_min_rbar`; the collapse is elementary,
  since with `d ≡ g ≡ 1` the seed `1` realizes the word and `r_N = 1`.

### (E) The branch criterion

- **S16. Branch identity with `j_N ∈ Z_{>=0}` unique, and
  `EXACT_N ⟺ v_2(3^{d_N} b_N + 2^{g_N} − 1) = g_N + d_{N+1} ⟺ (j_N = 0
  and b_{N+1} odd)`.** Refutation-failed inside the stated scope. Reducing
  `C_{N+1}` modulo `3^{D_{N+1}}` gives the congruence; `j_N` is forced,
  and `0 <= j_N < 2^{g_N+d_{N+1}}` whenever `b_{N+1} >= 1`; since a
  nonzero `j_N` is then below `2^{g_N+d_{N+1}}`, the valuation of the
  right side equals `v_2(j_N)` and cannot reach `g_N + d_{N+1}`.
  Checked on 10,368 hops of `(d,g) ∈ {1,2,3}×{1,2,3,4}` words: zero
  failures of the biconditional; the 81 hops with `j_N < 0` all have
  `b_{N+1} = 0`, i.e. `g_N` even, outside the scope "defined iff the last
  gap is odd".
- **S17. (E1)–(E3): realization forces `EXACT_N` once
  `2^{H_N} > m_0 + S_N`; failing infinitely often kills; each failure
  certifies `m_0 + S_N >= 2^{H_N}`; eventual exactness realizes the tail
  from `2^{d_{N_0}} b_{N_0} − 1`, the whole word iff the pullback is
  positive.** Refutation-failed. `b_N = m_N` exactly when
  `m_N < 3^{D_N}`, i.e. `m_0 + S_N < 2^{H_N}`; the tail claim is the hop
  law run forward from `b_{N_0}` (indexing: `b_{N_0}` must be odd, so
  `N_0` is one past the onset of exactness); the pullback is an odd
  integer congruent to `m_*` modulo `2^{H_{N_0}+1}`, and two positive
  integers with one infinite parity word coincide, which gives the "iff".
- **S18. (E4) "On the gap-one depth-`{1,2}` corner the modulus is `<= 8`",
  and the restatement table's row "branch exactness fails i.o. | `<= 8`
  on the corner".** Refuted-as-stated. At gap one `EXACT_N` reads
  `v_2(3^{d_N} b_N + 1) = 1 + d_{N+1}`; for `d_{N+1} = 2` this is
  `3^{d_N} b_N + 1 ≡ 8 (mod 16)`, a condition on `b_N` modulo 16, not 8.
  Exact witness, two corner words with `g ≡ 1`, both with
  `(d_12, d_13) = (1, 2)` and `b_12 ≡ 5 (mod 8)`:
  `d = (2,2,2,2,2,2,1,2,2,2,1,1,1,2)` has `b_12 = 6777458461 ≡ 13 (mod
  16)` and `v_2(3 b_12 + 1) = 3`, so `EXACT_12` holds;
  `d = (2,2,2,2,2,2,2,1,2,2,1,2,1,2)` has `b_12 = 13939901845 ≡ 5 (mod
  16)` and `v_2(3 b_12 + 1) >= 5`, so `EXACT_12` fails. Over all corner
  words to length 14 no class modulo 16 carries both values. Only the
  divisibility half `j_N = 0 ⟺ 2^{1+d_{N+1}} | 3^{d_N} b_N + 1` has
  modulus `<= 8`; the oddness of `b_{N+1}` adds one bit. On the four live
  corner words the mod-8 reading misses 25 to 36 of about 400 hops at
  which `j_N = 0` but `b_{N+1}` is even.
- **S19. (E4) measured firing densities 0.912, 0.925, 0.940, 0.922 and
  "`b_N mod 8` empirically flat".** Refutation-failed as computational
  evidence: recomputed here as 0.913, 0.926, 0.942, 0.924 over 394–403
  hops, and the lead's `converge_attack.py` rerun prints 0.9123, 0.9248,
  0.9398, 0.9223 with a flat mod-8 census.
- **S20. (E5) "The plus/twin split is the lift dichotomy: `m_* ∈ Z_{<0}
  ⟺ eventual high lift; `m_* ∈ Z_{>0} ⟺ eventual low lift with
  `EXACT_N`".** Refuted-as-stated. The lead's own control, the constant
  word `d ≡ 2`, `g ≡ 1` with plus seed `m_* = −1`, has `r̄_N = Q_N − 1`
  and `a_N = b_N = P_N − 1 < P_N` at every `N >= 1` (at `N = 1`:
  `P = 9`, `Q = 8`, `C = 1`, `r̄ = 7`, `a = b = 8`), so it is LOW lift
  forever. In general a negative integer seed has `a_N = P_N + m_N` with
  `m_N <= −1` its true mantissa, hence low lift at every `N` with
  `Q_N > |m_*|`; and eventual high lift is impossible on any word with
  bounded carry: high lift at `N+1` with `Q_N > B` forces
  `Q_{N+1} − r̄_{N+1} = Q_N − r̄_N = k`, so eventual high lift makes
  `m_* = −k`, whose orbit then has `C_N = 2^{H_N} m_N + k P_N < k P_N`,
  i.e. `S_N < k`, contradicting `k <= S_N`. Checked on 3,214 hops of
  negative seeds `m_0 ∈ {−1, …, −59}`, `d_0 ∈ {1,…,4}`: the only high
  lifts are at `N = 1` with `g_0` even (seven hops). The sign is carried
  by `j_N`, not by the lift: once `|m_N| < P_N` a negative seed has
  `j_N = 2^{g_N + d_{N+1}} − 1` and `EXACT_N` fails (verified on the
  `−1`, `−5`, `−27`, `−45` words), while a positive seed has `j_N = 0`.
  The second half of the sentence, read as "`m_* ∈ Z_{>0} ⟹` eventual
  low lift with `EXACT_N`", is S17.
- **S21. (E5) "the test fires at every tested index on twin-realized
  words".** Refutation-failed: proved in S20 (`j_N = 2^v − 1 ≠ 0`) and
  reproduced by `converge_attack.py` (21 of 21 on five seeds).
- **S22. (E6) the one-hop certificate `m_0 >= 2^{1109}` against a least
  representative of 1,103–1,109 bits.** Refutation-failed as
  computational evidence (`converge_attack.py` rerun: 1109, 1108, 1108,
  1103 bits at `H = 1109`); the exact certificate of E2 is
  `m_0 >= 2^{H_N} − S_N`, which for an integer `m_0` and `S_N < 2` reads
  `m_0 >= 2^{1109} − 1`; see the suggested corrections.
- **S23. L596's one-way floor as used.** Refutation-failed: an integer in
  `(0, 3^d)` is the least positive residue of its class.

### (E′) The parity criterion

- **S24. `b_N` even infinitely often kills; each even index certifies
  `m_0 + S_N >= 2^{H_N}`; the constant word has `b_N = 3^{D_N} − 1`.**
  Refutation-failed (`b_N = m_N` odd past the onset by S17; the closed
  form is `a_N = P_N + m_N` at `m_N = −1`, S20).
- **S25. Measured densities 0.48–0.52; 145 odd indices on member c.**
  Refutation-failed as computational evidence (recomputed 0.486–0.520;
  `cv4_parity_criterion.py` rerun prints 145).
- **S26. Adaptive stress: the 0.3886 plateau, 0.5891 and 0.4333 figures,
  "215/300" guard consumption; the correction note's claims that a coin
  model with the dodger's choice budget reproduces 0.3886/0.4333/0.5891 to
  the digit and that a lookahead-20 dodger reaches 0.052.** The three
  densities and the guard count are reproduced by `r3_criterion_stress.py`
  (0.3886, 0.5891, 0.4333; `t0/t+ = 67/232` on the letter dodger). The
  coin-model and lookahead sentences: proof defective; statement
  unresolved — no program in the lead's evidence tree computes either;
  the natural coin model for the recorded macro dodger (best of two
  nine-hop blocks of fair coins) gives even-density 0.4073, and its
  forcing mirror 0.5927, not 0.3886 and 0.5891. The lead points to another
  page for the record; that page was not read for it.

### (E″) The failed greedy construction

- **S27. "`b_N` is even at every hop, so both choices violate, the rule
  never binds, and the word drifts into the constant depth-two
  neighborhood".** Refuted-as-stated as a description of the recorded
  construction. The lead's own `cv3_branch_escape.py` prints, for its
  Thue–Morse and period-three controls, "325 free / 75 forced hops" and
  "330 free / 70 forced hops": at a forced hop `v_2(3^{d_N} b_N + 1) ∈
  {2, 3}`, so `b_N` is odd and the rule binds. A dense Thue–Morse control
  written here gives 140 odd-`b_N` hops of 300. The sentence is true
  only of the uncontrolled rule (depth 2 whenever both choices violate),
  which collapses onto the constant word, where `b_N = 3^{D_N} − 1` is
  even at every hop (S24); that is the variant `cv4_parity_criterion.py`
  diagnoses and the inverted-rule mutation (400 of 400 violations) also
  lands on. The obstruction sentence that follows is sound.

### (F) The diagonal escape subclass

- **S28. Strict cylinder escape, injectivity and aperiodicity transport,
  the coordinate weld `r_N = (R_x(W)+1)/2` at `1 + H_N = L − 1`, and the
  rate `2^{50n−1}`.** Refutation-failed. Nested least representatives
  that differ are congruent modulo `2^{|W_n|}`, so the escape is at least
  one modulus; with `d_0 = 1` the odd representative modulo `2^{H_N+1}`
  is `(R_x + 1)/2` when the word has `L = H_N + 2` letters, which is the
  `H_N = L − 2` the lead's `r4_diagonal.py` checks.
- **S29. Caveats: countability, `2^84 < 3^53`, the re-scoped `V_j`
  clause, the bar.** The cardinality sentence and the certificate are
  refutation-failed (`3^16 > 2^25` per macroletter; `3^53 > 2^84` is the
  `19/53` drift certificate). The `V_j` clause cites another page's
  record and is not assessed here. The bar sentence is not a mathematical
  claim.

### Ghost, twin, divergence

- **S30. Ghost: `2·6 ≠ 3·4 + 1`.** Refutation-failed against L34's
  statement field (`d_0 = 4`, `d_1 = ⌈3·4/2⌉ = 6`, marked odd).
- **S31. Twin: seeds `−1` and `+1` on the constant word; "the twin lane
  is the eventual-high-lift branch of (E5)".** The seeds are
  refutation-failed (`8·(−1) = 9·(−1) + 1`, `8·1 = 9·1 − 1`, cycle
  `5 → 7 → 10 → 5`). The eventual-high-lift sentence is refuted-as-stated
  by S20: the twin lane is low lift with `j_N = 2^v − 1`.
- **S32. Divergence consumed once through L683 + L325(e).**
  Refutation-failed against the two statement fields: L683 gives the
  convergent reciprocal sum on every divergent orbit, and L325(e) turns
  it into finitely many `W`-tame times for every `W`, which is NT.
  Their standing was not read.

### Failed approaches (bricks)

- **S33. Bricks 1, 2, 3, 6.** Refutation-failed (S3, S4, S14; brick 6
  recomputed: `s_0 = −2`, `ε_0 = 0`, `s_1 = −1`, `[C 2^{−1}]_3 = 2`).
  Brick 2's 3,700 of 5,550 witnesses are in `zero_run_coset.py`'s output.
- **S34. Brick 4: `k(3^{d_N} − 2^{1+d_{N+1}}) = 1` has the only positive
  solution `k = 1`, `d ≡ 2`.** Refutation-failed: `3^d − 1 = 2^e` has the
  solutions `(1,1)` and `(2,3)` only, and `(1,1)` needs `d_{N+1} = 0`.
- **S35. Brick 5: the varying perturbation is the twin hop law; finite
  evidence only.** Refutation-failed as scoped (`stretch_obstructions.py`
  and `explore_twin_cycles.py` rerun green).

### The demand-law flank

- **S36. Firing condition and exclusion law.** Refutation-failed. Among
  `p_w(K) + 1` positions two carry one length-`K` factor; L260(T1)'s
  bijection makes the values congruent modulo `2^K`; distinct positive
  values differ by at least `2^K` and at most `max − 1 <= Φ(P) − 2`.
- **S37. "Theorem A, Corollary A1 and the repetition law are one
  inequality."** Refutation-failed against `escape_time_complexity_floor`
  as read: `Φ = 2^K` below `τ(K)` and `Φ(n) = (x_0+1)2^{αn}` (each odd
  step multiplies `x+1` by exactly `3/2`) recover the two.
- **S38. Greedy seed escape, (a) the envelope.** Refutation-failed given
  the band (recomputed exactly: `|ρ_j − τ_j| < 1` for `74 <= j < 3000`;
  base certificates `2^219·75^2 > 3^146`, `2^220·75^2 < 3^147` and seam
  certificate `8·76^2 < 9·75^2` true). `S_∞ < 1 + 2/225 < 2`;
  `S_500 = 1.00137…`; the envelope `40(M+2)(n+4)^2` holds with room
  (`9(M+2)(n+4)^2` suffices).
- **S39. (b) `1{d_j = 2} = ⌈F(j)⌉ − ⌈F(j−1)⌉` for `j >= 74`, and the
  factor bound `C_q = (q+2)(binom(q+1,2)(6q+2) + 1)`.** Refutation-failed.
  `a_j = ⌈F(j−1)⌉` recomputed by exact integer comparison for all
  `74 <= j < 3000`; the region count is sound (the data change only where
  some `G_j − G_i` crosses an integer; each such difference is monotone
  with variation below `6q`; `q+2` rank cuts per region). The parity
  conversion `p_w(N) <= 3 C_{⌈N/2⌉+1}` omits windows that overlap the
  pre-seam prefix (finitely many; harmless for the asymptotic use).
- **S40. (c) Firing: aperiodicity, distinct values, polynomial against
  exponential, the seed-floor conclusion.** Refutation-failed. A period
  shifts `ρ` by `log_2(3^D/2^{D+p}) ≠ 0` per period, a linear drift
  against the greedy word's `ρ_j = O(log j)`.
- **S41. "`p_w(39) = 129`, slope ≈ 3.3; at `K = 39` the inequality forces
  `M > 7.8·10^5`."** Refutation-failed (129 recomputed on the depth-3000
  prefix; `(2^39 + 2)/(40·133^2) − 2 = 776972.1…`).
- **S42. Effective finite-depth form: the break index `k`, the
  congruence `2^ℓ | x_t − x_s`, `r_{N_q} > 2^ℓ/(16(t+2)^2) − 2`, and the
  `q_R` rule with `q_{2^64} = 60`, `q_{2^1024} = 553`,
  `q_{2^16297} = 8205`.** Refutation-failed: the `k` definitions make the
  band contradiction exact in both signs of `A − B_0`, and the three `q_R`
  values are recomputed from the displayed rule.
- **S43. The certificate table's "prefix depth" column (117, 323, 870,
  1450) read against the displayed `N_q = t + max(q, kp) + 1`.**
  Refuted-as-stated. The lead's `demand_law_flank/main.py` computes the
  column as `t + b + 1` with `b` the length of the maximal agreement
  `d_{s+i} = d_{t+i}` (`b = 25, 75, 139, 312`), and its leg 8 prints
  `k = 10, 47, 18, 14`; the displayed formula gives `91 + 170 + 1 = 262`,
  `247 + 517 + 1 = 765`, `730 + 1458 + 1 = 2189`, `1137 + 2590 + 1 =
  3728`. Both depths certify the collision (at `t + b + 1` the prefix
  already contains the letter `d_{s+b} ≠ d_{t+b}` that breaks
  `p`-periodicity from `s`, so no band argument is needed there), but the
  table's numbers are not values of the displayed formula. The remaining
  columns `(s,t)`, period, `ℓ`, certified floor and least seed are
  recomputed exactly (first equal pairs `(74,91)`, `(236,247)`,
  `(649,730)`, `(952,1137)`; `ℓ = 44, 175, 348, 695`; floors 27, 156,
  325, 671 bits).
- **S44. The `c`-family: band for every `c > 0` past a seam, carry
  convergence for `c > 1`, the certificate table.** Refutation-failed as
  scoped (seams 51, 74, 123, 34 and the `q = 64` pairs reproduced by the
  lead's driver; the band lemma's proof on `floor_forced_word_law`, with
  its initial-error fence, was read and is sound).
- **S45. "`S_∞(11/10) ≈ 4.6` against `S_∞(2) < 2`".** Refuted-as-stated
  for the first value. The lead's own driver prints the exact 399-term
  partial sum `1.1886` for `c = 11/10`; a float evaluation of the same
  word to `2·10^6` terms gives `1.62`; and the band bounds the whole sum:
  each post-seam term is `2^{−ρ_k − λ d_k − 2} < 2^{−1−λ}(k+2)^{−11/10}`,
  so the post-seam sum is below `2^{−1−λ}·10·35^{−1/10} < 2.34`, the
  pre-seam sum is `1 − (8/9)^34 < 0.99`, and `S_∞(11/10) < 3.33`. The
  qualitative sentence `S_∞(c) → ∞` as `c ↓ 1` stands.
- **S46. Corrected cap law and its two mutations; the memberwise
  transport control `(10)(110)^3`.** Refutation-failed
  (`γ 2^{hK} > K + 1` eventually; `Φ(2)^4 = 64 < 256`; `Φ(2) = 4 = 2 + 2`;
  seven ones in eleven letters, `3^7 = 2187 > 2048`, complexity `<= 11`).
  The law needs `Φ` nondecreasing, as the firing condition already has it.
- **S47. Trichotomy table and both "prose judgment" paragraphs.** Not a
  mathematical claim.
- **S48. θ-bracket (i)–(iv): well-definedness past `x_0(θ)`,
  nonresonance for rational θ by Gelfond–Schneider, the scope repair with
  witness `x = 100`, `a = 88`, the two-count identity, the exact strip,
  corner membership.** Refutation-failed. `x_0(1/4) = 1.673…`, `J_0 = 3`,
  `⌈F(2)⌉ = 4`, `Δ_0 = −1`; increments in `{0,1}` and
  `ρ_j − (j−1)^{1/4} ∈ (−1, −β)` for `3 <= j < 3000` recomputed with
  90-digit decimals (smallest ceiling margin met `8.4·10^{−5}`); the
  resonant-θ witness gives `100^θ = 188μ − 288` with `θ = 0.4994…`. The
  aperiodicity and carry arguments are as in S40 and S38.
- **S49. (v) `C^{(θ)}_q = (q+2)(binom(q+1,2)(κq^θ + 2) + 1)`.**
  Refutation-failed: the counting scheme transports with subadditivity of
  `x^θ` bounding the total variation by `κ q^θ`.
- **S50. (vi) Middle-row seed escape for `θ < θ* = (√13 − 3)/2`.**
  Refutation-failed. The envelope exponent is `O(K^{θ(3+θ)}) = o(K)`
  exactly when `θ(3+θ) < 1`; the realizer's distinct values follow from
  aperiodicity; the seed-floor conclusion follows as in S11.
- **S51. (vii) Effective form at `θ = 1/4` with `q_{2^64} = 51`,
  `q_{2^1024} = 614`, `q_{2^16297} = 8995`.** Refutation-failed: the
  break-index definitions make the strip contradiction exact (`λ < 1`),
  and the three values are recomputed with
  `C_q = (q+2)(binom(q+1,2)(⌈2q^{1/4}⌉ + 2) + 1)`, the rounding the
  lead's driver uses.
- **S52. Middle-row certificate tables (word, strip, cylinders, carry,
  collisions, factor census, mutation controls).** Refutation-failed as
  computational evidence: `middle_row_checks.py` rerun prints 41 checks,
  0 failures, the four collision rows `(13,17)/44/51`, `(150,203)/174/182`,
  `(182,284)/348/357`, `(728,794)/695/704`, `S_2200 = 14.9007`, factor
  counts 16/45/120/314/937/2194; `mutation_controls.py` prints 6 controls,
  0 escaped. Independently recomputed here: the first repeated length-16
  factor at `(13,17)`, `ℓ = 44`, `v_2(X_17 − X_13) = 51` on the walk from
  `4 r_N − 1` for `N ∈ {40, 60, 80, 120}`, `S_2200 = 14.90069…`, and the
  factor counts. The correction note's "exponent climbs to ≈ 1.67 by
  `N = 60000`" is reproduced: on the exact θ-word to depth 60,000 the
  counts at `q = 128, 256` are 1,237 and 3,928, ratio exponent 1.667.
- **S53. Novelty and scope paragraphs (published mechanism, Hardy-field
  bracket words, Stewart and Senge–Straus not consumed, L568's unwindowed
  form).** Not mathematical claims of the route except the L568 sentence,
  whose statement field confines its finite data to the `[0, 200000)`
  window as the lead says; the "`39/3 = 13` at offset 202742" witness lies
  outside the statement field and was not checked.

### Aiming and the evidence index

- **S54. Aiming: the three coordinates, (E′) as the cheapest target, the
  L545(d) fence.** Refutation-failed as a restatement of (D), (E), (E′)
  and of L545's statement field clause (d).
- **S55. Evidence index counts and run lines.** Refutation-failed with
  two exceptions below: `main.py` green in about seven seconds (eight
  legs); 2,187 words and 33 checkpoints; 13,230 unit pairs and 909,774
  positions; 81,400 affine cases; 3 × 120 stages, 126 coordinate words,
  360 escapes; 4,782,969 valuation checks; 93,312 words; 72,000 states;
  15,976 pairs, 3,450,816 windows, 27,659 witnesses; 4,094 words and
  2,096,128 checks; 4,824 states and 43,740 checks; `cv3` exits 1 with
  the `(400, 400)` assertion; the flank's three green lines. Exceptions:
  `independent_audit.py` run "after a full primary pass" of `main.py`
  exits 1 with a missing `digit_extraction_results.json`, because
  `main.py` writes `output/<driver>.json` while the audit reads
  `<driver>_results.json` beside the drivers; it passes after the seven
  primary drivers (including `stretch_obstructions.py` and
  `explore_twin_cycles.py`, which `main.py` does not run) are run with
  their default outputs. And `r3_criterion_stress.py`, described as
  "~3 min", completed in about one second.

## Required corrections

- **(E) item 4, first sentence.** Replace "On the gap-one
  depth-`{1,2}` corner the modulus is `<= 8`: the door's datum is a
  prescribed mod-8 congruence demand on the conductor-canonical
  representatives at every large `N`, replacing the exponential-scale
  anchored floor." with: "On
  the gap-one depth-`{1,2}` corner `EXACT_N` is the congruence
  `3^{d_N} b_N + 1 ≡ 2^{1+d_{N+1}} (mod 2^{2+d_{N+1}})` on `b_N`, of
  modulus 8 at a depth-one target and 16 at a depth-two target; its
  divisibility half `j_N = 0` alone has modulus `2^{1+d_{N+1}} <= 8`, and
  the remaining bit is the oddness of `b_{N+1}`. The door's datum is thus
  a bounded-modulus (at most 16) congruence demand on the
  conductor-canonical representatives at every large `N`, replacing the
  exponential-scale anchored floor."
- **(E′) restatement table, second row.** Replace the modulus entry
  "`<= 8` on the corner" with "`<= 16` on the corner (`<= 8` for the
  divisibility half `j_N = 0`)".
- **(E) item 5, second and third sentences.** Replace "The plus/twin
  split is the lift dichotomy: `m_* ∈ Z_{<0}` ⟺ eventual high lift;
  `m_* ∈ Z_{>0}` ⟺ eventual low lift with `EXACT_N`; the twin form reads
  the negated coset." with: "The plus/twin split is carried by `j_N`, not
  by the lift branch: once `2^{H_N} > |m_*| + S_N`, an integer seed is low
  lift with `a_N = P_N + m_N`, and `m_* ∈ Z_{>0}` gives `j_N = 0` with
  `EXACT_N` at every such `N`, while `m_* ∈ Z_{<0}` gives
  `j_N = 2^{g_N + d_{N+1}} − 1` with `EXACT_N` failing at every such `N`
  (the constant control: `a_N = b_N = 3^{D_N} − 1`); the twin form reads
  the negated coset. Eventual high lift occurs on no word with bounded
  carry."
- **Ghost, twin, divergence; the Twin bullet, last sentence.** Replace
  "Sharper: the twin lane is the eventual-high-lift branch of (E5), so
  the transfer's own dichotomy carries the sign; no law on this page is
  sign-blind." with: "Sharper: on the twin lane `j_N = 2^{g_N + d_{N+1}} −
  1` and `EXACT_N` fails at every large `N`, while a positive seed has
  `j_N = 0`, so the branch identity carries the sign; no law on this page
  is sign-blind."
- **(E″), first sentence.** Replace "Choosing `d_{N+1}` at each hop to
  violate exactness degenerates: `b_N` is even at every hop, so both
  choices violate, the rule never binds, and the word drifts into the
  constant depth-two neighborhood already closed by the periodic
  dichotomy" with: "Choosing `d_{N+1}` at each hop to violate exactness
  degenerates when the free hops default to depth two: `b_N` is then even
  at every hop, both choices violate, the rule never binds, and the word
  is the constant depth-two word already closed by the periodic
  dichotomy; with control bits on the free hops the rule binds at a
  positive fraction of hops (75 and 70 of 400 in the recorded controls)
  and the output is an escaping word on which exactness fails at every
  hop, a kill no stronger than (E′) at the free hops."
- **Demand-law flank, "Effective finite-depth form", the sentence
  beginning "So at prefix depth `N_q = t + max(q,kp) + 1`".** Either
  replace the certificate table's "prefix depth" column by the values of
  the displayed formula (262, 765, 2189, 3728 with `k = 10, 47, 18, 14`),
  or replace the sentence with: "So at any prefix depth `N` beyond the
  first index at which the two factors stop agreeing (`N = t + b + 1`
  with `b` the maximal agreement length; the table uses this `N`), or at
  `N_q = t + max(q, kp) + 1` through the band at `s` and `s + kp`, the
  anchor values at `s, t` are distinct and congruent modulo `2^ℓ`".
- **Demand-law flank, "Non-uniformity, stated".** Replace
  "`S_∞(11/10) ≈ 4.6` against `S_∞(2) < 2`" with "`S_∞(11/10)` exceeds
  1.6 and is below 3.4 by the band, against `S_∞(2) < 1.002`".
- **(E′), the correction note.** Replace "a coin model with the dodger's
  choice budget reproduces 0.3886/0.4333/0.5891 to the digit" with a
  sentence that names the page and program holding that computation, or
  with "a coin model with the dodger's choice budget gives densities of
  the same order (best of two nine-hop blocks: 0.41 and 0.59)"; likewise
  name the program behind "reaches even-density 0.052" or mark it as
  recorded elsewhere.

## Suggested corrections

- **(A), the sentence after the display.** "`H_{k+1} − H_k = g_k +
  d_{k+1} >= 2` makes the normalized tail odd" can read "`H_{k+1} − H_k >=
  1` already makes the normalized tail odd (here it is `>= 2`)".
- **(C), "Overlap" and the marginal-content sentence.** Since the high
  branch is empty past `Q_N > B` (S8, S20), "the high-lift branch as an
  outright kill" is vacuous on the class; say so beside the cross-cite,
  which already records it as not operative.
- **(E) item 6.** "certifies `m_0 >= 2^{1109}`" is exactly "`m_0 >=
  2^{1109} − S_N`", i.e. `m_0 >= 2^{1109} − 1` for an integer seed.
- **Demand-law flank, (b), parity conversion.** Add the finitely many
  windows overlapping the pre-seam prefix, as the middle-row version does
  with its `+ 3(J_0 + 1)` term.
- **Evidence index.** State that `independent_audit.py` needs the seven
  primary drivers run with their default `--output` paths (beside the
  drivers), including the two that `main.py` does not run; or point
  `main.py` and the audit at one set of paths. Update "~3 min" for
  `r3_criterion_stress.py` to the measured figure (about one second).
- **`demand_law_flank/_index.md`, green lines.** The middle-row line
  prints `checks=41`, not `checks=40`.

## Notes

- **Premises left unproved by the lead and relied on.** (1) The
  corner-class package: real convergence of the carry series
  (`B = sup S_N < ∞`) on every adaptive corner word, cited from
  `floor_forced_word_law`; proved there only for the greedy band family
  and here recomputed for the `{P,Q}` family through the per-macroletter
  certificate. (2) The band `|ρ_j − τ_j| < 1` for the greedy witness, an
  author-recorded proof on `floor_forced_word_law`, whose argument (with
  the initial-error fence) was read and found sound, and whose
  consequence was recomputed exactly to depth 3000. (3) The cited rows
  L683, L325(e), L582(ii), L268(a), L440(c), L260(T1), L545(d): their
  statement fields were read and support the uses made of them; their
  standing was not read and no tier is asserted or checked here. The
  route as written stands on these premises: it proves (A)–(F) and the
  flank theorems conditionally on (1)–(3) and claims no unconditional
  kill, which is consistent with its own scope sentences.
- **Consequential gap and next step.** The lead's named gap, the anchored
  floor or equivalently the kill on the adaptive aperiodic corner class,
  remains open; (D) shows the anchored floor is not an importable
  hypothesis but the kill itself, and (E′) names a sufficient parity
  demand that is open. Nothing found here shortens or lengthens that gap;
  the refuted sentences are expository (one bit of modulus, the sign
  carrier, the scope of the greedy failure, a table column, a numerical
  constant, two unsupported computational asides).
- **Theory claim cards.** No claim card's statement, proof or dependency
  list names this lead (text search, 2026-10-02); the refuted sentences
  are therefore not relied on by any claim card at any tier as far as the
  tree shows. The two files outside `collatz/research/` that name the
  lead's folder are review records of L571 and L302, not opened.
- **Rerun of the lead's evidence.** All programs were run on a copy of
  the evidence folder outside the repository with outputs directed there:
  `main.py` green; `independent_verify.py`, `converge_attack.py`,
  `r2_dictionary.py`, `r3_criterion_stress.py`, `r4_diagonal.py`,
  `stretch_obstructions.py`, `explore_twin_cycles.py`, `review_audit.py`,
  `r1_digit_extraction.py`, `cv4_parity_criterion.py` green;
  `cv3_branch_escape.py` exit 1 by design; `demand_law_flank/main.py`,
  `middle_row_checks.py` (depth 3000, starts 2700) and
  `mutation_controls.py` green; `independent_audit.py` green only in the
  mode described under S55.
