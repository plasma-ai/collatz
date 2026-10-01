---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle1/report
title: L594 whole-claim review (refutation charge)
desc: "First-cycle refutation-charge whole-claim review of L594 at revision bfff36c3 by a fresh-context session (Claude Fable 5.1): fifteen attacks on R-1, R-2 and the census clause, a direct-anchor recount and planted controls; verdict refutation-failed, with a disclosed over-read of the card body beyond the statement."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L594 whole-claim review (refutation charge)

***

Verdict: **refutation-failed**. Verdict words in full throughout; see the
Verdict section for the exact scope.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts are in
  the Independence section below; one exposure is disclosed there.
- Frozen subject revision: `bfff36c3` (full
  `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from a read-only
  worktree at that commit. The live
  checkout had the same HEAD at review
  time, so the frozen ledger and the live ledger coincide for the dependency
  reading below.
- Claim scope: the whole `statement:` field of
  `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` — part R-1
  (cofactor vacuity at g = 1, with the census sentence), part R-2
  (divergent-side self-termination, explicit conditional on L579(iv)), the
  consequence sentences pinned to their colon clauses, and the "not claimed"
  fence — together with the proof in `_proof.md` and the author evidence
  under `evidence/`. Convention: L577's anchor vocabulary on the positive
  shortcut map T (T(x) = (3x+1)/2 at odd x, x/2 at even); anchors are
  maximal-odd-run starts x = 2^d·m − 1 with d = v₂(x+1) ≥ 1 and m odd;
  consecutive anchors hop by THEOREM U, m′·2^{d′+g} = 3^d·m + (2^g − 1),
  g = v₂(3^d·m − 1) ≥ 1; the near-critical regime is the set of hops with
  g = 1 and m′ ≤ m; a divergent orbit is one in the sense of L29/L579.
- Repository-relative paths read (whole files unless stated):
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` (whole file;
    see the Independence section — only the statement and conventions were
    in the allowed set)
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_proof.md`
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/_index.md`
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/main.py`
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/bar_currency_witness.py`
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/exit_price_probe.py`
    (all 1,265 lines)
  - `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`
    (`statement:` field only)
  - `collatz/theory/g1_tower/L577_anchor_clearance_reduction/_index.md`
    (`statement:` field only)
  - `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/_index.md`
    (`statement:` field only)
  - `collatz/theory/g1_tower/L428_shared_break_ledger/_index.md`
    (`statement:` field only)
  - `collatz/standing.md` (header and the rows for L29, L379, L428, L577,
    L579, L594; a grep for the word "stale" over the whole file)
  - `wiki/verification.md` (whole page)
  - `wiki/anatomy.md` (the `## Tiers` section, lines 280–322, plus the
    section heading list)
  - `.gitignore` line 252 via `git check-ignore` (to confirm `output/` under
    `evidence/` is ignored)
- Not read: any research page (including the rank-1 door
  `break_ledger_rate` that the statement's "witness families" refer to), any
  roadmap, any other review or grade, any file under any claim's
  `evidence/verify/`, `collatz/lemmas.md`, the premise cards outside their
  `statement:` fields, any Lean file. No broad search of the tree was run;
  every `find`/`grep` was scoped to the paths above.
- Independent reasoning: sections (a)–(e) below. Computational checks: the
  committed evidence was run verbatim from a byte copy of the frozen
  `evidence/` folder (copied because `main.py` writes `output/` beside
  itself and the worktree was read-only for this review); the reviewer's
  own leg is the script reproduced in full in the appendix. Rerun
  instructions: from the claim's `evidence/` directory at `bfff36c3`,
  `python3 main.py` (exit 0 expected; the run here took 18.4 s wall on
  Python 3.13.12, arm64). The reviewer's leg: save the appendix script as
  `independent_recount.py` anywhere and run `python3 independent_recount.py`
  (exit 0, prints `RESULT MATCH`; 1.3 s).

## Independence

- Separation from authorship: this session was commissioned as a
  fresh-context reviewer with only the assignment text; it did not author,
  edit, or build on L594 or on any page in the read set; no messages were
  exchanged with anyone during the review; nothing was delegated.
- Allowed material actually read: listed above. The frozen commit resolves
  and its paths are what was read; `git status` on the worktree showed no
  modifications under the subject paths, `wiki/`, or `collatz/standing.md`.
- Exposure to disclose (isolation defect, reviewer-caused): the first read of
  the card printed the whole `_index.md`, not only its `statement:` field.
  That exposed the card's "Significance", "How to verify", "Current
  standing" and "Roadmap" prose, which the assignment excluded. The standing
  prose describes two earlier cycles: their verdicts, two pre-repair defects,
  and the first cycle's strongest attacks (the orbit-dependent choice
  M = m_N; the infinitely-often quantifier; a direct-anchor census route).
  No other review file, grade, or research page was read. The exposure did
  not supply any mathematical argument beyond what the statement and
  `_proof.md` contain, but it did name attack routes before this reviewer
  chose its own. The attacks below therefore include those routes and
  several that the exposed text does not mention (the eventual-constancy
  discharge via 2^a − 3^b = 1, the d′ = ⌈d·log₂3⌉ − 1 regime landing, the
  exit-class recount on a different primitive, the two planted controls, and
  the printed-not-asserted bracket leg). The grader must decide whether this
  exposure voids the report under the contract's isolation rule; it is
  disclosed here as the contract requires.
- The reviewer created no files under the worktree or the live checkout;
  all runs and this report live under the reviewer's scratch work area.

## (a) Restatement

Setting: every positive T-orbit has infinitely many anchors; write
consecutive anchors as (d, m) → (d′, m′) with gap g ≥ 1 and the hop identity
m′·2^{d′+g} = 3^d·m + 2^g − 1. The regime R is the set of hops with g = 1 and
m′ ≤ m.

R-1 (unconditional). For every hop with g = 1, gcd(m, m′) = 1. Consequently,
any hypothesis of the form "gcd(m, m′) | 2^g − 1" (per window or per stretch),
or any consequence of it, is true on every gap-1 hop, so adjoining it to a
local cost law cannot exclude a witness family whose hops all have g = 1; in
particular the door's refuting witness families have g = 1 on every window
and satisfy such a hypothesis verbatim. The sentence "no cofactor-conditioned
local law can price the near-critical regime" quantifies exactly this colon
clause and nothing more. Census sentence (labeled computational evidence,
scoped to what `main.py` regenerates at default bounds): over the committed
corpus, gcd(m, m′) | 2^g − 1 holds on all 1,888,645 anchor hops with zero
violations, and the wrong-divisor control gcd | 2^g + 1 fires.

R-2 (conditional on L579(iv), read live). On the door's two witness families
(one gap-1 hop with landing depth d′ = ⌈d·log₂3⌉, and its iteration), each
hop satisfies m′ < m < 4·m′. If any orbit had a tail of hops all in R from
some index N on, then g_n ≤ 1 and m_n ≤ m_N for all n ≥ N. L579(iv) says no
divergent positive T-orbit has an infinite anchor tail with g_n ≤ G and
m_n ≤ M (any fixed G, M ≥ 1). Hence, under L579(iv) and nothing stronger:
no divergent orbit is eventually always in R; equivalently, on every
divergent orbit infinitely many hops lie outside R. Not claimed: any density
of such hops; any bound on the length of finite stretches inside R.

## Attacks run

1. **Re-derivation of R-1 from the hop identity.** Outcome: holds. Rearranged,
   m′·2^{d′+g} − 3^d·m = 2^g − 1; gcd(m, m′) divides the left side, so it
   divides 2^g − 1; at g = 1 it divides 1. The proof's "lowest terms"
   substitution is a correct rewrite of the same fact. No hypothesis on m
   beyond oddness and positivity (m ≥ 1 since x ≥ 1) is used. Edge cases
   m = 1 or m′ = 1 are consistent (gcd 1).
2. **Re-derivation of THEOREM U itself** (so that the setting does not lean on
   a fence reading of L379; see (e)). Outcome: holds. From x = 2^d·m − 1 with
   m odd, d odd T-steps give 3^d·m − 1 (even), g = v₂(3^d·m − 1) halvings give
   the odd x′ = (3^d·m − 1)/2^g, which is an anchor because its predecessor
   is even; writing x′ + 1 = 2^{d′}·m′ gives 3^d·m + 2^g − 1 = 2^{d′+g}·m′.
3. **R-2 witness bracket, re-derived and counterexample-searched.** Outcome:
   holds. With g = 1 and 2^{d′−1} < 3^d < 2^{d′} (strict on both sides since
   3^d is never a power of two): m′ = (3^d·m + 1)/2^{d′+1} < (2^{d′}·m + 1)/
   2^{d′+1} ≤ m because 1 < 2^{d′}·m; and m = (m′·2^{d′+1} − 1)/3^d <
   m′·2^{d′+1}/2^{d′−1} = 4·m′. Sharper: m′ ≤ (m − 1)/2, so m ≥ 3 on such a
   hop (m = 1 is impossible). The reviewer's leg asserts m′ < m < 4·m′
   exactly for the constructed per-window family at every d = 1..300 (the
   author probe prints it at five d values) and checks the staircase landing
   2^{d′−1} < 3^d < 2^{d′} for twelve iterations from d = 3.
4. **R-2 tail step and use of L579(iv).** Outcome: holds. A non-increasing
   sequence of positive integers is bounded by its first term (and eventually
   constant). The tail has G = 1, M = m_N; L579(iv) is stated for arbitrary
   integers G, M ≥ 1 and per orbit, so choosing M from the orbit is
   legitimate. L579(iv) is about consecutive-anchor tails, and a regime tail
   is consecutive. "Infinite tail" is meaningful because anchors are infinite
   on every positive orbit (L577 setting; also elementary: a positive orbit
   cannot be eventually all even). The conclusion "not eventually always in
   R" is exactly "outside R infinitely often".
5. **Quantifier attack on "infinitely often".** Outcome: the logical content
   proved is ¬(∃N ∀n ≥ N: hop n ∈ R), which is equivalent to ∀N ∃n ≥ N:
   hop n ∉ R. That is what "infinitely often" must mean here. The verb
   "leaves" admits a stricter reading (transitions from inside R to outside
   R infinitely often), which the proof does not establish for an orbit that
   is never in R; see Finding 2 (wording, not load-bearing, and fixed by the
   statement's own "cannot persist as a tail" clause and the probe docstring's
   zero-prelude note).
6. **Regime geometry beyond the witness families.** Outcome: no defect. The
   regime allows landings d′ ≥ ⌈d·log₂3⌉ − 1 (from m′ ≤ m and the identity:
   2^{d′+1}·m′ > 3^d·m ≥ 3^d·m′ gives d′ + 1 > d·log₂3). At
   d′ = ⌈d·log₂3⌉ − 1 the bank ratio m′/m lies in (1/2, 1] and can be
   arbitrarily close to 1, so regime stretches need not shrink the bank
   geometrically. The proof correctly uses only non-increase for the tail,
   and the bracket is claimed only for the witness families, where
   d′ = ⌈d·log₂3⌉. Consistent.
7. **Discharge attempt of the conditional (does the proof need L579(iv)?).**
   Outcome: the conclusion is provable without it; see Finding 4. If hops
   n ≥ N are all in R then m_n is eventually constant, say m; a hop with
   g = 1 and m′ = m gives m·(2^{d′+1} − 3^d) = 1, so m = 1 and
   2^{d′+1} − 3^d = 1, whose only solution with d, d′ ≥ 1 is d = d′ = 1
   (2^a ≡ 1 mod 3 forces a even, then (2^{a/2} − 1)(2^{a/2} + 1) = 3^b forces
   the factors to be 1 and 3); the anchor is x = 1, so the orbit is in the
   trivial cycle, not divergent. The reviewer's leg checks 2^a − 3^b = 1 for
   1 ≤ a < 400, 1 ≤ b < 260 (only (2, 1)) and finds no hop with g = 1 and
   m′ = m in the census (the census stops at the anchor 1). This does not
   refute anything: the conditional as stated is true, and its antecedent is
   tier 1. It shows the statement is weaker than what is provable.
8. **Consequence sentence of R-1 as its own claim surface.** Outcome: holds
   under the pinned colon reading. If a witness set satisfies hypothesis H
   and refutes law L, it refutes H → L. The witness families have g = 1 on
   every window (asserted in `bar_currency_witness.py` line 118 for the
   single-hop family; forced by construction and confirmed by
   `generalized_exits == 0` for the staircase), and gcd | 2^1 − 1 = 1 is
   true on them. Whether the families refute the unconditioned law is the
   door's claim, outside this card's statement and outside this read set;
   the colon clause asserts only what was checked here.
9. **Author evidence run verbatim.** Outcome: exit 0, `RESULT GREEN`. Both
   probes exit 0; all five pinned counts reproduce (1,888,645 anchor hops;
   1,354,874 generalized exits; classes 790,842 / 197,827 / 366,205);
   `wrong_divisor_plus` fires 202,674 times; `failures_first_20` is empty;
   `theorem_u_checks` = 1,888,645. Runtime 18.4 s (the card and
   `evidence/_index.md` say "minutes"; the discrepancy is harmless).
10. **Reviewer's structurally different recount.** Outcome: `RESULT MATCH`
    on all five counts. Route: direct anchor recurrence (d, m) → (g, d′, m′)
    by exact arithmetic on the identity's ingredients, from the first odd
    value of each seed to the anchor 1, never walking orbit values step by
    step and never building depth or score arrays; the author's probe walks
    T step by step and detects anchors from a depth array. The two routes
    share only the corpus definition (copied from `corpus_seeds`) and the
    class definitions. A miscounted anchor boundary, an off-by-one in the
    gap, or a wrong mantissa read would not affect both the same way; a
    wrong corpus definition would, and that is exactly what the pinned
    counts are about, so the corpus was copied verbatim. Extra facts from
    the leg: 533,771 regime hops; 202,661 census hops with gcd > 1 (the
    probe's global counter adds 13 from the scheduled prefixes, which share
    the `mutations` counter — consistent); coprimality at g = 1 asserted
    directly on every gap-1 hop.
11. **Planted control A (wrong-divisor check).** Changed the probe's
    cofactor check from `carry % s` to `(2**g + 1) % s` in a scratch copy.
    Outcome: probe exit 1, `no_identity_or_scope_failures` FAIL, first
    failures `('cofactor', 23, 0, 3, 15)`, `('cofactor', 27, 15, 3, 15)`,
    `('cofactor', 29, 0, 3, 3)`; `main.py` exit 1, `RESULT RED`. The
    cofactor check is live.
12. **Planted control B (corpus perturbation).** First attempt removed seed 27
    from the closure sweep: no effect, because 27 is also in the `fixed`,
    `cofactor` and `flat` sets and the union re-adds it (a fact about the
    control, not a harness weakness). Second attempt removed seed 99,998
    from the final union. Outcome: probe still exit 0 (its own checks do not
    pin counts) but `main.py` reports all five pinned counts FAIL
    (1,888,630 vs 1,888,645, etc.), exit 1, `RESULT RED`. The pinned counts
    are live and sit in `main.py`, as the card says.
13. **Planted control C (witness probe bracket leg).** Changed the printed
    expression `s['m'] < 4 * t['m']` to `s['m'] < 1 * t['m']` (false on every
    row) in a scratch copy. Outcome: the probe prints `is False` five times
    and still exits 0. The bracket's upper side and its strictness are
    printed, not asserted; only m₁ ≤ m₀ is enforced indirectly (the
    `log2_bracket` assertion at line 104 fails when m₀ < m₁). See Finding 1.
14. **Gate-reads-cache check.** `main.py` reads `output/exit_price_results.json`
    after running the probe. A stale file could be read only if the probe
    failed before writing, and then the probe's nonzero exit already forces
    RED. The probe writes the file on every successful run before printing.
    Outcome: not a cache gate. `output/` is gitignored (`.gitignore` line
    252), matching `evidence/_index.md`'s "retains no copy".
15. **Dependency use versus premise text.** Outcome: see (e). No premise is
    used beyond its statement.

## Findings

1. **Witness probe's bracket leg is decoration; `main.py`'s docstring
   overstates harness coverage.** Severity: low. Load-bearing: no.
   `bar_currency_witness.py` prints `m_0 < 4*m_1 is True` (line 128) and the
   pd flags (line 125) without asserting them; planted control C confirms a
   false bracket line leaves exit 0. `main.py` lines 7–11 describe the probe
   as checking "both endpoints globally pd, and the exact bracket
   m_1 < m_0 < 4*m_1". The mathematics is unaffected: the bracket is proved
   in `_proof.md` (re-derived in attack 3) and the R-2 tail uses only
   non-increase. The statement's own words ("exact bracket ... per hop") are
   true. Suggested repair (owner's call): assert the bracket and pd flags in
   the probe, or soften the docstring to "prints".
2. **"Leaves the regime infinitely often" admits a stricter reading than
   the proof supports.** Severity: low. Load-bearing: no. The proof shows
   "not eventually always in R", i.e. "outside R infinitely often". An orbit
   never in R does not "leave" it under a transition reading. The statement's
   "cannot persist as a tail" clause and the probe's zero-prelude note fix
   the intended meaning; a one-word change ("is outside" or "exits, in the
   generalized sense of `exit_price_probe.py`") would close the gap.
3. **`depends_on` lists L428, which stands open with no tier, although the
   proof does not rely on it.** Severity: low. Load-bearing: no. The proof
   re-derives the cofactor law from the hop identity in one line and cites
   L428 "as machinery, never re-minted"; the card's own prose calls it a
   machinery citation. Under (e) this is a terminology citation, not a
   premise. Whether an open claim belongs in `depends_on` is a ledger
   convention question for the owner, not a defect of the mathematics.
4. **R-2's conditional is dischargeable (observation, not a defect).**
   Severity: informational. Load-bearing: no. Attack 7 gives an elementary
   unconditional proof that any positive T-orbit with an infinite regime
   tail is the trivial cycle {1, 2}; hence every orbit not reaching 1 —
   divergent or not — has infinitely many hops outside R. The proof even
   observes eventual constancy ("eventually constant-bounded") without using
   it. Under the contract, a stronger reading is a new claim with its own
   id, never an in-place upgrade; the statement as frozen is a true
   conditional whose antecedent stands at tier 1.
5. **THEOREM U's warrant on divergent orbits comes through L577(D) and
   direct re-derivation, not through L379's closing fence sentence.**
   Severity: informational. Load-bearing: no. L379's statement ends "All
   statements are cycle or mantissa-return statements; nothing here claims
   anything about divergent orbits", while its THEOREM U sentence is stated
   for "every hop". L577(D), tier 1, restates the identity for the anchor
   stream of every positive T-orbit, and attack 2 re-derives it from
   scratch. The card cites both L379 and L577 for the setting, so the
   composition is sound; the card's "fenced to hop identities" phrasing for
   L379 is a fair reading.
6. **Runtime note.** Severity: informational. The card and
   `evidence/_index.md` say "Expected runtime: minutes"; the run took 18 s.
   Not a reproducibility mismatch in the contract's sense (no count or
   verdict depends on it).

No finding is a real error, counterexample, unproved load-bearing step, or
checklist failure. Nothing in the statement is false as read under its own
conventions.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present**. R-1 is for every
  gap-1 hop by algebra; R-2 is for every divergent orbit by contradiction
  with L579(iv); the census is labeled evidence and scoped.
- induction that presupposes termination: **not present**. No induction; the
  tail argument assumes a tail exists and derives a contradiction from
  L579(iv), which does not presuppose convergence.
- probabilistic or averaging heuristics presented as proofs: **not present**.
- circular use of a statement equivalent to the claim: **not present**.
  L579(iv) is a bounded-(g, m) exclusion, not equivalent to R-2; R-1 uses
  only the hop identity.
- exceptional sets dropped from density arguments: **not applicable**; the
  statement explicitly declines any density claim.
- finite verification cited as more than base-case coverage: **not present**.
  The census sentence is labeled computational evidence, excluded from the
  proof by `_proof.md`, and scoped to the committed run.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present**. All objects are integer anchor hops of T-orbits.
- (Collatz-specific) 2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers: **not present**. Every step is on integer orbits;
  the CRT-realized schedules in the probe are diagnostics, not proof steps.

Named patterns:

- Model-class transport instead of entailment: **not applicable** (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family asserted from finitely many instances:
  **not present**. The bracket is proved for every d symbolically; the five
  printed d values are illustrations; constants (4, 1) do not depend on d.
- Extremal claims audited in the claim's own units: **not applicable** — no
  sharpness or inf/sup sentence. (The bracket's constant 4 is an upper bound,
  not claimed sharp.)
- Consequence sentences are claim surfaces: **checked, pass**. The R-1
  consequence is pinned to its colon clause and holds (attack 8); the R-2
  "hence" is the tail argument (attack 4); the "leaves" verb is Finding 2.
- Carry hypotheses actually used by a quantified argument: **pass**. The
  tail argument's only hypotheses (regime membership from N on; divergence)
  are stated; the bound M = m_N is the orbit's own, and L579(iv) admits it.
- A composition inherits its unproved premises: **pass**. L579(iv) is stated
  as the explicit hypothesis of R-2 and stands at tier 1; L428 is not
  consumed; L29(i) is consumed inside L579, not here.
- Reproducibility notes are claims: **checked, pass** on the counts and exit
  codes (attacks 9, 12); **one overstatement** in `main.py`'s description of
  the witness probe's checks (Finding 1); the "minutes" runtime note is
  loose (Finding 6).
- Verifier quotations are claims: **not checked here** — the card's standing
  prose quotes earlier reviews, but that prose is outside this assignment's
  statement-and-conventions scope, and the reports it refers to are
  excluded from this read set. Disclosed rather than judged.
- Verdict words spelled in full: **pass** in this report; the statement
  field carries no verdict words.
- Certified-bracket functions fail loudly: **pass**. `log2_bracket` asserts
  its enclosure; `orbit` and `finite_orbit` raise on their step caps;
  `ceil_log2_3_times` and `ceil_log2` are exact integer comparisons.
- A harness leg with no failing input is decoration: **one instance**
  (Finding 1): the witness probe's bracket and pd lines cannot fail the run.
  The census legs can fail (attacks 11, 12 name the failing inputs).
- A gate that reads caches instead of re-running is defective: **pass**
  (attack 14).

The two neighboring disciplines: no statistical inference is made
(correlated-samples discipline not applicable); the coverage of each check
is matched to its claim above — the census covers exactly the committed
corpus and is labeled as such.

## (c) Weakest steps, re-derived

1. **The tail's bound and its handoff to L579(iv).** If hops n ≥ N are in R,
   then m_{n+1} ≤ m_n for all n ≥ N, so m_n ≤ m_N; and g_n = 1 ≤ 1. L579(iv)
   with G = 1 and M = m_N: no divergent positive T-orbit has an infinite
   anchor tail with g_n ≤ 1 and m_n ≤ m_N. The tail from N is such a tail on
   consecutive anchors. Contradiction for divergent orbits. The step is
   sound; its only external input is exactly L579(iv)'s sentence, with G and
   M as the free integers L579(iii) introduces.
2. **The bracket's lower side m < 4·m′.** From m′·2^{d′+1} = 3^d·m + 1 we get
   3^d·m < m′·2^{d′+1}; with 3^d > 2^{d′−1} this gives m < m′·2^{d′+1}/2^{d′−1}
   = 4·m′. The strict inequality 2^{d′−1} < 3^d is the definition of
   d′ = ⌈d·log₂3⌉ together with 3^d ≠ 2^k. Sound.
3. **R-1's divisibility.** gcd(m, m′) divides m′·2^{d′+g} − 3^d·m = 2^g − 1.
   At g = 1 the right side is 1. Sound; the proof's reduced-fraction
   substitution s·(b·2^{d′+g} − a·3^d) = 2^g − 1 is the same statement with
   a = m/s, b = m′/s.

## (d) Strongest attack

The strongest attempt was to break R-2 at the "infinitely often" conclusion
by finding a reading of "regime" or "tail" on which the proof's
contradiction does not apply: a divergent orbit whose hops are eventually
all of the form g = 1 with m′ ≤ m but which L579(iv) does not reach. The
candidates were (i) a tail whose banks are non-increasing but unbounded —
impossible, a non-increasing positive sequence is bounded by its first term;
(ii) a tail that is not on consecutive anchors — excluded by the definition
of a tail from index N; (iii) an orbit-dependent M — permitted, since
L579(iv) is stated per orbit for arbitrary G, M ≥ 1; (iv) a regime hop with
landing d′ = ⌈d·log₂3⌉ − 1, where the bank barely decreases — still in R,
still bounded, still covered. The attack failed because the proof uses only
non-increase and the exclusion it invokes is stated for any bound. Going
further, the eventual-constancy step plus the equation 2^{d′+1} − 3^d = 1
(only d = d′ = 1, m = 1) shows a regime tail forces the trivial cycle, so no
counterexample can exist even without L579(iv) (Finding 4). On the
computational side, the strongest attack was the disjoint recount and the
two effective planted controls; both confirmed the pinned counts and the
liveness of the cofactor check and the count gate.

## (e) Dependencies

Dependency reading: `collatz/standing.md` at `bfff36c3`, which is also the
live HEAD of the main checkout at review time (frozen = live). The only
"(stale)" marks in that file are on L302 and L303, neither cited here.

| Premise | Role in L594 | Status / tier at bfff36c3 | Load-bearing? | Used beyond its statement? |
| --- | --- | --- | --- | --- |
| L379 | THEOREM U, the per-hop identity (setting; R-1 derivation; R-2 bracket) | proved / 1 | yes | no — only the hop identity; its dagger and cycle theorems are not used. Its closing fence sentence is discussed in Finding 5; L577(D) carries the identity on every positive orbit and it is re-derived in attack 2. |
| L577 | Anchor vocabulary; (D) the stream is THEOREM U's stream; anchors infinite | proved / 1 | yes (setting) | no |
| L579 | (iv) tail exclusion, the explicit hypothesis of R-2 | proved / 1 | yes, as the stated conditional's antecedent | no — used with G = 1, M = m_N on a consecutive-anchor tail, exactly (iv)'s form |
| L428 | Attribution of the cofactor law ("machinery, never re-minted") | open / no tier | no — the proof re-derives the law from THEOREM U in one line | not consumed |
| L29 | Mentioned in the proof as where L579(iv) consumes divergence | proved / 1 | not a direct premise | not consumed here |

Every load-bearing premise stands at tier 1 with no stale mark. The
conditional's antecedent L579(iv) is exposed as such in the statement's
desc, its R-2 heading, its "Conditional on L579(iv) (read live at its
row)" clause, and its "under that conditional and nothing stronger" clause;
no conditional conclusion is presented as unconditional. No pending grade
was visible in the standing table, so no prospective reading is needed.

## Verdict

**refutation-failed.** The statement of L594 at `bfff36c3` survives the
attacks above: R-1 is a one-line consequence of the hop identity; R-2 is a
valid composition whose single external input is L579(iv), stated as its
explicit hypothesis and standing at tier 1; the census sentence reproduces
exactly from the committed evidence and on a structurally different route;
the consequence sentences hold under their pinned readings. The findings are
a harness-coverage overstatement in a docstring (with a decorative probe
leg), two wording points, a `depends_on` convention point, and the
observation that R-2 could be stated unconditionally as a new claim. None is
a defect in the mathematics or in the frozen statement as read under its
conventions.

## Limitations

- The definition of "the door's refuting witness families" lives on a
  research page outside this read set. This review took the proof's and the
  evidence's characterization (single gap-1 hop with d′ = ⌈d·log₂3⌉, and its
  iteration) as the frozen definition. Whether those families refute the
  door's unconditioned law is the door's claim, not L594's, and was not
  assessed.
- "Divergent" was taken in L579's sense (L29(i)); L29's statement was not
  read beyond its standing row.
- The verifier-quotation pattern was not judged: the standing prose that
  quotes earlier reviews is outside the assignment's statement scope and the
  reports it cites are excluded from this read set.
- `collatz/lemmas.md` was not read; the dependency reading used
  `collatz/standing.md`, whose status column carries the stale mark.
- The reviewer's recount is a scratch script, reproduced in full below so it
  travels with the report; it is not filed under `evidence/verify/` because
  this assignment permitted writing only to this report path.
- The isolation exposure described under Independence is a reviewer-caused
  defect that the grader must resolve; the reviewer cannot certify its own
  independence from the exposed attack routes.

## Independence facts

Fresh context; only the assignment text as input; read only the paths listed
in the Subject block, with the one disclosed over-read of the subject card's
non-statement prose; no research pages, roadmaps, other reviews, grades, or
other claims' `evidence/verify/` read; no broad tree search; no messages sent
or received; no delegation; no edits under the worktree or the live
checkout; the frozen commit `bfff36c3` resolved throughout and its paths were
what was read.

## Appendix: reviewer's independent recount (exact text as run)

```python
#!/usr/bin/env python3
"""Reviewer's independent leg for L594 (fresh-context review at bfff36c3).

Route: the direct anchor recurrence.  Starting from the first anchor of each
seed's positive T-orbit, iterate (d, m) -> (g, d', m') by exact integer
arithmetic on the hop identity's ingredients (never walking the orbit value by
value, never building depth/score arrays), stopping at the anchor 1.  This is a
different enumeration primitive from the author's probe, which walks T step by
step, detects anchors from a depth array, and reads mantissas off the orbit.

Counts reproduced independently:  anchor hops, generalized exits, the three
exit classes, and the cofactor identity gcd(m, m') | 2^g - 1 on every hop
(with coprimality at g = 1 asserted directly, not via divisibility of 1).

Also: the R-2 bracket m' < m < 4 m' on every hop with g = 1 and
2^(d'-1) < 3^d < 2^d', checked exactly for the constructed per-window family
at d = 1..300 (the author's probe prints the bracket at five d values without
asserting it); and a census of hops with g = 1 and m' = m (the eventually
constant case), which the Diophantine step says can only be (d, m) = (1, 1).
"""

from __future__ import annotations

import sys
from collections import Counter
from math import gcd


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> int:
    x = seed
    while x % 2 == 0:
        x //= 2
    return x


def hops_from(x: int):
    """Yield (d, m, g, d', m') along the anchor stream from odd x until 1."""
    while x != 1:
        d = v2(x + 1)
        m = (x + 1) >> d
        y = 3**d * m - 1
        g = v2(y)
        xp = y >> g
        dp = v2(xp + 1)
        mp = (xp + 1) >> dp
        yield d, m, g, dp, mp
        x = xp


def corpus(seed_max: int = 100_000) -> list[int]:
    seeds = set(range(1, seed_max))
    seeds |= {
        27, 703, 26_623, 908_577_341, 670_617_279,
        2**20 - 1, 2**20 - 3, 2**20 - 5, 2**24 - 3, 2**24 - 5,
        2**31 - 1, 2**61 - 1, 2**89 - 1, 2**101 - 1, 2**127 - 1,
        46_856_990_301_342_269,
    }
    seeds |= {
        2**n - off
        for n in range(2, 201)
        for off in (1, 3, 5)
        if 2**n - off >= 1 and (2**n - off) % 2 == 1
    }
    return sorted(seeds)


def census() -> Counter:
    c: Counter = Counter()
    constant_g1: Counter = Counter()
    for seed in corpus():
        for d, m, g, dp, mp in hops_from(first_anchor(seed)):
            c["anchor_hops"] += 1
            # THEOREM U re-derived from the coordinates just computed.
            assert mp * 2 ** (dp + g) == 3**d * m + 2**g - 1, (seed, d, m)
            s = gcd(m, mp)
            assert (2**g - 1) % s == 0, ("cofactor", seed, d, m, g, s)
            if g == 1:
                assert s == 1, ("coprime_at_g1", seed, d, m, mp)
                if mp == m:
                    constant_g1[(d, m)] += 1
            if s > 1:
                c["hops_with_s_gt_1"] += 1
                if (2**g + 1) % s:
                    c["wrong_divisor_plus_fires"] += 1
            if g == 1 and mp <= m:
                c["regime_hops"] += 1
                continue
            c["generalized_exits"] += 1
            if g >= 2 and mp > m:
                c["exit_class:joint"] += 1
            elif g >= 2:
                c["exit_class:g_ge_2_only"] += 1
            else:
                c["exit_class:bank_increase_g1"] += 1
    c["constant_g1_hops_keys"] = len(constant_g1)
    print("constant-mantissa gap-1 hops by (d, m):", dict(constant_g1))
    return c


def bracket_family(d_max: int = 300) -> None:
    """Per-window family: least odd m with v2(3^d m + 1) = d' + 1."""
    for d in range(1, d_max + 1):
        p3 = 3**d
        dp = (p3 - 1).bit_length()           # ceil(log2 3^d), exact
        assert 2 ** (dp - 1) < p3 < 2**dp
        mod = 2 ** (dp + 1)
        m = (-pow(p3, -1, mod)) % mod
        while v2(p3 * m + 1) != dp + 1:
            m += mod
        assert m % 2 == 1
        g = v2(p3 * m - 1)
        assert g == 1, (d, g)
        mp = (p3 * m + 1) >> (dp + 1)
        assert mp % 2 == 1
        assert mp < m < 4 * mp, (d, m, mp)
        assert m >= 3
    print(f"bracket m' < m < 4m' holds on the per-window family for d = 1..{d_max}")


def staircase(d0: int = 3, steps: int = 12) -> None:
    """Iterated near-critical staircase depths; bracket per hop for any odd m
    realizing the hop with g = 1 is the same inequality, so check the depth
    landing 2^(d'-1) < 3^d < 2^d' along the iteration."""
    d = d0
    for _ in range(steps):
        dp = (3**d - 1).bit_length()
        assert 2 ** (dp - 1) < 3**d < 2**dp
        d = dp
    print(f"staircase from d={d0}: {steps} landings all near-critical")


def catalan() -> None:
    sols = [(a, b) for a in range(1, 400) for b in range(1, 260) if 2**a - 3**b == 1]
    assert sols == [(2, 1)], sols
    print("2^a - 3^b = 1 with 1<=a<400, 1<=b<260: only (a, b) = (2, 1)")


def main() -> int:
    bracket_family()
    staircase()
    catalan()
    c = census()
    pinned = {
        "anchor_hops": 1_888_645,
        "generalized_exits": 1_354_874,
        "exit_class:g_ge_2_only": 790_842,
        "exit_class:joint": 197_827,
        "exit_class:bank_increase_g1": 366_205,
    }
    ok = True
    for k, want in pinned.items():
        good = c[k] == want
        ok &= good
        print(f"{'MATCH' if good else 'MISMATCH'} {k}: independent={c[k]} pinned={want}")
    print("regime_hops:", c["regime_hops"],
          "hops_with_s_gt_1:", c["hops_with_s_gt_1"],
          "wrong_divisor_plus_fires:", c["wrong_divisor_plus_fires"])
    print("RESULT", "MATCH" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output as run (Python 3.13.12, arm64, 1.3 s):

```
bracket m' < m < 4m' holds on the per-window family for d = 1..300
staircase from d=3: 12 landings all near-critical
2^a - 3^b = 1 with 1<=a<400, 1<=b<260: only (a, b) = (2, 1)
constant-mantissa gap-1 hops by (d, m): {}
MATCH anchor_hops: independent=1888645 pinned=1888645
MATCH generalized_exits: independent=1354874 pinned=1354874
MATCH exit_class:g_ge_2_only: independent=790842 pinned=790842
MATCH exit_class:joint: independent=197827 pinned=197827
MATCH exit_class:bank_increase_g1: independent=366205 pinned=366205
regime_hops: 533771 hops_with_s_gt_1: 202661 wrong_divisor_plus_fires: 202661
RESULT MATCH
```

Planted-control diffs (each applied to a scratch copy of the frozen
`evidence/` folder, never to the repository):

- A: `exit_price_probe.py`, `if carry % s:` → `if (2**g + 1) % s:` — result:
  probe exit 1, `main.py` exit 1, RED, cofactor failures listed.
- B (ineffective): `closure = set(range(1, seed_max))` →
  `... - {27}` — result unchanged (27 re-added by the other sets).
- B2: `seeds = sorted(closure | cofactor | flat | fixed | saturation)` →
  `seeds = sorted((...) - {99_998})` — result: probe exit 0, `main.py` exit
  1, all five pinned counts FAIL, RED.
- C: `bar_currency_witness.py`, `{s['m'] < 4 * t['m']}` →
  `{s['m'] < 1 * t['m']}` — result: prints `is False` five times, exit 0.
