---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/report
title: "Independent review of L26 (schema v1 reduction) — refutation charge"
desc: |
  Refutation-charge whole-claim review of L26 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): seventeen attacks including
  re-derivation of (B1)/(B2), the (C2) reading, the two-way (C4)
  threshold, the discretized descent with its stall guard and the L24 and
  L25 instantiations, a search for a real certificate (none exists:
  (C1)+(C2) are jointly unsatisfiable), the evidence rerun and seven
  planted controls; five findings, none load-bearing; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-09-18T13:40:00Z
---

# Independent review of L26 (schema v1 reduction) — refutation charge

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1.
- **Charge:** refutation-charge whole-claim review of L26's statement field
  and proof, with the author evidence.
- **Frozen subject:** the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date, clean).
- **Extraction folder read:** the frozen extraction of L26 as of
  2026-09-18 (a scratch folder outside the repository, not filed),
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L24_statement.md`,
  `premises/L25_statement.md`, `standing_rows.md`.
- **Repository-relative paths the extraction names** (wiki root `collatz/`):
  - statement field of `theory/spine_potential/L26_schema_v1_reduction/_index.md`
    (as `statement.md` describes it: status proved, tier 0,
    depends_on ['L24', 'L25']; no separate Conventions paragraph — the
    statement field carries its own convention `[map: Syr -> C]`);
  - `theory/spine_potential/L26_schema_v1_reduction/_proof.md`;
  - `theory/spine_potential/L26_schema_v1_reduction/evidence/_index.md` and
    `evidence/main.py`;
  - statement fields of `theory/spine_potential/L24_windowed_descent_schema/_index.md`
    and `theory/spine_potential/L25_reaching_one_equivalence/_index.md`;
  - rows L24, L25, L26 of `collatz/standing.md` as of 2026-09-18.
- **Law pages read (read-only worktree):** `wiki/verification.md` (whole)
  and `wiki/anatomy.md` section "Tiers".
- **`tools/`:** not read. `evidence/main.py` imports only `sys` and
  `fractions.Fraction` (lines 38–39); nothing from `tools` is imported, so
  no definition there bears on the evidence.
- **Not read:** the L26 card outside its statement field (Standing, Status,
  History, Roadmap, front matter), any other card (including L27, whose
  statement I do not have), any research page, any `evidence/verify/`
  folder, any review or grade, the live ledger `collatz/lemmas.md`. No
  tree search was performed.
- **Exact claim scope and convention:** the whole statement field of L26:
  the definition of a schema-v1 certificate (gauge depth tau, gamma table on
  odd residues mod 2^tau, rational margin 0 < q < 1, classes (r_c, d_c)
  with window lengths L_c) with conditions (C1)–(C5), and the conclusion
  "if a schema-v1 certificate exists, then for every n >= 1 the C-orbit of
  n reaches 1", convention `[map: Syr -> C]`.
- **Reviewer code and rerun:** `independent_checks.py` beside this report
  (`python3 independent_checks.py`; prints `independent checks: PASS`,
  exit 0; standard library only, exact arithmetic, seeded) and
  `planted_controls.sh` beside this report (`sh planted_controls.sh`;
  mutates copies of `main.py` in a scratch folder, never the extraction;
  the mutated copies are filed under `planted/` beside this report as
  unified diffs against the frozen file). Note: the
  `window_boundary` mutation hangs by design of the defect it plants; run
  it under a timeout.

## (a) Restatement

Fix the Syracuse map Syr(n) = (3n+1)/2^{v(n)} on odd n >= 1, with
v(n) = v2(3n+1) (L25's convention). A *schema-v1 certificate* is the data
(tau, gamma, q, {(r_c, d_c, L_c)}) where tau >= 0 is an integer; gamma
assigns a positive rational to each odd residue mod 2^tau (the constant 1
when tau = 0); q is rational with 0 < q < 1; and finitely many classes
(r_c, d_c), each the set of odd integers congruent to the odd residue r_c
modulo 2^{d_c}, carry integers L_c >= 1; subject to:

- (C1) the classes are pairwise disjoint and their union is all odd
  integers;
- (C2) for each c the first L_c valuations v(n), v(Syr n), ...,
  v(Syr^{L_c - 1} n) take the same values v_1, ..., v_{L_c} for every n in
  the class, and s_c := v_1 + ... + v_{L_c} <= d_c - 1;
- (C3) d_c >= tau and d_c - s_c >= tau;
- (C4) with g_start(c) = gamma(r_c mod 2^tau), g_end(c) = gamma of the
  common residue Syr^{L_c}(n) mod 2^tau, and rho_c the offset in
  Syr^{L_c}(n) = (3^{L_c} n + rho_c)/2^{s_c} (taken from the proof's (B2);
  see Finding 2), the number K_c = q g_start(c) 2^{s_c} - 3^{L_c} g_end(c)
  is strictly positive, and N_c := max(1, ceil(rho_c g_end(c)/K_c));
- (C5) with gmax, gmin the largest and smallest gamma values and
  N** := max(max_c N_c, floor(gmax/gmin) + 1), every odd n with
  1 < n < N** has some k >= 0 with Syr^k(n) = 1 (established by a finite
  computation shipped with the certificate).

Claim: **if** such a certificate exists, **then** for every integer
n >= 1 the C-orbit of n (C(n) = n/2 for even n, 3n+1 for odd n) contains
1. The claim is a conditional; the existence of a certificate is a
hypothesis, not asserted.

## Attacks run

| # | Attack | Outcome |
|---|--------|---------|
| A1 | Re-derive (B1): for odd r, d >= 1, v := v2(3r+1) < d implies v(n) = v for all n = r + 2^d s (s >= 0) and Syr(n) ≡ (3r+1)/2^v mod 2^{d-v}, with (3r+1)/2^v odd and d - v >= 1. | Holds. 3n+1 = (3r+1) + 3·2^d s, second term has valuation >= d > v (or is 0). Divide by 2^v. |
| A2 | Re-derive (B2) by induction; check the Horner form rho_{k+1} = 3 rho_k + 2^{s_k} equals the closed sum; verify Syr^L(n) = (3^L n + rho)/2^s exactly (value and divisibility) for 400 random n up to 200 bits, L <= 40, and at n = 1 (where rho = 4^L - 3^L). | Holds (check A). |
| A3 | Statement/proof mismatch in (C2): the statement says "class-determined" (constant on the class); the proof says "iterating (B1) determines L_c blocks". Prove equivalence. | Equivalent. If v2(3r+1) >= d then r and r + 2^d have different first valuations (one exactly d, the other > d), so constancy forces v2(3r+1) < d; then (B1) applies and the image of the class under Syr is {r' + 2^{d-v}·3s}, on which the same argument with the odd multiplier 3 repeats. Sampled confirmation d <= 9, L <= 6 (check B). |
| A4 | (C2)'s bound s_c <= d_c - 1 is implied by determination (Remark 4). | Holds: each determined block needs v_i < d_c - s_{i-1}, so s_{L_c} < d_c. Redundant in the statement, harmless. |
| A5 | (C3) legibility of the end residue: Syr^{L_c}(n) mod 2^tau constant on the class. | Holds: by iterated (B1) the window lands in class (end residue, d_c - s_c) and d_c - s_c >= tau. Evidence line 121 computes the end residue as Syr^{L_c}(r_c) mod 2^tau, valid since r_c is a class member with the determined valuations. |
| A6 | (C4) equivalence in both directions by cross-multiplication; N_c formula. | Holds: multiply Syr^{L_c}(n) g_end <= q n g_start by 2^{s_c} > 0 and substitute (B2): n K_c >= rho_c g_end. With K_c > 0 this is n >= rho_c g_end/K_c, and for integer n that is n >= ceil(·). Since rho_c >= 3^{L_c - 1} >= 1 and g_end > 0 the ceiling is >= 1, so `max(1, ·)` is redundant. Brute-force scan of class members by direct iteration (a different route from the formula) agrees with the formula on 597 random passing combos, 65 of them with members strictly below N_c (check D). |
| A7 | Discretization: Psi(n) = least t >= 0 with Phi(n) <= gmax q^{-t} exists; descent transfer needs Psi(n) >= 1; positivity from n > gmax/gmin. | Holds: Phi(m) <= q Phi(n) <= gmax q^{-(t-1)} gives Psi(m) <= t - 1 when t >= 1. Without t >= 1 the wedge Psi(m) = Psi(n) = 0 is real (exhibited 6 times on random data, check E). n >= floor(gmax/gmin) + 1 > gmax/gmin gives Phi(n) >= n gmin > gmax, so Psi(n) >= 1. For tau = 0 this is N** >= 2 and any odd n >= 3 has Phi(n) = n > 1. |
| A8 | L24 instantiation: S = odd Z_{>=1}, F = Syr (maps S to S), t = 1, W = N, potential Psi on odd n >= 3, m(n) as given; does every odd n >= 3 fall in case (a) or (b)? | Holds. n < N**: (C5) covers exactly 1 < n < N**, orbit reaches 1 at some k >= 1, m(n) = k gives (a). n >= N**: n >= 3, class c unique by (C1), m(n) = L_c >= 1; if 1 is among Syr(n), ..., Syr^{L_c}(n), (a); else n' = Syr^{L_c}(n) is odd, n' != 1 so n' >= 3, Phi(n') = n' g_end <= q n g_start = q Phi(n) by (C3)+(C4) since n >= N** >= N_c, and Psi(n) >= 1 since n >= N** > gmax/gmin, so Psi(n') < Psi(n), (b). L24 uses nothing beyond its statement; the conclusion is exactly "every odd start reaches 1 under Syr". |
| A9 | L25 passage to C-orbits for every n >= 1 (including even n). | Holds: the certificate-transfer corollary of L25 is quoted with the same (S, F, t) = (odd Z_{>=1}, Syr, 1) and the same hypothesis of L24; nothing beyond L25's statement is used. |
| A10 | Edge cases: tau = 0 (gamma constant 1, gmax = gmin = 1, N** >= 2); d_c = 0 (excluded by (C2) since v2(3r+1) >= 1 > 0 for odd r, and s_c <= -1 is impossible); empty class list (impossible under (C1)); N** = 2 (no base cases, all odd n >= 3 in the descent branch); the class member n = 1 (Phi undefined there; n = 1 is the target t and never enters L24's hypothesis). | No defect. |
| A11 | Circularity: do L24 or L25 consume L26? | From the frozen statement fields, neither mentions L26, certificates, or schema v1; L25's corollary refers only to L24. No circularity visible in my read set (proof pages of L24/L25 not supplied; see Limitations). |
| A12 | L27 mentions (proof lines 133, 156). | Pointer only: Remark 2 cites L27 as the later result that the schema is empty; Remark 4 cites L27 as a consumer of the (C2) bound's form. Neither is used in the proof of L26; correctly absent from depends_on. |
| A13 | Search for a certificate satisfying (C1)+(C2) to test the whole pipeline on a real instance. | **None exists** for any finite partition (Finding 1). Verified two ways: the bad residue -3^{-1} mod 2^d has an undetermined first block for every d <= 24, and all 459,041 dyadic partitions of the odd integers with d_max <= 6 contain an undetermined class (check C). |
| A14 | Evidence rerun verbatim: `python3 main.py --quick` and `python3 main.py` in the extraction's `evidence/`. | Both print `L26 evidence: PASS`, exit 0 (Python 3.13.12). Quick: 34 threshold combos, 3 mutations bitten; full: 225 combos, 3 mutations bitten. Standard library only. |
| A15 | Planted controls on copies of `main.py` (7 mutations). | Caught with exit 1: rho exponent off by one (B2 leg), stall-guard leg without +1, floor instead of ceil in N_c (exactness leg), dropping the (C3) endpoint check (exactness leg, class (17 mod 64, L=2)), sign error in K_c (exactness leg). Caught by hang: `v > d` in `class_window` (loops forever once depth reaches 0; exit 143 under kill). **Not caught:** dropping the +1 in `check_certificate`'s own `stall_guard` (line 174) — passes (Finding 3). |
| A16 | Remark 4's unshipped probe ("all classes with d_c <= 10 over three maps ... max slack 0"). | Reproduced under the reading max_c (s_c - (d_c - 1)) = 0: true for 3n+1, 3n-1, 5n+1, d <= 10, with the bound attained by 511 of the 1013 classes having a determined block per map. Under the reading "every class has slack 0" it is false: class (3 mod 8) has greedy window [1], s = 1, d - 1 = 2 (Finding 4). |
| A17 | Checklist sweep (see (b)). | No canonical failure mode present. |

## Findings

1. **The antecedent of L26 is unsatisfiable: (C1) and (C2) cannot hold
   together, so no schema-v1 certificate exists and L26 is vacuously
   true.** Severity: medium as a disclosure matter; **not load-bearing**
   for the verdict (the implication is correctly proved; a conditional
   with a false antecedent is true, and the statement exposes the
   conditional shape). Proof: let d_max = max_c d_c and let r* be the
   odd residue in [1, 2^{d_max}) with 3r* + 1 ≡ 0 mod 2^{d_max}
   (r* ≡ -3^{-1}; it is odd because 3r* is odd). By (C1) r* lies in some
   class (r_c, d_c), so 3r_c + 1 ≡ 3r* + 1 ≡ 0 mod 2^{d_c}, i.e.
   w := v2(3r_c + 1) >= d_c. The members r_c and r_c + 2^{d_c} have
   different first valuations: if w = d_c then v(r_c + 2^{d_c}) > d_c = v(r_c);
   if w > d_c then v(r_c + 2^{d_c}) = d_c < w. So the first block valuation
   of class c is not class-determined, contradicting (C2) with L_c >= 1.
   The argument uses only that 3 and 1 are odd, so it applies verbatim to
   the maps 3n-1 and 5n+1 used by the evidence. Consequences the
   grader/integrator should weigh (outside my subject, so I only flag
   them): the proof's Remark 2 attributes emptiness to "its own potential
   class" via L27 and (C1)–(C4), when (C1)+(C2) alone force it with no
   reference to gamma, q, or thresholds; and the card's value as stated in
   Remark 2 is as a template only. Witness: check C in
   `independent_checks.py`.

2. **`rho_c` is used in the statement field's (C4) threshold
   N_c = max(1, ceil(rho_c g_end(c)/K_c)) but is defined nowhere in the
   statement field.** Severity: low; not load-bearing. The definition is
   supplied only by the proof's (B2) (rho_c = sum_{i=1}^{L_c} 3^{L_c - i}
   2^{s_{i-1}}, equivalently Syr^{L_c}(n) = (3^{L_c} n + rho_c)/2^{s_c})
   and implemented identically by `affine_data` (main.py lines 81–89). A
   reader of the statement field alone cannot compute N_c, hence N**,
   hence the (C5) range. Since the proof page is part of the frozen
   subject and fixes the only sensible meaning, the claim is
   well-defined as reviewed; the statement should name rho_c inline.

3. **The evidence never exercises `check_certificate`'s accepted path
   (main.py lines 164–175), where N** is assembled.** Severity: low; not
   load-bearing (the prose proof is the authority, the N** algebra is
   tested separately in the stall-guard leg and in my check E). Planted
   mutation dropping the `+ 1` on line 174 passes the whole harness. Every
   call in `check_checker` is a rejection; the docstring's "accepts a
   partial good class" refers to `check_class` only. By Finding 1 this
   path is unreachable for any certificate on any of the three maps, so
   Remark 1's "reports N** for (C5), stall guard included" describes
   code that is both untested and dead.

4. **Remark 4's probe is not shipped and its summary is ambiguous.**
   Severity: low; not load-bearing. `main.py` contains no slack probe, so
   "an exhaustive probe of all classes with d_c <= 10 over the three
   maps ... finds the implication tight: max slack 0" is a reproducibility
   claim without a rerun path in the evidence. Reproduced by me (attack
   A16): true under the reading max_c (s_c - (d_c - 1)) = 0 (the bound is
   never exceeded and is attained), false under the reading "every class
   has zero slack" (class (3 mod 8): window [1], s = 1 < d - 1 = 2). The
   remark's mathematical content — the bound is implied by determination
   and cannot be tightened — is correct (attack A4).

5. **Minor documentation inaccuracies in `main.py`** (informational, not
   load-bearing): the docstring line "(--quick and default = full; ...)"
   reads as if both modes were full, whereas `full = "--quick" not in
   sys.argv` (line 380) makes `--quick` the reduced mode (4 lifts, n < 200,
   depth 4 versus 8, 600, 6). `class_window` has no depth guard and relies
   on the `v >= d` test to keep `d >= 1`; correct as written, and the
   planted `v > d` mutation manifests as a hang rather than a FAIL.

No finding refutes the statement or breaks a step of the proof.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **absent** — every obligation is a
  pointwise inequality over a full residue class, proved by algebra.
- Induction presupposing termination: **absent** — termination is the
  conclusion of L24's well-founded descent on N; nothing assumes it.
- Probabilistic or averaging heuristics: **absent**.
- Circular use of a statement equivalent to the claim: **absent** — the
  Collatz conclusion is never used; L24 and L25's statement fields do not
  consume L26 (attack A11).
- Exceptional sets dropped from density arguments: **absent** (no density
  argument).
- Finite verification cited as more than base-case coverage: **absent** —
  (C5) is used only for 1 < n < N** in case (a); all n >= N** are handled
  by the algebraic descent.
- Convergence of a relaxed or averaged system: **absent** — the objects
  are the integer Syr-orbits.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no
  axiom-system or certificate-class *extension* is classified). Related
  observation: the certificate class itself admits no model (Finding 1).
- Uniformity over an infinite family from finitely many instances:
  **absent** — (B1), (B2), (C4)'s equivalence and the descent are proved
  for all class members; the evidence's finite sweeps are cross-checks,
  not the warrant.
- Extremal claims audited in the claim's own units: **pass** — the
  "at no class member below the exact rational bound" sentence was checked
  in exact rationals by the evidence and by my brute-force scan (check D).
- Consequence sentences are claim surfaces: **checked** — Remark 4's
  tightness sentence (Finding 4, true under the natural reading); Remark
  2's emptiness sentence is a fortiori true (Finding 1), but its
  characterization of *L27's* content could not be checked (Limitations).
- Carry hypotheses actually used: **pass** — the proof uses exactly
  0 < q < 1, gamma > 0, finiteness of the class list (for the maxima in
  N**), and (C1)–(C5); all are in the statement.
- A composition inherits its unproved premises: **pass** — L24 and L25
  stand at tier 1 in the frozen standing rows; nothing consumed is owed.
- Reproducibility notes are claims: **pass with one gap** — the rerun line
  and "PASS"/exit 0 verified in both modes (A14); Remark 4's probe is not
  shipped (Finding 4); docstring mode wording (Finding 5).
- Verifier quotations are claims: **not in the reviewer's subject** (card
  standing text excluded).
- Verdict words spelled in full: **complied with** below.
- Certified-bracket functions fail loudly: **inapplicable** (exact
  arithmetic, no enclosures or caps); `class_window`'s lack of a depth cap
  noted in Finding 5.
- A harness leg with no failing input is decoration: **pass with one
  gap** — failing inputs exhibited for the B1, B2, checker, exactness and
  stall-guard legs by planted mutations (A15); the accepted-certificate
  path has no leg (Finding 3).
- A gate that reads caches: **absent** — `main.py` recomputes everything
  and reads no files.
- Collatz-specific, 2-adic conjugacy misuse: **absent** — (B1) is a
  congruence statement about integers and is applied only to integers;
  no shift-space fact is transported.

## (c) Weakest steps, re-derived

1. *Class determination gives a legible end residue* ((B1)+(C2)+(C3)).
   If v2(3r+1) = v < d then for n = r + 2^d s, 3n+1 = (3r+1) + 3·2^d s has
   valuation exactly v, so Syr(n) = (3r+1)/2^v + 3·2^{d-v} s lies in the
   class ((3r+1)/2^v, d - v) with d - v >= 1. Iterating L_c times lands the
   whole class in a class of depth d_c - s_c >= tau, so Syr^{L_c}(n) mod
   2^tau is constant. Conversely, constancy of the valuations on the class
   forces the (B1) predicate at each stage (attack A3), so the statement's
   wording and the proof's wording define the same certificates.
2. *The (C4) threshold is exact in both directions.* From (B2),
   Syr^{L_c}(n) g_end <= q n g_start ⟺ (3^{L_c} n + rho_c) g_end
   <= q n g_start 2^{s_c} ⟺ n K_c >= rho_c g_end ⟺ n >= rho_c g_end/K_c
   (K_c > 0) ⟺ n >= ceil(rho_c g_end/K_c) for integer n. Both directions
   are pure equivalences; the ceiling is >= 1 automatically.
3. *Strict descent of Psi above N**.* For n >= N** in class c, n >= N_c
   gives Phi(n') <= q Phi(n) with n' = Syr^{L_c}(n) (when n' != 1), and
   n > gmax/gmin gives Phi(n) > gmax so Psi(n) = t >= 1; then
   Phi(n') <= gmax q^{-(t-1)} gives Psi(n') <= t - 1. Without the second
   half, Psi(n) = Psi(n') = 0 is possible (check E), which is why N**
   carries floor(gmax/gmin) + 1; every n where that could happen has
   n <= gmax/gamma(n) <= gmax/gmin < N** and is a (C5) base case.

## (d) Strongest attack

The attack most likely to break the proof was to construct an actual
certificate satisfying (C1)+(C2) and drive it through the (C3)–(C5)
pipeline looking for an n >= N** in some class whose window neither passes
1 nor strictly lowers Psi. The construction step failed for a structural
reason: every finite dyadic partition of the odd integers contains the
class of the 2-adic point -1/3 at its own depth, and that class's first
valuation is not constant (Finding 1; exhaustive over d_max <= 6, and the
general argument is two lines). So the pipeline is never entered on a
real instance, and the claim holds vacuously. Independently of that, the
descent step was attacked at its boundary: the only way for Psi not to
drop strictly is Psi(n) = 0, i.e. Phi(n) <= gmax, which forces
n <= gmax/gmin < N**, and such n are covered by (C5) rather than by the
descent branch. No gap survives.

## (e) Dependencies

Dependency standing read from `standing_rows.md` as of 2026-09-18 (the
frozen extraction; I did not open the live ledger — see Limitations):

| Claim | Status | Tier | Role in L26's proof | Uses more than the statement? |
|-------|--------|------|---------------------|-------------------------------|
| L24 (windowed descent schema) | proved | 1 | **Load-bearing**: supplies "every Syr-orbit of an odd start reaches 1" from the case-(a)/(b) hypothesis with (S, F, t) = (odd Z_{>=1}, Syr, 1), W = N, potential Psi, m as defined. | No. The proof instantiates exactly the objects L24 names and verifies (a) or (b) for every n in S \ {t}. |
| L25 (reaching-one equivalence) | proved | 1 | **Load-bearing**: its certificate-transfer corollary carries the L24 conclusion on Syr to every C-orbit on Z_{>=1}. | No. The corollary is quoted with the same triple and hypothesis. |
| L27 (schema v1 impossibility) | not supplied | not supplied | **Pointer only** (Remarks 2 and 4). Not consumed by the proof; correctly absent from depends_on. | n/a |

Neither L24's nor L25's statement field mentions L26, so no circularity
is visible from the frozen bytes. Both cited premises stand at tier 1 with
status proved in the frozen rows; no `stale` mark appears in those rows.
No batch-internal citations.

## Verdict

**refutation-failed.** The statement is a conditional whose shape it
exposes; the proof of the implication is correct at every load-bearing
step (block algebra, class determination and legibility, the two-way
threshold equivalence, discretization with the stall guard, and the L24
and L25 instantiations), and the author evidence reruns green in both
modes. The findings above are disclosure and evidence-coverage matters:
the antecedent is unsatisfiable (Finding 1), so the theorem is true
vacuously and can never be activated; `rho_c` is undefined in the
statement field (Finding 2); one checker path is untested and, by Finding
1, unreachable (Finding 3); one remark's probe is unshipped and ambiguously
summarized (Finding 4). None refutes the frozen statement or breaks its
proof.

## Limitations

- I read only the extraction, `tools/` was not needed (no import), and the
  two law pages. I did not read the proofs or cards of L24 and L25, so
  "neither consumes L26" rests on their statement fields only.
- L27's statement and proof are outside my read set. I cannot check
  Remark 2's characterization of what L27 proves or how; Finding 1 shows
  the emptiness L27 is credited with follows from (C1)+(C2) alone, which
  bears on Remark 2's framing but not on L26's correctness.
- I did not open the live ledger. Dependency standing is reported from
  `standing_rows.md` as of 2026-09-18; the grader or integrator must
  confirm L24 and L25 still stand at tier 1 without a `stale` mark at
  filing.
- The card's own Standing, Status, History and Roadmap text and its tier
  field are outside the subject; whether the card presents the conclusion
  as anything other than conditional, and whether it discloses the
  emptiness of the certificate space, is for the grader/integrator.
- (C5) is a hypothesis of the certificate; since no certificate exists, no
  base-case computation was available or needed to check.
- Random components of my checks are seeded (20260918) and reproducible;
  they are cross-checks of algebraic facts I derived by hand, not the
  warrant for them.

## Independence

- Fresh-context session; reviewer identified by role and model only:
  fresh-context session, Claude Fable 5.1.
- Material allowed: the frozen extraction folder, `wiki/verification.md`,
  `wiki/anatomy.md` "Tiers", and `tools/` in the read-only worktree.
  Material actually read: the whole extraction folder and both law pages;
  `tools/` not read because nothing in the evidence imports it.
- No card, research page, `evidence/verify/` folder, review, grade or
  ledger was opened; no search of the tree was performed (the only
  repository commands were `git rev-parse HEAD`, `git status --short`,
  `wc`, `grep -n '^## '` on `wiki/anatomy.md`, and `sed`/`awk` prints of
  the two law pages).
- The frozen subject stayed unchanged: the worktree was the repository as
  it stood on 2026-09-18, with a clean status, and the extraction files
  are what I read.
- No messages received or sent; no delegation to other agents; no
  interactive commands. Nothing was written outside a scratch folder
  outside the repository and the reviewer's own output file.
- Evidence rerun and all reviewer code use only the Python standard
  library (Python 3.13.12) with exact integer and rational arithmetic.
