# Verify-steward report: recurrence and pd-horizon rows

## Header

- Vehicle: `main.collatz.g1.verify_mint_recycle` (verify steward).
- Frozen branch: `main.collatz.g1`.
- Pinned commit: `aca633b3f2da7d2e677e98f97ccf10bf3372f157`.
- Frozen claim roots read by `git archive`:
  - `math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/`
    (`_index.md` and `evidence/`);
  - `math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/`
    (`_index.md`, `evidence/_index.md`, and
    `evidence/pd_horizon_check.py`);
  - `math/lemmas.md` for the cited rows.
- Live dependency surface read at verdict filing:
  `git show main.collatz.g1:math/lemmas.md`, at parent tip
  `d86ffc439759f038fbc5bd0ae10a1d8ad957c49e`.
- Verification law read from `wiki/nodes/verify.md` in this worktree.
- Independent, exact-arithmetic harness:
  `.fractal/main.collatz.g1.verify_mint_recycle/report/harness/`.
  Exact rerun commands and the disjointness account are in its `README.md`.
- The named kernel source
  `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean` exists at
  the pin (targeted `git cat-file -e` check).  Its content was not added to
  the frozen read set; the integer clock calculation was instead re-derived
  below.

This report files verdicts, not corpus standing assertions.

## Independence

The following facts were read from command output, not inferred from the
author's narrative.

1. **Committed-clean/no merge.** At the first check, `HEAD` was the pin;
   `git status --porcelain=v1` showed only this verifier's untracked seed
   directory and no tracked project edit.  There was no `MERGE_HEAD` and no
   merge commit on the verifier branch.  All later writes are confined to that
   seed directory.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g1` was
   `aca633b3f2da7d2e677e98f97ccf10bf3372f157`, exactly the first-PREPARE
   merge-base.  The parent branch later advanced outward, but no parent byte
   entered this verifier's branch and the merge-base did not move.
3. **Pin resolving.** `git rev-parse
   aca633b3f2da7d2e677e98f97ccf10bf3372f157^{commit}` returned that same
   hash.  Targeted `git cat-file -e` checks also resolved the named kernel
   source and the author's referenced `.fractal/main.collatz.g1/memory/audits.md`.
   The latter was not read.
4. **Frozen read.** Both route trees and the pinned ledger were extracted with
   `git archive aca633b3f2da7d2e677e98f97ccf10bf3372f157 ... | tar -x` into
   this verifier's scratch tree.  No claim byte was read from any working tree.

At first PREPARE, two automatically wired subscriptions to the parent's
`public` and `outbox` channels were found and removed before any consumption.
`fractal radio subs --json` returned `[]` at EXECUTE entry.  No channel was
subscribed afterward.  The first sealed inbox listing returned zero messages.
At verdict filing, the metadata-only listing showed one unread arrival from the
commissioning parent, UUID `64CF39A3`, subject
`Re: REFUTATION PDHORIZON: displayed 12.2394... constant is false`, priority
10.  It was not a KILL/STOP subject, so its body was not opened and no reply or
action was taken before verdict filing.

## RECURRENCE (a) Restatement

For a finite binary word (u), write (o(u)=\sum_j u_j),

\[
 K(u)=\sum_{j<|u|}u_j2^j3^{o(u_{>j})},\qquad
 K_0(u)=\sum_{j<|u|}(1-u_j)2^j3^{o(u_{>j})},
\]

and (\delta(u)=3^{o(u)}-K(u)-2^{|u|}).  The row asserts the following
package, including its fences and evidence sentences.

1. **LEMMA Z.** (\delta(u)=-K_0(u)), with
   (\delta(u0)=\delta(u)-2^{|u|}), (\delta(u1)=3\delta(u)), and
   (\delta(\varnothing)=0).  Thus (\delta\le0), with equality exactly
   on all-one words.
2. **Window law.** If positions (t,\ldots,t+L-1) are all odd and
   (A(t)=-(C_t+2^t)3^{-O_t}\), then
   (\rho_{t+L}=A(t)+2^{t+L}3^{-O_{t+L}}).  Consequently the alleged
   forced class is exactly the ordinary prefix parity cylinder.  This is an
   identity, excludes no word, and cannot itself be charged as a rarity cost.
3. **Transfer law.** For two such windows, a boundary separation
   (t'=t+L+h) with intervening word (v) gives
   (A(t')=A(t)-2^{t+L}3^{-O_{t'}}K_0(v)); a nested start
   (t<t'\le t+L) gives (A(t')=A(t)).  The page calls this total on the
   full pd stream.
4. **Positive-term hit law.** With
   (H=(y_t+1)/2^L) and (H'=(y_{t'}+1)/2^{L'}), a boundary pair obeys
   
   \[
     2^{h+L'}H'=3^{L+b}H+K_0(v),
   \]
   
   while a nested pair at offset (s) obeys (H'=3^sH).  At exact
   depths,
   (L'=v_2(3^{L+b}H+K_0(v))-h).  For (v=0^g), this is identified with
   THEOREM U.  The page then says that the displayed valuation tending to
   infinity is exactly the H1 TENDING horn, and calls this an equivalent
   formulation rather than a reduction.
5. **Integer wall.** If the 2-adic seed is an integer (m\ge1), then for
   every (N\ge\operatorname{bitlength}(m)) the least cylinder
   representative is (m), every later refinement bit is zero, and the
   class stream freezes.  Thus the recurrence identities exclude nothing on
   their own and the raw class-counting bridge is declared dead.

The filed evidence sentence says that `evidence/main.py` checks 32,767 words,
then the full pd streams of seeds 1 through 4095 with 54,423 boundary and
42,682 nested consecutive pairs, and requires three named mutations to fire.

## RECURRENCE (b) Checklist

- **"almost all" quietly upgraded to "all":** not found in the algebraic
  identities.  The separate false use of “FULL pd stream” is filed below under
  the dropped-inventory and reproducibility items.
- **induction that presupposes termination:** not applicable to the proof.
  The finite author run terminates on its stated finite seeds; no orbit
  induction is used to prove the universal identities.
- **probabilistic or averaging heuristics presented as proofs:** not
  applicable.
- **circular use of a statement equivalent to Collatz:** not found.  The page
  correctly calls the identities a wall/equivalent currency, not a kill.
- **exceptional sets dropped from density arguments:** **failure.**  The
  checker defines its alleged full pd stream by
  `flag[j] and depth[j] >= 1`, dropping genuine depth-zero pd times.  Seed 3
  reaches pd states 8 and 4 of depth zero.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  the window paragraph carries the necessary no-exclusion fence.  However, the
  later H1 consequence is false on the page's positional word reading and has
  no added positive-integer hypothesis; that defect is filed under consequence
  sentences.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found as an inference to the algebraic laws.  The exact finite evidence
  counts are presented as finite counts.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not applicable.
- **Model-class transport instead of entailment:** not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found in the proofs.  Their uniformity comes from finite-word algebra,
  not the 4095-seed run.
- **Consequence sentences are claim surfaces:** **failure.**  The sentence
  saying the boundary valuation limit is “exactly” H1 drops the clearance
  inventory.  The explicit block family in part (d) has boundary depths tending
  to infinity but fails H1.
- **Sequence quantifiers carry inventory bounds in the claim text:**
  **failure.**  “Full pd stream” silently becomes positive-depth pd times in
  code, and the H1 consequence silently becomes the boundary-anchor subsequence
  rather than all pd times.
- **Reproducibility notes are claims:** **failure.**  The literal baseline
  counts reproduce, but the printed “FULL pd stream” scope is false, and the
  exact boundary-pair result can be doubled while the aggregator still prints
  its terminal all-checks-pass sentence.
- **Verdict words spelled in full:** applicable to this report; every verdict
  below is spelled in full.  The pinned row itself carries no verifier verdict.
- **Certified-bracket functions fail loudly:** not applicable; the row has no
  capped bracket routine.
- **A harness leg with no failing input is decoration:** **failure on the exact
  coverage-count leg.**  The three law mutations do have named failing inputs,
  but no author assertion gates the claimed 54,423 boundary count.  The
  independent replacement names `(0)` as the failing input for a sign reversal.

The neighbouring evidence-tests-its-own-clauses discipline is checked in part
(d), not added as another checklist item.

## RECURRENCE (c) Weakest steps

1. **Window/cylinder equality.**  From
   (C_{t+L}=3^LC_t+2^t(3^L-2^L)) and
   (O_{t+L}=O_t+L), direct substitution gives
   
   \[
   -C_{t+L}3^{-O_{t+L}}
     =-(C_t+2^t)3^{-O_t}+2^{t+L}3^{-O_{t+L}}.
   \]
   
   Reducing modulo (2^{t+L}) gives the same residue as the ordinary
   cylinder.  Backward-cylinder enumeration found no defect here.
2. **Transfer and hit conversion.**  For the segment (u=w[t:t']),
   
   \[
   A(t')-A(t)=2^t3^{-O_{t'}}\delta(u).
   \]
   
   LEMMA Z gives (\delta(1^Lv)=-2^LK_0(v)), proving the boundary
   transfer.  Substitution of (y_t=2^LH-1) and
   (y_{t'}=2^{L'}H'-1) into the cylinder evolution yields the positive
   hit recurrence.  The boundary conversion survived the independent
   word-first checks and is exactness-independent.  The nested clause
   (H'=3^sH) holds only for co-terminal windows ((L'=L-s), which exact
   depths supply): over the page's stated merely-forced quantifier it is
   false — seed 7, windows ((0,2),(1,2)), gives (H'=3\ne3\cdot2) — as
   radioed in finding `1E1A3E7C`.
3. **From boundary depth to H1.**  The valuation identity only identifies the
   next boundary depth (L').  H1 is an eventually-always condition on every
   pd time.  L577's exact interface uses (Q_i\to\infty), not merely
   (L_i\to\infty).  No implication from one to the other is supplied, and
   part (d) gives a positional counterfamily.

## RECURRENCE (d) Strongest attack

Three independent defects reproduce.

1. **False full-stream scope.**  On the actual orbit of seed 3, states
   (8=T^2(3)) and (4=T^3(3)) have depth zero and are pd: relative to
   each state, the future score (3v_2(T^k(x)+1)-2k) never exceeds its
   value zero at (k=0).  The author's line
   `times = [... if flag[j] and depth[j] >= 1]` omits both.  Thus the printed
   and filed “FULL pd stream” claim is false.  Rerun:
   
   ```sh
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/check_recurrence.py \
     --scope-probe
   ```
2. **Ungated computed result.**  In a scratch copy, changing only
   `tally["boundary_pairs"] += 1` to `+= 2` changes the reported count from
   54,423 to 108,846, but `main.py` still exits zero and prints
   `CARRY-SEED RECURRENCE EVIDENCE: ALL CHECKS PASS`.  The preserved
   reproducer is:
   
   ```sh
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/audit_author_gating.py \
     .fractal/main.collatz.g1.verify_mint_recycle/tmp/frozen/math/spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/evidence
   ```
3. **The H1 “exactly” consequence.**  Consider the infinite positional word
   with blocks (1^{d_i}0^{g_i}), where (d_i=i+2) and
   (g_i=\lceil3d_{i+1}/2\rceil).  If (t_i) is the (i)-th block start,
   its anchor score is (B_i=3d_i-2t_i), and
   
   \[
   B_{i+1}-B_i=3-2d_i-2g_i<0.
   \]
   
   Hence every anchor is pd and (d_i\to\infty).  But the exit clearance is
   (Q_i=\max(0,3d_{i+1}-2g_i)=0); consequently the last odd point of every
   block, of depth one, is also pd.  H1 fails.  Thus boundary valuation depths
   tending to infinity do not entail the all-pd-time horn.  If the page meant
   only positive-integer realizations, that restriction and an argument using
   it are absent; the displayed “hence/exactly” still does not follow.

The literal author run did reproduce its filtered counts:
32,767 words, 54,423 boundary pairs, 42,682 nested pairs, and all three named
mutations exited nonzero at their named assertions.  Source inspection also
found no author assertion for the window-cylinder equality or the integer
freeze; those clauses lack their own red-if-false evidence leg.

The structurally disjoint exact reproduction used backward cylinder generation
rather than orbit/pd-pair discovery.  It checked 2,047 words, 124 window laws,
1,860 boundary and 310 nested transfers, 240 boundary and 10 nested hit laws,
and 60 integer-wall instances, including (2^N-1,2^N-3,2^N-5) at
(N=32,64,96).  The false sign (\delta=+K_0) fails on the named input
`(0)` and makes the harness exit nonzero.  The identities so checked and the
integer freeze survived this attack; the nested-hit leg exercises only the
co-terminal form (it fixes (L'=L-s)), so it does not test — and cannot save —
the page's merely-forced nested clause, which the seed-7 counterexample of
finding `1E1A3E7C` refutes as stated.

## RECURRENCE (e) Dependencies

The live ledger was re-read from the parent branch at filing.

- L379 is `proved|1` with no stale mark.  Its THEOREM U statement matches the
  (v=0^g) specialization exactly, so that identification is admissible.
- L577 is `proved|1` with no stale mark.  Its part (E) says H1 is equivalent to
  (Q_i\to\infty), which exposes rather than repairs the row's anchor-depth
  consequence.
- L601 is `proved|0`.  Dual reading required by the contract: if the citation
  supplies only the displayed definitions of (O_N,C_N,\nu), the finite
  cylinder identity was independently checked and the definitions are
  well-defined without consuming L601's unproved equivalence.  If the global
  assertion `nu <-> word is a bijection` is consumed as a theorem, it is a
  load-bearing live `proved|0` citation and the dependency check fails on that
  reading.
- L527 is the open host/target and supplies terminology, not a premise proving
  the package.

There is no batch-internal dependency on PDHORIZON.

## RECURRENCE Verdict

**refuted-as-stated.**  The full-pd-stream evidence scope is false, a claimed
exact evidence result is ungated, the asserted H1 consequence drops the
clearance/all-pd-time inventory, and the nested hit clause is false over the
page's stated merely-forced window quantifier (seed-7 counterexample, finding
`1E1A3E7C`).  Surviving fragments: LEMMA Z, the window-cylinder identity and
its no-exclusion fence, the boundary/nested transfer identities, the BOUNDARY
positive-term hit and exact valuation identities, the nested hit clause in its
exact-depth/co-terminal form only, the THEOREM U one-hop specialization, and
the integer bitlength freeze.

## PDHORIZON (a) Restatement

Let (y\ge1), write (y+1=2^LH) with (H) odd, and let (T) be the
shortcut Collatz map.  The row asserts that any offset (k\ge1) satisfying

\[
3v_2(T^k(y)+1)-2k>3L
\]

must satisfy the exact integer certificate

\[
2\cdot32^k\le27^kH^3.
\]

It follows that every violating offset has
(k<3\log_2H/\log_2(32/27)<12.24\log_2H).  The pinned page additionally
prints the intermediate decimal as `12.2394...`.

The corollaries are: (H=1) sites (y=2^L-1) are pd; if

\[
K^*(H)=\min\{k\ge1:2\cdot32^k>27^kH^3\},
\]

then pd-ness is equivalent to absence of a violation at
(1\le k<K^*(H)); the consulted depths are clock-bounded, so an explicit
finite parity window of size approximately (L+20\log_2H) decides the
site; and this is false for a general 2-adic point, because any fixed finite
word can be completed with a sufficiently deep all-one run.  Positivity and
the Archimedean clock, not a parity-cylinder identity, warrant the decision
law.  The proof is claimed kernel-composable because it uses only exact integer
powers and the named clock inequality.

The machine sentence claims a 5,250,639-site run, 2,675,491 violations,
4,771,448 fitted windows split as 2,464,599 pd and 2,306,849 non-pd,
2,403,962 (H=1) sites, maximum (K^*=265), and three firing named
mutations.

## PDHORIZON (b) Checklist

- **"almost all" quietly upgraded to "all":** not found in the exact proof.
- **induction that presupposes termination:** not applicable.  The clock bound
  iterates a one-step inequality for a fixed finite (k); it does not assume
  orbit termination.
- **probabilistic or averaging heuristics presented as proofs:** not
  applicable.
- **circular use of a statement equivalent to Collatz:** not found.
- **exceptional sets dropped from density arguments:** not applicable; this is
  a pointwise integer statement.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  passed.  The page explicitly says the 2-adic surrogate is false and names
  positivity plus the Archimedean clock as the warrant.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found.  The universal lemma is derived algebraically, not inferred from the
  seed sweep.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not applicable.
- **Model-class transport instead of entailment:** not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  passed; the uniform (H)-dependent bound follows from the exact inequality.
- **Consequence sentences are claim surfaces:** **failure.**  The displayed
  equality `12.2394...` is false, although the coarser `< 12.24` consequence
  survives.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed.
  The integer domain, (H), offsets (k\ge1), and the 2-adic exclusion are
  explicit.
- **Reproducibility notes are claims:** **failure of content gating.**  The
  literal counts reproduce, but doubling the computed site counter leaves the
  terminal `PASS` unchanged.
- **Verdict words spelled in full:** applicable to this report; the verdict is
  written in full below.
- **Certified-bracket functions fail loudly:** not applicable.  `k_star` has no
  cap and terminates monotonically because (32>27); the reporting decimals
  are not used as certified decision brackets.
- **A harness leg with no failing input is decoration:** **failure on the exact
  site-count leg.**  The three mathematical mutations do fire, but the claimed
  site count has no red condition.  The independent certificate leg names
  `(y,k)=(2,1)` as its failing input under inequality reversal.

The neighbouring evidence-tests-its-own-clauses discipline is addressed in
part (d), not added as another checklist item.

## PDHORIZON (c) Weakest steps

1. **Clock inequality.**  For one shortcut step,
   (2(T(x)+1)\le3(x+1)): equality holds for odd (x), while for even
   (x\ge1) it is (x+2\le3x+3).  Iteration gives
   (2^k(T^k(y)+1)\le3^k(y+1)).  This establishes the named kernel-facing
   interface without importing a claim row.
2. **Integer rounding.**  With (a=v_2(T^k(y)+1)), the clock gives
   (2^{a+k}\le3^k2^LH).  Cubing and using the strict integer violation
   (3a\ge3L+2k+1) yields
   (2^{3L+5k+1}\le27^k2^{3L}H^3), hence the certificate after exact
   cancellation.  No real logarithm occurs in this core.
3. **Decision threshold and fence.**  Since
   (2(32/27)^k) increases strictly, a violation can occur only before
   (K^*(H)).  Conversely, checking all earlier offsets checks pd-ness.  On
   (\mathbb Z_2), a finite prefix can instead be extended by (1^M0) with
   (3M-2W>3L), so the integer/Archimedean hypothesis is essential.

## PDHORIZON (d) Strongest attack

The mathematical core survived, but two filed surfaces fail.

1. **False numerical equality.**  Let
   (c=3/\log_2(32/27)).  Exact integer comparisons give
   
   \[
   32^{122392}<27^{122392}2^{30000},\qquad
   32^{122393}>27^{122393}2^{30000}.
   \]
   
   Therefore (12.2392<c<12.2393), so the pinned `12.2394...` text is
   false.  The important bound (c<12.24) remains true.  Rerun:
   
   ```sh
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/pdhorizon/check_pdhorizon.py \
     --constant-only
   ```
2. **Ungated computed result.**  In a scratch copy, changing only
   `sites += 1` to `sites += 2` changes the printed count to 10,501,278 while
   the checker still exits zero and prints `PASS`.  Rerun:
   
   ```sh
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/pdhorizon/audit_author_gating.py \
     .fractal/main.collatz.g1.verify_mint_recycle/tmp/frozen/math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/evidence/pd_horizon_check.py
   ```

The literal author command reproduced every filed count, and each named
mutation exited nonzero at its named assertion.  The independent route
enumerated 4,105 integer states directly rather than discovering sites along
seed orbits, checked 394,080 state/offset pairs with 2,834 violations, tested
12,384 pure-tower offsets, constructed four Z2 fence completions backwards,
and included (2^N-1,2^N-3,2^N-5) for (N=32,64,96).  Its hand instance
((y,k)=(2,1)) has violation (1>0) and certificate (64\le729); reversing
that certificate makes the harness exit nonzero.

Surviving mathematics: the exact certificate, the strict
(<12.24\log_2H) horizon, pure-tower corollary, monotone (K^*) decision,
finite word-window consequence, Z2-FALSE fence, and exact-integer
kernel-composability calculation.

## PDHORIZON (e) Dependencies

The live parent ledger was re-read at filing.  No outside claim is consumed as
a load-bearing premise.  L527 is the open host/definition target, not a theorem
used to infer the horizon.  The named clock declaration lives in its statement
module, but the needed inequality was independently re-derived in part (c).
The link to RECURRENCE only identifies a shared (H)-currency and is not used
in the proof.  Consequently this row has no batch-internal dependency on the
already-refuted RECURRENCE row.

## PDHORIZON Verdict

**refuted-as-stated.**  The pinned decimal equality is false and the claimed
exact site-count result is not content-gated.  The exact integer lemma and all
substantive corollaries listed as surviving mathematics in part (d) survived
the adversarial audit.

## THETA2 (a) Restatement

VERDICT PENDING — not yet verified.

## THETA2 (b) Checklist

VERDICT PENDING — not yet verified.

## THETA2 (c) Weakest steps

VERDICT PENDING — not yet verified.

## THETA2 (d) Strongest attack

VERDICT PENDING — not yet verified.

## THETA2 (e) Dependencies

VERDICT PENDING — not yet verified.

## THETA2 Verdict

VERDICT PENDING — not yet verified.

## L604CARD (a) Restatement

VERDICT PENDING — not yet verified.

## L604CARD (b) Checklist

VERDICT PENDING — not yet verified.

## L604CARD (c) Weakest steps

VERDICT PENDING — not yet verified.

## L604CARD (d) Strongest attack

VERDICT PENDING — not yet verified.

## L604CARD (e) Dependencies

VERDICT PENDING — not yet verified.

## L604CARD Verdict

VERDICT PENDING — not yet verified.

## L605CARD (a) Restatement

VERDICT PENDING — not yet verified.

## L605CARD (b) Checklist

VERDICT PENDING — not yet verified.

## L605CARD (c) Weakest steps

VERDICT PENDING — not yet verified.

## L605CARD (d) Strongest attack

VERDICT PENDING — not yet verified.

## L605CARD (e) Dependencies

VERDICT PENDING — not yet verified.

## L605CARD Verdict

VERDICT PENDING — not yet verified.

## Batch ordering

RECURRENCE was verified before PDHORIZON, in the docket's binding order.
PDHORIZON does not consume RECURRENCE as a premise, so the former's verdict
does not inherit the latter's defects.  THETA2, L604CARD, and L605CARD remain
undischarged and are explicitly pending; no dependency cycle has been created.
