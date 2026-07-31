# Repair-wave verification report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_repair_wave`.
- **Audited branch:** `main.collatz.g1`.
- **Frozen commit:** `751891a6a4575e086cbe9e7ea2bed24015b5cf2f`.
- **Read discipline:** every subject byte was extracted with path-scoped
  `git archive` from the frozen commit into
  `.fractal/main.collatz.g1.verify_repair_wave/tmp/pin`; no subject was read
  from the working tree. The initial archive is
  `.fractal/main.collatz.g1.verify_repair_wave/tmp/pin.tar`, SHA-256
  `2667ed2e4332d51cf1025407785e7ff0a2bb0094375273b1c5e5092342d1ca25`.
  Exact cited lead paths were subsequently extracted from the same commit.
- **Docket roots read:**
  - `math/g1_tower/L600_post_tape_universality/` — `_index.md`,
    `_proof.md`, and the complete `evidence/` tree.
  - `math/g1_tower/L601_tape_infinitude_form/` — `_index.md`,
    `_proof.md`, and the complete `evidence/` tree.
  - `math/g1_tower/L599_record_skeleton_package/` — `_index.md`,
    `_proof.md`, and the complete `evidence/` tree.
  - `math/g1_tower/L428_shared_break_ledger/` — `_index.md` and the complete
    `evidence/`, `leads/`, `doors/`, and `routes/` trees; there is no
    `_proof.md`.
- **Reached spare roots read:** complete card, proof, and evidence trees for
  `math/g1_tower/L578_clearance_financing_cap/`,
  `math/g1_tower/L579_bounded_recycling_exclusion/`, and
  `math/g1_tower/L580_bounded_bank_sunit_exclusion/`.
- **Other frozen roots read:** the L600/L601/L599/L428 rows of
  `math/lemmas.md`; the exact cited
  `math/spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/`
  and `.../flat_face_bank_price/` trees; and the reports of record
  `.fractal/main.collatz.g1.verify_tape_pair/REPORT.md` and
  `.fractal/main.collatz.g1.verify_spine_pass/report/verdict_report.md`.
- **Audit law read:** `wiki/nodes/verify.md`, especially the canonical
  checklist and report contract.
- **Local harness:** `.fractal/main.collatz.g1.verify_repair_wave/harness/`.
  Exact commands are in `harness/README.md`; printed runs and JSON are in
  `harness/runs/`. All claim-bearing calculations use integers or
  `Fraction`.

Exact bounded harness rerun from the repository root:

```sh
PY=.fractal/main.collatz.g1.verify_repair_wave/tmp/venv/bin/python
H=.fractal/main.collatz.g1.verify_repair_wave/harness
P=.fractal/main.collatz.g1.verify_repair_wave/tmp/pin
$PY $H/disjoint_docket.py --claim L600 --word-bits 7 \
  --boundary-hops 32 --witness-depth 24 \
  --output $H/runs/L600_disjoint.json
$PY $H/disjoint_docket.py --claim L601 --boundary-hops 32 \
  --linear-length 384 --output $H/runs/L601_disjoint.json
$PY $H/disjoint_docket.py --claim L599 --seed-max 400 \
  --step-cap 2000000 --tail-steps 96 --boundary-hops 12 \
  --output $H/runs/L599_disjoint.json
$PY $H/disjoint_docket.py --claim L428 --schedule-blocks 120 \
  --hop-depth-max 7 --hop-mantissa-max 511 --boundary-hops 8 \
  --output $H/runs/L428_disjoint.json
$PY $H/surface_attacks.py --pin-root $P --subprocess-timeout 120 \
  --output $H/runs/surface_attacks.json
$PY $H/spare_surface_recheck.py --pin-root $P \
  --subprocess-timeout 120 --output $H/runs/s1_surface_recheck.json
```

Fresh author reruns used the same interpreter and each frozen evidence
directory as its working directory:

```sh
$PY $P/math/g1_tower/L600_post_tape_universality/evidence/main.py
$PY $P/math/g1_tower/L601_tape_infinitude_form/evidence/main.py
$PY $P/math/g1_tower/L599_record_skeleton_package/evidence/main.py
$PY $P/math/g1_tower/L599_record_skeleton_package/evidence/main.py 20000
$PY $P/math/spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/evidence/main.py 40000
$PY $P/math/g1_tower/L428_shared_break_ledger/evidence/verify/main.py \
  --blocks 160 --saturation-hops 8 \
  --output .fractal/main.collatz.g1.verify_repair_wave/tmp/execute/l428_verify_fresh_results.json
$PY $P/math/g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence/main.py
$PY $P/math/g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/evidence/main.py
```

The full-subject verdicts are: L600 **refuted-as-stated**, L601
**refuted-as-stated**, L599 **refuted-as-stated**, and L428
**refuted-as-stated**. The reached s1 surface rechecks L578, L579, and L580
are each **refutation-failed**. These words are verdicts only.

## Independence

- **Committed isolation:** at filing, `git diff --quiet` over all paths
  outside this vehicle returned 0. `git status --short --branch` showed only
  the vehicle's own untracked seed directory. `git log --merges
  main.collatz.g1..HEAD` printed no merge.
- **Merge base:** `git merge-base HEAD main.collatz.g1` printed
  `751891a6a4575e086cbe9e7ea2bed24015b5cf2f`, unchanged from PREPARE.
  The parent had advanced outward to
  `265b06c1730996f1e9fbe9a286cab8ea9c58278a`; no parent byte entered this
  branch.
- **Pin resolution:** `git cat-file -t
  751891a6a4575e086cbe9e7ea2bed24015b5cf2f` printed `commit`.
- **Frozen artifact:** the audited files came from the path-scoped archive
  above, not the working tree. The four isolation command outputs are
  preserved in `tmp/execute/isolation_at_filing.out`.
- **Subscriptions:** `fractal radio subs --json` printed `[]` at first PLAN
  and again at filing. No subscription was created.
- **Inbox seal:** the sole arrival was UUID `7069B892`, sender
  `main.collatz.g1`, priority 6, subject
  `Commissioning: docket #6 repair-wave verify, pin 751891a6`. Its body was
  never opened or acted on. No other UUID arrived. Metadata is preserved at
  `tmp/execute/inbox_metadata_at_filing.json`.
- **Live dependency read:** immediately before filing,
  `git show main.collatz.g1:math/lemmas.md` was saved read-only as
  `tmp/execute/live_ledger_at_filing.md`, SHA-256
  `77f8d54af60c67158612e26e64d1fa758097630892c4ad62dd297c3379b12f28`.
  No merge was performed.

## L600 (a) Restatement

For the shortcut map \(T\), the inverse-cylinder recurrence determines the
unique parity-cylinder residue \(R_N\) and its successive seed bit
\(\eta_N\). THEOREM 1 says every finite odd-start parity word is realized
after the binary tape of a Mersenne seed \(2^{2q}-1\). LEMMA A makes the bank
direction positional once \(m\ge 2^g-1\); LEMMA B makes finite depth/run data
positional but fences pd and clearance by the attaining-index qualifier;
LEMMA C proves eventual constancy of the finite-window 3-adic writes.
THEOREM 2 realizes the word and zeros every in-window access payment, and
asserts eventual stability only for the bank/exit/write inventory and
completed finite runs. The repaired CLEARANCE FENCE expressly denies
eventual pd or clearance stability and gives
\(W_r=(1,0,0,1^r,0)\), \(Q_0\ge3r-4\). The corollary excludes only
finite-window positional antecedents from forcing positive access.

The full subject also includes the evidence prose and its claim that the
aggregate exits nonzero on any assertion failure.

## L600 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found in the repaired
  theorem.** The bank/write statement says “for all large \(t\),” and the
  clearance exception is explicit.
- **induction that presupposes termination — not applicable.** All induction
  is finite cylinder or finite-word recursion.
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.** The proof is congruence, valuation, and exact orbit algebra.
- **circular use of a statement equivalent to Collatz — not found.** The
  package constructs positive finite windows and proves an obstruction; it
  assumes no termination theorem.
- **exceptional sets dropped from density arguments — not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.** THEOREM 1 constructs an actual positive integer
  representative for every word.
- **finite verification (~2^71) cited as more than base-case coverage — not
  found in the proof.** The finite tables are evidence, not the proof of
  universality. Their separate coverage failure is below.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — failed on the evidence surface.** The evidence docstring infers fixed pd
  and clearance throughout the infinite \(q\)-class from one finite parity
  word.
- **Consequence sentences are claim surfaces — failed.** Frozen
  `extended_post_tape.py:7-10` still says every in-window “pd flag and
  clearance” is fixed, exactly the excised false consequence.
- **Sequence quantifiers carry inventory bounds in the claim text — passed
  on the card, failed in that evidence sentence.** The card fences completed
  in-window runs and future-reading quantities; the docstring drops the
  attaining-index inventory.
- **Reproducibility notes are claims — failed.** The aggregate driver says
  it exits nonzero on any assertion failure
  (`evidence/main.py:1-7`), but `extended_post_tape3.py:25-31,78-85` merely
  prints its truth values.
- **Verdict words spelled in full — passed.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed for the local
  leg, failed for the frozen print-only legs.** The local \(q=5\) high-bit
  flip to \(69\) is rejected; the frozen residue/access prints can be made
  false without affecting the aggregate.

The evidence-tests-its-own-clauses discipline fails at the print-only
residue/access legs. The ensemble-deduplication discipline is not applicable.

## L600 (c) Weakest steps

1. The map \(f(q)=(9^q-1)/8\) is a 2-adic isometry: its difference quotient
   is odd. Thus every odd cylinder residue has one odd \(q\bmod 2^H\).
   `harness/disjoint_docket.py` reconstructed 127 cylinders through
   \(H=7\) by binary Hensel lifting, then checked the actual post-tape word.
2. LEMMA A follows directly from
   \(m'2^{d'+g}=3^dm+(2^g-1)\). LEMMA C is legitimate only because the
   finite numerator has a nonzero 3-adic limit; it gives finite-window write
   stability, not a future maximum.
3. For the fixed \(H=2,w=(1,0)\) family, the compatible longer word has a
   run of depth \(r\) at time 3 after exit \(e=1\), giving the direct lower
   bound \(3r-2(3-1)=3r-4\). The disjoint leg reached \(r=24\), lower bound
   68. This defeats the old stability clause but agrees with the repaired
   fence.

## L600 (d) Strongest attack

The old docket-#3 clearance counterexample does **not** refute the repaired
card: the card now states it as the CLEARANCE FENCE, excludes pd/clearance
from THEOREM 2(3), and excludes them from the corollary's conditioning class.
The mathematical survivors passed the disjoint affine/Hensel route on all
twelve \(2^N-1,2^N-3,2^N-5\) inputs for
\(N=32,64,128,256\).

The full frozen package nevertheless falls. In a scratch copy,
`harness/surface_attacks.py` shifted all four predicted 3-adic residues and
changed both access values from 0 to 1. The output printed four
`constant & correct: False` lines and two false access rows, yet exited 0
and ended `POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS`. The exact
result is `harness/runs/surface_attacks.json`; the fresh unmutated author run
is `tmp/execute/l600_author_main.out`. This is independent of, and stronger
than, merely observing the stale docstring.

## L600 (e) Dependencies

At filing, L577, L379, and L326 were `proved` with numeric cell 1 and no
stale mark. L577 supplies the anchor vocabulary, L379 supplies only THEOREM
U's hop identity, and L326 supports the explicitly named cross-horn fence.
L527 is the refutation target/definition of the open horn, not an unproved
premise. The repaired proof does not consume L601 or any later row. Thus the
mathematical dependency check passes; the verdict falls on L600's own
evidence and consequence surfaces.

## L600 Verdict

**refuted-as-stated.** The repaired mathematical statement correctly excises
clearance stability, but the full frozen evidence tree reasserts it and its
aggregate silently accepts six deliberately false outputs.

## L601 (a) Restatement

For an infinite parity word \(w\), define its compatible 2-adic seed
\(\nu(w)\), cylinder carry \(C_N\), \(S_N\), and
\(P_N=3^{O_N}/2^N\). The exact affine identity
\[
x_N=P_N(n+S_N)
\]
gives, for a fixed positive integer seed,
\[
P_N(1+S_N)\le x_N\le nP_N(1+S_N),
\]
so DIV* is exactly divergence. Finite binary expansion of \(\nu(w)\) is
equivalent to a nonnegative integer realizer; DIV* rules out zero. Hence
L527 counterexamples are exactly the DIV*+H1 words whose \(\nu\) has finite
binary support, and L527 is equivalent to TIF*. The card separately proves
H1 implies divergence for a positive integer orbit and proves, in place,
the bank-direction lemma needed after L600's excision; L600 is only
corroborative, not a premise.

## L601 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found in the card.**
- **induction that presupposes termination — not applicable.**
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.** The
  result is an equivalence formulation and claims no kill.
- **exceptional sets dropped from density arguments — not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.** The finite-support direction reconstructs an integer and
  then checks its actual \(T\)-word.
- **finite verification (~2^71) cited as more than base-case coverage —
  failed on the evidence note.** Four positions in each of two fixed
  \(K=40\) templates are described as “rising without bound.”
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not found in the proof.** The displayed templates are evidence
  only; the exact sandwich proves the actual-orbit equivalence.
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — failed.** `evidence/divergence_is_positional.py:72-90` samples four
  points and makes no monotonicity or asymptotic assertion before printing
  the unbounded-growth sentence.
- **Consequence sentences are claim surfaces — failed.** The evidence
  `_index.md` says the finite template magnitudes rise without bound, beyond
  what its program checks.
- **Sequence quantifiers carry inventory bounds in the claim text — passed
  on the card, failed on the template note.** The card's limits are genuine
  \(N\to\infty\) statements; the note suppresses \(K=40\) and the four-mark
  inventory.
- **Reproducibility notes are claims — failed.** The aggregate's promise to
  exit nonzero on any check failure is false for the sampled-growth claim.
- **Verdict words spelled in full — passed.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed locally,
  failed for the frozen growth print.** The local shifted-carry input fails
  at seed 3, prefix 1. The frozen template print has no input on which its
  “unbounded” conclusion turns red.

The evidence-tests-its-own-clauses discipline fails at the finite-template
conclusion. Ensemble deduplication is not applicable.

## L601 (c) Weakest steps

1. The fixed-factor sandwich is exact and is sufficient in both directions:
   multiplication by fixed \(n\ge1\) preserves tending to infinity.
   `harness/runs/L601_disjoint.json` checks it on all twelve standing
   skeletons, plus \(\nu=0\) and eventually-zero boundaries.
2. Prefix-compatible residues converge to \(\nu\); finite binary support
   gives a nonnegative integer. If that integer were zero then the word
   would be all even and DIV* would decay, so the realizer is positive.
   Conversely every positive integer word has exactly that finite
   expansion.
3. H1 implies divergence without L600: H1 and pd recurrence give arbitrarily
   large values by \(x\ge2^d-1\); if the positive integer orbit did not tend
   to infinity, a bounded value would recur, making the deterministic orbit
   eventually periodic and bounded, contrary to H1. The inlined
   bank-direction algebra is proved directly from THEOREM U.

## L601 (d) Strongest attack

The old batch edge into L600's excised clearance clause is absent from
`depends_on` and absent from the proof's logical chain. The old
`tape_infinitude.py` “never terminates” language is also repaired to a finite
table reading.

The remaining evidence overclaim is executable. The local attack reversed
the four sample positions. Both reported magnitude lists became strictly
decreasing:
\([487,234,110,51]\) and \([2829,1346,622,285]\). The program retained
“rising without bound,” exited 0, and the aggregate printed
`TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS`. See
`harness/runs/surface_attacks.json` and the raw mutation output
`tmp/execute/l601_mutated_author_main.out`. The exact affine/TIF* core
survived the structurally disjoint route.

## L601 (e) Dependencies

L577 and L379 were `proved` with numeric cell 1 and no stale mark. L527
provides the well-defined target horn and kernel definition, not an assumed
kill. L600 is not declared and is not consumed: the bank lemma is proved
where used. Thus the repaired batch edge satisfies the ordering rule
independently of L600's verdict. The failure is internal to L601's evidence
surface.

## L601 Verdict

**refuted-as-stated.** The \(\nu\)/DIV*/TIF* equivalence, the H1-to-DIV*
note, and the inlined bank lemma survived, but the finite-template evidence
still claims an infinite conclusion and accepts a decreasing mutation.

## L599 (a) Restatement

The plus-lane record package asserts: (a) the mandatory score decrement;
(b) the first future anchor-score maximum is exactly the first later pd
anchor, with the clearance identity and disjoint pd witness windows; (c)
the pd clearance cap and the L578 financing imports; (d) the exact positive
Mersenne carry telescope and L579 error bound; (e) every tied maximum
attainer is pd; (f) the reset iff only on \(Q_i>0\), tie-safe; (g) the
terminal-reset deferral identity with \(h\) the immediately previous
all-anchor; and (h) the cited score/bank identity. The repaired card is
explicitly plus-lane only and carries the twin cycle
\(5\to7\to10\to5\), factor \(8/9\), against the plus factor \(10/9\).

## L599 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found.**
- **induction that presupposes termination — not applicable.**
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.** The
  package is bookkeeping and claims no kill.
- **exceptional sets dropped from density arguments — not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.**
- **finite verification (~2^71) cited as more than base-case coverage — not
  found.** The finite evidence supports separately proved identities.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — not found.**
- **Consequence sentences are claim surfaces — passed mathematically.** The
  reset, tie, \(Q=0\), predecessor, scope, and twin consequences are all
  explicitly fenced.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  Pairwise-distinctness is attached to the telescope segment; positivity is
  attached to the reset face.
- **Reproducibility notes are claims — passed.** Fresh default and
  20,000-bound runs printed zero failures with all four controls firing;
  the flat-face run printed 347,947 hops and no failure.
- **Verdict words spelled in full — passed.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed.** Named
  inputs are seed 3 for dropping \(Q>0\), seed 27 for the wrong predecessor,
  a dropped \(3^t\) factor, and the exact twin cycle for the sign.

Both pointed disciplines pass on the mathematical/evidence clauses. The
failure below is the separate dependency contract.

## L599 (c) Weakest steps

1. Direct comparison of every later anchor score shows that the first
   maximum attainer is the first later pd anchor; any earlier pd anchor
   would dominate it. The same argument makes every tied maximum attainer
   pd.
2. Clipping loses argmax information at \(Q=0\): seed 3 has \(Q=0\), raw
   reset margin \(-3\), and a pd next anchor. At \(Q>0\), the reset term
   attains iff that next anchor is pd. Seed 27 also verifies the inclusive
   tie and that (g)'s \(h\) is the previous all-anchor, not previous pd
   anchor.
3. THEOREM U gives the positive factor and the score/bank equality
   algebraically. On the twin cycle the carry sign reverses, producing
   \(8/9<1\), so no sign-blind transfer survives. The repaired card states
   exactly this boundary.

## L599 (d) Strongest attack

The old docket-#3 twin counterexample no longer refutes the card:
`_index.md:65-74` states it verbatim and limits (a)–(h) to the plus lane.
The node-local route used direct all-later comparison rather than the
author's suffix dynamic program. It checked 199 odd seeds, 7,639
preperiodic steps, 2,105 anchors, and all twelve standing skeletons; all
(a)–(h) checks passed. Seed 27 gave the wrong predecessor value 16 against
\(Q=10\), and the twin factors were exactly \(8/9\) and \(10/9\).

The strongest successful attack is the dependency field, not the repaired
mathematics.

## L599 (e) Dependencies

L577 and L379 were `proved` with numeric cell 1 and no stale mark. L527 is
used for the pd definition/target vocabulary, and the cited
`flat_face_bank_price` identity was independently rederived.

But `_index.md:78` declares L578 and L579, and the statement expressly
imports L578(a)–(d) in part (c) and L579(vi) in part (d). At filing both
rows were `proved` with numeric cell 0. They are load-bearing premises, so
the full card fails (e) outright. The later s1 rechecks below cannot repair
the binding order: a batch-internal citation must pass **before** its
consumer, while L599 precedes the spare lot.

## L599 Verdict

**refuted-as-stated.** The corrected twin scope and plus-lane mathematics
survived; the full repaired card still consumes two ineligible rows and
therefore fails the mandatory dependency audit.

## L428 (a) Restatement

The headline equivalence is
\[
\mathrm{H1}\iff Q_r\to\infty\quad\text{along pd anchors},
\]
not anchor-depth divergence and not clearance on all anchors. The two
record-margin schedules prove only non-entailment over abstract structural
laws and are fenced from integer-orbit realizability. THEOREM U gives the
per-hop coset form; the cofactor law prices repeated mantissas; L381's LOCK
is used only in its stated regime. Cycles close through L379's ledger,
whereas divergent orbits still need a rate law. The full card additionally
calls L579's bounded-bank/bounded-gap exclusion its first fragment. The
repaired standing gives the same five-row roster in all three places and
marks the L579 read provisional pending a fresh pass.

## L428 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found.** H1 uses the
  eventually-every pd-anchor quantifier.
- **induction that presupposes termination — not applicable.**
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.** The
  divergent-side rate law remains named and open.
- **exceptional sets dropped from density arguments — not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.** Cosets are literal consequences of THEOREM U, and the
  schedules are not promoted to integer orbits.
- **finite verification (~2^71) cited as more than base-case coverage — not
  found.** Infinite schedule envelopes have closed formulas.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not found.** The abstract schedules support only their stated
  structural non-entailments.
- **Model-class transport instead of entailment — passed.** Missing seed,
  value, and mantissa data are explicit.
- **Uniformity over an infinite family asserted from finitely many instances
  — not found.** First-difference formulas prove both schedule families.
- **Consequence sentences are claim surfaces — passed internally.** The
  roster is consistent, the actual-orbit relation remains open, and the
  L579 read is called provisional.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  Clearance is along pd anchors; the bounded-corner fragment fixes its bank
  and gap inventories.
- **Reproducibility notes are claims — passed.** The keeper, record-margin,
  and cofactor runs all reran; the first two JSON snapshots byte-matched.
- **Verdict words spelled in full — passed.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed.** Named
  failures include block 3 for \(2i\mapsto2i-1\), block 2 for all-anchor pd,
  \(2^{32}-1\) for \(x+1\mapsto x-1\), and the trivial hop for reversed
  carry.

Both pointed disciplines pass on the repaired mathematical/evidence
surfaces. The strict dependency failure remains separate.

## L428 (c) Weakest steps

1. L577(E) gives the equivalence with clearance tending along pd anchors.
   Neither abstract schedule has enough arithmetic data to contradict it.
2. Taking \(v_2\) of THEOREM U is exact because the landing mantissa is odd;
   reducing modulo \(\gcd(m_k,m_{k+1})\) gives the cofactor price. No
   unpriced freshness claim remains.
3. The cycle ledger is a cycle-only identity. The bounded-corner divergent
   fragment can be rederived from the elementary L579 window exclusion, but
   it does not yield the missing rate law on the unbounded-bank/gap face.

## L428 (d) Strongest attack

The old schedule-scope and roster attacks failed: the card fences abstract
schedules from actual orbits, and the roster string
`L577, L578, L579, L580, this row` occurs consistently. Fresh evidence
printed 17 record-margin checks, 77,245 cofactor hops, and all twelve
standing skeletons. The independent algebraic route generated 1,767 valid
THEOREM-U words and confirmed the coset/cofactor laws.

The strict dependency attack succeeds. `_index.md:169-176,198-210`
simultaneously calls L579 consumed/provisional and gates a clean full-package
pass on L579's future pass. That is honest standing prose, but it does not
make a numeric-0 premise eligible at this earlier docket position.

## L428 (e) Dependencies

L378, L379, L381, and L577 were `proved` with numeric cell 1 and no stale
mark. They suffice for the H1-clearance equivalence, coset/cofactor
arithmetic, LOCK fence, and cycle ledger.

Under an **equivalence-only reading**, L579 is irrelevant and that
substatement survives independently, exactly as the mission requested.
Under the binding **full-subject reading**, however, L428 declares L579 in
`depends_on`, calls L579(iv) the first fragment in hand, and uses it to
state the surviving divergent face. L579's live numeric cell was 0. The
report contract says such a load-bearing citation fails outright. The s1
L579 pass occurs later and cannot retroactively satisfy the cited-before-
citing rule.

## L428 Verdict

**refuted-as-stated.** The repaired H1-iff-clearance equivalence, roster,
provisional gate, schedule scopes, and ledger mathematics survive. The full
card nevertheless still consumes L579 before an eligible L579 pass exists
in this binding order.

## L578 (a) Restatement

The s1 spare claims: \(Q\le5d\) at pd anchors; an exact
\((E,O)\)-financing inequality and integer certificate on every
positive-clearance witness window; on a divergent tail the even-step budget
\(32^E<8x_e^3\); a packing correction for \(O\ge1\) with a separate
\(O=0\) boundary; and, under H1, canonical next-pd witnesses with disjoint
windows and an exact score-drop telescope. It is a price board, not a kill.

## L578 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found.**
- **induction that presupposes termination — not found.**
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.**
- **exceptional sets dropped from density arguments — not found.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.**
- **finite verification (~2^71) cited as more than base-case coverage — not
  found.**
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — not found.**
- **Consequence sentences are claim surfaces — passed.** The \(O=0\)
  boundary and weaker \(\tau\)-form are explicitly separated.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  Divergence, tail floor, \(O\ge1\), and H1 are named where consumed.
- **Reproducibility notes are claims — passed.** The repaired eq21 predicate
  is true on the fresh author run and checked independently.
- **Verdict words spelled in full — passed.** This report uses
  `refutation-failed`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed.** Reversing
  the repaired eq21 comparison makes the program exit 1 and name
  `S2_route_and_targets.eq21_pinch`; the keeper names seven other failures.

Both pointed disciplines pass on the repaired evidence.

## L578 (c) Weakest steps

1. Substitution of the attained clearance identity
   \(Q=3D-2\tau\) into L521(e) yields the exact
   \(2^{Q+5\tau}\) certificate; splitting \(\tau=E+O\) gives the five-unit
   even charge.
2. On a divergent tail the odd values eventually exceed 6; L134's span
   funding then leaves a positive \(c_6O\) term, so dropping it gives
   \(32^E<8x_e^3\).
3. The earliest future maximum attainer is the next pd anchor, giving the
   canonical disjoint windows and score-drop telescope. The \(O=0\)
   windows bypass \(\log O\) and use the direct form.

## L578 (d) Strongest attack

The prior `or True` bypass and reversed \(c_6\) factor are gone at
`evidence/main.py:166-176`. The fresh author run checked 3,004 orbits,
47,523 exact certificate windows, and printed
`eq21_pinch: true`. The structurally disjoint keeper checked 3,013 seeds,
34,004 positive-clearance windows, and all twelve standing skeletons.
`harness/spare_surface_recheck.py` reversed only the repaired eq21
comparison; the aggregate exited 1 and named the failed leg. The old
counterexample therefore does not reproduce.

## L578 (e) Dependencies

L577, L521, L134, and L29 were `proved` with numeric cell 1 and no stale
mark. L63 is only the cited ancestor of the consumed L134 span form and also
had numeric cell 1. The dependency check passes.

## L578 Verdict

**refutation-failed.** The repaired eq21 leg is the actual clause-(c)
consequence, has no bypass, and is exit-determining; the mathematical package
and \(O=0\) fence survived.

## L579 (a) Restatement

For anchor hops of fixed type \((m',m,2^g-1)\), two exponent solutions obey
an LTE separation. With bounded gaps and mantissas, depths eventually rise
strictly; pigeonhole repetition of a hop type then contradicts the
separation past an explicit \(d^*(G,M)\). Hence no divergent orbit has a
tail with both inventories bounded. The bank-churn and telescope readings
retain their exact inventories, the ceiling correction \(-1\), and the
general log-in-count versus divergent-orbit constant error distinction.

## L579 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found.**
- **induction that presupposes termination — not found.**
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.**
- **exceptional sets dropped from density arguments — not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.**
- **finite verification (~2^71) cited as more than base-case coverage — not
  found.**
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — passed.** The \(d^*\) asymptotic fixes the mantissa inventory, and the
  card explicitly denies a uniform moving-\(B\) form.
- **Consequence sentences are claim surfaces — passed.** The exact
  \(B\ge2\lceil B/2\rceil-1\) unit is retained, and sparse recurrence remains
  open.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
  \(G,M\), consecutive windows, divergence, and distinctness are named.
- **Reproducibility notes are claims — passed.** The N3 control and
  documented results-path byte match reproduced.
- **Verdict words spelled in full — passed.** This report uses
  `refutation-failed`.
- **Certified-bracket functions fail loudly — passed.** The threshold keeper
  raises/fails when its explicit search cap cannot certify a bound.
- **A harness leg with no failing input is decoration — passed.** Seed 23's
  first hop has \(m=m'=3,g=4\): \(3\mid15\) but \(3\nmid17\).

Both pointed disciplines pass on the repaired package.

## L579 (c) Weakest steps

1. Subtracting two same-type equations eliminates the carry. LTE gives
   \(\Delta a\,3^{v_3(\mu)+1}\ge2\,3^{\min b_i}\), independently of carry
   sign.
2. A bounded window above \(D_0\) has strictly increasing depths. There are
   \(P+1\) hops but \(P\) types, so a collision plus the LTE lower bound
   contradicts the iterated upper depth bound past \(d^*\).
3. Divergence plus bounded mantissa forces anchor depth to infinity, yielding
   the tail contradiction. THEOREM U telescopes exactly; distinct landing
   values give the \(N+1\) product bound, while L683 gives the
   divergent-orbit constant.

## L579 (d) Strongest attack

The primary program now tests
`(2**g + 1) % gcd != 0` at
`evidence/main.py:317-324`, records seed 23, and requires the control at
lines 383-392. Replacing that test by the true carry \(2^g-1\) makes the
control false and the aggregate exit 1. The exact documented keeper command
using `/tmp/L579_verify_results.json` produced a byte-identical JSON and all
twelve skeleton rows. The prior keeper's literal-\(0.42\) attack concerns
the old card; the repaired card uses exact
\(\alpha=\log_3(\log_2 3)\), preserves \(D_0\), and states the
counterinventory.

## L579 (e) Dependencies

L379, L29, and L683 were `proved` with numeric cell 1 and no stale mark.
They supply THEOREM U, divergence/distinctness, and the reciprocal-sum
sharpening respectively. The dependency check passes.

## L579 Verdict

**refutation-failed.** The N3 control, results path, and ceiling unit are
repaired; the finite and asymptotic scopes survived the attack.

## L580 (a) Restatement

Conditional on the cited qualitative Evertse S-unit theorem, a divergent
positive orbit has only finitely many consecutive anchor hops with bounded
endpoint mantissas, and for fixed \(M,K\) only finitely many bounded-endpoint
anchor pairs separated by at most \(K\) hops. The four-term hop equation and
the \(2W+2\)-term bridge equation are nondegenerate S-unit sums; the bridge
omits intermediate mantissas, and labeled projective ratios recover the
whole exponent word. L29's visit-once property turns finite words into finite
orbit occurrences. The result is qualitative and ineffective.

## L580 (b) Checklist

- **"almost all" quietly upgraded to "all" — not found.**
- **induction that presupposes termination — not found.** The only induction
  is over fixed finite bridge length.
- **probabilistic or averaging heuristics presented as proofs — not
  applicable.**
- **circular use of a statement equivalent to Collatz — not found.**
- **exceptional sets dropped from density arguments — not found.** The finite
  prefix is retained before the lower-density consequence.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
  — not found.**
- **finite verification (~2^71) cited as more than base-case coverage — not
  found.** Evertse supplies finiteness; computation checks only the assembly.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances
  — passed.** \(M,K\), coordinate count, and place set are fixed before the
  theorem is applied; no effective uniform cutoff is claimed.
- **Consequence sentences are claim surfaces — passed.** The old future-lead
  and fifth-row notes are absent; the current card says the lead landed and
  this was the fourth row.
- **Sequence quantifiers carry inventory bounds in the claim text — passed.**
- **Reproducibility notes are claims — passed.** Fresh author JSON
  byte-matched; the historical keeper also byte-matched its named old-pin
  snapshot.
- **Verdict words spelled in full — passed.** This report uses
  `refutation-failed`.
- **Certified-bracket functions fail loudly — not applicable.**
- **A harness leg with no failing input is decoration — passed.** Reversed
  carry, dropped positive depth, shuffled valuation ladder, swapped
  coordinates, omitted endpoint primes, and \(x-1\) anchor mutations all
  have named failures.

Both pointed disciplines pass.

## L580 (c) Weakest steps

1. For a fixed endpoint pair, all four signed terms are S-units in one fixed
   finite place set. Parity and positivity rule out every two-term proper
   cancellation; a three-term cancellation would force a singleton.
2. In a bridge, exactly two terms are odd and every other selected term has
   a unique least 2-adic valuation in the strict ladder. This exhausts every
   proper subsum and proves nondegeneracy.
3. Scale-free labeled ratios recover every \(g_i,d_i\) and both endpoint
   depths. The constant coordinate pins scale. A word and source mantissa
   fix the source anchor, and L29 permits one visit.

## L580 (d) Strongest attack

The two old note failures do not reproduce. The source note now says no
frozen copy is carried and identifies the already-present
`leads/evertse_primary_pass/_index.md`; current standing says “fourth row”
(`_index.md:154-166`). Fresh author evidence printed seven mathematical and
four mutation passes on 334,324 hops and 1,650,930 bridge windows, and its
JSON byte-matched. The historical disjoint keeper generated 610 projective
tuples and all twelve standing skeletons.

The cited primary paper was checked at its official NUMDAM locator:
Theorem 1 gives finite nondegenerate admissible projective points for fixed
field, finite place set, and coordinate count; the S-unit tuple is the
\((1,0,S)\) case. The proof's field, place sets, nonzero coordinates,
nondegeneracy, fixed \(W\), and projective-scale recovery meet those
hypotheses. No effective bound is imported.

## L580 (e) Dependencies

L379, L577, and L29 were `proved` with numeric cell 1 and no stale mark.
They supply THEOREM U, its anchor reading, and distinctness. The Evertse
publication is an external cited theorem, not a ledger row; its statement
and hypotheses were checked, not its published proof. L376/L381 are
positioning references, and L579 is a comparison target rather than a
premise. The dependency check passes.

## L580 Verdict

**refutation-failed.** Both repaired notes are accurate, the finite assembly
reproduces, and the S-unit theorem's hypotheses are met.

## Batch ordering

The binding docket was audited in this order:

1. L600 — **refuted-as-stated**.
2. L601 — **refuted-as-stated**; its proof no longer consumes L600.
3. L599 — **refuted-as-stated**; its L578/L579 imports were ineligible at
   this earlier position.
4. L428 — **refuted-as-stated** under the full-subject dependency rule; its
   equivalence-only substatement survived independently.

Only after all four rows were discharged, the s1 spare lot ran in order:

1. L578 — **refutation-failed**.
2. L579 — **refutation-failed**.
3. L580 — **refutation-failed**.

Those later spare verdicts do not retroactively repair L599 or L428's
cited-before-citing failures. The L579 result is the named input to L594's
gate and should be graded before any consumer uses it.

The following ordered spares were **not reached** and are handed up
explicitly:

- `math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/`
  — the D1 \(\delta_{13}\)/window transcription against L332/L334/L336.
- L614,
  `math/g1_tower/L614_supply_side_positional_saturation/`.

The decisive findings were radioed as UUIDs `ABF68F2E`, `F8AE7EE2`,
`C63FC8C0`, and `45AF703F`. Report-ready UUID `0A999CA2` was sent at
priority 7; the final gate rerun is recorded in the execution ledger.
