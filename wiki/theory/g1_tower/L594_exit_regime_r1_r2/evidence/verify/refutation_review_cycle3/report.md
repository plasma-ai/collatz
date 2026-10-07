---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_cycle3/report
title: L594 refutation review, cycle 3
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of L594 (R-1 cofactor
  vacuity at g = 1, R-2 divergent-side exit conditional on L579(iv)) by a
  fresh-context independent reviewer (Opus 5.5). Attacks: the trivial-cycle
  regime tail, the width of the g = 1 regime, the premise fit of L579(iv),
  a self-contained cofactor derivation, and an independent accelerated-hop
  census and 3-adic witness rebuild. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-10-07T21:05:03Z
updated: 2026-10-07T21:05:03Z
---

# L594 refutation review, cycle 3

***

## Subject

- **Reviewer.** Independent reviewer, model Opus 5.5, in a fresh context with
  no prior exposure to L594. The reviewer is not the author of L594 and did not
  help construct it. The review is a single-claim tier-1 refutation-charge
  whole-claim review under `docs/verification.md`, commissioned as a fresh blind
  cycle on a repaired statement; no earlier cycle's attacks were supplied or
  read.
- **Frozen subject (frozen 2026-10-07).** The `statement:` field of
  `wiki/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` and
  `wiki/theory/g1_tower/L594_exit_regime_r1_r2/_proof.md`, with the evidence
  program in `wiki/theory/g1_tower/L594_exit_regime_r1_r2/evidence/`
  (`main.py`, `bar_currency_witness.py` and `exit_price_probe.py`; excluding
  the evidence `_index.md` and `evidence/verify/`), the statement fields and
  standing rows of L379, L577, L579 and L428, and no library sources. Read
  through the commissioner's extraction `tmp/review_L594/subject.md` (ignored
  scratch), examined 2026-10-07.
- **Claim scope and convention.** The whole statement field, parts R-1 and
  R-2 with their in-statement fences. Convention: L577's anchor vocabulary on
  the plus lane of the shortcut map `T` (`T(x) = (3x+1)/2` at odd `x`, `x/2`
  at even `x`): an anchor is a maximal odd-run start `x = 2^d m − 1`, depth
  `d = v_2(x+1) >= 1`, odd mantissa `m`; a hop runs to the next anchor with
  gap `g = v_2(3^d m − 1) >= 1` and obeys THEOREM U (L379),
  `m'·2^{d'+g} = 3^d·m + (2^g − 1)`. The near-critical regime is the set of
  hops with `g = 1` and `m' <= m`.
- **Independent code.** `independent_check.py` in this folder. Rerun from the
  repository root with
  `python3 wiki/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_cycle3/independent_check.py`
  (seconds; `--skip-census` omits the census leg). It needs only the Python
  standard library, uses exact integers throughout, and exits 0 iff every leg
  is green. It shares no code with the evidence program.

## Independence

The reviewer was separated from authorship: it received only the computed
assignment and worked from the frozen extraction. Read: the extraction
`tmp/review_L594/subject.md`; the three evidence programs named above;
`docs/verification.md` in full; `docs/anatomy.md` section "Tiers"; and, at verdict
filing, the rows of L29, L379, L428, L577 and L579 in `wiki/standing.md`. The
card file `wiki/theory/g1_tower/L594_exit_regime_r1_r2/_index.md`, the
evidence `_index.md` and the earlier records under `evidence/verify/` were not
opened.

The frozen subject stayed unchanged. The body of `_proof.md` on disk was
compared with the extraction's proof section and is identical; no subject file
was edited. Running `evidence/main.py` wrote its result file into the
git-ignored `evidence/output/` folder, which is not part of the subject.

Exposure, disclosed for the grader's ruling. (1) The command that read the
premises' standing rows matched L594's own row in `wiki/standing.md` as well,
so the reviewer saw that the card's front matter records status `proved` and
tier 1. This carries no mathematical content; it was seen after the subject
and evidence had been read and the evidence rerun, and no attack below
depends on it. (2) A directory listing showed that folders
`refutation_review_cycle1` and `refutation_review_cycle2` exist under
`evidence/verify/`; only their names were seen, and the assignment already
states that this is a fresh cycle on a repaired statement. No other excluded
material, message or broad search reached the reviewer.

## (a) Restatement

Work on any positive `T`-orbit, plus lane, in L577's anchor coordinates.

**R-1 (unconditional).** On every hop, `gcd(m, m')` divides the Mersenne
carry `2^g − 1`. Hence on every hop with `g = 1`, consecutive mantissas are
coprime. Every consequence of the cofactor law therefore holds automatically
on gap-1 hops, and the only content of "no cofactor-conditioned local law can
price the near-critical regime" is this: adding `gcd(m, m') | 2^g − 1` as a
hypothesis on each window or stretch does not rescue a local law that the
rank-1 door's witness families refute, because those families have `g = 1` on
every window and satisfy the hypothesis. Beside the statement, as
computational evidence only: on the committed default census, THEOREM U's
cofactor identity has zero violations on 1,888,645 anchor hops, and the wrong
control `gcd | 2^g + 1` fires.

**R-2 (conditional on L579(iv)).** (i) Along the witness families (the
single-window family and the iterated near-critical staircase), each hop has
`g = 1` and landing depth `d' = ⌈d·log2 3⌉`, and the bank strictly decreases
with the exact bracket `m_{i+1} < m_i < 4·m_{i+1}`. (ii) Any infinite tail of
regime hops (`g_n = 1`, `m_{n+1} <= m_n` for `n >= N`) on any orbit has
`g_n <= 1` and `m_n <= m_N`, a bounded-`(g, m)` anchor tail. (iii) L579(iv)
excludes such a tail on every divergent orbit, so, under that premise and
nothing stronger, every divergent orbit has infinitely many hops outside the
regime. Not claimed: any density of exits; finite regime stretches of any
length are not excluded on divergent orbits.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all".** Not applicable in substance: no density
  or almost-all statement occurs; R-2 explicitly disclaims exit density. Pass.
- **Induction that presupposes termination.** Pass. The tail step is not an
  induction: a non-increasing sequence of positive integers is bounded by its
  first term, which needs no termination.
- **Probabilistic or averaging heuristics as proofs.** Pass. The census is
  labelled computational evidence and the proof does not use it.
- **Circular use of an equivalent statement.** Pass. R-2 is a corollary of
  L579(iv); L579's statement neither cites L594 nor assumes any exit
  conclusion, and R-1 rests only on THEOREM U.
- **Exceptional sets dropped from density arguments.** Not applicable: no
  density argument.
- **Finite verification cited as more than base-case coverage.** Pass. The
  census (finite convergent orbit prefixes) supports only the census sentence,
  which states exactly its count. The witness families are finite
  constructions, and the claims about them are per-hop algebra proved for all
  `d`.
- **Relaxed or averaged system standing in for the actual objects.** Pass.
  The witness seeds are actual integers replayed under `T`; R-2 speaks of
  actual orbits through L579(iv).
- **Model-class transport instead of entailment.** Pass. R-1 is precisely the
  entailment check: THEOREM U already entails the cofactor law, so adjoining
  it adds no strength. No extension is classified by syntactic form.
- **Uniformity from finitely many instances.** Pass. The constant 4 in the
  bracket is proved for every `d` (it depends only on `2^{d'−1} < 3^d`), not
  read off the five listed `d`; the independent bracket leg checks it on
  `d = 1..60` as a check, not a warrant.
- **Extremal claims in the claim's own units.** Pass. The bracket is an exact
  integer ratio claim, and no sharpness is asserted. The independent leg
  checks `m' < m < 4m'` as integers and shows that each side fails once the
  landing depth leaves `⌈d·log2 3⌉` (`m < 4m'` at `d' + 1`, `m' < m` at
  `d' − 2`).
- **Consequence sentences are claim surfaces.** Pass, with one wording
  observation. Each "consequently / so / hence" was attacked separately:
  "every consequence ... satisfied identically" (true, since the law holds on
  every hop); "repairs nothing there" (true: a witness that refutes a law `L`
  and satisfies `H` refutes `H → L`); "so an infinite tail ... would have
  `g_n <= 1`, `m_n <= m_N`" (true, though it follows from the regime's
  definition, not from the witness bracket that precedes the "so"); "hence
  ... cannot persist", scoped by its colon clause to "infinitely many hops
  outside the regime" (true given L579(iv)).
- **Carry hypotheses actually used.** Pass. L579(iv) needs a fixed inventory
  `(G, M)`; the tail supplies `G = 1`, `M = m_N`, orbit-dependent but fixed
  along the tail, and L579(iv) quantifies over all integers `G, M >= 1`.
- **A composition inherits its unproved premises.** Pass. The consumed clause
  L579(iv) is asserted in L579's statement (tier 1); its own divergence input
  L29(i) is tier 1. The L428 citation is not load-bearing, because the proof
  derives the cofactor law in full from THEOREM U (see (c) and (e)).
- **Reproducibility notes are claims.** Pass for every claim surface of the
  statement, with finding F1 on an evidence docstring. `evidence/main.py` was
  rerun verbatim from the committed bytes: `RESULT GREEN`, about 25 s, with
  every pinned count reproduced (1,888,645 anchor hops; 1,354,874 generalized
  exits; 790,842 / 197,827 / 366,205) and the wrong-divisor control firing.
- **Verifier quotations are claims.** Not applicable to the reviewer: the
  card's standing text is outside the subject. Left to the grader.
- **Verdict words spelled in full.** Pass: refutation-failed throughout.
- **Certified-bracket functions fail loudly.** Pass. `log2_bracket` in
  `bar_currency_witness.py` has no iteration cap and asserts its bracket;
  `exit_price_probe.py` raises on its step cap and counts the orbit as a
  failure; no cap artifact can be returned as certified.
- **A harness leg with no failing input is decoration.** Finding F1 (minor,
  evidence only). Other legs have named failing inputs: the census fails on
  any THEOREM U or cofactor violation; the witness leg fails if the gap is not
  1 or a landing depth differs; the reviewer's bracket leg carries mutations
  that are required to fail.
- **A gate that reads caches instead of re-running.** Pass. `main.py`
  re-executes both probes, and its JSON read follows the probe run in the
  same invocation; if the probe failed and an older JSON remained, the
  nonzero exit code already forces `RED`.
- **2-adic conjugacy misuse** (Collatz-specific). Pass. The author builds the
  witnesses by forward 2-adic parity lifts and the reviewer by backward 3-adic
  CRT, but every seed is an integer replayed under `T`; no shift statement is
  transferred to integers.

The two neighbouring disciplines: no statistical inference is made, so the
correlated-samples discipline does not apply; each check is matched to its
coverage above (census to the census sentence only, the per-hop algebra to
the bracket and coprimality).

## (c) Weakest steps re-derived

**1. The witness bracket (R-2 (i)).** Let a hop have `g = 1` and
`d' = ⌈d·log2 3⌉`. Since `3^d` is odd and `d >= 1`, `3^d` is never a power
of two, so `2^{d'−1} < 3^d < 2^{d'}`. THEOREM U at `g = 1` gives
`m'·2^{d'+1} = 3^d·m + 1`. Decrease: `3^d·m + 1 < 2^{d'}·m + 1 <= 2^{d'+1}·m`
because `2^{d'}·m >= 1`, so `m' < m`. Bound:
`3^d·m = m'·2^{d'+1} − 1 < m'·2^{d'+1}` and `3^d > 2^{d'−1}` give
`m < 4·m'`. Both sides use the exact landing depth: at `d' + 1` the factor
becomes 8 and `m < 4·m'` fails, and at `d' − 2` the bank increases, so
`m' < m` fails. The independent leg confirms all three (12,000 hops at the
true depth and at `d' + 1`, 11,600 at `d' − 2` with `d >= 3`). The step is
sound; it depends on the witness families landing exactly at `⌈d·log2 3⌉`,
which both families in the evidence do by construction, as the reviewer's
independent rebuild confirms.

**2. The tail and the premise fit (R-2 (ii)-(iii)).** On a divergent orbit
the anchors are infinite (the orbit can be neither eventually all odd, since
the run law decrements depth by one per odd step, nor eventually all even),
so the hop sequence is infinite past the first anchor. If every hop from
index `N` on is a regime hop, then `g_n = 1 <= 1` and `m_{n+1} <= m_n`, so
`m_n <= m_N` for all `n >= N`; both `m_n` and `m_{n+1}` stay within
`M = m_N`. That is exactly L579(iv)'s forbidden object with `G = 1` and
`M = m_N`, and L579(iv) excludes it on every divergent positive `T`-orbit
with no further hypothesis. Hence the set of non-regime hops is infinite.
The non-strict `<=` matters: the trivial cycle shows that an infinite regime
tail with constant bank exists on a convergent orbit (see (d)), so no
stronger, divergence-free version holds.

**3. The cofactor law and vacuity (R-1).** Put `s = gcd(m, m')`,
`m = s·a`, `m' = s·b`. THEOREM U becomes
`s·(b·2^{d'+g} − a·3^d) = 2^g − 1`, so `s | 2^g − 1`; at `g = 1`, `s = 1`.
This derivation is complete within the proof and uses only THEOREM U, so
L428 is cited for attribution only. Vacuity: since the law holds on every
actual hop, a hypothesis `H` = "the law holds on each hop of the window" is
true on every actual window. If a family `W` of actual windows refutes a
local law `L`, then `W` satisfies `H` and still violates `L`, so `W` refutes
`H → L`. This needs no fact about the door beyond its witnesses being actual
hops, and at `g = 1` it holds even for abstract schedules that satisfy
THEOREM U, by the same algebra.

## (d) Strongest attack

**Attack: an infinite regime tail, and the width of the regime.** The
strongest route to refuting R-2 is to find an infinite run of regime hops, or
to show that the regime is wider than the witness bracket and that the tail
argument silently uses the bracket.

- The trivial cycle `1 → 2 → 1` is an infinite tail of regime hops: from the
  anchor `x = 1` (`d = 1`, `m = 1`) the hop has `g = v_2(3 − 1) = 1`,
  `d' = 1`, `m' = 1`, so `g = 1` and `m' = m`. This is the only hop with
  `g = 1` and `m' = m`: coprimality forces `m = m' = 1`, and
  `2^{d'+1} = 3^d + 1` has only the solution `d = 1`, `d' = 1`. It does not
  refute R-2, because the orbit is convergent and R-2 speaks only of
  divergent orbits through L579(iv). It does show that the statement must use
  non-strict `m_{n+1} <= m_n` and must lean on divergence, which it does.
- The regime is wider than the witness families. The independent `regime`
  leg shows that at `g = 1` the bank is non-increasing exactly when
  `d' >= ⌈d·log2 3⌉ − 1`; at `d' = ⌈d·log2 3⌉ − 1` (714 such hops in the
  sweep) the bracket is `m' <= m < 2m' + 1`, not the witness bracket. If
  the tail argument needed the witness bracket, the regime hops at
  `⌈d·log2 3⌉ − 1` would escape it. It does not: the proof uses only
  non-increase, which every regime hop satisfies by definition, and claims
  the bracket only along the witness families. The attack fails.
- The premise fit of L579(iv) was attacked for hidden extra hypotheses: a
  depth floor, a distinct-values requirement, a bound needed on `m_{n+1}` as
  well as `m_n`, or an initial-segment exclusion. L579(iv) as stated carries
  none of these: its depth growth comes from divergence inside its own proof,
  and the tail bound covers `m_{n+1}`. The attack fails.

**Census reproduction.** The census sentence was attacked by recounting it on
a structurally different route. The author's probe builds the full `T`-orbit
list and finds anchors by scanning `v_2(x_k + 1)` for odd-run starts. The
reviewer's leg never materializes the orbit: it iterates the accelerated hop
map `x ↦ (3^d·m − 1)/2^g` from the first odd value to the anchor 1. A bug in
odd-run start detection, in the time indexing of anchors, or in the treatment
of the orbit horizon (first hit of 1 plus the padded tail) cannot affect both
routes the same way. On the same 100,554-seed corpus the reviewer obtains
1,888,645 anchor hops, zero THEOREM U and zero cofactor violations, 899,976
gap-1 hops all coprime, 1,354,874 generalized exits split
790,842 / 197,827 / 366,205, and 202,661 hops with `gcd > 1`. The
wrong-divisor control fires on all 202,661 and is never silent, as it must
since `gcd(2^g − 1, 2^g + 1) = 1`. The witness families were rebuilt by
backward 3-adic CRT on the last mantissa, not the author's forward 2-adic
parity lift; on the five per-window seeds (`d = 6, 10, 20, 40, 80`) and the
nine-anchor staircase (depths 3, 5, 8, 13, 21, 34, 54, 86, 137; a 369-bit
seed), every hop replayed under `T` has `g = 1`, the stated landing depth,
coprime mantissas and `m_{i+1} < m_i < 4·m_{i+1}`.

## (e) Dependencies

Consumed rows, derived again from the frozen statement and proof:

- **L379** (THEOREM U, the per-hop identity), load-bearing for R-1 and R-2.
  Standing at filing: proved, tier 1, no stale mark.
- **L577** (anchor vocabulary, the hop stream being THEOREM U's stream),
  load-bearing as the setting. Standing at filing: proved, tier 1, no stale
  mark.
- **L579(iv)** (tail exclusion on divergent orbits), load-bearing for R-2,
  which is stated as conditional on it. Standing at filing: proved, tier 1,
  no stale mark.
- **L428** (the `cofactor_divides_carry` lead), cited "as machinery, never
  re-minted". Standing at filing: open, no tier. It would fail (e) if it
  were load-bearing. It is not: the proof derives `s | 2^g − 1` in full from
  THEOREM U (step 3 of (c)), so the citation is attribution and the
  derivation stands without it.

Rows mentioned but not consumed directly: **L29(i)** is named in the proof
only as the divergence input inside L579(iv) ("consumed there ... and
nowhere else"); standing at filing: proved, tier 1, no stale mark. The
"rank-1 door" is a research page, not a ledger row; its witness families are
carried by the evidence program and were rebuilt independently. The
commissioner's list (L379, L577, L579, L428) omits no consumed row.

R-2 is an explicitly conditional statement whose hypothesis L579(iv) stands
at tier 1, and the statement labels it conditional ("under that conditional
and nothing stronger"); no conditional conclusion is presented as
unconditional. Dependency reading used: the live `wiki/standing.md` rows read
on 2026-10-07 at verdict filing.

## Findings

- **F1 (minor, evidence only; not verdict-bearing).** `evidence/main.py`'s
  docstring says that `bar_currency_witness.py` establishes, for
  `d = 6, 10, 20, 40, 80`, that "both endpoints [are] globally pd, and the
  exact bracket `m_1 < m_0 < 4*m_1`". The probe asserts `g = 1`, the landing
  depth, THEOREM U and (inside `log2_bracket`) `m_1 <= m_0`, but it only
  prints the pd flags and `m_0 < 4*m_1`; its exit code, and so `main.py`'s
  `GREEN`, would not change if either were false. Those two clauses of the
  docstring have no failing input. On the rerun both print `True` for every
  `d`, `m_0 < 4·m_1` is proved in the proof for every `d`, and pd is not
  part of L594's statement, so no statement surface is affected. Repair:
  assert `s['m'] < 4 * t['m']`, `t['m'] < s['m']` and both pd flags in
  `bar_currency_witness.py`.

Observations (not findings): (i) the mutation tallies that `main.py` reads
include the probe's schedule replays (one of which re-runs the census seed
908,577,341), so the printed wrong-divisor count 202,674 exceeds the census
count 202,661; the statement says only that the control fires, which holds
on the census alone. (ii) In R-2 the connective "so" ties the infinite-tail
bound to the witness bracket, while the bound actually follows from the
regime's definition; the sentence it introduces is true as stated.

## Verdict

**refutation-failed.** R-1 is a complete one-substitution consequence of
THEOREM U, and its vacuity clause is true in the scoped reading it fixes. R-2
is a correct composition: the witness bracket is proved for every depth, and
the exit conclusion follows from L579(iv) with `G = 1`, `M = m_N`, with its
conditional status exposed. The census sentence reproduces exactly on rerun
and on a structurally different route. Every consumed load-bearing premise
stands at tier 1 with no stale mark at filing. One minor evidence-harness
finding (F1) does not touch the statement or the proof.
