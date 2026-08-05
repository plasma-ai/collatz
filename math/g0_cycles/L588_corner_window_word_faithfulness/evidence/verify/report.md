---
name: g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/report
title: 'Independent verification report: area-2 shell docket'
desc: Independent verification report for L588 within the area-2 shell docket, judged from a pinned commit by four verifier-owned legs -- refuted-as-stated pre-adjudication on an exact consequence-surface counterexample, with the surviving certificate surfaces reproduced; no tier change is made.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-07-30T09:47:37Z
---

# Independent verification report: area-2 shell docket

This is a pre-adjudication verifier report. It makes no tier change.

## Header — vehicle and freeze

- **Verify vehicle:** `main.collatz.g0.verify_area2_shell`, a leaf verify
  steward distinct from the authoring chain.
- **Source branch:** `main.collatz.g0`.
- **Pinned commit:** `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`.
- **Frozen L587 surfaces read:**
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/_index.md`;
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/_proof.md`;
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/` (aggregate
  driver, `cover/`, `mag2_census/`, and their committed outputs).
- **Frozen L576 surfaces read:**
  `math/g0_cycles/L576_uniform_area2_exclusion/_index.md`;
  `math/g0_cycles/L576_uniform_area2_exclusion/_proof.md`;
  `math/g0_cycles/L576_uniform_area2_exclusion/evidence/_index.md`,
  `evidence/main.py`, `evidence/util/uniform_check.py`, and
  `evidence/util/tail_closure.py`; and
  `math/g0_cycles/L576_uniform_area2_exclusion/leads/_index.md`.
- **Frozen W2S implementation-sweep surfaces read:** the L576 evidence path
  above,
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/main.py`,
  and `math/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py`. The last
  two were inspected only to test the docket's implementation-count assertion,
  never consumed as mathematical premises.
- **Frozen dependency surfaces consulted:** `math/lemmas.md`;
  `math/g0_cycles/L372_area1_shell/_proof.md` and the relevant checks in
  `evidence/main.py`; and the L328 ledger statement. The governing report
  contract was read from `wiki/nodes/verify.md` at the same pin.
- **Read method:** the files above were extracted beneath node scratch only by
  `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa ... | tar -xf ...`. No
  claim or proof was read from an author's working tree.
- **Verifier artifacts:** `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/README.md` and its three independent
  legs; `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/README.md` and its four independent legs. Scratch
  transcripts are not evidence of record; every result cited below is
  reproducible with the commands printed in the harness READMEs.

## Independence

The PREPARE and EXECUTE checks were read from command output, not inferred.

1. **Committed-clean/no merge at each freeze check.** The first PREPARE printed
   `## main.collatz.g0.verify_area2_shell` followed only by the node's own
   untracked estate row (a session-local home, not retained); the tracked
   project surface was clean. The L576 PREPARE began from the committed L587
   result `05ce69ce` and printed `nothing to commit, working tree clean`. In both
   iterations `git log --merges main.collatz.g0..HEAD --oneline` printed nothing
   and the MERGE_HEAD check printed `no_MERGE_HEAD`. Subsequent changes are
   confined to this report, verifier harnesses, and this node's own records.
2. **Merge base fixed.** `git merge-base HEAD main.collatz.g0` printed
   `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`, identical to the first PREPARE
   value and to the artifact pin.
3. **Pin resolves.** In both iterations
   `git cat-file -t 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` printed `commit`;
   `git archive ... --list` printed the pinned tree inventory.
4. **Archive, not worktree.** The extraction command and its complete file
   inventory are recorded in the execution record. All author reruns invoked
   code beneath that extraction.
5. **Subscriptions.** PREPARE found two automatic subscriptions to the parent's
   `outbox` and `public`, before any feed was listed or read, and removed both.
   The current `fractal radio subs` output is the header
   `sub_id,node,target,channel,created_at` with no rows. Thus the late-found
   auto-wiring was caught before message consumption.
6. **Inbox seal.** Every PREPARE and EXECUTE listing through the L576 filing
   printed `0 unread (0 total)` and `[]`. There are no arrival UUIDs and no
   KILL/STOP directive. The inbox was listed passively but never opened.
7. **Only sanctioned live read.** The sole parent-branch content read was
   `git show main.collatz.g0:math/lemmas.md` for contract part (e). No merge,
   fetch, subscription, author plan, author memory, or sibling material was
   used.
8. **Final-row isolation check.** The L588 PREPARE began from committed row 2 at
   `7a0a77e1` and printed `nothing to commit, working tree clean`,
   `no_MERGE_HEAD`, and no rows between the markers around
   `git log --merges main.collatz.g0..HEAD`. The merge base again printed
   `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`; the pin type printed `commit`;
   and the archive inventory printed the L588 card, proof, evidence index,
   driver, and supplied output from that pin. The subscription command printed
   only its header, while the passive inbox listing printed `0 unread (0 total)`
   and `[]`; there are still no arrival UUIDs. The later dirty status consists
   only of this verifier's permitted report, L588 harness, and own node records.

## L588 — verdict

**refuted-as-stated.**

This pre-adjudication verdict moves no tier. The counterexample is exact and
attacks a sentence in the canonical ledger statement, not merely an expository
aside:

- Take `x = 1`. Then the odd Syracuse orbit is fixed: `3 * 1 + 1 = 4`, so
  `a_j = 2`, `c_j = 2j`, and `x_j = 1` for every `j >= 1`.
- At `j = 1`, `2^c_1 = 4 > 3`, so the first word-descent index is `1 < J`.
- There is no strict integer-descent index because `x_j = x = 1` always.

The frozen statement nevertheless says, without an `x > X_w`, frame, or `x > 1`
qualifier, that “the first integer-descent index equals the first word-descent
index whenever either is below `J`.” The premise “either is below `J`” holds,
while the asserted equality does not. The proof derives that consequence only
after silently using `x > X_w`
(`math/g0_cycles/L588_corner_window_word_faithfulness/_proof.md:396-400`). The
author's own evidence recognizes the boundary—its rerun prints
`x=1,j=1: word descent but integer equality at threshold 1`—but excludes it from
the code path that asserts equality of first indices.

The principal framed theorem and its numerical certificates survived the
remaining attacks. An apparent repair is to qualify the first-descent
consequence by `x > X_w` (or by the relevant above-floor prefix frame), but a
repair is not part of the frozen proposition and cannot change this
**refuted-as-stated** verdict.

The L588 bytes audited were
`math/g0_cycles/L588_corner_window_word_faithfulness/_index.md`, `_proof.md`,
`evidence/_index.md`, `evidence/main.py`, and `evidence/output/summary.txt`, all
extracted from the pinned commit. The verifier artifacts are
`math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/README.md` and its four exact-arithmetic legs.

## L588 (a) claim restated

For an odd positive starting integer `x`, let `x_j` be its odd Syracuse orbit,
let `a_j` be the successive exact 2-adic valuations, let
`c_j = a_1 + ... + a_j`, and let

```text
rho_j = SUM_(i<j) 3^(j-1-i) 2^(c_i).
```

The claimed transfer is `2^(c_j) x_j = 3^j x + rho_j`. Word ascent/descent
compares `2^(c_j)` with `3^j`, while integer descent means the strict inequality
`x_j < x`.

The statement has four main clauses and one consequence sentence:

1. Word ascent implies `x_j > x` for every positive odd `x` and every `j >= 1`.
2. For `1 <= j < J = 137528045312`, word descent and strict integer descent are
   equivalent if every proper-prefix orbit value is above
   `X_w = 8320000000000000000000`. Quantitatively, with `mu = min_(i<j) x_i`,
   the descent threshold is at most `(x/mu) Theta*`, where
   `Theta* < 8.3185621513e21 < X_w`. The minimum-orbit frame is the special case
   `mu >= x`. The word-only inequalities `x 3^i > X_w 2^(c_i)` imply the frame.
   A refined lattice inequality gives `Theta** < 4.3585e21` and the
   self-consistent lower floor `X_s = 4.4e21`.
3. The statement then asserts, without repeating any frame, that the first
   strict integer-descent index and first word-descent index coincide whenever
   either is below `J`, and that the predicates agree through that index.
4. At the index-43 convergent
   `(K,A) = (205632218873398596256,325919355854421968365)`, the threshold
   `T' = (3^K - 2^K)/(2^A - 3^K)` has floor `11235001691093021257301`. Thus the
   odd corner window is exactly
   `[11235001691093021257303,17233559145553948757361]`, and every member exceeds
   `1.35 X_w`.
5. On `1 <= j <= 122`, the frame is deleted for that corner window by the stated
   realisable-word envelope `RHO(j,c)`. The envelope inequality holds for every
   admissible `c` through `j = 122` and first fails at `(j,c) = (123,195)`. The
   extremal cap-feasible vector already fails there, establishing the ceiling
   for bounds that use only those two caps.

The card expressly claims nothing at `j >= J`, and expressly leaves open frame
deletion for `123 <= j < J` when a prefix reaches `X_w` or below. Those scope
fences are faithful. The unqualified first-descent consequence is the one
sentence that exceeds them.

## L588 (b) audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all” — survived except for the separately refuted
   consequence.** The framed theorem covers every `j < J` by a proved
   semiconvergent partition, not a density assertion. Clause (iv) exhausts every
   admissible integer `c` in its finite range. The fatal issue is a dropped
   hypothesis, recorded under the consequence and inventory checks below, not an
   almost-all argument.
2. **Induction presupposing termination — not applicable.** The induction is
   over the finite transfer/carry recurrences and the elementary realisability
   bound. No orbit-termination claim is assumed.
3. **Probabilistic or averaging heuristic — survived.** The only heuristic,
   concerning the likely scale of a frame-free witness for `123 <= j < J`, is
   labelled heuristic and explicitly not claimed. No theorem clause depends on
   it.
4. **Circular Collatz-equivalent premise — survived.** The proof is
   self-contained apart from its exact finite certificate. It does not assume
   cycle exclusion, orbit termination, or an equivalent of Collatz.
5. **Exceptional set dropped — failed on the consequence sentence.** The dossier
   explicitly computes the exceptional boundary `x = 1`, but the canonical
   first-descent sentence does not exclude it. That exact omitted case refutes
   the statement.
6. **2-adic conjugacy misuse — not applicable.** The argument uses the exact
   positive-integer transfer identity. The `3x-1` twin is used only as a
   correctly separated sign control.
7. **Finite verification overreach — survived on the numerical clauses.** The
   one-million scan is advertised only as a redundant anchor. Uniform coverage
   of all `j < J` comes from the unimodular lattice lemma and the complete
   semiconvergent partition. Clause (iv)'s range is genuinely finite and
   exhaustively enumerated.
8. **Relaxed or averaged dynamics substituted — survived.** The `RHO` envelope
   dominates every realisable word by two proved coordinatewise caps, and its
   strict threshold inequality is then transferred back to the exact odd orbit.
   The relaxed vector at `(123,195)` is used only to prove a limitation of that
   cap-only method.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate class is classified by syntactic analogy.
2. **Finite instances asserted uniformly — survived.** The 44 stretches tile the
   full integer interval `[1,J)`, and the lattice lemma applies symbolically on
   each. The constants do not arise by extrapolating the million-denominator
   anchor.
3. **Consequence sentence — failed.** The exact witness is `x = 1`, `j = 1`:
   word descent holds (`4 > 3`) while strict integer descent never occurs. This
   is precisely a stronger unqualified reading than the framed theorem proves.
4. **Sequence inventory bounds — failed at the same sentence.** The main clauses
   fence their inventories—framed prefixes below `J`, or corner-window prefixes
   through 122—but the first-descent quantifier omits the required floor/frame
   inventory. The omission admits `x = 1`.
5. **Reproducibility notes — survived with a coverage finding.** The frozen
   default driver reran in 2.31 seconds and printed all 40 advertised checks
   through `ALL 40 CHECKS PASSED`. Its printed values agree with the independent
   legs. Its “9999 strict-threshold successes” out of 10000 odd inputs
   deliberately excludes `x = 1`, so the run does not test the unqualified
   first-descent sentence.
6. **Verdict words — survived.** This section uses **refuted-as-stated** in
   full.
7. **Certified-bracket functions — survived.** Both interval continued fractions
   abort on a straddled floor. The optional deep anchor aborts on comparisons
   inside its certified margin rather than returning a capped artifact. The
   verifier's independent atanh enclosures reproduce the certificate.
8. **Decorative harness — survived.** All four ordinary legs print
   `VERDICT=PASS`; all four mathematics-changing controls print `VERDICT=FAIL`
   and exit 1.

The neighbouring merged-orbit deduplication discipline is not applicable: there
is no statistical orbit-ensemble claim. The evidence-per-clause discipline fails
exactly at the first-descent consequence: the driver tests threshold semantics
but never asserts equality when the threshold is attained, which is the omitted
`x = 1` case.

### Docket-specific attack surfaces

1. **Frame scope — refuted at the consequence surface; otherwise survived.**
   From positive carry, `x_i >= x 3^i/2^(c_i)`, so the word-only condition
   implies every proper prefix is above `X_w`; the framed equivalence then
   applies. For a cycle minimum, `mu >= x` is indeed automatic. But the proof of
   equality of first descent indices uses `x > X_w`, while the statement's
   consequence sentence does not say so. The exact `x = 1` witness breaks it.
2. **`Theta*` and its margin — survived.** Using the different exact series
   `log 2 = 2 atanh(1/3)` and `log(3/2) = 2 atanh(1/5)`, the verifier
   reconstructed all 44 upper semiconvergent stretches and found the final one
   uniquely maximal: `Theta* <= 8.318562151294e21`, leaving more than
   `1.4378e18` below `X_w`. The refined maximum is `4.358487209841e21`, with
   improvement factor greater than `1.9085893`.
3. **Clause (iv) ceiling — survived.** Exact enumeration of every admissible
   `(j,c)` passes through 122 and first fails at `(123,195)`. The worst
   threshold at `(121,192)` is `9.577271780450e21`; the `(123,195)` value is
   `8.998369465186e22`. The literal vector `c_i = 72+i` satisfies both
   coordinatewise caps, and its carry equals `3^122(1+2^73)-2^195`, which
   already violates the floor test.
4. **Strict horizon and `j = J` obstruction — survived.** The independent
   interval calculation gives upper error `1.296484925663...e-12` and envelope
   `5.101255582911e22 > T'`. The card labels this only as failure of the method
   and makes no faithfulness claim at or beyond `J`.
5. **Scope honesty — failed only at first descent.** The flat region
   `123 <= j < J` is explicitly called open, and `j >= J` is explicitly
   excluded. Clause (iv) says no more than frame-free agreement through 122. The
   first-descent consequence nevertheless deletes the floor globally,
   contradicting that otherwise careful scope.
6. **Corner-window arithmetic — survived.** The independent index-43 continued
   fraction is exactly `(K,A)`; the outward exponential enclosure gives both
   endpoint floors as `11235001691093021257301`; the odd endpoints, population,
   `1.35 X_w` headroom, and `(3/2)^125 < T'_odd <= (3/2)^126` all hold exactly.
7. **Prior-row W2S surface finding — not a premise here.** The third frozen
   carrier found in row 2 is the L618 evidence function named
   `clause_iv_w2s_anchor_at_aj1`. Its name places it in the surrounding
   clause-(iv) audit orbit, but L588's actual clause (iv) proof is the `RHO` cap
   envelope and invokes no W2S identity or implementation. The false “no third
   implementation” docket expectation therefore remains a
   reproducibility-surface correction, not support for or against L588.

## L588 (c) weakest steps re-derived

1. **Frame logic and the missing qualifier.** Iterating
   `2^(a_(i+1)) x_(i+1) = 3x_i+1` gives `2^(c_j)x_j = 3^j x+rho_j`, with
   positive `rho_j`. Hence word ascent makes `x_j-x` strictly positive. At word
   descent,

   ```text
   x_j < x  iff  x > rho_j/(2^(c_j)-3^j).
   ```

   Writing `r_i=rho_i/3^i` gives `r_(i+1)=r_i+(1/3)2^(c_i-i alpha)`. If
   `mu=min_(i<j)x_i`, the transfer gives `2^(c_i-i alpha) <= (x+r_i)/mu`, and
   geometric iteration yields the stated carry bound. The word-only inequalities
   imply `x_i >= x3^i/2^(c_i) > X_w`, so they safely imply the frame. For
   equality of first indices, however, one must also infer before the first
   descent that `x_i >= x > X_w`; the final inequality is unavailable at
   `x = 1`. This is the exact missing hypothesis.

2. **Diophantine envelope, corner floor, and horizon.** If an upper lattice
   point `(q,p)` and lower point `(s,r)` are unimodular, writing
   `(n,ceil(n alpha))=u(q,p)+v(s,r)` proves `delta(n) >= ceil(n/q)(p-q alpha)`
   for `q <= n < q+s`. Continued-fraction semiconvergents therefore partition
   `[1,J)` into 44 stretches. Independent atanh-series intervals reproduce the
   index-23 and index-43 convergents. Pairing each stretch with its exact
   directed error gives the two maxima quoted above. At index 23 itself the next
   error is much smaller and gives the displayed `5.101255582911e22`
   obstruction. For the corner pair, the same independent log intervals enclose
   `Lambda=A log 2-K log 3` positively; an outward six-term exponential series
   encloses `(e^Lambda-1)`, while `(2/3)^K < 2^-1000`. Both resulting bounds on
   `T'` have floor `11235001691093021257301`.

3. **Frame-free cap envelope and its ceiling.** Chain positivity gives
   `c_i <= c-(j-i)`. From the transfer and induction, `rho_i <= x(4^i-3^i)`,
   hence `2^(c_i) <= 4^i x <= 4^i X*`. Taking the minimum of these two
   coordinatewise bounds yields `RHO(j,c)`. Exact enumeration verifies
   `RHO(j,c) < T'_odd(2^c-3^j)` for every admissible `c` through `j=122`. At
   `(123,195)`, the vector `c_i=72+i` meets the chain bound with equality and
   meets every realisability cap; summing it gives exactly
   `3^122(1+2^73)-2^195`, already at least the right side. Thus no envelope
   required to dominate every vector satisfying only these caps can pass that
   cell.

## L588 (d) strongest attack

The strongest attack succeeded. `math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py` iterates the
literal odd map and independently rebuilds `rho_j`; it prints:

```text
CONTROL=none
X1_WITNESS=x=1 first_word=1 first_strict_integer=None fixed_orbit=True
SCOPE_COUNTS=identity=16320 ascent=1953 framed=9 word_frame=248
X165_SCOPE=x17=167 c17=27 below_floor=True
FAILURES=0
VERDICT=PASS
```

Its mathematical control changes strict descent to non-strict descent, which
repairs this particular counterexample:

```text
CONTROL=nonstrict-descent
X1_WITNESS=x=1 first_word=1 first_strict_integer=1 fixed_orbit=True
FAILURES=1
FAIL=the exact x=1 strict-descent counterexample disappeared
VERDICT=FAIL
```

The other independent attacks failed to refute the framed and numerical
subclaims. Run from the repository root:

```sh
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py
```

The last three ordinary outputs respectively printed:

```text
LADDER_ROWS=44
THETA_STAR_UPPER=8.318562151294E+21 ROW=[72057431991,137528045312)
THETA_REFINED_UPPER=4.358487209841E+21
HORIZON_ENVELOPE=5.101255582911E+22
CHECKS=15 FAILURES=0
VERDICT=PASS

CF43=205632218873398596256,325919355854421968365
T_PRIME_FLOORS=11235001691093021257301,11235001691093021257301
ODD_WINDOW=[11235001691093021257303,17233559145553948757361]
FAILURES=0
VERDICT=PASS

FIRST_FAILURE=(123, 195)
WORST_ROWS=j41=65 j121=192:9.577271780450E+21
  j122=194:5.698383501387E+21
FAILURE_123_195=8.998369465186E+22
CHECKED_INDICES=123 FAILURES=0
VERDICT=PASS
```

The planted controls were:

```sh
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/frame_scope.py --control nonstrict-descent
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/theta_star.py --control include-horizon
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/corner_window.py --control decrement-A
python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/envelope_iv.py --control lower-floor
```

They printed, respectively, one failure after the `x=1` witness disappeared; one
`proper_prefix_below_floor` failure with the `j=J` rung included; two failures
after `A-1` made `Lambda` negative; and two failures after the lower floor moved
the first envelope failure to `(121,192)`. Every control printed `VERDICT=FAIL`
and exited 1. The aggregate command `bash math/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/run_all.sh` printed all
eight runs and ended `SUITE=PASS`.

The frozen author's default driver was separately rerun from the archived bytes.
It printed `ALL 40 CHECKS PASSED` after reproducing the same constants,
including the explicit `x=1` boundary. This is agreement on the checks it
implements, not the independent reproduction leg.

The disjointness is structural: the candidate encloses logarithms by
`sum 1/(k b^k)` at bases 2 and 3, whereas the verifier uses odd-power atanh
series at `1/3` and `1/5`; clause (iv) is re-enumerated from its literal integer
formula; and the counterexample leg uses direct dynamics rather than the
candidate's threshold-success loop.

## L588 (e) dependency check

The card declares `depends_on: []`, faithfully. L1, L2, L369, L370, and L371
appear only as convention or constant cross-checks, and the proof explicitly
re-derives every fact used. The sole sanctioned live command

```sh
git show main.collatz.g0:math/lemmas.md |
  rg '^\| L(1|2|328|337|369|370|371|372|375|588) \|'
```

printed L1 and L2 as proved at tier 2 and L369, L370, and L371 as proved at tier
1, all without stale marks. The other docket-foundation rows are not consumed by
this proof: L328, L372, and L375 supply neighbouring chains, while L337 is tier
0 and is not cited here. L227–L230 and L573–L575 are expressly disclaimed; L526
is only the roadmap target. There is no batch-internal dependency and no
citation cycle. Contract part (e) therefore passes vacuously, but it cannot
rescue the false canonical consequence. The row verdict remains
**refuted-as-stated**.
