---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/report
title: L594 — second independent cycle, refutation charge
desc: "Second-cycle refutation-charge whole-claim review of L594 at revision bfff36c3 by a fresh-context session (Claude Fable 5.1) on a tightened read set: THEOREM U and R-1 re-derived, R-2's bracket and tail argument, the census recounted along the 3n+1 map, four planted controls; verdict refutation-failed."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L594 — second independent cycle, refutation charge

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: no
  part in authoring L594, its proof, its evidence, or the rank-1 door; the
  first-cycle report, every grade, every research page and the L594 card body
  were excluded and not read; the frozen subject was read from a read-only
  worktree at the pinned commit.
- **Frozen subject:** commit `bfff36c3` (`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`),
  a read-only worktree at the commit, `git status` clean.
  The live checkout is at the same commit;
  `git diff bfff36c3 HEAD -- collatz/standing.md collatz/theory/g1_tower/L594_exit_regime_r1_r2`
  is empty, so the dependency reading below is both the frozen and the live one.
- **Repository-relative paths read, with depth:**
  - `wiki/verification.md` — whole page.
  - `wiki/anatomy.md` — lines 280–322 (section "Tiers") only; a heading list
    (`grep '^#'`) was used to locate it.
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` — lines 1–48
    (front matter from the first line through the end of the `statement:`
    field), extracted with `sed -n '1,48p'` to a scratch file and
    read from there. Nothing below line 48 was read as text; see the
    isolation note under Independence for an incidental grep exposure.
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_proof.md` — whole.
  - `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/_index.md`,
    `evidence/main.py`, `evidence/bar_currency_witness.py`,
    `evidence/exit_price_probe.py` (1265 lines) — whole.
  - Premise `statement:` fields only, sed-extracted:
    `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md` lines 15–70;
    `collatz/theory/g1_tower/L577_anchor_clearance_reduction/_index.md` lines 14–76;
    `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/_index.md` lines 13–125;
    `collatz/theory/g1_tower/L428_shared_break_ledger/_index.md` lines 15–71;
    `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` lines 15–41.
  - `collatz/standing.md` — header lines 1–20 and the rows of L379, L577,
    L579, L428, L29; a `grep stale` to learn how a stale mark is rendered
    (it showed rows L302, L303, "proved (stale)"; not premises, not read
    further).
  - `lean/Collatz/Core.lean` — the file head (facade comment and four
    imports). It defines no maps itself; I did not follow into
    `Collatz/Core/Maps.lean` (outside the read set). The map convention was
    taken from the L379, L577 and L579 statements, which agree:
    T(x) = (3x+1)/2 for odd x, x/2 for even x.
- **Explicitly not read:** the L594 card body (Standing, Roadmap,
  Significance, everything below line 48); any `evidence/verify/` folder;
  the first-cycle report and any grade; any research page including the
  rank-1 door; `collatz/lemmas.md`; any other claim card or any part of the
  premise cards beyond their `statement:` field; any Lean module beyond the
  `Core.lean` facade head.
- **Exact claim scope and convention:** L594, both parts R-1 and R-2 as
  they stand in lines 15–48 of the card, map T (shortcut map), plus lane,
  positive T-orbits, L577's anchor vocabulary (anchor = maximal-odd-run
  start, x = 2^d·m − 1, d = v_2(x+1) ≥ 1, m odd, gap g = v_2(3^d·m − 1) ≥ 1,
  THEOREM U m'·2^{d'+g} = 3^d·m + (2^g − 1)); the near-critical regime
  g = 1 ∧ m' ≤ m; the census clause pinned to `evidence/main.py` at its
  default bounds.
- **Independent reasoning and code:** the mathematics is re-derived in
  sections (c) and (d). Code used: `recount_c_map.py` (independent
  census recount along the 3n+1 map), `math_checks.py` (THEOREM U,
  R-1, the bracket for all d ≤ 120, the staircase by independent 2-adic
  lifting, the regime counterexample to an unscoped bracket), an edge-case
  snippet (trivial cycle, longest regime stretch below 2·10^5), and four
  planted-control copies of the evidence (controls A, B, C and D). Both
  scripts are reproduced in full in Appendix A so they survive the scratch
  directory. Rerun: from any copy of the evidence folder, `python main.py`;
  the recount with `python recount_c_map.py`; `python math_checks.py`. Only
  the Python standard library is needed.

## Independence

- Separation from authorship: this session was given only the assignment
  text, the two law pages, and the tightened read set above. It did not
  write or revise any of the subject bytes and had no exchange with the
  author or the first-cycle reviewer.
- Allowed material actually read: exactly the paths and depths listed above.
- Frozen subject unchanged: the commit resolves, the worktree is clean at
  it, and the paths read are those listed. The evidence programs were run
  only in scratch copies; nothing under the worktree or the live checkout
  was modified.
- Excluded communication: none received.
- **Isolation note (incidental exposure, disclosed for the grader to rule):**
  to locate the front-matter boundary I ran `grep -n '^[a-z_]*:'` on the
  L594 card. Its output listed the key names and line numbers of the
  remaining front-matter fields (`status: proved`, `tier: 1`,
  `depends_on: [L379, L577, L579, L428]`, `created`, `updated`) and three
  single-line fragments from the body that happen to start with a
  key-shaped word: line 67 `door: bar_currency_witness.py (the near-critical
  family's exact`, line 121 `author: (1) R-2's proof consumes L579(iv)
  load-bearing at tier 0 while the`, line 134 `disjunctions: R-2 is restated
  in the statement as an explicit`. I read no further body text. The
  fragments contain no mathematical content beyond what the statement itself
  says (R-2 is explicitly conditional on L579(iv), read live). I judged the
  exposure immaterial and continued; the grader decides.
- **Assignment note (contract item 7):** the assignment for a second cycle
  is to identify the first cycle's attack routes and require structurally
  different ones. This assignment instead excluded the first-cycle report
  and supplied no list of its routes, so I cannot state disjointness
  against it. Section (d) and the Attacks list describe my routes in
  structural terms (reproduction primitive, enumeration direction,
  refutation strategy) so the grader can compare them with the first
  cycle's and judge whether this counts as a complementary cycle.

## (a) Restatement

Setting: a positive orbit of the shortcut map T. Anchors are the odd orbit
values reached from an even value (or the initial odd point); an anchor is
written x = 2^d·m − 1 with d = v_2(x+1) ≥ 1 and m odd. From an anchor the
orbit takes d odd steps to the even value 3^d·m − 1, then g = v_2(3^d·m − 1)
≥ 1 halvings to the next anchor x' = 2^{d'}·m' − 1, and THEOREM U (L379)
holds on every such hop: m'·2^{d'+g} = 3^d·m + (2^g − 1). The near-critical
regime is the set of hops with g = 1 and m' ≤ m.

**R-1 (unconditional).** On every hop with g = 1, gcd(m, m') = 1. Hence
adjoining "gcd(m, m') | 2^g − 1" as a hypothesis on a window or stretch of
hops excludes no gap-1 hop, in particular none of the door's refuting
witness families (which have g = 1 on every window) — this colon clause is
the whole quantified content of the sentence "no cofactor-conditioned local
law can price the regime". Census clause (computational evidence only,
asserting nothing beyond what `evidence/main.py` regenerates at its default
bounds): the cofactor identity gcd(m, m') | 2^g − 1 has zero violations on
1,888,645 anchor hops, and the control "gcd | 2^g + 1" is violated somewhere
(fires).

**R-2 (conditional on L579(iv), read live).** On the two witness families —
the per-window family (one hop from x = 2^d·m − 1 with g = 1 and landing
depth d' = ⌈d·log_2 3⌉) and the iterated near-critical staircase — every hop
has m_1 < m_0 < 4·m_1. If an orbit had all hops from index N on in the
regime, then g_n ≤ 1 and m_n ≤ m_N for all n ≥ N, a bounded-(g, m) anchor
tail; L579(iv) says no divergent positive T-orbit has one. Therefore, for
every divergent positive T-orbit, infinitely many hops lie outside the
regime. No exit density is claimed; arbitrarily long finite regime stretches
are not excluded by this claim.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** R-1 is per hop, universal
  and proved; R-2's conclusion is an infinitude statement derived from a
  tail exclusion, no density is claimed and the fence says so.
- induction that presupposes termination: **inapplicable** (no induction).
- probabilistic or averaging heuristics presented as proofs: **not present.**
  The census is labeled computational evidence and fenced to what the run
  regenerates.
- circular use of a statement equivalent to the claim: **not present.** R-2
  is a specialization of L579(iv) (G = 1, M = m_N); L579(iv) is a strictly
  more general statement proved elsewhere, not a restatement of L594.
- exceptional sets dropped from density arguments: **inapplicable.**
- finite verification cited as more than base-case coverage: **not present.**
  The 1,888,645-hop census is presented as a census fact only; the
  mathematical clauses are proved for all hops / all d.
- convergence of a relaxed system standing in for the actual objects:
  **inapplicable** (integer orbits throughout).

Named patterns:

- Model-class transport instead of entailment: **inapplicable.**
- Uniformity over an infinite family from finitely many instances: **not
  present.** The bracket constants 1 and 4 are proved for every d from
  2^{d'−1} < 3^d ≤ 2^{d'}; the evidence's five d values are illustrations.
  Checked for d = 1..120 independently (Appendix A).
- Extremal claims audited in the claim's own units: **checked.** The bracket
  is an exact integer inequality and was re-verified as such; the evidence's
  float log ratios are descriptive. See Finding 1 for the leg's inability
  to fail.
- Consequence sentences are claim surfaces: **checked, two findings.** R-1's
  rhetorical sentence is fenced to its colon clause and that clause is true
  (Finding 2 on wording). R-2's "THE CONFIGURATION THAT KILLS EVERY
  UNCONDITIONAL COST LAW" is an unfenced door-side label (Finding 4); its
  operative clause "a divergent orbit leaves the regime infinitely often"
  is proved under the stated reading (Finding 3 on the reading).
- Carry hypotheses actually used: **carried.** Positivity and divergence
  are stated; divergence enters only through L579(iv), and the trivial
  cycle 1 → 1 (d = m = g = d' = m' = 1, a regime hop repeated forever)
  shows the divergence hypothesis is necessary, not decorative.
- A composition inherits its unproved premises: **no owed clause.** L579's
  statement says (iv) consumes divergence at L29(i) and nothing else, with
  no height fence; L594 carries that. THEOREM U is unfenced per hop (L379's
  fences concern its cycle thresholds).
- Reproducibility notes are claims: **rerun verbatim, reproduced.**
  `python main.py` exits 0, prints RESULT GREEN, and the pinned counts
  1,888,645 / 1,354,874 / 790,842 / 197,827 / 366,205 match; the control
  fires (202,674). Runtime about 2.5 minutes. One mismatch of description
  versus behavior in the witness program (Finding 1).
- Verifier quotations are claims: **checked.** "(L379, tier 1, fenced)" and
  "L579(iv) (read live at its row)" match `standing.md`: L379 proved, tier
  1; L579 proved, tier 1; neither stale.
- Verdict words spelled in full: **inapplicable** on the frozen subject;
  observed in this report.
- Certified-bracket functions fail loudly: **pass.** `log2_bracket` asserts
  its bracket (and would fail if m_1 > m_0); orbit caps raise; no cap
  artifact is returned as a result.
- A harness leg with no failing input is decoration: **one instance, Finding
  1.** The bracket clause and the pd flags in `bar_currency_witness.py` are
  printed, not asserted.
- A gate that reads caches instead of re-running: **pass.** `main.py`
  re-executes both probes and reads the JSON the probe just wrote; a probe
  failure would already make the gate red before the JSON is consulted. No
  results file is committed.
- 2-adic conjugacy misuse (Collatz-specific): **inapplicable** — every
  object is an integer orbit; the only 2-adic step (solving
  3^d·m ≡ −1 mod 2^{d'+1}) produces an integer seed whose literal T-orbit is
  then checked.

Neighboring disciplines: no statistical inference is made (correlated
samples inapplicable); coverage of each check is stated in Attacks.

## (c) Weakest steps, re-derived

1. **THEOREM U from the map.** For odd x = 2^d·m − 1, T(x) = (3x+1)/2 =
   3·2^{d−1}·m − 1, so one odd step lowers the depth by exactly one and
   multiplies the mantissa by 3; after d odd steps the value is 3^d·m − 1,
   which is even because 3^d·m is odd. Then g = v_2(3^d·m − 1) halvings give
   the odd x' = (3^d·m − 1)/2^g, and x' + 1 = (3^d·m − 1 + 2^g)/2^g =
   2^{d'}·m' gives m'·2^{d'+g} = 3^d·m + 2^g − 1. Verified by literal T
   iteration on all 162,979 anchor hops of the odd seeds below 20,000
   (Appendix A), zero failures.

2. **R-1.** s = gcd(m, m') divides m'·2^{d'+g} − 3^d·m = 2^g − 1. At g = 1
   this is s | 1. The proof's detour through m'/m = b/a in lowest terms is
   unnecessary but harmless. Adjoining s | 2^g − 1 as a hypothesis on any
   window restricts nothing because it is a theorem on every hop (any g);
   in particular it restricts nothing on the gap-1 witness windows. The
   clause is therefore true, and true more widely than stated (Finding 2).

3. **R-2, bracket and tail.** With g = 1 and 2^{d'−1} < 3^d ≤ 2^{d'}:
   m' = (3^d·m + 1)/2^{d'+1} ≤ (2^{d'}·m + 1)/2^{d'+1} < m since
   2^{d'}·m > 1; and m = (m'·2^{d'+1} − 1)/3^d < m'·2^{d'+1}/2^{d'−1} = 4·m'.
   (3^d is never a power of two, so d' = ⌈d·log_2 3⌉ gives the strict left
   inequality.) Tail: if g_n = 1 and m_{n+1} ≤ m_n for all n ≥ N then
   trivially g_n ≤ 1 and m_n ≤ m_N for all n ≥ N. L579(iv), read at its
   statement, is universally quantified over integers G, M ≥ 1 (inherited
   from (iii)'s "Let G, M ≥ 1 be integers") and says no divergent positive
   T-orbit has an infinite anchor tail with g_n ≤ G and m_n ≤ M; apply it
   with G = 1, M = m_N. Hence the set of non-regime hop indices on a
   divergent orbit is infinite. The premise is used exactly at its
   statement: same map, same anchor convention, same "divergent positive
   T-orbit", same tail form, and divergent orbits do have infinitely many
   anchors (every positive T-orbit has infinitely many even and odd values,
   since a run of odd steps ends after d steps and a run of halvings ends
   at an odd value).

## (d) Strongest attack

**Route 1 — break the bracket inside the regime.** The regime is g = 1 ∧
m' ≤ m; the statement claims m_1 < m_0 < 4·m_1 only along the witness
families (near-critical landing). I searched all odd seeds below 20,000 for
a regime hop violating the lower bracket m < 4·m' and found one at once:
seed 9 (d = 1, m = 5, g = 1, d' = 3, m' = 1; THEOREM U: 1·2^4 = 3·5 + 1).
This would refute the bracket if it were claimed on the whole regime. It
is not: the statement and the proof scope it to hops whose landing depth is
exactly ⌈d·log_2 3⌉, and the tail argument uses only non-increase. The
attack therefore fails, and confirms that the statement's scoping is
load-bearing and correct. The bracket itself was then verified for the
per-window family at every d = 1..120 (construction: the least odd m with
v_2(3^d·m + 1) = d' + 1 exactly, which always exists — adding 2^{d'+1} to m
changes 3^d·m + 1 by a term of valuation exactly d' + 1) and for the
nine-depth staircase realized independently by bit-by-bit lifting of the
parity word (seed of 369 bits, every hop g = 1, m' < m < 4·m', gcd = 1).

**Route 2 — a persisting regime tail.** The regime does persist forever on
the trivial cycle (hop 1 → 1). This is not a counterexample: the statement
is about divergent orbits and L579(iv) is stated for them. It shows that
divergence is the one hypothesis the argument cannot drop, and that it is
consumed exactly where the proof says (inside L579(iv), at L29(i)). Among
all seeds below 2·10^5 the longest finite regime stretch is 8 hops (seed
131073 = 2^17 + 1), consistent with "arbitrarily long finite stretches are
not excluded here" while the census bound at 100,000 shows a maximum of 7.

**Route 3 — the census clause by a structurally different primitive.** The
probe walks the T-orbit into arrays, builds score/suffix data, and reads
hops off the anchor rows. My recount walks the 3n+1 map instead, never forms
THEOREM U, never builds score arrays, and identifies a T-anchor as an odd
value preceded by a run of at least two halvings (the T-gap is the halving
count minus one). On the same 100,554-seed corpus it returns anchor hops
1,888,645; cofactor and gap-1 coprimality failures 0; generalized exits
1,354,874; classes 790,842 / 197,827 / 366,205; exits with gcd > 1 equal to
202,661, every one of them failing "gcd | 2^g + 1". All five pinned counts
and the control agree with the probe; the probe's fire count 202,674
exceeds mine by the 13 schedule hops it also feeds through the shared
mutation counter (Finding 7). An anchor-detection or hop-boundary bug would
have to affect both a T-array suffix scan and a C-map halving-run counter
in the same way to survive this comparison.

**Route 4 — can the checks fail?** Four planted controls in scratch copies:
(A) `main.py` pinned `anchor_hops` changed to 1,888,644 → FAIL on that
pin, RESULT RED, exit 1. (B) the probe's cofactor test changed from
`carry % s` to `(carry + 2) % s` (i.e. demanding gcd | 2^g + 1) →
`no_identity_or_scope_failures` FAIL with witnesses such as seed 23 hop 0
(s = 3, carry = 15), RESULT RED, exit 1. (D) the regime redefined as
g ≤ 2 ∧ m' ≤ m → generalized exits 1,011,686 and g_ge_2_only 447,654
instead of the pins, plus `all_required_mutations_fire` FAIL, RESULT RED.
(C) in `bar_currency_witness.py` the printed clause flipped to
`4·m_1 < m_0` → prints "False" five times and still exits 0; a genuine
assertion `m_0 < 2·m_1` inserted instead fails at d = 6 with
(m_0, m_1) = (2711, 965). Controls A, B, D show the driver and probe can
fail; control C shows the witness program's bracket line cannot (Finding 1).

No attack produced a defect in the statement or the proof.

## (e) Dependencies

Dependency reading: `collatz/standing.md` at `bfff36c3`, which is also the
live checkout at filing (no diff). Stale marks render as "proved (stale)" in
the status column; none of the rows below carries one.

| id | how L594 uses it | status | tier | verdict |
| --- | --- | --- | --- | --- |
| L379 | THEOREM U, load-bearing in R-1 and R-2; used at exactly its per-hop, quantifier-free, unfenced form | proved | 1 | satisfies (e) |
| L577 | anchor vocabulary (definitions of anchor, depth, mantissa, gap); definitional, used at no more than its statement | proved | 1 | satisfies (e) |
| L579 | part (iv) load-bearing in R-2 with G = 1, M = m_N; the claim is stated conditional on it and the condition is discharged at tier 1 | proved | 1 | satisfies (e) |
| L428 | attribution of the cofactor law ("cited as machinery, never re-minted"); the proof re-derives the law from THEOREM U, so validity does not rest on L428 | open | — | not an (e) citation (Finding 5) |
| L29 | named only as the place where L579(iv) consumes divergence; not consumed by L594's proof directly | proved | 1 | not an (e) citation; noted |

No pending grade affects the reading. The conditional form of R-2 is
exposed in the statement ("explicitly conditional statement", "Conditional
on L579(iv) (read live at its row)") and no conditional conclusion is
presented as unconditional.

## Findings

Severity scale: high = defeats a clause or the proof; medium = a real gap
the record must repair; low = wording or harness quality; info = note.

1. **Low, non-load-bearing — decorative leg in `bar_currency_witness.py`.**
   The exact bracket `m_0 < 4*m_1` and the pd flags are printed, not
   asserted (only depth, landing depth, g = 1 and THEOREM U are asserted;
   m_1 ≤ m_0 is enforced indirectly by `log2_bracket`'s assertion). Witness:
   flipping the printed clause leaves exit code 0. `main.py`'s docstring and
   `evidence/_index.md` describe the program as exhibiting the bracket; the
   printed values are True for all five d and the bracket is proved for all
   d in `_proof.md`, so the statement is unaffected. Recommend asserting
   the bracket and the flags. The printed `Q_0 = 3d' − 2g` is likewise not
   asserted (in general Q_0 ≥ 3d' − 2g; equality is observed).

2. **Low, non-load-bearing — "VACUOUSLY" is the wrong word.** The cofactor
   law is a theorem on every hop for every g, so adjoining it as a hypothesis
   restricts nothing on any hop; the truth is "identically satisfied", not
   vacuous (false antecedent). The fenced colon clause is true as stated
   and holds a fortiori beyond g = 1.

3. **Low, non-load-bearing — reading of the R-2 conclusion.** (i) The
   statement's chain "along the witness families the bank strictly
   decreases … so an infinite tail of such hops … hence a divergent orbit
   leaves the REGIME infinitely often" narrows the antecedent to
   strictly-decreasing witness hops while the conclusion is about the
   non-increasing regime; the proof handles the regime directly, so the
   conclusion is proved, but the statement's "so/hence" is valid only via
   the proof's general form. (ii) "Leaves … infinitely often" must be read
   as "infinitely many hops lie outside the regime" (the evidence's
   generalized-exit reading, including hops with no preceding regime
   stretch); under an in→out-transition reading the sentence would not be
   proved. Recommend the statement fix both readings in words.

4. **Low, non-load-bearing — unfenced label.** "THE CONFIGURATION THAT KILLS
   EVERY UNCONDITIONAL COST LAW" imports a door-side characterization into
   the theory statement; from the frozen subject it is a name for the
   regime, not a proved clause, and unlike R-1's rhetorical sentence it is
   not fenced to its colon clause. Recommend the same fence.

5. **Info, non-load-bearing — L428 in the citation list.** L428 stands open
   with no tier. The proof cites it as attribution only and re-derives the
   cofactor law in one line from THEOREM U, so (e) is met without it. The
   grader should confirm the card's dependency metadata (which I did not
   read; `depends_on` incidentally seen to include L428) does not present
   it as load-bearing.

6. **Info, non-load-bearing — over-inclusive gate.** `main.py`'s GREEN rides
   on the probe's `all_pass`, which includes checks unrelated to L594
   (H-REC/H-DROP height laws, the CGN proxy, mandatory schedules, F1 length
   triggers). A failure there would redden L594's evidence without bearing
   on its statement; their passing adds nothing to L594. The census clause
   itself is pinned separately in `main.py` and reproduces.

7. **Info — mixed fire count.** The reported `wrong_divisor_plus fires=202674`
   is 202,661 census exits with gcd > 1 plus 13 schedule hops (the
   `mutations` counter is shared with `mandatory_schedules`). The statement
   says only "fires", so no mismatch; noted for anyone who later pins the
   number.

8. **Info, non-load-bearing — the "arbitrarily long stretches" fence.** Read
   as "not excluded by this claim" it is correct. Note that L579(ii)/(iii)
   do bound the length of a regime stretch on a divergent orbit in terms of
   its starting bank m_N and depth (non-increase and g = 1 put the stretch
   inside (iii)'s window hypotheses once the depth exceeds the threshold),
   so such stretches would need unbounded starting banks. Not a defect;
   a reading note so the fence is not taken as an existence claim.

9. **Info — docstring over-description.** `main.py` says it pins "the census
   counts R-1 cites", listing generalized exits and the three-way
   classification; R-1's statement cites only the hop count and the firing
   control. The extra pins reproduce and are harmless.

No finding is load-bearing. No finding refutes a clause of the statement or
defeats a step of the proof.

## Verdict

**refutation-failed.** Both parts survive: R-1 is a one-line consequence of
THEOREM U (tier 1) and holds on every gap-1 hop; R-2's bracket is proved for
every near-critical hop and its conclusion follows from L579(iv) (tier 1,
not stale) applied at exactly its statement with G = 1, M = m_N. The census
clause reproduces from the committed evidence and from an independent
recount along a different map, and the gate's checks demonstrably fail
under planted defects.

## Limitations

- The tightened read set excluded the rank-1 door, so "the door's refuting
  witness families" were identified with the constructions carried in the
  evidence (`bar_currency_witness.py`'s per-window family and the probe's
  `near_critical_staircase`); if the door defines the families differently,
  that is outside what I could check.
- Disjointness from the first cycle's attacks could not be stated (the
  first-cycle report was excluded and no route list was supplied); see the
  assignment note under Independence.
- The independent recount and mathematical checks live in scratch and are
  reproduced in Appendix A; they are not filed under `evidence/verify/`.
  If the integrator wants a durable independent leg, Appendix A is the
  source.
- R-2 is not independently checkable by counterexample search (no divergent
  orbit is known); its verification here is the re-derivation of the
  argument and of the exact premise reading.

## Independence facts

Fresh-context session, Claude Fable 5.1, given only the assignment and the
read set listed above; no authorship, collaboration or prior review of L594
or its premises; no communication received during the review; subject
frozen at `bfff36c3` and verified unchanged in the worktree and the live
checkout; one incidental grep exposure and one assignment gap disclosed
under Independence.

## Appendix A — independent code (standard library only)

### A.1 `recount_c_map.py` — census recount along the 3n+1 map

```python
from math import gcd

def seeds(seed_max=100_000):
    s = set(range(1, seed_max))
    s |= {27, 703, 26_623, 908_577_341, 670_617_279, 2**20-1, 2**20-3, 2**20-5,
          2**24-3, 2**24-5, 2**31-1, 2**61-1, 2**89-1, 2**101-1, 2**127-1,
          46_856_990_301_342_269}
    s |= {2**n - off for n in range(2, 201) for off in (1, 3, 5)
          if 2**n - off >= 1 and (2**n - off) & 1}
    return sorted(s)

def strip2(n):
    while n % 2 == 0:
        n //= 2
    return n

def hops_of(seed):
    """Yield (m, g, m') for every T-anchor hop from seed until the anchor at 1."""
    x = seed
    while x % 2 == 0:
        x //= 2
    m = strip2(x + 1)
    if x == 1:
        return
    while True:
        y = 3 * x + 1
        h = 0
        while y % 2 == 0:
            y //= 2
            h += 1
        x = y
        if h >= 2:            # T-anchor: preceded by an even T-value
            mp = strip2(x + 1)
            yield m, h - 1, mp
            m = mp
            if x == 1:
                return

def main():
    hops = cof_fail = exits = plus_control = gcd_gt1 = 0
    cls = {"g_ge_2_only": 0, "joint": 0, "bank_increase_g1": 0}
    for seed in seeds():
        for m, g, mp in hops_of(seed):
            hops += 1
            carry = 2**g - 1
            s = gcd(m, mp)
            if carry % s or (g == 1 and s != 1):
                cof_fail += 1
            if g == 1 and mp <= m:
                continue
            exits += 1
            if g >= 2 and mp > m:
                cls["joint"] += 1
            elif g >= 2:
                cls["g_ge_2_only"] += 1
            else:
                cls["bank_increase_g1"] += 1
            if s > 1:
                gcd_gt1 += 1
                if (2**g + 1) % s:
                    plus_control += 1
    print("anchor_hops", hops, "failures", cof_fail, "exits", exits, cls,
          "gcd>1 exits", gcd_gt1, "plus-control fires", plus_control)
    print("MATCH_PINNED", hops == 1_888_645 and cof_fail == 0
          and exits == 1_354_874 and cls == {"g_ge_2_only": 790_842,
          "joint": 197_827, "bank_increase_g1": 366_205} and plus_control > 0)

main()
```

Observed output: `anchor_hops 1888645 failures 0 exits 1354874
{'g_ge_2_only': 790842, 'joint': 197827, 'bank_increase_g1': 366205}
gcd>1 exits 202661 plus-control fires 202661`, `MATCH_PINNED True`.

### A.2 `math_checks.py` — THEOREM U, R-1, bracket, staircase, regime search

```python
from math import gcd

def v2(n): return (n & -n).bit_length() - 1
def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2

def anchors_T(seed):
    xs = [seed]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    return [(t, x) for t, x in enumerate(xs)
            if x & 1 and (t == 0 or not (xs[t-1] & 1))]

def hop_data(anc):
    for (t, x), (t2, x2) in zip(anc, anc[1:]):
        d = v2(x + 1); m = (x + 1) >> d
        d2 = v2(x2 + 1); m2 = (x2 + 1) >> d2
        yield d, m, t2 - (t + d), d2, m2

bad_u = bad_r1 = n = 0; lower_fail = None; equal = set()
for seed in range(1, 20000, 2):
    for d, m, g, d2, m2 in hop_data(anchors_T(seed)):
        n += 1
        assert g == v2(3**d * m - 1) >= 1 and d2 >= 1
        bad_u += m2 * 2**(d2 + g) != 3**d * m + (2**g - 1)
        bad_r1 += g == 1 and gcd(m, m2) != 1
        if g == 1 and m2 <= m and not m < 4 * m2 and lower_fail is None:
            lower_fail = (seed, d, m, d2, m2)
        if g == 1 and m2 == m:
            equal.add((d, m))
print(n, "hops; THEOREM U failures", bad_u, "; R-1 failures", bad_r1)
print("regime hop violating m < 4m' (bracket is NOT claimed there):", lower_fail)
print("g=1 hops with m' == m below 20000 (only 1->1 is possible):", equal)

def ceil_log2_3(d):
    k = 0
    while 2**k < 3**d: k += 1
    return k

def family(d):
    dp = ceil_log2_3(d); mod = 2**(dp + 1)
    m = (-pow(3**d, -1, mod)) % mod
    if v2(3**d * m + 1) != dp + 1: m += mod
    assert m & 1 and v2(3**d * m + 1) == dp + 1
    return m, dp

ok = True
for d in range(1, 121):
    m, dp = family(d)
    g = v2(3**d * m - 1); x2 = (3**d * m - 1) >> g
    d2 = v2(x2 + 1); m2 = (x2 + 1) >> d2
    ok &= g == 1 and d2 == dp and m2 < m < 4 * m2 and gcd(m, m2) == 1
    if d <= 40:  # literal orbit check for moderate d
        (t0, a0), (t1, a1) = anchors_T(2**d * m - 1)[:2]
        ok &= a0 == 2**d * m - 1 and a1 == x2 and t1 - (t0 + d) == 1
print("per-window family d=1..120 all clauses:", ok)

depths = [3]
for _ in range(8): depths.append(ceil_log2_3(depths[-1]))
word = sum(([1] * d + [0] for d in depths), [])
x = 0
for k in range(len(word)):            # bit-by-bit lift of the parity word
    for b in (0, 1):
        cand = x | (b << k); y = cand; good = True
        for j in range(k + 1):
            if (y & 1) != word[j]: good = False; break
            y = T(y)
        if good: x = cand; break
    else: raise AssertionError(k)
seed = x or 2**len(word)
xs = [seed]
for _ in word: xs.append(T(xs[-1]))
assert [v & 1 for v in xs[:-1]] == word
anc = [(t, v) for t, v in enumerate(xs[:-1]) if v & 1 and (t == 0 or not (xs[t-1] & 1))]
st = len(anc) == len(depths)
for (t, a), (t2, a2), de in zip(anc, anc[1:], depths):
    d = v2(a + 1); m = (a + 1) >> d; d2 = v2(a2 + 1); m2 = (a2 + 1) >> d2
    g = t2 - (t + d)
    st &= d == de and g == 1 and m2 < m < 4 * m2 and gcd(m, m2) == 1
    st &= m2 * 2**(d2 + g) == 3**d * m + 1
print("staircase", depths, "every hop regime+bracket+coprime:", st,
      "seed bits", seed.bit_length())
```

Observed output: `162979 hops; THEOREM U failures 0 ; R-1 failures 0`;
`regime hop violating m < 4m' …: (9, 1, 5, 3, 1)`; `g=1 hops with m' == m
…: set()`; `per-window family d=1..120 all clauses: True`; `staircase [3, 5,
8, 13, 21, 34, 54, 86, 137] every hop regime+bracket+coprime: True seed bits
369`.

### A.3 Planted controls (scratch copies of `evidence/`)

- A: `main.py` `"anchor_hops": 1_888_644` → `FAIL pinned:anchor_hops`,
  RESULT RED, exit 1.
- B: `exit_price_probe.py` line `if carry % s:` → `if (carry + 2) % s:` →
  `FAIL no_identity_or_scope_failures` (first witnesses `('cofactor', 23,
  0, 3, 15)`, `('cofactor', 27, 15, 3, 15)`), RESULT RED, exit 1.
- C: `bar_currency_witness.py` printed clause `s['m'] < 4 * t['m']` →
  `4 * t['m'] < s['m']` → prints False five times, exit 0 (cannot fail);
  inserting `assert s["m"] < 2 * t["m"]` → `AssertionError: (6, 2711, 965)`.
- D: `in_regime = g <= 2 and mp <= m` → `FAIL pinned:generalized_exits =
  1011686`, `FAIL pinned:exit_class:g_ge_2_only = 447654`,
  `FAIL all_required_mutations_fire`, RESULT RED, exit 1.
