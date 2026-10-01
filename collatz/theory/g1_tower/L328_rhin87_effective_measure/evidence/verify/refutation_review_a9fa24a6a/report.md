---
name: theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/report
title: L328 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L328 at revision a9fa24a6a by a
  fresh-context session (Claude Fable 5.1): Rhin's Proposition (7) checked
  against the held primary and the pinned Wu page, the Case B seam to
  q = 2000, the kappa bracket two-sidedly, a convergent counterexample
  search, the consumption arithmetic by a third route, the evidence rerun
  and six planted controls; eleven attacks with a runnable check; verdict
  refutation-failed, seven findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T04:15:00Z
updated: 2026-09-18T04:15:00Z
---

# L328 refutation-charge whole-claim review

***

Verdict (in full): **refutation-failed**. No defect in the frozen statement or
in its supplied proof survived the attacks below. Seven low or informational
findings are filed; none is load-bearing for the measure.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Not the author; no
  hand in constructing the subject; no prior context on L328.
- Frozen subject revision: `a9fa24a6a` (full
  `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), read from a read-only
  checkout. `git diff a9fa24a6a HEAD -- collatz/theory/g1_tower/L328_rhin87_effective_measure tools`
  is empty at filing, so the paths named below are the bytes read.
- Claim scope and convention: the `statement:` field of
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`
  (status proved, tier 0, `depends_on: []`, no Lean pin), with its exactness
  convention `x^(14.3)` = the positive `t` with `t^10 = x^143`.
- Paths read, repository-relative:
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`
    (frontmatter: `statement`, `desc`, `status`, `tier`, `depends_on`; see
    Independence for an over-read of the body)
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/_proof.md` (whole)
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening.md` (whole)
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/_index.md` (whole)
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/main.py` (whole; run twice)
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/assets/wu2000_p82_prop_III_1_1.png` (viewed)
  - `collatz/standing.md`: header and the row `| L328 | ... | g1_tower | proved | 0 |  |`
  - `collatz/library/rhin_1987_pade_effective_measures/proposition.md` (the
    cited premise's card; statement section and read status)
  - `collatz/library/rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf`,
    PDF pages 5-7 = printed pp. 159-161 (the primary source page the proof cites)
  - `tools/core/exactlog.py`: `sign_log2_form`, `log2_enclosure` (the two
    routines the evidence imports); `tools/core/harness.py`: `Checker.finish`
    (exit protocol)
  - Law pages: `wiki/verification.md` (whole), `wiki/anatomy.md` section
    "Tiers" (and the sections that follow it on that page through "Naming")
- Not read: any research page, roadmap file, other review or grade, any other
  claim's `evidence/verify/`, `collatz/lemmas.md`, any other claim card, the
  Wu / Waldschmidt / Simons-de Weger / Zudilin library cards or PDFs.
- Independent reasoning: in this report (sections (a)-(d) and Attacks). The
  independent computation is the short script quoted under "Independent
  check code" below; rerun instructions are given there. It is confirmation
  of exact integer inequalities that are also re-derived by hand here; the
  verdict does not rest on the script alone.

## Independence

- Fresh context: this session received only the assignment text; no author
  narrative, plan, or sibling verdict was supplied.
- No messages were sent or received during the review; no delegation; no
  web access used.
- The frozen subject stayed unchanged: the commit resolves and the paths
  above are what was read (diff against HEAD empty).
- Disclosure of two deviations from the literal read set, for the grader to
  resolve:
  1. **Over-read of the card body.** I printed the whole `_index.md` with a
     single `cat`, which exposed, beyond the frontmatter, the Significance,
     Provenance-grade, How-to-verify, Standing and Roadmap prose. The Standing
     prose describes an earlier, unretained fresh-context pass and its
     attacks. This is excluded material under the assignment ("the claim's
     Standing prose beyond the statement and its conventions", "roadmaps").
     It reached my context before any attack was run. Its content is a
     description of attacks on the same seams the assignment itself names
     (transcription, the H >= 2 seam, the kappa bracket, the window floors)
     and the assertion that nothing was found; the card itself says no record
     of it is retained and that it warrants no tier. Every attack and finding
     below is derived from the frozen statement, proof, evidence and source
     page, and the one finding that touches that prose (Finding 5) is
     supportable from the evidence docstring alone, which is allowed
     material. Whether this exposure voids the report is the grader's call.
  2. **Source-fidelity reads outside the literal list.** To carry out the
     commissioned transcription check ("check the transcription against what
     the source page states"), I read the cited premise's library card
     (`library/rhin_1987_pade_effective_measures/proposition.md`) and the
     primary's printed pp. 159-161 in the held PDF, plus the two `tools`
     routines the evidence imports and the `Checker.finish` exit protocol.
     None of these is an excluded category (research, roadmap, review, grade,
     another claim's `evidence/verify/`), and no broad search was run.

## (a) Restatement

Let `L3 = log2(3) = ln 3 / ln 2` (the constant; not claim L3 -- see Finding
6). The claim asserts:

1. **Measure.** For every integer `p` and every integer `q >= 1`,
   `|L3 - p/q| > 1 / (360 * q^(143/10))`, the inequality strict, valid on both
   sides of `L3`, with no exceptional `q` (so `q0 = 1`), every constant
   explicit; here `q^(143/10)` is the positive real `t` with `t^10 = q^143`,
   so every comparison is an exact 10th-power rational comparison.
2. **Provenance clause.** The measure is derived from Rhin's 1987
   Proposition (p. 160): for rational integers `u0, u1, u2` with
   `H = max(|u1|, |u2|) >= 2`, `|u0 + u1 ln 2 + u2 ln 3| >= H^(-13.3)`, by a
   case split on the window `79/50 < p/q < 8/5`: outside (Case A, which
   includes every `p <= 0` and every `q = 1`) the bound `1/205` closes without
   Rhin; inside (Case B) `H = p >= 2` with `(u0, u1, u2) = (0, -p, q)` and the
   bracket `(8/5)^133 * ln2_hi^10 < 360^10` closes.
3. **CF-control form.** The continued-fraction denominators of `L3` satisfy
   `q_(k+1) < 360 * q_k^(133/10)` for all `k >= 0`, obtained from the measure
   and `|L3 - p_k/q_k| < 1/(q_k q_(k+1))`; the statement calls this an
   "equivalent consumption interface".
4. **Consumption clause (conditional).** Under the u=1 depth-reduction
   formula, kill fires when
   `log2 X_f > (133/10) log2 O + log2 360 + log2(N + 2) + 53/100`; at
   `N = O = 10^6` the right side lies in `(294.03, 294.05)`, so any
   `X_f >= 2^295` kills. The statement says this line is stated for the G1
   u=1 lane, whose provenance rides with the reduction, not with this claim,
   and that no Collatz map is consumed.

## Attacks run

Each attack is named with its outcome.

- **A1. Source transcription against the primary (p. 160).** Read the held
  PDF's printed p. 160. It states: "Proposition. Soient u0, u1, u2 trois
  entiers tels que H = max(|u1|,|u2|) >= 2. Alors la forme
  Λ = u0 + u1 log 2 + u2 log 3 vérifie (7) |Λ| >= H^{-13,3}. De plus pour
  H >= H0 (H0 effectivement calculable) (8) |Λ| >= H^{-7,616}." No
  multiplicative constant, no threshold on (7), `u0` unrestricted by `H`,
  height over `(u1, u2)`. The logarithm is natural: p. 159 of the same text
  computes `μ(log 2) = 4,622...` (Apéry's value for ln 2) from integrals of
  `H_n(d - dzt) / (d^n (1 - zt)^{n+1})`, which produce `log(1 - z)` in the
  natural sense. **Outcome: transcription exact; the proof uses exactly
  exponent 13.3 and constant 1 from (7) and never uses (8).**
- **A2. Transcription against the pinned Wu page image.** The PNG at
  `evidence/assets/wu2000_p82_prop_III_1_1.png` reads word for word as quoted
  in `sources_and_sharpening.md` item 1 ("Soient u0, u1, u2 trois entiers
  tels que H = max(|u1|, |u2|) >= 2 ... |Λ| >= H^{-13,3}. De plus, pour
  H > H0 (H0 effectivement calculable) |Λ| >= H^{-7,616}"), with the six
  polynomials `x-2, x-3, x-4, 5x-12, 17x^2-102x+144, 19x^2-108x+144` and
  exponents `0,552418, 0,704324, 0,447582, 0,109072, 0,038934, 0,054368`
  as listed. I checked the two rescaling identities by hand:
  `17(3z)^2 - 102(3z) + 144 = 9(17z^2 - 34z + 16)` and
  `19(3z)^2 - 108(3z) + 144 = 9(19z^2 - 36z + 16)`. **Outcome: exact.**
  (The primary prints `H >= H0` where Wu prints `H > H0`; immaterial, since
  `H0` is unspecified and (8) is not consumed.)
- **A3. Hidden-threshold / height-convention attack on the premise.** Tried
  the readings under which the derivation would break: (i) (7) valid only
  for `H >= H0`; (ii) height including `|u0|`; (iii) `log = log10`. (i) is
  refuted by the primary's own layout (the `H0` clause is attached to (8)
  only). (ii) is harmless anyway: with `u0 = 0`, `max(0, p, q) = p`. (iii)
  is refuted by A1's context. **Outcome: failed to break the premise as
  consumed.**
- **A4. Case B hypothesis seam, exhaustive for small q.** For `q >= 1` and
  `79/50 < p/q < 8/5`: `p > (79/50) q > q >= 1` gives `p >= 2` and
  `max(|-p|, |q|) = p`. Verified exhaustively for all `q <= 2000` and all
  `p` in `[-5, 2q + 5]` that every in-window pair has `p > q` and `p >= 2`
  (no violations), and that no integer lies in `(79/50, 8/5)` (so `q = 1` is
  Case A). **Outcome: seam holds.**
- **A5. Case A floors, re-derived exactly.** `2^79 < 3^50`, `3^5 < 2^8`,
  `3^2050 > 2^3249`, `3^205 < 2^327` all recomputed as exact integers (true);
  `3249/2050 - 79/50 = 10/2050 = 1/205` and `8/5 - 327/205 = 1/205` exact;
  numerically `L3 - 79/50 = 0.0049625... > 1/205 = 0.0048780...` and
  `8/5 - L3 = 0.0150374...`. `360 q^14.3 >= 360 > 205` for `q >= 1`.
  **Outcome: Case A closes strictly, never using Rhin.**
- **A6. Case B conversion chain and the kappa bracket, two-sided,
  independently.** `|L3 - p/q| = |q ln 3 - p ln 2| / (q ln 2)` (exact
  identity, `q ln 2 > 0`). From (7): `>= p^(-13.3) / (q ln 2)`. From
  `p < (8/5) q` and monotonicity of `x -> x^133` on positive reals:
  `p^(-13.3) > ((8/5) q)^(-13.3)`, giving
  `> 1 / ((8/5)^13.3 * ln 2 * q^14.3)`. Independently of the evidence's atanh
  brackets, I bracketed `ln 2` by the 36-digit rational
  `lo = 0.693147180559945309417232121458176568`, `hi = lo + 10^-36` (checked
  against a 120-digit `decimal` evaluation) and verified the two exact
  integer inequalities `2^399 * hi_num^10 < 360^10 * 5^133 * hi_den^10` and
  `2^399 * lo_num^10 > 359^10 * 5^133 * lo_den^10`; the 120-digit value of
  `(8/5)^13.3 * ln 2` is `359.4357168...`. **Outcome: kappa = 360 valid,
  359 invalid; strictness accounting correct (the `p < (8/5) q` step and the
  bracket are both strict).**
- **A7. Counterexample search for the measure.** Independent continued
  fraction of `L3` from a 120-digit decimal value:
  `[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1, 9, 2, 5, 7, 1, 1, 4, 8, ...]`,
  denominators `1, 1, 2, 5, 12, 41, 53, 306, 665, 15601, 31867, 79335,
  111202, 190537, 10590737, 10781274, ...` (agrees with the evidence's
  Gauss-map route, which uses no series). Over the first 28 convergents the
  minimum of `|L3 - p/q| / (1 / (360 q^14.3))` is `149.4` at `2/1`, and
  local exponents `-ln|L3 - p/q| / ln q` on convergents with `q >= 2` lie in
  `[2.01, 3.56]`. By the best-approximation property a violation at some
  `p/q` with `q_k <= q < q_(k+1)` needs `q_k + q_(k+1) >= 360 q^13.3`, i.e. a
  partial quotient `a_(k+1)` of order `360 q_k^12.3`; none exists in the
  certified range, and beyond it Rhin's (7) is the warrant. **Outcome: no
  counterexample; the finite search is base-case coverage only, as the
  proof presents it.**
- **A8. CF-control derivation and its "equivalence".** Forward:
  `1/(360 q_k^14.3) < |L3 - p_k/q_k| < 1/(q_k q_(k+1))` gives
  `q_(k+1) < 360 q_k^13.3`, valid for every `k >= 0` (including `k = 0`,
  `q_0 = q_1 = 1`). Verified exactly (`q_(k+1)^10 < 360^10 q_k^133`) on 27
  consecutive pairs. Reverse (control with constant 360 implies measure with
  constant 360): attempted via the sharp convergent lower bound
  `|L3 - p_k/q_k| > 1/(q_k (q_k + q_(k+1)))`; that needs
  `q_k + q_(k+1) <= 360 q_k^13.3`, which the control does not supply. The
  reverse holds only up to a constant factor (2 suffices), i.e. same
  exponent, not same constant. **Outcome: the asserted control holds; the
  word "equivalent" overstates the reverse direction (Finding 1).**
- **A9. Consumption arithmetic by a third route.** 120-digit decimal:
  `T = (133/10) log2(10^6) + log2 360 + log2 1000002 + 53/100 = 294.04328652...`;
  exact integer: `P = 10^7980 * 360^100 * 1000002^100 * 2^53` has
  `bit_length - 1 = 29404` and `2^29403 < P < 2^29405`; `log2 P = 100 T`
  because `100 * (133/10) * 6 = 7980`. `log2(1/ln 2) = 0.52876... < 0.53`.
  `295 > 294.05 > T`. **Outcome: arithmetic exact; the conclusion is
  conditional on the unstated formula (Finding 2).**
- **A10. Evidence program: rerun of the stated lines.** From the frozen
  checkout, with `PYTHONPATH` pointing at the frozen `tools` package:
  `python evidence/main.py --quick` -> exit 0, `ALL CHECKS PASS (11 checks)`,
  0.35 s user; `python evidence/main.py` -> exit 0, 11 checks, 2.10 s user.
  Both modes report 14 certified CF terms, as the docstring claims.
  Read the program line by line: the atanh tail bound
  `x^(2T+1) / ((2T+1)(1 - x^2))` is correct and strict; the four `ln`
  decompositions (`ln 2 = 2 atanh(1/3)`, `ln(3/2) = 2 atanh(1/5)`,
  `ln(5/4) = 2 atanh(1/9)`, `ln(1000002/10^6) = 2 atanh(1/1000001)`) are
  correct; the kappa comparison uses `8^133 = 2^399` correctly; the Gauss-map
  recursion matches `x -> 1/(x - floor x)` on monomials `2^a 3^b`; the
  10th-power `measure_check` uses a distance lower bound for `pass` and an
  upper bound for `violated`; `Checker.finish` returns 1 on any failure; no
  leg reads a cache. `cf_log2_3` raises if fewer than 12 terms certify and
  presents only certified terms after the exponent cap. **Outcome: the
  program checks what its docstring says; the Reproducibility notes hold.**
- **A11. Planted controls (scratch copies of `main.py`; the checkout was not
  touched).** Each variant run with `--quick`:
  - P1 `KAPPA = 359` and `360 -> 359` in the kappa leg: exit 1 (kappa leg
    fails).
  - P2 `MU10 = 20`: exit 1 (only the consistency leg `mu > 8.6155` fails;
    the convergent and battery legs still pass, since `1/(360 q^2)` is not
    violated by any certified convergent).
  - P3 window comparison `3^2050 > 2^3250`: exit 1 (window leg fails).
  - P4 threshold interval shifted to `(294.05, 294.07)` in both routes:
    exit 1 (threshold leg fails).
  - P5 `KAPPA = 359` in the measure legs only (kappa leg left at 360): exit
    0, all 11 pass.
  - P6 `MU10 = 130` (mu = 13.0, below anything Rhin warrants): exit 0, all
    11 pass.
  **Outcome: the derivation legs (window, kappa, threshold) have failing
  inputs at the claimed constants; the measure legs (checks 6, 7, 9b) do
  not, and the harness cannot see the source theorem (Finding 3).**

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** The statement quantifies
  over all `p`, all `q >= 1`; Cases A and B partition all pairs; no density
  language anywhere.
- Induction presupposing termination: **not applicable** (no induction).
- Probabilistic or averaging heuristics as proofs: **not applicable.**
- Circular use of an equivalent statement: **not present.** Rhin's (7) is an
  external theorem on linear forms in `1, ln 2, ln 3`; the "equivalent"
  CF-control form is derived from the measure, not used to prove it.
- Exceptional sets dropped: **not present.** `p <= 0`, `q = 1`, the window
  boundary rationals and both sides of `L3` are each handled explicitly.
- Finite verification cited as more than base-case coverage: **pass, with
  a reading note (Finding 3).** The evidence's convergent, semiconvergent and
  battery legs are finite; the proof does not cite them as the warrant for
  infinitely many `q` -- Rhin's (7) is. The phrase "machine-certified end to
  end" (desc) is true of the derivation arithmetic, not of the source
  theorem, which the proof says is "consumed as published, not re-derived".
- Convergence of a relaxed or averaged system: **not applicable.**

Named patterns:

- Model-class transport instead of entailment: **not applicable.**
- Uniformity over an infinite family from finitely many instances: **pass.**
  `mu = 14.3` and `kappa = 360` are derived analytically from (7) and the
  window; they depend on no family parameter and on no sampled instance.
- Extremal claims audited in the claim's own units: **pass.** The only
  extremal-flavored sentence is the proof's "kappa = 360 ... carries no
  hidden slack", i.e. `(8/5)^13.3 ln 2 in (359, 360)`; I recomputed it in the
  claim's own exact 10th-power units (A6) and by 120-digit decimal
  (`359.4357...`). The statement itself asserts no sharpness of the measure.
- Consequence sentences are claim surfaces: **attacked separately.** (i) The
  CF-control consequence holds (A8; wording note Finding 1). (ii) The kill
  consequence `X_f >= 2^295` holds as arithmetic under its named hypothesis
  (A9; Finding 2).
- Carry hypotheses actually used: **pass.** The `H >= 2` hypothesis is
  carried and verified at every in-window pair (A4). The depth-reduction
  formula is named as a hypothesis in the statement ("under the u=1
  depth-reduction formula").
- A composition inherits its unproved premises: **pass with disclosure.**
  The proof consumes Rhin (7) as published and says so in the statement, the
  proof and the library card (read status "claims checked; proof not
  verified"). The consumption clause consumes an unstated formula and says
  so. Neither conditional is presented as unconditional in the statement
  field (the desc line drops the qualifier -- Finding 2).
- Reproducibility notes are claims: **pass.** "~0.3 s quick / ~2 s full",
  "exactly 14 continued-fraction terms" in both modes, "11 checks", exit 0:
  all reproduced from committed bytes (A10).
- Verifier quotations are claims: **finding filed (Finding 5).** The
  evidence docstring and `evidence/_index.md` say the claim "has survived"
  two independent harness designs including "a fresh-context verifier's";
  no frozen report of that pass exists in the repository to check against.
  The card does not derive standing from it.
- Verdict words spelled in full: **pass**; this report writes
  refutation-failed in full.
- Certified-bracket functions fail loudly: **pass.** `cf_log2_3` raises
  below 12 certified terms and never presents an uncertified term;
  `log2_enclosure` raises on ladder exhaustion; `atanh_bracket` has a
  closed-form tail, no cap.
- A harness leg with no failing input is decoration: **partially applies
  (Finding 3).** Legs 6, 7 and 9b pass for any `(mu, kappa)` near the claimed
  constants (P5, P6). Legs 1, 3 and 10 fail on P3, P1 and P4 respectively;
  the negative-control leg 8 fails only at fake constants far from the claim.
- A gate that reads caches: **pass.** Every leg recomputes from integers and
  Fractions; nothing is parsed from a prior run.

Collatz-specific:

- 2-adic conjugacy misuse: **not applicable.** No 2-adic dynamics; the claim
  is pure Diophantine approximation of `log2 3`.

Neighboring disciplines: no statistical inference is made (no
correlated-sample question); coverage of each computational check is
matched to what the proof claims for it (A10, Finding 3).

## (c) Weakest steps, re-derived

1. **The Case B hypothesis `H = p >= 2` with `u0 = 0`.** In-window means
   `79q/50 < p < 8q/5`. Since `79/50 > 1`, `p > q >= 1`, so `p >= 2` and
   `p > q` gives `max(|-p|, |q|) = p`. The Proposition's height ranges over
   `u1, u2` only and `u0` is any integer (primary p. 160: "Soient u0, u1, u2
   trois entiers tels que H = max(|u1|,|u2|) >= 2"), so `(0, -p, q)` is an
   admissible triple and `|q ln 3 - p ln 2| >= p^(-13.3)`. Exhaustive check
   of the seam for `q <= 2000` found no exception (A4).
2. **The kappa step.** `p < (8/5) q` and `x -> x^133` increasing on
   `(0, inf)` give `p^133 < ((8/5) q)^133`, hence `p^(-13.3) > ((8/5)q)^(-13.3)`
   (10th roots preserve order). Then `|L3 - p/q| > 1/((8/5)^13.3 ln 2 q^14.3)`
   and `(8/5)^13.3 ln 2 < 360` iff `2^399 ln2_hi^10 < 360^10 5^133` for any
   rational `ln2_hi > ln 2`, which I verified with my own 36-digit bracket
   (A6). The value is `359.4357...`, so `360` is the least integer that
   works and the bracket has no slack to hide an error.
3. **The CF-control form for all `k >= 0`.** For an irrational `x` with
   convergents `p_k/q_k`, `|x - p_k/q_k| < 1/(q_k q_(k+1))` for every
   `k >= 0`. With the measure, `q_k q_(k+1) < 360 q_k^14.3`, so
   `q_(k+1) < 360 q_k^13.3`. At `k = 0`, `q_0 = q_1 = 1` and `1 < 360`. The
   evidence's exact 10th-power check on 13 pairs and mine on 27 pairs agree.

## (d) Strongest attack

The strongest attack was on the imported premise, since it is the only
non-elementary step and the only one the evidence cannot test: I tried to
find that Rhin's inequality (7) carries a hidden height threshold, a
different height convention, a multiplicative constant, or a non-natural
logarithm, any one of which would break Case B for small `p` (in particular
the `q0 = 1` clause, which rests on `H = p >= 2` being the only hypothesis).
Reading the primary's p. 160 directly (A1) shows (7) with hypothesis
`H = max(|u1|,|u2|) >= 2` and no other condition, the `H0` clause attached
only to (8), and the natural-log convention fixed by the neighboring
computations (p. 159, `μ(log 2) = 4,622...`). The pinned Wu page (A2) and
the library card agree. The attack failed: the proof uses exactly the
exponent `13.3` and constant `1` that (7) states, and nothing from (8).

The second strongest attack was a counterexample search (A7): by the
best-approximation property, a violation of the measure requires a partial
quotient of `L3` of order `360 q_k^12.3`; all certified partial quotients
through `q_13 = 190537` are at most `55`, and the minimum slack ratio over
28 convergents is `149.4` (at `2/1`). It failed; beyond the certified range
only Rhin's (7) forbids such a quotient, which is exactly what the proof
says.

## (e) Dependencies

- `depends_on: []` on the card. I derived the consumed rows from the frozen
  bytes: the statement field and the proof contain no claim citation. The
  token `L3` appears throughout as the notation for the real number
  `log2(3)` (defined in the proof's notation line and the statement's first
  sentence), not as a citation of claim L3 (Finding 6). No ledger row is
  consumed, so no premise standing is read; there is no tier-0 load-bearing
  citation.
- Subject's own row at `a9fa24a6a` in `collatz/standing.md`:
  `| L328 | rhin87 effective measure | g1_tower | proved | 0 |  |` (tier 0,
  no Lean declaration).
- External premise: Rhin 1987, Proposition, inequality (7), consumed as
  published. Its library card records read status "claims checked; proof not
  verified"; the primary p. 160 further notes that the proof of (7) uses
  computed best simultaneous approximations of `ln 2`, `ln 3` for
  `q <= 7,32 * 10^12` (Dubois-Toffin, Macsyma). This is an explicit
  published-theorem hypothesis, not a corpus claim; the audit warrants the
  derivation from it, and the statement and proof expose this qualification.
- Conditional clause: the u=1 depth-reduction formula (with its `53/100`
  constant) is an explicit hypothesis of the consumption sentence, stated as
  such, not certified here (Finding 2).

## Findings

1. **"Equivalent consumption interface" overstates the reverse direction.**
   Severity: low. Load-bearing: no. The statement labels the CF-control form
   "equivalent", and the desc says "equivalently". The forward implication
   (measure -> `q_(k+1) < 360 q_k^13.3`) is proved. The reverse with the same
   constant is not proved and does not follow: the sharp convergent bound
   `|L3 - p_k/q_k| > 1/(q_k(q_k + q_(k+1)))` needs `q_k + q_(k+1) <= 360 q_k^13.3`,
   which the control does not give; only same-exponent equivalence (constant
   720, or 360 with a factor 2) follows. The proof's parenthetical already
   concedes "same exponent up to the standard convergent sandwich". Suggested
   repair: "equivalent up to the constant" or "consequence form".
2. **The kill consequence is conditional on an unstated, unlocated
   formula.** Severity: low. Load-bearing: no (for the measure). The
   statement's clause "under the u=1 depth-reduction formula, kill at ..."
   names its hypothesis but the frozen subject neither states the formula's
   derivation nor cites it by claim id; the `53/100` constant is "consumed as
   printed" from an unnamed source. The desc line ("the G1 u=1 / door G2'-Z
   kill fires at X_f >= 2^295") drops the qualifier. What is certified is the
   arithmetic `T in (294.03, 294.05)` and `0.53 > log2(1/ln 2)`, both of
   which I confirmed. Suggested repair: keep the qualifier in the desc, and
   cite the formula's home when one exists.
3. **The measure legs of the evidence have no failing input at the claimed
   constants.** Severity: informational. Load-bearing: no. Planted variants
   with `(mu, kappa) = (14.3, 359)` in the measure legs and `(13.0, 360)`
   pass all 11 checks (P5, P6). The legs that bind to the specific constants
   are the window, the two-sided kappa bracket and the threshold, which fail
   on P1, P3 and P4. The evidence therefore certifies the derivation
   arithmetic and finite base-case coverage; the statement's content for
   infinitely many `q` rests on Rhin (7) alone, exactly as the proof states.
   The desc's "machine-certified end to end" should be read as the
   derivation, not the theorem; the card's How-to-verify text already says
   the transcendence input is consumed as published.
4. **The consistency leg's rationale is a plausibility guard, not a
   necessity.** Severity: informational. Load-bearing: no. The docstring's
   "an effective measure must be no stronger than the best asymptotic
   record" is not a theorem: a valid effective exponent may lie below any
   *proved* record (the true exponent is expected to be 2). The check is a
   sound guard against claiming a new record by accident, and it is the leg
   that caught P2; only its wording is off.
5. **Verifier characterization without a retained ruling.** Severity: low.
   Load-bearing: no. `evidence/main.py` and `evidence/_index.md` state that
   the claim "has survived" a fresh-context verifier's harness design. No
   report, grade or record of that pass exists in the repository, so the
   sentence cannot be checked against a frozen ruling as the checklist
   requires. The card derives no standing from it (tier 0 is asserted). The
   harness-provenance fact (which legs came from where) is fine to keep; the
   survival claim should be dropped or moved to a filed record.
6. **Notation collides with a claim id.** Severity: informational.
   Load-bearing: no. `L3` denotes `log2(3)` in the statement and proof while
   `L3` is also a claim id in this corpus (named on the law page). A
   mechanical derivation of consumed rows from the frozen bytes would
   surface a false citation; a reader may misread the statement's first
   sentence. Suggested repair: write `lambda` or `log2 3` in the statement
   field.
7. **Primary vs. restatement, one glyph.** Severity: informational.
   Load-bearing: no. The primary p. 160 prints the companion (8) for
   `H >= H0`; Wu's Proposition III-1.1 prints `H > H0`, and the sources page
   quotes Wu. Nothing consumed depends on it since `H0` is unspecified and
   (8) is unused.

## Verdict

**refutation-failed.** The frozen statement's measure clause follows from
Rhin's inequality (7) by an exact chain whose every step I re-derived (A4-A6)
and whose two machine-certified constants I recomputed by an independent
route (A6, A9); the transcription of (7) matches the primary and the pinned
restatement exactly, and the proof uses no more than (7) states (A1-A3). No
counterexample exists in the certified range and none can exist beyond it
if (7) holds (A7). The CF-control clause follows (A8). The consumption clause
is correct as conditional arithmetic (A9). The evidence program checks what
it says and fails on planted errors in every derivation leg (A10, A11). The
seven findings are wording, disclosure and harness-coverage notes; none
defeats a load-bearing step or the statement.

## Limitations

- Rhin's inequality (7) is consumed as published. I did not verify its
  Pade-approximant proof or the cited Dubois-Toffin computation for
  `q <= 7,32 * 10^12`; the library card's read status is "claims checked;
  proof not verified". If (7) were false, the measure clause would be
  unsupported for `q` beyond the certified range (about `q < 10^7`), though
  no counterexample is known.
- The depth-reduction formula behind the consumption clause is outside the
  frozen subject and outside my read set; I certified only its arithmetic.
- My independent numerics used Python `decimal` at 120 digits as a
  cross-check; the load-bearing inequalities were also verified as exact
  integer comparisons (window powers, kappa bracket with my own rational
  `ln 2` bracket, CF control on 27 pairs, `P` bit length). The scratch
  script is quoted below rather than filed under `evidence/verify/`; the
  integrator may retain it there if desired.
- The isolation deviations in the Independence section stand for the grader
  to resolve.

## Independent check code

Rerun: save as `indep_check.py` and run `python3 indep_check.py` (standard
library only; ~2 s). Expected printed values are given in A5-A9.

```python
from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec = 120
ln2 = Decimal(2).ln(); ln3 = Decimal(3).ln(); L3 = ln3 / ln2
assert 2**79 < 3**50 and 3**5 < 2**8 and 3**2050 > 2**3249 and 3**205 < 2**327
assert Fraction(3249,2050)-Fraction(79,50) == Fraction(1,205) == Fraction(8,5)-Fraction(327,205)
print("(8/5)^13.3 ln2 =", (Decimal(8)/5) ** (Decimal(133)/10) * ln2)
lo = Fraction(693147180559945309417232121458176568, 10**36); hi = lo + Fraction(1, 10**36)
assert Decimal(lo.numerator)/lo.denominator < ln2 < Decimal(hi.numerator)/hi.denominator
assert 2**399 * hi.numerator**10 < 360**10 * 5**133 * hi.denominator**10   # kappa = 360 valid
assert 2**399 * lo.numerator**10 > 359**10 * 5**133 * lo.denominator**10   # kappa = 359 invalid
x = L3; cf = []
for _ in range(30):
    a = int(x); cf.append(a); x = 1/(x - a)
P, Q = [0,1], [1,0]
for a in cf:
    P.append(a*P[-1]+P[-2]); Q.append(a*Q[-1]+Q[-2])
conv = list(zip(P[2:], Q[2:]))
print("cf", cf, "\nq_k", [q for _, q in conv[:16]])
ratios = [abs(L3 - Decimal(p)/q) * 360 * Decimal(q) ** (Decimal(143)/10) for p, q in conv[:28]]
print("min slack ratio over convergents", min(ratios))
assert all(q2**10 < 360**10 * q1**133 for (_, q1), (_, q2) in zip(conv, conv[1:28]))
T = Decimal(133)/10 * (Decimal(10)**6).ln()/ln2 + Decimal(360).ln()/ln2 + Decimal(1000002).ln()/ln2 + Decimal(53)/100
prod = 10**7980 * 360**100 * 1000002**100 * 2**53
print("T =", T, " floor(100T) =", prod.bit_length()-1, " log2(1/ln2) =", -(ln2.ln())/ln2)
assert 2**29403 < prod < 2**29405 and prod.bit_length()-1 == 29404
bad = [(p,q) for q in range(1, 2001) for p in range(-5, 2*q+5)
       if Fraction(79,50) < Fraction(p,q) < Fraction(8,5) and not (p > q and p >= 2)]
assert bad == [] and not any(Fraction(79,50) < p < Fraction(8,5) for p in range(-3, 5))
print("all independent checks pass")
```

Planted-control variants (A11) were `sed` edits of a scratch copy of
`evidence/main.py`: `KAPPA = 359` (+ `360 -> 359` in `check_kappa`);
`MU10 = 20`; `3 ** 2050 > 2 ** 3249` -> `2 ** 3250`; the threshold interval
and bit-length pin shifted by `+2`; `KAPPA = 359` alone; `MU10 = 130`. Exit
codes: 1, 1, 1, 1, 0, 0.
