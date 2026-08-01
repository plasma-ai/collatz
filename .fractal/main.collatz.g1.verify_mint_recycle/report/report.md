# Verify-steward report: five docket rows and four spares, all filed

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
  - `math/g1_tower/L600_post_tape_universality/`
    (`_index.md`, `_proof.md`, and `evidence/`, including `evidence/verify/`);
  - `math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/`
    (`_index.md` and `evidence/`);
  - `math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/`
    (`_index.md` and `evidence/`);
  - `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/`
    (`_index.md`, `audit.md`, `derivation.md`, `literature.md`, and
    `evidence/`);
  - `math/g1_tower/L604_toll_transfer_seed_lift/`
    (`_index.md`, `evidence/_index.md`, and `evidence/main.py`);
  - `math/g1_tower/L605_toll_selected_subcritical_family/`
    (`_index.md`, `evidence/_index.md`, and `evidence/main.py`);
  - `math/g1_tower/L601_tape_infinitude_form/`
    (`_index.md` and the complete `evidence/` tree) and
    `math/spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/`
    (`_index.md`), for the bounded `sub_kappa` resolution probe and the L601
    terminating-tape quantifier audit as its plan-designated plausible
    referent;
  - `math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/`
    (the complete `_index.md` and `evidence/` tree), as the plan-designated
    plausible N-family referent for MPLUSN;
  - `math/spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/_index.md`
    (the THEOREM T/T5 source actually invoked by the bridge) and
    `math/g1_tower/L577_anchor_clearance_reduction/_index.md` (the cited
    anchor-schedule carrier);
  - `math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/`
    (complete `_index.md` and `evidence/` tree) for UNDERCUT;
  - `math/g1_tower/L614_supply_side_positional_saturation/`
    (`_index.md`, `_proof.md`, `evidence/_index.md`, and `evidence/main.py`),
    first as a bounded MPLUSN name-resolution surface and then whole for the
    L614RECHECK spare;
  - `math/lemmas.md` for the cited rows.
- Live dependency surface read at verdict filing:
  `git show main.collatz.g1:math/lemmas.md`, at parent tip
  `d86ffc439759f038fbc5bd0ae10a1d8ad957c49e` for the five primary rows and
  `e24c889429b39bf2fca01a5f1a312d8d18ce4a16` for SUBKAPPA, MPLUSN,
  UNDERCUT, and L614RECHECK.
- Live dependency card read at verdict filing:
  `git show main.collatz.g1:math/g1_tower/L577_anchor_clearance_reduction/_index.md`.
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
   merge commit on the verifier branch.  At the final EXECUTE entry, after the
   verifier's own earlier report commits, status again showed no tracked edit
   and only the current untracked plan; `git rev-list --merges <pin>..HEAD`
   printed nothing and `MERGE_HEAD` remained absent.  All later writes are
   confined to the seed directory.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g1` was
   `aca633b3f2da7d2e677e98f97ccf10bf3372f157`, exactly the first-PREPARE
   merge-base.  The parent branch later advanced outward, but no parent byte
   entered this verifier's branch and the merge-base did not move.
3. **Pin resolving.** `git rev-parse
   aca633b3f2da7d2e677e98f97ccf10bf3372f157^{commit}` returned that same
   hash.  Targeted `git cat-file -e` checks also resolved the named kernel
   source and the author's referenced `.fractal/main.collatz.g1/memory/audits.md`.
   The latter was not read.
4. **Frozen read.** The named route, lead, card, and evidence trees and the
   pinned ledger were extracted with
   `git archive aca633b3f2da7d2e677e98f97ccf10bf3372f157 ... | tar -x` into
   this verifier's scratch tree.  The final extraction expressly included both
   L604 and L605 triples and their shared route-page fidelity baseline.  No
   claim byte was read from any working tree.

At first PREPARE, two automatically wired subscriptions to the parent's
`public` and `outbox` channels were found and removed before any consumption.
`fractal radio subs --json` returned `[]` at EXECUTE entry and again at verdict
filing.  No channel was subscribed afterward.  The first sealed inbox listing
returned zero messages.  At verdict filing, the metadata-only listing showed
one unread arrival from the
commissioning parent, UUID `64CF39A3`, subject
`Re: REFUTATION PDHORIZON: displayed 12.2394... constant is false`, priority
10.  It was not a KILL/STOP subject, so its body was not opened and no reply or
action was taken through the five-primary-row verdict filing.  At the continued
run's PREPARE, after that filing had discharged the original seal, the message
was opened.  It was only an acknowledgment that the parent would treat the
displayed PDHORIZON decimal as refuted and retain separately certified exact
inequalities and the `<12.24` consequence; it contained no directive and bears
on no spare.  SUBKAPPA's EXECUTE-entry metadata check showed zero unread and one
total inbox message and did not reopen the body.  The subscription table again
returned `[]`.

The continued PREPARE independently re-read all four isolation facts from
command output: the worktree was committed-clean with no `MERGE_HEAD` and no
merge commit; `git merge-base HEAD main.collatz.g1` remained
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; that pin resolved; and a targeted
`git archive` extraction of `math/lemmas.md` succeeded.  SUBKAPPA then used a
new targeted archive extraction for the L601 and tape-lead roots, never claim
working-tree bytes.

MPLUSN's continued PREPARE re-read the same four facts from command output:
committed-clean with no `MERGE_HEAD` or merge commit; merge-base still the
pinned hash; pin resolving; and a targeted archive extraction succeeding.
Its EXECUTE made two further targeted archives, one of the complete bridge
plausible referent and route citation page, and one of the exact named
row/spare roots used by the bounded resolution inventory.  No claim working
tree was read.  At MPLUSN entry and filing, `fractal radio subs --json`
printed `[]`; the metadata-only inbox listing showed zero unread, one total,
and the same sole UUID `64CF39A3`.  No new message arrived, no body was opened
this pass, and no subscription was added.  The parent tip at filing was
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`; its outward position did not move
the merge-base or admit a parent byte.

UNDERCUT's continued PREPARE re-read the same four facts from command output:
committed-clean with no `MERGE_HEAD` or merge commit; merge-base still
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; that pin resolving; and a
targeted `git archive` extraction succeeding.  EXECUTE then extracted the
complete undercut lead and its already permitted tracking-route baseline from
the pin.  At UNDERCUT entry and filing, `fractal radio subs --json` printed
`[]`; the metadata-only inbox listing showed zero unread, one total, and the
same sole UUID `64CF39A3`.  No new message arrived, no body was opened, and no
subscription was added.  The parent tip at filing was
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`; its outward position did not move
the merge-base or admit a parent byte.

L614RECHECK's continued PREPARE and EXECUTE re-read the same four facts from
command output: before the current plan was created the worktree was
committed-clean, with no `MERGE_HEAD` or merge commit; at EXECUTE entry status
showed only that node-local untracked plan and no project edit; the merge-base
remained `aca633b3f2da7d2e677e98f97ccf10bf3372f157`; the pin resolved; and a
targeted `git archive` of the complete four-file L614 card succeeded.  The
fresh extraction's SHA-256 manifest is preserved in the execute record.  No
claim working-tree byte was read.  At entry and filing,
`fractal radio subs --json` printed `[]`; the metadata-only inbox listing
showed zero unread and one total, still the sole UUID `64CF39A3`.  No new
arrival appeared, no body was opened this pass, and no subscription was added.
The parent tip at filing was
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`; its outward position did not move
the merge-base or admit a parent byte.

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
   python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/check_recurrence.py \
     --scope-probe
   ```
2. **Ungated computed result.**  In a scratch copy, changing only
   `tally["boundary_pairs"] += 1` to `+= 2` changes the reported count from
   54,423 to 108,846, but `main.py` still exits zero and prints
   `CARRY-SEED RECURRENCE EVIDENCE: ALL CHECKS PASS`.  The preserved
   reproducer is:
   
   ```sh
   python3 \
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
4. **False nested-hit clause over the stated merely-forced windows.**  Seed
   (y=7) has the nested forced windows ((t,L)=(0,2)) and
   ((t',L')=(1,2)) in the same orbit word: the states begin
   (7,11,17), so (H=(7+1)/2^2=2) and
   (H'=(11+1)/2^2=3).  The pinned clause claims
   (H'=3^{t'-t}H=6), a contradiction.  More generally, for a hop
   (s=t'-t) through odd states,

   \[
      H'=3^sH\,2^{L-s-L'}.
   \]

   Thus the displayed clause holds precisely when the windows are co-terminal,
   (L'=L-s), as exact depths are, but mere forcedness does not supply that
   condition.  The new red-capable leg prints the seed-7 witness and exits
   nonzero in its default as-stated mode; its `--coterminal` mode checks 158
   repaired pairs and exits zero:

   ```sh
   python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/check_nested_hit_as_stated.py
   python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/check_nested_hit_as_stated.py \
     --coterminal
   ```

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
   python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/pdhorizon/check_pdhorizon.py \
     --constant-only
   ```
2. **Ungated computed result.**  In a scratch copy, changing only
   `sites += 1` to `sites += 2` changes the printed count to 10,501,278 while
   the checker still exits zero and prints `PASS`.  Rerun:
   
   ```sh
   python3 \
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

This is one composite row.  Its subject is the following four repaired
surfaces, as filed at the pin, together with a fresh verification of the
growing-gap R1/R2 core.  It is not a claim that these families exhaust the
residual cell.

1. **L600 evidence gate.**  The post-tape card carries a clearance fence:
   finite parity windows determine the listed positional data, but pd and
   clearance read an unbounded future and are excluded.  Its machine surface
   says that `evidence/main.py` composes its checks and exits zero only on
   all-green printed output.  Among its exact reproducibility claims are all
   1,023 odd-start words of lengths at most 10, the six stated post-tape
   instances, and exactly 1,781,129 anchor hops with zero bank-direction
   disagreements.  The two independent verifier scripts and their boundary
   inputs are also part of that surface.
2. **LIFTBIT scope and informs fence.**  For the inverse-cylinder residues
   \(R_N\), truncated endpoints \(\alpha_N\), and lift bits \(\eta_N\), the
   page states the displayed dictionary, grammar-window cosets, the all-zero
   THEOREM-U face, the exact implication
   \(3^{O_r}<2^D\Rightarrow\sum_{j<D}\eta_{r+j}\ge1\), and the H1 TENDING
   demand.  L614's linear ray only **informs** that demand and supplies no
   premise.  The repaired scope says that dictionary/grammar/coset decisions
   are integral, while the C6 import-certificate leg uses two exact integer
   certificates and otherwise labelled floating-point corroboration.  Its
   evidence surface claims aggregation with a red exit on any failed leg and,
   in particular, exactly 34,502 endpoint-bound/endpoint-identity instances.
3. **SURPLUS aggregation, exact-decision scope, and labels.**  The page states
   the schedule-free block telescope, the block-height irrationality
   criterion, its 8/5 and STRATA-2 consequences, the mantissa identities, the
   M-dependent surplus demand, the virtual-LOCK test, and the fence that this
   height/LOCK family is silent on displayed parts of the residual cell.  Its
   repaired machine surface says that `main.py` aggregates five legs and exits
   zero only on all-green output; that every claim-bearing decision is made in
   integer/rational arithmetic and floating point appears only in report
   lines; and that the three named rays are labelled according to the computed
   surplus-demand predicate.  The repaired page bracket for
   \((1+S_{r_J})/H_J\) is \([0.0198,1.479]\), explicitly not the old
   \([1/2,1]\) bracket.
4. **THETA repair and R1/R2 core.**  For positive integers
   \(d_0,g_0,c,h\), let

   \[
   v=1^{d_0}0^{g_0}1^{d_0+c}0^{g_0+h}1^{d_0+2c}0^{g_0+2h}\cdots,
   \quad q=\frac{3^c}{2^{c+h}},\quad
   \rho=\frac{2^{d_0+g_0}}{3^{d_0}},
   \]

   and \(f_q(x)=\sum_{n\ge0}q^{-n(n+1)/2}x^n\).  R1(a) is the exact
   two-point identity in \(\mathbb Z_2\)

   \[
   \nu(v)=-1-\rho\{f_q(\rho)-2^{-g_0}f_q(\rho2^{-h})\}.
   \]

   R1(b), explicitly conditional on the Väänänen--Wallisser SATZ, says
   that

   \[
   \frac hc>\theta_*:=\frac{\sqrt{17}-1}{4}\log_2 3-1
   =0.2375013\ldots
   \]

   makes \(\nu(v)\) irrational; hence no nonnegative integer realizes the
   word, and the conclusion persists under a finite prefix and a shift.
   R1(c) says that the additional inequality
   \(h/c<\log_2 3-1\) gives DIV* and H1: pd begins at the exact first
   \(j\) satisfying \(2(d_0+g_0+(c+h)j)\ge3c\), clearance tends to
   infinity, and the minimum block multiplier tends to infinity.  Thus the
   open corridor between those two constants is an infinite killed family,
   not a cell kill.  R2 says restriction to \(j\equiv s\pmod k\) replaces
   \(q\) by \(q^{k^2}\), leaves the VW exponent \(\gamma\) invariant, and
   increases the point count, so the VW threshold only worsens.  The strip
   \(1\le h\) and \(h/c\le\theta_*\) remains open.  The repaired evidence
   labels its ten certificate pairs as seven corridor and three
   beyond-corridor cases, computes D2 and E2 rather than hardcoding them, and
   retracts application novelty in favor of the recorded prior literature.

## THETA2 (b) Checklist

Every item in the canonical section is adjudicated below in its filed wording.

1. **"almost all" quietly upgraded to "all": not found.**  R1 quantifies
   over the displayed four-parameter schedule and its shifts, not arbitrary
   residual-cell words.  The L600 finite census remains explicitly measured.
2. **induction that presupposes termination: not applicable.**  The finite
   recurrences and telescopes do not assume an orbit terminates; irrationality
   is used in the opposite direction to rule out a finite integer seed.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.**  The load-bearing R1/R2 comparisons are deterministic.
4. **circular use of a statement equivalent to Collatz: not found in the R1/R2
   core.**  The seed series and finite-prefix transport were re-derived.  The
   SURPLUS and LIFT pages themselves carry the realized-word/circularity
   fences.  This verdict does not use their heuristic orientation sentences.
5. **exceptional sets dropped from density arguments: not applicable.**  No
   density inference is made.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   not found.**  R1(a) is a \(\mathbb Z_2\) identity.  R1(b) first proves the
   seed irrational and only then concludes that it is not a nonnegative
   integer; it does not infer integer realizability from shift dynamics.
7. **finite verification (~2^71) cited as more than base-case coverage:
   not found in the mathematical core.**  The universal statements are
   algebraic or conditional on the cited theorem, not extrapolated from the
   ten certificate pairs.  The exact evidence-count sentences nevertheless
   fail the separate reproducibility/gating test below.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.**  The series is the exact word seed; R1(c) checks
   word-level positional criteria rather than an averaged orbit.
9. **Model-class transport instead of entailment: not applicable.**  No
   axiom-system extension is classified.
10. **Uniformity over an infinite family asserted from finitely many
    instances: not found.**  The dependence on \(d_0,g_0,c,h\) is explicit;
    the finite evidence grids are labelled checks, not a proof of uniformity.
11. **Consequence sentences are claim surfaces: partly failed on the evidence
    consequences, not on R1.**  Irrationality really implies nonintegrality,
    and rational-affine finite-prefix transport preserves it.  In contrast,
    the three evidence surfaces' "only on all-green" and exact-scope/count
    consequences are false as detailed in part (d).
12. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
    The inventories are the arithmetic run/gap schedules, sufficiently late
    pd anchors, and explicit finite grids.  H1 is used only in its TENDING
    form; the statement does not replace it by mere unbounded depths.
13. **Reproducibility notes are claims: failed.**  All 23 named executable
    scripts were freshly rerun and their printed output read.  Their unmutated
    runs reproduced, but three claim-bearing computed results can be falsified
    while their respective aggregators still print all-green; one asserted
    exact-arithmetic scope is false; and one cited module still states the
    retracted bracket.
14. **Verdict words spelled in full: passed.**  This report uses
    `refuted-as-stated` and does not abbreviate it.
15. **Certified-bracket functions fail loudly: passed for the repaired THETA
    D2 leg.**  Its exact rational certificates feed a false value into the
    aggregator under mutation, and the independent checker brackets both
    boundaries with integer-power comparisons.  No capped routine silently
    returns an endpoint.
16. **A harness leg with no failing input is decoration: failed on three
    author evidence results, passed for the repaired THETA legs and the
    independent core.**  The L600 census count, LIFTBIT coverage count, and
    SURPLUS ray classifications have falsifying mutations that remain green.
    The THETA pairs/D2/E2 mutations all turn the author aggregator red.  The
    companion matrix makes every other named leaf visibly red, and the
    independent harness names four concrete negative-control inputs.

The two neighbouring disciplines are only pointed to: the orbit-deduplication
rule in `approach_vetting` and the evidence-tests-its-own-clauses rule in
`node_authoring`.

## THETA2 (c) Weakest steps

The three weakest mathematical steps were attacked independently.

1. **Two-point regrouping.**  With
   \(A_j=jd_0+cj(j-1)/2\),
   \(r_j=A_j+jg_0+hj(j-1)/2\), and
   \(E_j=2^{r_j}3^{-A_j}\), direct division gives
   \(E_{j+1}/E_j=\rho q^{-j}\), hence
   \(E_j=\rho^j q^{-j(j-1)/2}\).  Splitting
   \((1-2^{-g_{j-1}})E_j\) gives exactly the two displayed values of
   \(f_q\).  The independent checker instead sums finite run blocks as
   `Fraction`s and retains the terminal telescope term; four unrelated inputs
   agreed exactly.  This step survived.
2. **VW threshold and hypotheses.**  In the branch
   \(3^c>2^{c+h}\), the source exponent is
   \(\gamma=1-(1+h/c)/\log_2 3\); solving
   \(\gamma<(5-\sqrt{17})/4\) gives precisely \(h/c>\theta_*\).  In the
   other branch \(\gamma=0\).  The primary SATZ was inspected at its
   statement pages: \(q=3^c/2^{c+h}\) is reduced with numerator magnitude
   greater than one, both points are nonzero rationals, their ratio \(2^h\)
   is no integral power of \(q\), the 2-adic convergence condition holds,
   and the rational-seed assumption supplies a nonzero integer linear form.
   The checker brackets \(\theta_*\) independently between
   \(95000274701/400000000000\) and
   \(475003727539/2000000000000\).  The imported proof was not re-proved;
   the conditional application survived.
3. **Cell membership and regrouping.**  The pd onset follows for every
   future offset from monotonicity of \(d_j+g_j\).  The exact lower bound
   \((3c-2h)j+O(1)\) makes clearance tend to infinity, and the quadratic
   coefficient of the minimum block multiplier is
   \(\tfrac c2(\log_2 3-1-h/c)\).  Direct schedule checks covered four
   corridor inputs.  Replacing \((c,h)\) by \((k^2c,k^2h)\) in a
   subladder preserves both height branches of \(\gamma\); a wrong
   \(k\)-rather-than-\(k^2\) scaling is detected.  These steps survived.

## THETA2 (d) Strongest attack

The mathematical attack in part (c) did not break R1/R2, but the repaired
evidence subject broke in five independently reproducible places.

1. **L600 exact census count is ungated.**  In a copied frozen tree, changing
   `tot = sum(agree.values())` in `extended_post_tape2.py` to twice that
   value makes the output say `hops = 3562258`, contradicting the filed exact
   1,781,129 count.  `main.py` still exits zero and prints `ALL CHECKS PASS`.
2. **LIFTBIT exact coverage count is ungated.**  Changing the computed
   `n_alpha += 1` to `n_alpha += 2` makes the printed count 69,004 rather than
   34,502, yet its aggregator exits zero and prints `all legs green`.
3. **SURPLUS ray labels are ungated.**  Replacing the computed `fires`
   predicate by `False` for all three named rays changes a substantive
   classification (including the printed 8/5 result), but the leaf records no
   failure and `main.py` again exits zero with `all legs green`.
4. **The SURPLUS exact-decision scope sentence is false.**
   `strata_and_rays.py` imports `math.log`; its DIV*, height-trend, lambda, and
   L614-slack booleans use those floating values directly in PASS decisions.
   They are not merely report lines.  This is a content defect in the repaired
   scope, distinct from numerical falsity of the underlying inequalities.
5. **A stale false bracket remains in a cited artifact.**  The repaired page
   correctly retracts \([1/2,1]\), but `virtual_lock.py` still claims it in
   its module text.  From its own one-block formula
   \((2-x)/(1+2^g x)\), \(x=(2/3)^d\), exact witnesses are
   \((d,g)=(1,5)\), giving \(4/67<1/2\), and \((6,1)\), giving
   \(1394/857>1\).

The preserved reproducer is
`.fractal/main.collatz.g1.verify_mint_recycle/report/harness/theta2/`.
After the README's targeted frozen extraction, run

```sh
PY=python3
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
$PY "$ROOT/report/harness/theta2/audit_surfaces.py" \
  --frozen-root "$ROOT/tmp/theta2_frozen"
$PY "$ROOT/report/harness/theta2/mutation_matrix.py" \
  --frozen-root "$ROOT/tmp/theta2_frozen"
$PY "$ROOT/report/harness/theta2/check_core.py"
```

The same README gives the exact `run_author_evidence.py` command for all 23
unmodified author scripts and preserves every printed stream and command in a
requested output directory.

The surface audit reports all eight expected outcomes: the three ungated
results, three red repaired THETA controls, the stale bracket, and the false
scope sentence.  The mutation matrix makes the other 15 named leaves visibly
red (a nonzero final failure marker counts as red even where a leaf itself
returns zero).  The core checker is structurally disjoint: it uses exact
finite-run regrouping with the terminal boundary term and independent
integer-power brackets, rather than the author's modular per-one/cylinder/
theta three-way comparison.  Its named failing inputs are
`(d0,g0,c,h,blocks)=(1,1,2,1,7)` for the two-point coefficient,
`(c,h)=(5,1)` for the lower threshold, `(1,1,1,1)` for cell membership,
and `(c,h,k)=(2,1,2)` for R2 scaling.  All four negative controls turn it
red.  It is a pure word-series/schedule leg, so saturation seeds are not
applicable; the rerun L600 orbit reproduction includes
\(2^N-1,2^N-3,2^N-5\) at \(N=16,32,64\), and its flipped-parity input
fails.

All 23 named author executables were also run unmodified from the fresh frozen
bytes under a 600-second bound, and every printed log was read.  All returned
zero and matched the pages' substantive baseline values.  THETA's
`audit_forms.json` and `literature_window.json` reproduced byte-for-byte;
`probe.json` and `deep_probe.json` differed only in their elapsed-time fields.
That baseline success does not cure the five content/gating defects above.

The surviving fragments are: the conditional R1(a)--(c) derivation and R2;
the repaired THETA pairs/D2/E2 gates and novelty retraction; the LIFTBIT
L614-informs fence and qualified C6 scope; the SURPLUS page's corrected
reported ratio bracket; and the unmutated finite computations as computations,
not as proof of their ungated exact-result sentences.

## THETA2 (e) Dependencies

The parent ledger was re-read from committed bytes at tip
`d86ffc439759f038fbc5bd0ae10a1d8ad957c49e`.  Its live records for L326,
L379, and L577 are `proved|1` with no stale marker; L600, L601, and L614
are `proved|0`; L683 is `proved|2`.  The dependency reading is as follows.

- L600's proof surface names L379's hop identity, L577's anchor setting, and
  L326 for its fenced archimedean consequence.  Those cited live card texts
  match the stated uses.  The present finding is in L600's evidence gate and
  does not assume any of them false.
- LIFTBIT consumes L379/THEOREM U and L577(E) in TENDING form; both statements
  match the live cards.  L601 is re-derived/inform-only, and L614 is expressly
  inform-only.  The latter supplies no load-bearing premise.
- SURPLUS consumes L577(E) for its H1 TENDING consequence.  L614 only informs
  its displayed silence witnesses, so no conclusion here is based on that
  record.
- R1(c) consumes L577(B)/(C)/(E), whose positional pd, backward-clearance, and
  TENDING statements match the uses.  R1(a)'s seed coordinates and the DIV*
  display are attributed to L601.  On the narrow reading they are definitions
  plus elementary identities re-derived in this audit, so no proposition from
  that row is load-bearing.  On a broader reading in which "the tape never
  terminates" imports L601's global equivalence, that citation would not
  support the consequence at the live ledger state; however irrationality
  directly excludes every nonnegative integer, so the R1 conclusion does not
  need that broader import.  This is the required dual reading.
- K. Väänänen and R. Wallisser, *Zu einem Satz von Skolem über lineare
  Unabhängigkeit von Werten gewisser Thetareihen*, `Manuscripta Mathematica`
  **65** (1989), 199--212
  (`https://eudml.org/doc/155434`), is a published import, not a ledger row.
  The retrieved scan's SHA-256 is
  `420703b1071ffaa20a260e9dc566bc0f08856a8230104e2cd4b4a10c2dd6c116`,
  matching the pinned source record.  Its SATZ and statement hypotheses were
  checked at printed pages 200--201, including
  the nonzero-point and no-\(q^n\)-ratio conditions.  Its proof was not audited,
  exactly as the row's conditional fence says.  The cited Hankel-window page,
  L577, L601, and L614 artifacts all exist at the pin.  L683 is not consumed by
  this row.  Every named executable, THETA output JSON, and bundled literature
  asset in the docket's four frozen roots also exists at the pin.

There is no batch-internal dependence on RECURRENCE or PDHORIZON.

## THETA2 Verdict

**refuted-as-stated.**  Three repaired evidence results remain ungated, the
SURPLUS exact-decision scope sentence is false, and a cited SURPLUS module
retains a false bracket.  These are evidence-surface defects; no mathematical
counterexample to the conditional R1/R2 core was found.

## L604CARD (a) Restatement

For the shortcut map (T), suppose a positive integer (M) has, from time
(t), the parity block (1^d0^g1^{d'}), where the zero following the first
run makes its depth exactly (d).  Put

\[
 T^t(M)+1=2^dH,\quad
 2^tT^t(M)=3^{O_t}M+C_t,\quad A=g+d',
\]

and let (r) be the least positive representative of
(3^{-d}(1-2^g)\pmod {2^A}).  The card asserts a unique nonnegative lift
coordinate (k) with

\[
 H=r+k2^A,\qquad
 3^{O_t}M=2^{t+d}(r+k2^A)-C_t-2^t,
\]

and consequently the corresponding seed floor.  It further asserts the exact
four-face dichotomy

\[
 H<2^g\quad\Longleftrightarrow\quad r<2^g\ \hbox{ and }\ k=0,
\]

with (k>0) forcing (H>2^{g+d'}).  For fixed (d) and (d'\ge3), two
adjacent alternative gaps cannot both have (r<2^g); hence every interval of
(m) candidate gaps contains at least (\lfloor m/2\rfloor) toll-active
gaps.  Finally, for a word (v) of length (h), beginning in zero and
containing (b) ones, the same assertions hold with

\[
 K_0(v)=C(v)+2^h-3^b,\quad A=h+d',\quad
 r=[-3^{-(d+b)}K_0(v)]_{2^A}.
\]

The whole row also includes its evidence and reproducibility sentences: four
schedule words, every odd seed through 2001 for 28 shortcut steps, the stated
identity/dichotomy/general-word checks, and three mutations that must fire.
The card fences the density statement to alternative gap completions, makes no
orbit-frequency or divergence claim, and leaves (k=0) as orbit-state data.

## L604CARD (b) Checklist

- **"almost all" quietly upgraded to "all":** not found in the mathematical
  law.  Its universal quantifiers follow from congruence algebra; the density
  statement is explicitly about alternative gaps, not sampled orbit gaps.
- **induction that presupposes termination:** not applicable.  The sole
  induction is on a finite cylinder length and has both parity cases; no orbit
  termination is assumed.
- **probabilistic or averaging heuristics presented as proofs:** not
  applicable.
- **circular use of a statement equivalent to Collatz:** not found.  The card
  proves a finite-prefix identity and expressly disclaims a divergence result.
- **exceptional sets dropped from density arguments:** not found in the
  adjacent-gap argument.  Its inventory is every integer gap in a stated
  finite interval, and the no-adjacent-inactive lemma gives the floor directly.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found.  The binary-block calculation is used only to classify alternative
  residues; positivity of the actual integer (H) is separately used to prove
  (k\ge0), and the page carries the orbit-state fence.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found in the proof.  The finite author run is labelled evidence, not the
  source of universality.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not applicable.
- **Model-class transport instead of entailment:** not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  not found in the proof.  The law is symbolic in (d,g,d',v,t,M), and no
  constant is inferred from the finite sweeps.
- **Consequence sentences are claim surfaces:** the seed floor, lift
  dichotomy, positive-lift strengthening, adjacent-gap density, and generalized
  word form were attacked separately and survived.  The evidence PASS
  consequence does not survive, as recorded under reproducibility and
  decoration below.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed.
  The only density inventory is “alternative gap lengths” for fixed (d,d'),
  and the card explicitly warns that this is not the window inventory of one
  orbit.
- **Reproducibility notes are claims:** **failure.**  The literal baseline and
  all three advertised author mutations reproduce, but independent mutations
  can double either computed pair count, or reverse the computed schedule
  activity classification, while the run still exits zero and prints `PASS`.
- **Verdict words spelled in full:** applicable to this report; the verdict is
  written in full below.  The pinned author card carries no verifier verdict.
- **Certified-bracket functions fail loudly:** not applicable; no capped
  numeric enclosure occurs.
- **A harness leg with no failing input is decoration:** **failure on three
  author result fields.**  The raw-pair count, two-hop count, and schedule
  activity result can each be corrupted without making the author run red.
  The independent replacement's named mathematical failing input is
  ((d,g,d',H)=(1,1,3,5)).

The neighbouring evidence-tests-its-own-clauses discipline fails exactly at
those three computed outputs.  The orbit-ensemble deduplication discipline is
not applicable: no statistical claim is made.

## L604CARD (c) Weakest steps

1. **Hit congruence and generalized carry.**  Starting with
   (T^t(M)+1=2^dH), the (d) odd steps end at (3^dH-1).  Applying the
   finite-word identity across (v) gives

   \[
   2^hT^{t+d+h}(M)=3^b(3^dH-1)+C(v).
   \]

   If the following run has depth at least (d'), adding (2^h) and
   factoring its (2^{d'}) gives

   \[
   2^{h+d'}H'=3^{d+b}H+C(v)+2^h-3^b
                 =3^{d+b}H+K_0(v).
   \]

   Because (v_0=0), (C(v)) is even, so (K_0(v)) is odd.  Reduction
   modulo (2^{h+d'}) therefore gives the stated nonzero residue class.
2. **Archimedean lift and dichotomy.**  An odd positive (H) in that class is
   (r+k2^A).  Since (0<r<2^A), positivity excludes (k<0).  Adding
   (2^t) to the finite cylinder identity gives the exact seed lift.  Dropping
   the nonnegative (k)-term gives the floor.  If (k=0), comparison with
   (2^g) is exactly comparison of (r); if (k\ge1), then
   (H\ge r+2^A>2^A\ge2^g), proving every face of the dichotomy.
3. **Adjacent-gap obstruction.**  Write (U=3^{-d}\in\mathbb Z_2).  Inactivity
   at (g) says the (d') bits of (U) beginning at (g) repeat its first
   (d') bits.  Inactivity also at (g+1) makes the (d'+1) shifted bits
   constant, hence makes the first (d') bits all one because (U) is odd.
   Thus (3^{-d}\equiv-1\pmod {2^{d'}}), or
   (3^d\equiv-1\pmod {2^{d'}}), impossible modulo 8 when (d'\ge3).
   A binary string with no two adjacent inactive positions has at most
   (\lceil m/2\rceil) inactive positions in an interval of length (m),
   giving the claimed active floor.

## L604CARD (d) Strongest attack

The mathematical counterexample attack used
`report/harness/l604card/check_l604card.py`.  Unlike the author's closed
inverse-cylinder schedules and seed-forward orbit sweep, it generates hits by
scanning the positive quotient (H'), solves the residue one bit at a time,
and brute-forces short prefix truth tables.  It checked 1,860 generalized hits,
all four dichotomy faces, 5,120 adjacent-gap triples, 216 arbitrary-prefix
transfers, and 281 run pairs on the required
(2^N-1,2^N-3,2^N-5) families for (N=32,64,96).  It found no mathematical
counterexample.  Its false inverse-direction control fails at the named word
(10111), corresponding to ((d,g,d',H)=(1,1,3,5)).

The evidence-gating attack **succeeded**.  The frozen baseline printed

```text
PASS: L604 toll-transfer seed-lift evidence green
(4 schedule words, 6618 raw orbit pairs, 6126 two-hop boundary pairs)
```

and each advertised residue mutation exited nonzero at ATS0 pair 0.  But three
separate source copies behaved as follows:

- `orbit_pairs += 1` changed to `+= 2`: exit 0 and `PASS` with 13,236;
- `two_hop_pairs += 1` changed to `+= 2`: exit 0 and `PASS` with 12,252;
- the returned activity predicate reversed: exit 0 and `PASS`, with changed
  schedule result fields.

The durable reproducer is
`report/harness/l604card/audit_author_gating.py`; it goes red if these defects
are repaired.  The author's finite-inventory guards were also probed directly:
they silently skip no member of the stated 1--2001/28-step inventory.  Every
named L604 card/evidence link exists at the pin.

**Mint fidelity.**  A clause-by-clause comparison against the frozen route
section found no scope or strength inflation.  The card carries the exact-first
run/at-least-second-run reading, positivity, the alternative-gap fence, the
mod-8 condition (d'\ge3), the generalized odd-(K_0) condition, Candidate
proof hedge, and the no-divergence/no-orbit-density disclaimers.  The route
calls L604 the card of record and defers these proof/evidence details to it.
The card re-proves the finite cylinder law rather than relying on the route's
L577 provenance sentence; this changes no mathematical claim or hedge.

Thus the surviving fragments are the whole displayed seed-lift mathematics,
including the generalized form and adjacent-gap density, and the unmutated
finite computations as computations.  What falls is the card's evidence
surface and terminal green consequence.

## L604CARD (e) Dependencies

The live parent ledger was read from committed bytes.  The card declares no
consumed row, and the proof above is self-contained.  L379/THEOREM U is named
only as an identification of the (v=0^g) specialization; no inference rides
on it.  L601 is expressly disclaimed, and L605 is a consumer rather than a
premise.  On either reading of the route's statement that its bridge context
“consumes L577,” no L577 assertion is needed for the finite-word theorem
re-derived here.  Therefore there is no external or batch-internal
load-bearing dependency capable of curing or causing the evidence defect.

## L604CARD Verdict

**refuted-as-stated.**  Three computed evidence results are accepted after
deliberate corruption.  This is an evidence-surface refutation; the exact
seed-lift law, dichotomy, adjacent-gap lemma, and generalized (K_0) form
survived independent mathematical attack.

## L605CARD (a) Restatement

This row is only the restricted family theorem, not the route page's
parametric wedge.  Fix (c\in\{0,2\}) and any (d_0\ge24), then set

\[
 d_{i+1}=\left\lceil\frac{4d_i}{3}\right\rceil,\qquad
 G_i=\left\lceil\frac{d_i}{4}\right\rceil+c.
\]

For (g=G_i,G_i+1), let

\[
 r(g)=[3^{-d_i}(1-2^g)]_{2^{g+d_{i+1}}},
\]

and choose (g_i) to be the first of those two gaps with
(r_i=r(g_i)\ge2^{g_i}).  L604's adjacent-gap obstruction is asserted to
make this possible.  Form

\[
 w_c=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots,\quad
 t_i=\sum_{j<i}(d_j+g_j),\quad O_i=\sum_{j<i}d_j.
\]

Using the card's exact finite carry (C_N), put
(P_N=3^{O_N}/2^N), (S_N=C_N/3^{O_N}), and define DIV* by
(P_N(1+S_N)\to\infty).  The theorem asserts, for both offsets and every
allowed initial depth:

1. every anchor is positionally pd, its exit clearance is exactly
   (Q_i=3d_{i+1}-2g_i\to\infty), and L577(E)'s eventually-always
   TENDING version of H1 holds;
2. DIV* holds;
3. the anchor margin
   (\lfloor O_i\log_2 3\rfloor-t_i-d_i\to+\infty);
4. every boundary is toll-active, so its boundary-window toll density is one;
5. the least nonnegative length-(N) cylinder representatives (R_N\to\infty),
   equivalently (\beta(N)=\lfloor\log_2R_N\rfloor\to\infty); hence the
   forecast parity disagrees at infinitely many stages and no nonnegative integer realizes
   (w_c).

The card explicitly calls this a family-level construction, not a region or a
Collatz divergence theorem, and makes no assertion for general rational
((R,\beta)).

## L605CARD (b) Checklist

- **"almost all" quietly upgraded to "all":** not found in the mathematical
  proof.  “Every (d_0\ge24)” is supported by inequalities uniform in (d_i),
  not extrapolated from ATS0/ATS2 at (d_0=24).
- **induction that presupposes termination:** not applicable.  The depth
  recursion and finite-prefix compatibility are ordinary integer recursions;
  no shortcut orbit is assumed to terminate.
- **probabilistic or averaging heuristics presented as proofs:** not
  applicable.
- **circular use of a statement equivalent to Collatz:** not found.  The
  constructed parity words are shown to have no integer realizer; the card does
  not assume that all integer orbits converge.
- **exceptional sets dropped from density arguments:** not found in the
  theorem.  Every constructed boundary is selected active; “density one” is
  expressly density on that complete boundary inventory.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  not found in the proof.  The cylinder word is treated as an abstract
  compatible system, and the divergent Archimedean seed floor is the separate
  argument excluding an integer realizer.
- **finite verification (~2^71) cited as more than base-case coverage:** not
  found as a proof step.  The author labels the (d_0=24), 25-pair checks as
  finite structural evidence.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** not found.  DIV* and the sub-critical margin are calculated on the
  exact selected word; the no-realizer conclusion uses exact representatives.
- **Model-class transport instead of entailment:** not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  the finite evidence alone would not warrant the (d_0) quantifier, but the
  proof does: (d_i\ge24), (g_i\le\lceil d_i/4\rceil+3), and the two exact
  power certificates make all estimates uniform.  No failure was found on this
  mathematical surface.
- **Consequence sentences are claim surfaces:** the H1, DIV*, sub-critical,
  density-one, (R_N\to\infty), forecast-disagreement, and no-realizer consequences
  were attacked separately and their derivations survived.  The evidence's
  terminal exact-decision consequence fails below.
- **Sequence quantifiers carry inventory bounds in the claim text:** passed on
  the mathematics.  The family, offsets, initial depths, complete boundary
  inventory, pd-anchor subsequence, and eventually-always H1 quantifier are all
  named; the parametric wedge is expressly excluded.
- **Reproducibility notes are claims:** **failure.**  The baseline and the three
  advertised residue mutations reproduce, but false exact sub-critical
  decisions at ATS0/19 and ATS2/22, a corrupted intermediate clearance, and a
  false selector count all remain green.
- **Verdict words spelled in full:** applicable to this report and written in
  full below.
- **Certified-bracket functions fail loudly:** not applicable; the evidence
  contains no capped enclosure routine.
- **A harness leg with no failing input is decoration:** **failure.**  The
  author assigns (Q_i) to the claimed formula instead of computing the
  suffix maximum, so replacing (Q_{10}) by 1 still passes.  Its exact-decision
  and selector-count outputs likewise have no expected-value gate.  The
  independent leg's named failing input is ATS0, (d_0=24), pair 19.

Under the neighbouring evidence-tests-its-own-clauses rule, these three author
legs fail.  Orbit-ensemble deduplication is not applicable because no
statistical orbit ensemble is used.

## L605CARD (c) Weakest steps

1. **Positional records and TENDING clearance.**  With
   (B_i=3d_i-2t_i),

   \[
   B_{i+1}-B_i=3d_{i+1}-5d_i-2g_i
      \le 3-\frac32d_i<0.
   \]

   Thus every anchor dominates its later anchors.  For the exit of block (i),
   the later-anchor expression differs from (B_j) by the fixed quantity
   (2(t_i+d_i)), so its maximum is attained at (j=i+1).  Hence
   (Q_i=3d_{i+1}-2g_i\ge7d_i/2-8\to\infty).  Since every anchor is pd,
   L577(E)'s exact iff yields the eventually-always TENDING form of H1; the
   source word begins at an odd anchor, so its initial-segment fence is harmless.
2. **DIV* and the sub-critical side.**  At anchor starts let
   (A_i=2^{t_i}/3^{O_i}) and (c_i=C_{t_i}/3^{O_i}).  Exact block updates give

   \[
   \frac{A_{i+1}}{A_i}=\frac{2^{d_i+g_i}}{3^{d_i}}<\frac12,
   \qquad
   c_{i+1}=c_i+A_i\bigl(1-(2/3)^{d_i}\bigr).
   \]

   The inequality follows uniformly from (2(d_i+g_i+1)\le3d_i) and
   (3^{2d_i}>2^{3d_i}).  Thus (A_i<2^{-i}), (c_i<2), and (P_N=1/A_N)
   tends to infinity even at each block's minimum; (1+S_N\ge1) gives DIV*.
   Stolz--Cesàro gives (O_i/d_i\to3) and
   ((\sum_{j<i}g_j)/d_i\to3/4), so the normalized margin tends to
   (3\log_2 3-19/4>0), with the strict sign certified by
   (3^{12}>2^{19}).
3. **Toll floor to absence of a realizer.**  L604's active residue floor and
   (A_i\le1,c_i<2) give every positive prefix realizer

   \[
   M>F_i-3,\qquad F_i=\frac{2^{t_i+d_i+g_i}}{3^{O_i}}.
   \]

   Moreover

   \[
   \frac{F_{i+1}}{F_i}=\frac{2^{d_{i+1}+g_{i+1}}}{3^{d_i}},\qquad
   \left(\frac{F_{i+1}}{F_i}\right)^3
       \ge(32/27)^{d_i}\to\infty.
   \]

   Therefore (F_i\to\infty).  The least representative at the end of the
   next odd run is positive and obeys the floor.  Compatibility gives
   (R_{N+1}=R_N+\varepsilon_N2^N) with
   (\varepsilon_N\in\{0,1\}), so the divergent subsequence makes the whole
   representative sequence diverge.  A fixed nonnegative realizer is then
   impossible.

## L605CARD (d) Strongest attack

The independent mathematical route is
`report/harness/l605card/check_l605card.py`.  It uses a
precision-doubling Hensel inverse rather than the author's built-in inverse,
computes (Q_i) from the actual suffix maximum rather than assigning the
claimed formula, evolves the height bounds with exact `Fraction` arithmetic,
and finds representatives by searching the two compatible binary lifts at each
new parity bit.  It reproduced the (d_0=24) exact first indices 20/23,
clearances 84/80 through 87076/87072, 25 active boundaries and no fallback in
each word; it also checked 34 schedules for (d_0=24,\ldots,40), directly
searched four 564--614 bit prefixes with no realizer below (2^{16}), and
validated the search primitive on all nine saturation inputs
(2^N-1,2^N-3,2^N-5), (N=32,64,96).  No mathematical counterexample was
found.  Its negative control correctly goes red because ATS0 pair 19 still has
negative exact margin.

The evidence attack **succeeded in three independent ways**.  The frozen
baseline exited zero and printed first pairs 20/23 and 25+25 active pairs; all
three advertised residue mutations exited nonzero.  Yet:

- changing the exact predicate to classify ATS0/19 and ATS2/22 as
  sub-critical exits zero and prints first pairs 19/22;
- replacing the computed (Q_i) by 1 at (i=10) exits zero with an unchanged
  PASS, exposing that no suffix maximum is computed;
- adding one to `selector_plus_one_count` changes both JSON values from 0 to 1
  and exits zero.

The durable reproducer is
`report/harness/l605card/audit_author_gating.py`.  Every named card, route,
dependency, and executable artifact exists at the pin, and the code's
exact-integer scope line is accurate.

**Mint fidelity.**  The card matches the frozen selected-family paragraph at
exactly its restricted scope: ((R,\beta)=(4/3,1/4)), both stated offsets, every
(d_0\ge24), TENDING rather than merely unbounded H1, DIV*, sub-critical
margin, density one, representative divergence, and no nonnegative realizer.
It retains the two-word/family and no-universal-region fences.  The route's
parametric wedge is explicitly downgraded there and deliberately absent from
this card; that exclusion is not a fidelity defect.

The surviving mathematical fragments are all five restricted-family
conclusions conditional on the L604 fragments used in the proof.  The author
evidence gate and the row's dependency warrant do not survive.

## L605CARD (e) Dependencies

At the filing-time parent tip
d86ffc439759f038fbc5bd0ae10a1d8ad957c49e, the live ledger records L577
as proved|1 with no stale marker.  Its clause (E) says exactly that H1 in the
eventually-always TENDING form is equivalent to (Q_i\to\infty) along pd
anchors, and its
initial-segment fence is carried.  Thus L605's L577 use matches the cited text.

The second declared and genuinely load-bearing premise is L604: its active
residue floor, exact seed lift, and adjacent-gap lemma power conclusions 4--5.
L604 precedes L605 in this batch, but its row is **refuted-as-stated** on its
evidence surface.  The batch rule requires the cited row itself to pass; a
fragment-survival note is not a passing citation.  Independently, the incoming
live ledger records L604 as proved|0 with no stale marker.  Therefore L605 fails
part (e), even though this audit re-derived the particular L604 mathematical
fragments and found them sound.  L601, L602, and L603 are expressly not
consumed.

## L605CARD Verdict

**refuted-as-stated.**  False exact decisions, a corrupted clearance, and a
false selector count are all accepted as green; additionally, the declared
L604 dependency does not pass this batch.  The restricted-family mathematics
itself survived the independent attack.

## SUBKAPPA (a) Restatement

The commissioned spare is the **sub_kappa terminating-tape quantifier audit**.
The name is part of the subject: it should resolve to a symbol, law, or
artifact on the permitted frozen surfaces.  A case-insensitive probe for
sub_kappa, hyphen/space variants, and corresponding Greek-kappa variants over
the pinned ledger, complete pinned L601 tree, and pinned door-facing
tape_infinitude_form lead has zero matches.  The row therefore has no exact
named mathematical object at the pin.  Following the commissioned fallback,
the rest of this section audits L601's terminating-tape statements as the
plausible referent without equating L601 with the missing name.

For an infinite parity word w=(omega_k), L601 defines O_N as the number of odd
letters before N, the carry recurrence

    C_0 = 0,   C_(N+1) = 3^(omega_N) C_N + omega_N 2^N,

the compatible residues R_N = -C_N 3^(-O_N) modulo 2^N, and their 2-adic limit
nu(w).  With

    S_N = sum_(k<N) omega_k 2^k 3^(-O_(k+1)),   P_N = 3^O_N / 2^N,

the page claims C_N=3^O_N S_N and, for every positive integer seed n realizing
w,

    x_N = P_N(n+S_N),
    P_N(1+S_N) <= x_N <= n P_N(1+S_N).

Thus DIV*(w) means P_N(1+S_N) tends to infinity and is equivalent to x_N
tending to infinity for each fixed n>=1.

The terminating-tape quantifiers are:

1. for every w, nu(w) is a nonnegative rational integer exactly when its
   binary expansion has finitely many nonzero digits;
2. for every w satisfying DIV* and H1, finite support of nu(w) gives a
   positive integer realizer whose orbit is divergent and satisfies H1, while
   every L527 counterexample gives such a word;
3. consequently L527 is equivalent to TIF*: every DIV*-and-H1 word has
   infinitely many nonzero seed digits;
4. WordH1(w) has the literal order “for every V, there exists K, for every
   k>=K,” followed by the implication “WordIsPd w k -> V < runDepth w k”;
   it is deliberately vacuous if pd positions are eventually absent; and
5. on natural realizers H1 alone implies divergence, so DIV* is redundant in
   TIF*: equivalently, every H1 word has an infinite-support seed.

This is an equivalence, not a reduction and not a proof of L527.  The evidence
surface claims only bounded exhibits: exact affine lifts and tabulated residue
metrics, 120 prefix identities for nine seeds, finite template magnitudes, a
finite-orbit H1/divergence sanity face, and two adopted bounded verifier
scripts.  It expressly says that the finite tables prove no infinite
nontermination result.  The evidence index says main.py exits zero iff every
assertion holds, while the driver promises a nonzero exit on any assertion or
check failure; one such check is labeled “pd times recur on every tested
orbit.”

## SUBKAPPA (b) Checklist

1. **"almost all" quietly upgraded to "all" — not found in the
   mathematics.**  The proof quantifies over every word by compatible residues
   rather than extrapolating a density-one class.  The evidence recurrence
   label has a separate quantifier defect below.
2. **Induction that presupposes termination — not found.**  Tape termination
   is an explicit antecedent in one implication, never an induction
   hypothesis smuggled into TIF*.
3. **Probabilistic or averaging heuristics presented as proofs — not found.**
   The approximately one-half bit densities are fenced as a finite exhibit.
4. **Circular use of a statement equivalent to Collatz — not found in the
   terminating-tape derivation.**  L527 is the target of an iff, not assumed
   true.  The H1-to-divergence argument uses pd recurrence, not the
   no-counterexample conclusion.
5. **Exceptional sets dropped from density arguments — not applicable.**  No
   density inference proves the result, and the eventually-pd-free word class
   is explicitly retained under implication-form H1.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — not found.**  A word is passed to an ordinary integer only when its
   compatible 2-adic seed has finite nonzero support; no arbitrary 2-adic
   orbit is transported to the positive integers.
7. **Finite verification (~2^71) cited as more than base-case coverage — found
   on the recurrence evidence label, not in the theorem proof.**  The code prints “pd
   times recur” but gates only all(v[1] > 0), existence of at least one sampled
   pd position.  After every computed pd list was truncated to its single
   terminal point, all six rows printed “1 pd times,” yet the check and
   aggregate driver remained green.  The residue tables themselves are
   correctly fenced as finite and are not used to prove TIF*.
8. **Convergence of a relaxed or averaged system standing in for the actual
   orbit — not found.**  The exact identity is checked against actual shortcut
   iterates; abstract words enter only the explicitly 2-adic formulation.
9. **Model-class transport instead of entailment — not applicable.**  No
   axiom-system or certificate-class extension is classified.
10. **Uniformity over an infinite family asserted from finitely many instances
    — not found in the mathematical statement.**  The page repeatedly limits
    template numbers to checked prefixes.  The ungated exact table values are
    a reproducibility defect, not an infinite-uniformity inference.
11. **Consequence sentences are claim surfaces — attacked.**  “H1 implies
    DIV*,” “the hypothesis pair collapses,” and “every H1 word has an
    infinite-support seed” survive the derivation in part (c).  The evidence
    consequence “pd times recur” does not survive its mutation gate.
12. **Sequence quantifiers carry inventory bounds in the claim text — found on
    the evidence gate.**  The card states H1's full pd-position inventory and
    pd-free convention.  h1_implies_div_check.py replaces recurrence
    (for every K there exists k>=K) by a nonempty-list test; its label outruns
    its gate.
13. **Reproducibility notes are claims — refuted on two outputs.**  Six named
    scripts reran successfully from fresh pinned bytes, but success is not
    adequately gated.  Truncating each pd inventory to one point remains
    green.  Separately, flipping the computed residue's low bit after the
    existing assertions changes every exact printed one-bit tally (for example
    33 becomes 32 in the first table row) while main.py still prints its
    all-checks-pass line.  A false exact identity does go red with 120
    mismatches per seed, so the reproducer is not a cannot-fail wrapper.
14. **Verdict words spelled in full — satisfied here.**  This report uses
    refutation-failed and refuted-as-stated in full.
15. **Certified-bracket functions fail loudly — not applicable.**  No capped
    enclosure routine carries a claim; integer powers and Fraction values make
    the checked comparisons exact.
16. **A harness leg with no failing input is decoration — found twice on the
    author surface.**  The named one-point inventory should falsify recurrence
    but passes, and a low-bit-corrupted residue should falsify the exact table
    but passes.  The preserved verifier harness has a red singleton-inventory
    control at {3}, K=4, while the author's exact-identity gate rejects the
    named x_N+1 corruption.

## SUBKAPPA (c) Weakest steps

1. **Finite support gives one integer realizer, with no quantifier swap.**
   Prefix compatibility gives a unique residue R_N modulo 2^N realizing the
   first N letters.  If nu(w) has finitely many nonzero digits, write it as one
   fixed n in the nonnegative integers.  Then R_N is congruent to n modulo 2^N
   for every N, so the ordinary orbit of this one n, not a sequence n_N,
   realizes every prefix and hence all of w.  If DIV* holds then n is not zero,
   since the all-even word has P_N(1+S_N)=2^(-N) tending to zero.  Conversely,
   the parity word of a natural seed has R_N congruent to n for every N, hence
   nu(w)=n and finite support.
2. **The divergence transfer is exact and uniform only in the fixed seed.**
   Substitution of C_N=3^O_N S_N in the cylinder identity gives
   x_N=P_N(n+S_N).  For fixed n>=1, positivity of P_N and S_N gives the stated
   sandwich; therefore either sequence tends to infinity exactly when the
   other does.  Together with step 1, this maps finite-support
   DIV*-and-H1 words to L527 counterexamples and every such counterexample
   back, proving the iff without assuming its truth.
3. **The H1 quantifiers really imply divergence.**  Fix V>=0.  H1 chooses K
   such that every pd k>=K has depth greater than V.  Pd recurrence then
   chooses such a k, giving 2^(V+1) dividing x_k+1 and
   x_k>=2^(V+1)-1; hence the orbit is unbounded.  A repeated value in a
   deterministic orbit makes the tail periodic and the orbit bounded, so an
   unbounded orbit is injective.  An injective sequence in the nonnegative
   integers tends to infinity because only finitely many values lie below any
   fixed bound.  The zero orbit fails H1.  Thus every finite-support H1 word is
   a positive realizer and automatically has DIV*; an infinite-support word
   already satisfies the tape conclusion.  This preserves the order
   “for every V, there exists K, for every k.”

## SUBKAPPA (d) Strongest attack

The first attack was resolution.  The command-line-bounded probe of the pinned
ledger, full L601 root, and source tape lead returned no occurrence of the
commissioned sub_kappa name under any normalized spelling.  This is an
as-filed defect: a reader cannot identify the named subject without crossing
the sealed path boundary.

The strongest content attack targeted recurrence rather than re-running a
favorable sample.  In a copied frozen evidence tree, every computed pd list
was replaced by pd[-1:].  Output then reported one pd time and zero inter-pd
gap for each of six seeds, but line 65's gate all(v[1] > 0) still printed “pd
times recur on every tested orbit,” the local verdict remained PASS, and
main.py exited zero with its aggregate all-pass line.  An existential witness
is therefore accepted for a recurrence quantifier.

A second isolated mutation flipped the low bit of every computed R_N after the
realization and pre-mutation count assertions.  All ten displayed one-bit
counts changed, including 33 to 32 in the first row, while the aggregate still
exited zero.  In contrast, replacing the exact identity's right side by x_N+1
produced 120 mismatches for every seed and a nonzero exit.  The two defects are
specific ungated result channels, not an inert mutation runner.

Fresh baseline output for main.py, its three leaves, and both adopted verifier
scripts was read; all six returned zero at explicit bounds.  The structurally
disjoint reproduction at
.fractal/main.collatz.g1.verify_mint_recycle/report/harness/subkappa/check_quantifiers.py
enumerates residues first and builds the word dictionary by brute-force
shortcut iteration, whereas the author starts from a word and affine-bit-lifts
its residue.  It checked 2,046 word rows, 2,044 prefix compatibilities, 256
finite-tape roundtrips, and the nine saturation seeds 2^N-1, 2^N-3, 2^N-5 for
N=16,32,64.  Its named red inputs are word (1,) against the false residue 0,
seed 6 against the false reconstruction 7, boundary seed 2^16-3 against an
injected +1, and singleton pd inventory {3} against recurrence at K=4.  Thus
every load-bearing subleg is red-capable.  None of these bounded computations proves TIF*; the direct
derivation in part (c) is what survived the mathematical attack.

Exact reruns from the worktree root are:

    PY=python3
    ROOT=.fractal/main.collatz.g1.verify_mint_recycle
    $PY "$ROOT/report/harness/subkappa/check_quantifiers.py" --max-word-length 10
    for CASE in dictionary tape saturation quantifier; do ! $PY "$ROOT/report/harness/subkappa/check_quantifiers.py" --max-word-length 10 --negative-control "$CASE"; done
    $PY "$ROOT/report/harness/subkappa/audit_author_gating.py" "$FROZEN/math/g1_tower/L601_tape_infinitude_form/evidence"

The extraction command and exact-arithmetic discipline are recorded in
report/harness/subkappa/README.md.  Fresh outputs and mutation manifests are
under this node's tmp/execute/157.1 scratch record; the runnable harness is
preserved on the tracked report surface.

## SUBKAPPA (e) Dependencies

The live ledger was read from committed parent bytes at
e24c889429b39bf2fca01a5f1a312d8d18ce4a16.  It records L379 and L577 as
proved|1, with no stale mark.  L379 supplies the fenced hop identity used in
the broader positionality inventory; L577 supplies, in particular, the exact
eventually-always H1 quantifier and pd-anchor recurrence.  There is no
batch-internal citation and no citation cycle.

L527 and L529 are recorded live as open.  On the substantive reading they are
not premises: L527 is the refutation target whose statement is being
re-expressed, and L529 contributes the definition of divergence, not the claim
that no divergent orbit exists.  The recurrence theorem hosted in L527's
statement module can equivalently be read from live L577(F), so the proof above
does not assume L527.  Under a literal reading of L601's frontmatter
depends_on list as declaring every listed row load-bearing, part (e) would
instead fail because L527 and L529 are open.  This dual reading is filed for
the commissioner; the row's verdict does not depend on choosing between them.

L601 itself is the audited plausible referent, not a premise.  The page's named
phi_conjugacy_dictionary/_index.md artifact exists at the pin by a targeted
git cat-file existence check; its contents and the published conjugacy
identification are not needed for the elementary terminating-tape quantifier
chain re-derived here.

## SUBKAPPA Verdict

**refuted-as-stated.**  The commissioned sub_kappa subject does not resolve on
any permitted pinned surface.  On the plan-designated L601 plausible referent,
the claimed recurrence exhibit accepts a singleton pd inventory and the
claimed exact residue-table outputs accept corrupted metrics while both still
print aggregate success.  These are distinct evidence-surface defects.  The
finite-support realization, exact divergence transfer, TIF* equivalence,
literal H1 quantifier order, pd-free convention, and H1-to-DIV* collapse
survived the independent mathematical attack.

## MPLUSN (a) Restatement

The commissioned spare is the **M-plus/N promotion lot**.  The name is itself
part of the subject.  A fresh, bounded scan of the complete permitted frozen
row/spare roots and pinned ledger finds no occurrence of an exact `M-plus`
spelling (`M-plus`, `M_plus`, `Mplus`, `M^+`, `M.plus`, `M⁺`, or `M₊`).  The
single `M_+` occurrence is L333's explicitly paired plus/minus **map** notation
`M_+`/`M_-`, in the unrelated wall chapter.  All 43 literal `M+` occurrences
are arithmetic strings such as `M+1` and `M+S`.  Thus the `M-plus` component
does not resolve to a promotion object inside the sealed path fence.

The tracking route directly names the bridge's THEOREM N1 and THEOREM N2.
Following that citation, this report treats the bridge N-family as a plausible
referent, without identifying it with the missing `M-plus` component.  At the
pin the bridge has THEOREM N1, one corollary labeled `COROLLARY N1′`, and
THEOREM N2; there is no separate unprimed `COROLLARY N1` heading.

For a binary word, let $O_n$ and $C_n$ be defined by

\[
 C_0=0,\qquad C_{n+1}=3^{w_n}C_n+w_n2^n,
\]

and let $R_n=(-C_n3^{-O_n})\bmod 2^n$ be the least nonnegative prefix
representative.  Put
$y_n=(3^{O_n}R_n+C_n)/2^n$ and
$\beta(n)=\lfloor\log_2R_n\rfloor$.  For an all-one window $[t,t+L)$ define

\[
 \Lambda_t=3^{O_t}+C_t,\quad
 \widehat\delta(t,L)=\lfloor O_t\log_2 3\rfloor-t-L,\quad
 \delta(t,L)=\lfloor\log_2\Lambda_t\rfloor-t-L.
\]

The whole N1 statement is:

1. $R_{t+L}\ge(2^{t+L}-2^t-C_t)/3^{O_t}$ unconditionally.
2. If $L\ge2$ and $\delta(t,L)\le-2$, then
   $\beta(t+L)\ge-\delta(t,L)-3$.  The family $0^t1^L$ has
   $R_{t+L}=2^t(2^L-1)$ and $\beta=t+L-1$.
3. If $\widehat\delta(t,L)\ge1$, the lower bound in item 1 is below 2 and
   forces no seed digit.
4. For a maximal one-run flanked by zeros at $z_J=t-1$ and $z_{J+1}=t+L$,
   the lacunary product-formula gap is exactly
   $z_{J+1}-\lfloor O_t\log_2 3\rfloor=-\widehat\delta(t,L)$.
5. On the explicit tower word $w^*$, the nine displayed $\delta$ values are
   $-17,1,57,192,491,1125,2435,5105,10505$.  The page additionally claims
   $\widehat\delta(t_i,L_i)/L_i\to4/3$ and $t_i/L_i\to4$.

`COROLLARY N1′` says that every argument whose only non-congruence input is
archimedean reduces to the sign of this one scalar; hence no such argument can
close the digit-forcing branch on $w^*$.  It identifies T5 lock vacuity with
the sparse-zero irrationality obstruction, says this closes one lane rather
than the kill, and leaves residue nonvanishing, the N2 toll, and a genuinely
2-adic finiteness principle untouched.

For N2, write a parity word in maximal runs as
$1^{d_1}0^{g_1}1^{d_2}0^{g_2}\cdots$.  At the start $p_i$ of a one-run put
$z_i=T^{p_i}(m)+1=2^{d_i}a_i$ with $a_i$ odd.  The theorem asserts

\[
 a_i\equiv3^{-d_i}(1-2^{g_i})\pmod {2^{g_i+d_{i+1}}},\qquad
 a_{i+1}=\frac{3^{d_i}a_i-1+2^{g_i}}{2^{g_i+d_{i+1}}}.
\]

The modulus, and hence the local toll index, is exactly
$2^{g_i+d_{i+1}}$.  Back-solving successive affine recursions determines
the initial state, and therefore the 2-adic seed, to precision
$\sum_{j\le i}(g_j+d_{j+1})$.  The page consequently says there is no
independent residual seed supply to price against a fixed schedule, while
explicitly warning that a measure statement still cannot exclude its one
selected 2-adic point.

The evidence surface claims 15/15 checks in `bridge_driver.py`, 32/32 in
`dictionary_deficit_driver.py`, a deficit walk through block 20, and 20/20 in
`r2_wedge_driver.py`; three regenerated JSON reports; exact integer decisions;
and, expressly, that every driver is exit-determining in the content sense.

## MPLUSN (b) Checklist

1. **"almost all" quietly upgraded to "all" — found in COROLLARY N1′.**
   N1(4) identifies one named product-formula gap, but the corollary upgrades
   that instance to *every* archimedean argument without a classification or
   entailment theorem.
2. **Induction that presupposes termination — not found.**  The carry and run
   recursions are finite identities; no Collatz termination is used.
3. **Probabilistic or averaging heuristics presented as proofs — not found.**
   No probabilistic inference carries N1 or N2.
4. **Circular use of a statement equivalent to Collatz — not found in the
   surviving elementary identities.**  A parity word is analyzed
   conditionally; integer realization is not assumed.  The universal N1′
   inference fails for a different reason.
5. **Exceptional sets dropped from density arguments — not applicable.**  No
   density-one argument proves the N-family.  N2 retains the single-point
   exception to any measure heuristic.
6. **2-adic conjugacy misuse — not found.**  N2 concludes only that a schedule
   selects one 2-adic seed and explicitly says this does not exclude that
   point from the nonnegative integers.
7. **Finite verification cited as more than base-case coverage — found.**
   The evidence description says the block-20 trend confirms a $4/3$ limit,
   while the exact analytic limit is different.  Three other exact finite
   scopes remain aggregate-green after their scope is reduced.
8. **Convergence of a relaxed or averaged system standing in for the actual
   orbit — not found.**  The N2 equations are the exact shortcut orbit laws.
9. **Model-class transport instead of entailment — not applicable.**  No
   axiom-system extension or certificate class is classified.
10. **Uniformity over an infinite family asserted from finitely many instances
    — found.**  The block-20 table is attached to the false asymptotic
    $\widehat\delta/L\to4/3$; the cited T5 source supplies only a lower bound
    $(4/3)L-O(i^2)$, not that limit.
11. **Consequence sentences are claim surfaces — refuted twice.**  N1(5)'s
    limit is false, and N1′'s “every archimedean argument” consequence does
    not follow.  N2's local-schedule and no-independent-supply consequences
    survive at their stated fixed-schedule scope.
12. **Sequence quantifiers carry inventory bounds in the claim text — not
    found in N2.**  Its precision sum ranges over one fixed run schedule.
    The author evidence has separate scope-gating defects, but no hidden
    global run inventory is used in the surviving proof.
13. **Reproducibility notes are claims — refuted on five channels.**  All four
    baselines reran and all three JSONs reproduced byte-for-byte, but four
    scope/result corruptions remain green.  Independently, the deficit
    driver's alleged exact floor routine is wrong and changes the block-20
    result by 11,611.
14. **Verdict words spelled in full — satisfied here.**  This report uses
    `refutation-failed` and `refuted-as-stated` in full.
15. **Certified-bracket functions fail loudly — found in the exact-floor
    analogue.**  `flog(k)` silently returns 83 at $k=53$ although the exact
    floor is 84; there is no certificate check or failure path.
16. **A harness leg with no failing input is decoration — found on the author
    surface.**  `deficit_trend.py` has no content-failure channel at all, and
    the three other exact scope sentences are not gates.  The verifier legs
    fail at the named cylinder $0^11^2$, tuple
    $(d,g,d',k)=(1,1,1,0)$, boundary seed $2^{16}-3$, and virtual label
    `THEOREM M-plus`.

The two pointed-elsewhere disciplines do not add checklist items.  No orbit
ensemble significance claim is made, so deduplication is inapplicable.  The
evidence-tests-its-own-clauses discipline fails exactly on the four mutated
scope/result channels and the false fixed-point “exact” sentence.

## MPLUSN (c) Weakest steps

1. **N1(1)--(4) are elementary and survive, including the `-3` constant.**
   Matching the $L$ one-steps gives $v_2(y_t+1)\ge L$, hence
   $y_t\ge2^L-1$ and N1(1).  Let $B=t+L$.  If $L\ge2$ and
   $\delta\le-2$, then $2^t\le2^{B-2}$ and
   $C_t<\Lambda_t<2^{B-1}$, so the numerator in N1(1) is greater than
   $2^{B-2}$.  Also $3^{O_t}\le\Lambda_t<2^{B+\delta+1}$, whence
   $R_{t+L}>2^{-\delta-3}$ and
   $\beta(t+L)\ge-\delta-3$.  If $\widehat\delta\ge1$, then
   $3^{O_t}\ge2^{B+1}$ while the numerator is below $2^B$, proving the
   advertised vacuity.  For a maximal run, the two zero positions give N1(4)
   by direct substitution.
2. **N1(5)'s claimed limit is false.**  In the cited tower construction the
   window span is exactly
   $s_i=1+(3L_i-u_i)/2$, with $u_i\le25(i+1)$, and
   $\sum_{j<i}L_j=L_i-32$.  Therefore
   $t_i=4L_i-80+i-\frac12\sum_{j\le i}u_j$ and $t_i/L_i\to4$.
   Each window has $O(i)$ zeros by the stated geometric shrinkage of $u$, so
   the cumulative zero count is $O(i^2)$ and $O_{t_i}/L_i\to4$.  Consequently

   \[
   \frac{\widehat\delta(t_i,L_i)}{L_i}
   \longrightarrow 4\log_2 3-5,
   \]

   not $4/3$.  Exact integers $3^{12}=531441>524288=2^{19}$ show the true
   limit is strictly greater than $4/3$.  The exact block-20 recomputation is
   22,477,159, while the author script prints 22,465,548.
3. **N2 and the route's toll identification survive; N1′ does not.**  On odd
   steps $z=x+1$ maps to $3z/2$, and on even steps to $(z+1)/2$.
   Exact maximality gives $z_i=2^{d_i}a_i$ with $a_i$ odd; traversing the zero
   gap yields
   $2^{g_i+d_{i+1}}a_{i+1}=3^{d_i}a_i+2^{g_i}-1$, proving both N2 displays.
   Since $K_0(0^{g_i})=2^{g_i}-1$, this is exactly the positive-term hit law
   in its pure-zero-gap specialization.  Likewise the route's lift
   $H=r+k2^{g+d'}$ genuinely upgrades N1(1)'s $H\ge1$ to $H\ge r$.
   But N1(4) classifies only one lacunary functional, not all conceivable
   archimedean inputs, so the universal N1′ conclusion is unsupported.
   There is also a citation-scope nick: the route formulates a later criterion
   at $\widehat\delta\ge0$ while crediting N1(3), whose displayed hypothesis
   is $\widehat\delta\ge1$.  Vacuity at the missing endpoint is directly
   repairable, but it is not supplied by the cited clause as written.

## MPLUSN (d) Strongest attack

The first attack was resolution.  A fresh exact-root archive covered the two
route pages, five cards, four repaired leads, SUBKAPPA's two roots, UNDERCUT,
L614, the bridge, and the pinned ledger.  The preserved detector reports zero
named `M-plus` spellings, one unrelated L333 `M_+` map occurrence, 43
arithmetic `M+` strings, and exactly the three bridge N-family headings.  Its
virtual `THEOREM M-plus` input exits nonzero.

All four author programs were then run from newly extracted pinned bytes and
their printed output was read.  They printed 15/0, 32/0, the complete
20-block trend, and 20/0 respectively; the regenerated bridge, independent,
and R2 JSONs are byte-identical to the committed copies.  Agreement did not
survive adversarial mutation:

- reducing the bridge's actual abstract sample from 24 words to 23 changes
  2,764 runs to 2,657 while JSON still says scope 24 and aggregate PASS;
- reducing the dictionary ceiling from 14 to 13 changes 32,766 words to
  16,382 while all 32 checks pass;
- changing the first displayed deficit from $-19$ to $-18$ exits zero because
  `deficit_trend.py` has no failure gate;
- reducing the R2 audit from 12 blocks/sign-sites to 11 leaves all 20 checks
  green.

The alleged fixed-point exactness fails independently of mutation.  At the
named input $k=53$, the author's constant gives
`(53*L2_3)>>64 = 83`, whereas

\[
 2^{84}=19342813113834066795298816
 <3^{53}=19383245667680019896796723<2^{85}.
\]

Thus the exact floor is 84.  Because the driver calls the same false `flog`
on both sides of its per-block `MATCH`, that agreement shares the bug.  A
separate exact big-integer block-20 run found the 11,611 discrepancy stated in
part (c).

The structurally disjoint reproduction at
`.fractal/main.collatz.g1.verify_mint_recycle/report/harness/mplusn/check_n_family.py`
generates N2 states quotient-first from $(d,g,d')$ and the unique toll residue,
rather than discovering triples in forward orbits or words.  It checked 4,096
such states, 4,088 N1 windows, 4,088 maximal-gap identities, and 1,113 triples
on $2^N-1,2^N-3,2^N-5$ for $N=16,32,64$.  Its three named negative controls
all exit nonzero.  The independent tower-geometry and exact-deficit legs carry
the two mathematical counterchecks above.

Exact reruns from the worktree root are:

    PY=python3
    ROOT=.fractal/main.collatz.g1.verify_mint_recycle
    $PY "$ROOT/report/harness/mplusn/check_n_family.py"
    nice -n 15 $PY "$ROOT/report/harness/mplusn/exact_deficit_probe.py" --block 20
    for CASE in identity n1 boundary; do ! $PY "$ROOT/report/harness/mplusn/check_n_family.py" --negative-control "$CASE"; done
    $PY "$ROOT/report/harness/mplusn/resolution_probe.py" "$RESOLUTION_FROZEN"
    $PY "$ROOT/report/harness/mplusn/audit_author_gating.py" "$EVIDENCE"

The exact extraction commands, disjointness account, expected inputs, and
scope are in `report/harness/mplusn/README.md`.  Fresh outputs and JSON diffs
are in this node's `tmp/execute/157.2/` record.

## MPLUSN (e) Dependencies

The live ledger was read from committed parent bytes at
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`.  It records L379 and L577 as
`proved|1` with no stale mark.  L577 supplies only the cofinal anchor schedule
where the bridge invokes it; L379's hop identity agrees with the independently
derived N2 equation.  L604 and L605 appear live as `proved|0`, but here they
are downstream consumers and comparison targets, not premises of N1 or N2.

The bridge's $w^*$ asymptotic expressly invokes THEOREM T/T5 on
`reanchor_realizer_pinch`.  That source is an author-labeled candidate lead,
not a qualifying live ledger premise.  More decisively, its actual T5 text
proves only the lower estimate
$\text{margin}\ge(4/3)L_i-O(i^2)$; it does not state the bridge's false limit.
Thus the as-filed dependency reading fails.  The elementary geometry in part
(c) removes any need to trust that source and simultaneously refutes the
imported conclusion.

The earlier RECURRENCE batch row supplies the tracking page only as a citation
surface here.  Its earlier evidence and nested-window defects do not enter the
N1/N2 algebra.  The route's rent-floor and pure-zero toll identifications were
checked directly, so there is no batch-internal premise cycle.

## MPLUSN Verdict

**refuted-as-stated.**  The commissioned `M-plus` component has no resolvable
object inside the permitted frozen surfaces.  On the bridge N-family plausible
referent, N1(5)'s $4/3$ limit is mathematically false, COROLLARY N1′'s
universal classification of archimedean arguments is unproved, the cited T5
source does not supply the asserted limit, the fixed-point floor routine is
false, and four advertised result/scope channels remain green after
corruption.  The route also widens N1(3)'s cited threshold by one at a later
consumer.

The surviving fragments are N1(1)--(4), the nine exact $\delta$ values as
finite values, $t_i/L_i\to4$, the corrected limit
$4\log_2 3-5$, N2's congruence/affine recursion and exact index, the
pure-zero-gap identity with the positive-term hit law, and the toll rent-floor
upgrade.  The unmutated finite evidence remains finite computation, not a
warrant for the false labels or ungated exact scopes.

## UNDERCUT (a) Restatement

The commissioned spare is the **undercut_clearance_dictionary transcription
lot**. It resolves directly at the pinned root
`math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/`.
The row is the whole lead: blocks (A)-(D), their sign and scope fences, the
pd-block chain dictionary, its terrain fence and hypothesis trace, and the
reproducibility sentences in the evidence index.

On a positive shortcut orbit, set `a_k = v2(x_k+1)` and
`B_k = 3*a_k-2*k`; time `k` is pd exactly when `B_k` is the attained suffix
maximum. A maximal odd run has anchor `r_u`, depth `D_u=a_(r_u)`, exit
`e_u=r_u+D_u`, mantissa `m_u=(x_(r_u)+1)/2^D_u`, gap
`g_u=r_(u+1)-e_u`, and clearance `Q_u=D3(x_(e_u))`. The Phi-anchor
instrument is

```text
Phi = x^24 * 2^(5 D3(x)),
Phi_y = (x+1)^24 * 2^(15a),
Lambda = log2(Phi_y) = 39a + 24log2(m),
beta = 39 - 24log2(3) > 0,
delta_13 = 39 - 24log2(40/13) > 0,
b(x) = 24log2(1+1/x).
```

1. **(A), last-pd dictionary.** If `p` is a deep `K`-local Phi-anchor in
   the block of `r_s`, with `h=a_p>=2`, `x_p>=13`, `K>=p+h-1`, and its
   repay in the comparison window, then

   ```text
   p=e_s-h,  h=ceil(Q_s/5),
   x_p+1=2^h * 3^(D_s-h) * m_s,  C_p=Q_s-2h.
   ```

   If `r_t` is the first later run anchor attaining `Q_s`, then
   `k*=r_t`, `Q_s=3D_t-2(r_t-e_s)`, and `r_t` is the first pd time after
   `p`. Hence EARLY `p'<k*` is empty: only cascade `p'=k*` and
   undercut-past `p'>k*` remain. The slack is
   `s_p=5h-Q_s in {0,1,2,3,4}` and `C_p=3h-s_p`.
2. **(B), exact hop ledgers.** For
   `f_u=1+(2^g_u-1)/(3^D_u*m_u)`, `epsilon_u=log2(f_u)`, and a target
   `p'=e_j-h_j` satisfying the same deep hypotheses, empty sums included,

   ```text
   Lambda(r_t)-Lambda(p)
     = 24[(log2(3)-1) sum_(u=s+1)^(t-1) D_u
          - sum_(u=s)^(t-1) g_u + sum_(u=s)^(t-1) epsilon_u]
       + 15D_t - beta*h,

   Lambda(p')-Lambda(r_t)
     = 24[(log2(3)-1) sum_(u=t+1)^j D_u
          - sum_(u=t)^(j-1) g_u + sum_(u=t)^(j-1) epsilon_u]
       + beta*(h_j-D_t).
   ```
3. **(C), floor-refined wash.** At every undercut,
   `Lambda(p')-Lambda(k*) < b(x_p')-b(x_k*)`, and on a divergent orbit

   ```text
   sum_undercuts [Lambda(p')-Lambda(k*)]_+
     <= (24/ln 2) * sum_k 1/x_k < infinity.
   ```

   This is one orbit-dependent total, not a per-event allowance.
4. **(D), internal toll.** At `r_t=k*`, if `Q_t>0` and `x_(r_t)>=13`, put
   `h_t=ceil(Q_t/5)`, `J_t=D_t-h_t>=0`, and
   `z_t=e_t-h_t=r_t+J_t`. The page states that `z_t` is the last pd point
   of the block and

   ```text
   Phi_y(z_t) * 2^(39J_t) = Phi_y(r_t) * 3^(24J_t),
   Lambda(z_t)-Lambda(r_t) = -beta*J_t.
   ```

   With the `p'` introduced above, but with no added undercut-past qualifier
   in (D), it then states

   ```text
   log2(Phi(r_t))-log2(Phi(p')) >= delta_13*J_t.
   ```

   It says the toll vanishes exactly when
   `J_t=0 iff 5D_t-4 <= Q_t <= 5D_t`; then the target lies outside the
   repay block. Its SIGN TRAP says replacing `delta_13` by `beta` is false:

   ```text
   log2(Phi(r_t))-log2(Phi(z_t))
     = beta*J_t - (b(x_(r_t))-b(x_(z_t))) < beta*J_t.
   ```

   It further calls `delta_13` exact and tight at `x_(r_t)=13, J_t=1`,
   using `delta_13 = beta - 24log2(40/39)`.

The loud scope sentence says every clause is a reformulation or exact identity
plus one inequality; (A), (B), and (D) are unconditional under their displayed
hypotheses; only (C) consumes divergence; and none of this bounds a divergent
orbit's resources or closes L527. It retains `h>=2`, `x_p>=13`, and
`K>=p+h-1`.

The second part is a candidate pd-block chain dictionary. It is fenced to
consecutive pd anchors `r<r'` with `Q>0` and no even pd time between them. The
page claims this terrain is eventually automatic under the divergent
H1-TENDING horn: eventually every pd time has depth above one and `Q` tends to
infinity along pd anchors. Put

```text
tau=r'-e=O+E>=1,  J=D-ceil(Q/5),
s=5ceil(Q/5)-Q,  S(r)=3a_r-2r,
H=log2(m),  f=product_(gap evens)(1+1/(x_k+1)),  kappa=log2(f).
```

It asserts:

1. the pd points of the source block are exactly the prefix
   `r,...,z=e-ceil(Q/5)`, with no pd time in `(z,r')`;
2. `Q=3D'-2tau`, attained at the next pd anchor;
3. `S(r)-S(r')=5J+s`;
4. the exact bank identity

   ```text
   m'^3 * 2^(5(D+tau))
     = m^3 * 3^(3(D+O)) * 2^(5J+s) * f^3,
   ```

   equivalently
   `3H'=3H-c(D+O)-5E+5J+s+3kappa`, with
   `c=5-3log2(3)`; and
5. over `N` consecutive pairs,

   ```text
   5 sum J_j + sum s_j
     = c sum(D_j+O_j) + 5 sum E_j
       + 3(H_N-H_0) - 3 sum kappa_j,
   ```

   hence, on a divergent orbit,

   ```text
   sum J_j >= (c/5)sum(D_j+O_j) + sum E_j
              - (4/5)N - (3/5)H_0 - (3/5)sum kappa_j,
   ```

   with `sum kappa_j < infinity`.

The hypothesis trace attributes the prefix and minimum-depth laws to L577(E),
attainment to L577(A)-(C) plus positional pd, the exact step laws to
L334(DL-2) and L379's positive-carry sign-site, the `J,s` ranges to ceiling
arithmetic and source pd, the finite `kappa` sum to L683 over disjoint gaps,
and the eventual reading to L577's initial-segment and TENDING fences. It
requires every reuse to carry the `Q>0`, no-even-pd, and eventually-always
fences.

Finally, the evidence surface claims that `independent_converge_check.py`
checks (A)-(D) on 1,523 seeds, 1,719 sources, and 1,145 undercuts, with three
named mutation controls firing; that `pd_block_chain.py` checks (i)-(v) on
1,526 orbits, 2,377 pairs, and 694 telescopes, with four mutation controls
firing; and that `main.py` exits zero only if each child returns zero and
prints its exact PASS first line.

## UNDERCUT (b) Checklist

1. **"almost all" quietly upgraded to "all" - not found in that literal
   form.** No density-one premise carries the dictionary. Clause (D) does not
   repeat (B)'s target hypotheses, but the natural inherited reading retains
   them; the dual reading is audited below rather than booked as an upgrade.
2. **Induction that presupposes termination - not found.** The proofs are
   finite block identities or conditional telescopes; no induction assumes an
   orbit reaches one.
3. **Probabilistic or averaging heuristics presented as proofs - not found.**
   The battery summaries are finite computations, not probabilistic warrants.
4. **Circular use of a statement equivalent to Collatz - not found.** The
   divergent H1 horn is an explicit conditional terrain. The page does not
   assume that L527 has no counterexample.
5. **Exceptional sets dropped from density arguments - not applicable.** No
   density inference is used, and the `Q=0` terrain is explicitly excluded
   rather than silently discarded.
6. **2-adic conjugacy misuse - true-for-the-shift is not true-for-the-integers
   - not applicable.** This page works on actual positive shortcut orbits.
7. **Finite verification (~2^71) cited as more than base-case coverage - not
   found in the mathematical derivation.** The finite batteries remain
   labeled checks and are not offered as proofs of the infinite statement.
8. **Convergence of a relaxed or averaged system standing in for the actual
   orbit - not found.** The finite-sum bound uses L683 on the actual orbit; no
   averaged dynamics replace it.
9. **Model-class transport instead of entailment - not applicable.** No axiom
   extension or certificate class is classified.
10. **Uniformity over an infinite family asserted from finitely many instances
    - not found.** The displayed identities are derived symbolically; battery
    constants are reported only for the finite battery.
11. **Consequence sentences are claim surfaces - refuted.** The advertised
    tight tuple `x_(r_t)=13, J_t=1` is incompatible with `Q_t>0`.
    Consequently the claimed equality case and exact-sharpness sentence fail
    on the stated terrain even though the weaker `delta_13` bound survives.
12. **Sequence quantifiers carry inventory bounds in the claim text -
    satisfied.** The chain quantifier names consecutive pd anchors on
    positive-demand terrain, and its H1 use retains the eventually-always
    TENDING inventory and initial-segment fence.
13. **Reproducibility notes are claims - refuted.** All three baseline
    commands reproduce their printed counts. However, changing the computed
    floor-mutation tally from 546 to zero leaves `main.py` at return code zero
    with both PASS lines and prints `mut_d: 0`.
14. **Verdict words spelled in full - satisfied here.** This report writes
    `refutation-failed` and `refuted-as-stated` in full.
15. **Certified-bracket functions fail loudly - not applicable.** The
    logarithm bracket has a fixed, analytically bounded rational series; no
    capped numeric enclosure supplies a verdict. Floating conversions occur
    only in printed summaries.
16. **A harness leg with no failing input is decoration - found on the author
    surface.** The four advertised pd-chain mutation tallies are printed but
    never asserted, so a zero tally stays aggregate-green. The verifier legs
    fail at seed 447, the exact reversed `delta_13` certificate, the impossible
    tight tuple, and boundary seed `2^16-3`.

The two pointed-elsewhere disciplines do not add checklist items. No orbit
ensemble significance claim is made, so deduplication is inapplicable. The
evidence-tests-its-own-clauses discipline fails at the impossible tight-case
label and the ungated four-control result sentence.

## UNDERCUT (c) Weakest steps

1. **The advertised tight case is impossible under (D)'s own terrain.** If
   `x_(r_t)=13`, then `D_t=v2(14)=1`. Since `Q_t` is a positive integer,
   `h_t=ceil(Q_t/5)>=1`, so `J_t=D_t-h_t<=0`, never one. The identity
   `delta_13=beta-24log2(40/39)` is valid for the relaxed one-step bound, but
   does not exhibit equality in the stated repay-anchor domain. Thus the
   lower bound may be conservative there; the page's exact-sharpness claim is
   not established and its named equality tuple is false.
2. **Clause (D)'s scope has two readings; the natural inherited reading
   survives.** For seed 447 the direct definitions give analysis-window anchors
   `[4,9,15,23]`. At `p=15`, `h=3`, `K=23>=17`, the first repay is `k*=23`,
   and the next Phi anchor is the cascade `p'=k*=r_t=23`. At that repay,
   `x_(r_t)=767`, `D_t=8`, `Q_t=1`, `h_t=1`, and `J_t=7`. Thus (D)'s left
   side would be zero while its right side is positive under a reading that
   uses only the hypotheses repeated locally in (D), because

   ```text
   13^24 * 2^39 = 298407879296195459704416306334760173568
                > 281474976710656000000000000000000000000 = 40^24.
   ```

   But (B) introduced `p'` as a target satisfying the same deep hypotheses,
   and this witness fails that inherited requirement: its depth is eight but
   `K=23<23+8-1`. For any eligible cascade, (A) applied again at
   `p'=r_t` gives `ceil(Q_t/5)=D_t`, hence `J_t=0`; the toll becomes
   `0>=0`. The report therefore does not use seed 447 as a counterexample.
3. **The exact bank and terrain derivations survive.** From the raw
   `y=x+1` laws over the source block and its gap,

   ```text
   2^D' * m' = 2^D * m * (3/2)^(D+O) * 2^(-E) * f,
   ```

   so `m'^3 * 2^(3D'+3tau) = m^3 * 3^(3(D+O)) * f^3`.
   Attainment gives `Q=3D'-2tau`, while
   `5J+s=5D-Q=5D-3D'+2tau`. Multiplication by the resulting power of two
   is exactly clause (iv); summing its logarithm gives clause (v), with no
   sign reversal or omitted bank term. Even pd times have depth zero, so H1's
   eventual statement with threshold one excludes them. L577(E)'s equivalent
   form gives `Q` tending to infinity along late pd anchors, hence `Q>0`. On disjoint gaps,
   `kappa <= (1/ln 2)sum 1/x`, so L683 supplies the finite telescope
   correction. This proves a conditional exact dictionary, not a resource
   bound or a kill.

## UNDERCUT (d) Strongest attack

All author evidence was rerun from a fresh archive of the pin and its printed
output was read. `independent_converge_check.py` returned zero with 1,523
seeds, 1,719 sources, 1,145 undercuts, and all three of its named controls
true. `pd_block_chain.py` returned zero with 1,526 orbits, 2,377 pairs, 3,389
prefix blocks, 694 telescopes, and printed mutation counts
1,496/1,468/1,468/546. `main.py` returned zero and reproduced both complete
outputs.

The strongest mathematical attack tested the advertised equality tuple
against the definitions and produced the exact contradiction
`D_t=v2(14)=1`, `h_t>=1`, `J_t<=0`. A separate cascade attack initially
looked stronger, but adversarial checking found that its seed-447 target fails
(B)'s inherited `K`-adequacy; that attack is expressly withdrawn under the
natural reading. Separate live corruptions of (A)'s ceiling and exit rebasing,
(B)'s carry sign, (C)'s wash, (D)'s toll, pd-chain (i)-(v), and the aggregate
PASS line all returned nonzero at named inputs. In contrast, changing the computed `mut_d`
increment from one to zero left the complete aggregate driver green and
printed `PD-BLOCK CHAIN CHECK PASS` with `mut_d: 0`. The advertised
four-control result is therefore not exit-determining.

The structurally disjoint reproduction is
`.fractal/main.collatz.g1.verify_mint_recycle/report/harness/undercut/check.py`.
It fixes seed 447 first and evaluates pd and Phi-anchor definitions by direct
pairwise comparison with every later score/value; it shares neither author's
suffix-maximum array nor chain-walk primitive. It reaches 1 after 63 steps,
reproduces every witness coordinate above, and rejects the exponentiated (D)
inequality on the local-only reading while recording that the target fails
the inherited hypothesis. It independently rejects the advertised tight case
using integers only. It also checks 576 exact step laws on
`2^N-1`, `2^N-3`, and `2^N-5` for `N=16,32,64`. Its named negative controls
are the false anchor 22 at seed 447, the reversed exact `delta_13` order, the
impossible tight tuple, and an injected `+1` at step zero of `2^16-3`; all
exit nonzero.

Exact reruns from the worktree root are:

```sh
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
PYTHONDONTWRITEBYTECODE=1 python3 "$ROOT/report/harness/undercut/check.py"
for CASE in anchor delta tight boundary; do
  ! PYTHONDONTWRITEBYTECODE=1 python3 \
    "$ROOT/report/harness/undercut/check.py" --negative-control "$CASE"
done
PYTHONDONTWRITEBYTECODE=1 python3 \
  "$ROOT/report/harness/undercut/mutate_author.py" "$EVIDENCE" \
  --output-dir "$ROOT/tmp/undercut_mutations"
```

The extraction command, exact-arithmetic discipline, disjointness account,
and named failing inputs are in `report/harness/undercut/README.md`. Fresh
baseline outputs and the twelve-case mutation manifest are under this node's
`tmp/execute/157.3/` record.

On transcription fidelity, the surviving source mappings match exactly:
L577 carries the prefix criterion, positional attainment, H1 equivalence, and
initial/TENDING fences; L334(DL-2) carries the exact `y`-step laws; L379
carries the positive `2^g-1` hop carry; and L683 carries the actual-orbit
reciprocal sum. On the inherited-target reading, (A) also supplies the
zero-`J_t` cascade boundary and suffix-minimality supplies the positive-`J_t`
undercut comparison. The earlier RECURRENCE audit's evidence defects do not
enter this direct one-hop derivation.

## UNDERCUT (e) Dependencies

The live ledger was read from committed parent bytes at
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`. It records L332, L334, L379,
and L577 as `proved|1`, and L683 as `proved|2`, with no stale mark. L332/L334
carry the deep-anchor window and exact `y`-dynamics; L379 carries the positive
hop identity; L577 carries the anchor-clearance and TENDING laws; L683 carries
the finite reciprocal sum. These are exactly the premises used by the
surviving derivations.

L578 and L579 are cited only as confirmation and the page expressly re-derives
their relevant identities; they are not necessary premises (and the live
ledger in any event records each as `proved|1`). L336 is recorded `proved|0`,
but it is an identification/sharpening target and a source of terminology, not
a premise: the trichotomy and every surviving comparison are re-derived here.
L527 is open and is the conditional refutation target, not an assumed theorem.
Thus the dependency check passes for the surviving fragments; it does not
supply the false claimed equality tuple.

The earlier RECURRENCE row supplies the tracking page only as a checked
citation surface. That row was refuted-as-stated on other scope/evidence
surfaces; the positive one-hop carry used here was independently derived and
also stands directly on L379. There is no batch-internal premise cycle.

## UNDERCUT Verdict

**refuted-as-stated.** Clause (D)'s advertised tight tuple is impossible under
its own `Q_t>0` hypotheses, and the evidence's claim that four pd-chain
mutation controls fire is not content-gated. The seed-447 cascade does not
carry this verdict: it fails (B)'s inherited target hypothesis, and eligible
cascades have `J_t=0`.

The surviving fragments are (A), both exact ledgers in (B), the divergent
orbit wash (C), (D)'s last-pd and exact `y`-ledger statements, the `delta_13`
lower bound under the inherited-(B) target scope, the warning that `beta` is too
strong, the saturation equivalence, the positive-demand terrain reduction,
and pd-chain clauses (i)-(v). Their source transcriptions retain their exact
scope and hedges. None supplies a resource bound or closes L527.

## L614RECHECK (a) Restatement

The commissioned final spare is the whole claim card
`math/g1_tower/L614_supply_side_positional_saturation/`: statement, proof,
evidence prose, driver, consequence sentences, fences, and reproducibility
claims.

Work with the positive shortcut map and L577's anchor vocabulary.  At a
maximal-odd-run start (r_i), write

\[
 x_{r_i}+1=2^{d_i}m_i,qquad
 r_{i+1}=r_i+d_i+g_i,qquad
 B_{r_i}=3d_i-2r_i .
\]

THEOREM U gives

\[
 m_{i+1}2^{d_{i+1}+g_i}
   =3^{d_i}m_i+(2^{g_i}-1).
\]

The card fixes (g_i=1) and either the linear schedule
(d_{i+1}=d_i+1, d_0\ge4), or the variant schedule
(d_{i+1}=\lceil3d_i/2\rceil, d_0\ge18).  Its infinite parity word is

\[
 w=1^{d_0}0,1^{d_1}0,1^{d_2}0\cdots .
\]

It asserts the following five clauses for both schedules.

1. **PD and clearance.**  The anchor-score increment is
   (3d_{i+1}-5d_i-2<0).  Every anchor is therefore pd, the next anchor is
   the next pd anchor, and both L577(B)'s suffix maximum and L578(b)'s
   one-even-step accounting give
   (Q_i=3d_{i+1}-2).
2. **H1 in TENDING form.**  Since (Q_i\to\infty), L577(E) gives H1;
   the minimum pd depth in block (i) is
   (\lceil Q_i/5\rceil\to\infty), the depth-zero gap point is not pd,
   (5d_i\ge Q_i), and
   (B_{r_i}-B_{r_{i+1}}=5d_i-Q_i).
3. **DIV*.**  With L601's
   (P_N=3^{O_N}/2^N) and
   (S_N=\sum_{k<N}w_k2^k3^{-O_{k+1}}\ge0), the block endpoints multiply
   (P) by (3^{d_i}/2^{d_i+1}>1).  The endpoint minima tend to infinity,
   so (P_N(1+S_N)\to\infty).
4. **Universal bank rise.**  At every hop
   (2^{d_{i+1}+1}<3^{d_i}).  The exact bases are
   (3^4=81>64=2^6) and
   (9^{18}=150094635296999121>
   144115188075855872=8^{19}), with the displayed inductions.  Hence
   (m_{i+1}>m_i) for every odd source mantissa.  The variant's raw
   predicate is explicitly nonmonotone below 18: it holds at 12 and fails at
   17.
5. **Finite realizations above every floor.**  For every (W\ge1) and floor
   (M), some positive integer realizes the prefix through the first (W)
   hops with (m_0>M), and all its (W+1) displayed banks exceed (M).
   With (A_0=D_0=C_0=0),
   
   \[
   A_{i+1}=A_i+d_{i+1}+1,quad D_{i+1}=D_i+d_i,quad
   C_{i+1}=3^{d_i}C_i+2^{A_i},
   \]
   
   the source class is
   
   \[
   m_0\equiv(2^{A_W}-C_W)3^{-D_W}\pmod {2^{A_W+1}}.
   \]

**COROLLARY 1**, the advertised supply-side no-go, says that no instrument
whose only inputs are positional anchor data, DIV*, H1, and the enumerated
displays of L577/L578/L598/L600/L610/L612/L613 can force one low bank, low-bank
recurrence, or positive low-landing frequency.  **COROLLARY 2** says this
closes route (i), the infinite-tail branch of L600's trichotomy, for bank-level
conclusions; with the archimedean branch pre-killed, only seed-bitlength
nonuniformity or a new global currency remains.  In L601's language, the
remaining instrument must consume integrality of the 2-adic seed
(\nu(w)).

The loud scope says that (w) is only a candidate counterexample **word**;
whether (\nu(w)) is a nonnegative integer is open, nothing here proves or
disproves L527, every eventual quantifier is TENDING, and the initial-segment
fence is retained.  NBT-Q's antecedent is empty, L610's low-bank displays are
only vacuously satisfied, no L591 face is consumed, and no novelty is claimed.

The evidence surface claims a deterministic exact-integer/`Fraction`
raw replay on five cases across both rays, exact clause-(d) threshold
certificates, and six firing negative controls.  It says no float enters a
verdict and, most importantly, that `main.py` exits zero **iff every check is
true and every control fires**.  It expressly limits the run to finite seams
and does not claim that finite computation proves a divergent integer orbit.

## L614RECHECK (b) Checklist

1. **"almost all" quietly upgraded to "all" - not found as a density
   move.**  The two schedules and their floor quantifiers are explicit.  The
   global upgrade that does fail is the finite-prefix-to-tail inference under
   items 6, 9, and 11, not an almost-all argument.
2. **induction that presupposes termination - not found.**  The clause-(d)
   inductions propagate explicit integer inequalities and assume no orbit
   termination.
3. **probabilistic or averaging heuristics presented as proofs - not
   applicable.**  Every displayed derivation is deterministic.
4. **circular use of a statement equivalent to Collatz - not found as an
   assumed theorem.**  The card correctly labels integrality of (\nu(w)) as
   open.  Its failure is that the corollary is asserted without that missing
   integrality bridge, not that integrality was assumed true.
5. **exceptional sets dropped from density arguments - not applicable.**  No
   density argument supplies any clause or corollary.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   - refuted.**  DIV* and H1 are established for one infinite 2-adic word;
   bank avoidance is established for a changing family of positive integers
   realizing only finite prefixes.  The proof never exhibits one positive
   integer orbit having both properties.
7. **finite verification (~2^71) cited as more than base-case coverage - not
   found in clauses (a)--(e).**  The page labels its five machine cases as
   finite seams.  The corollary failure is logical even though clause (e) is
   proved for every finite prefix.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit - not applicable.**  No averaged dynamics is used; the substituted
   object is instead a nonintegral-or-not-known-integral 2-adic word, caught by
   item 6.
9. **Model-class transport instead of entailment - refuted.**  The undefined
   class of “instruments consuming the enumerated displays” is classified by
   what the hybrid word/prefix family appears to satisfy.  No entailment or
   locality theorem says a consequence about positive integer orbits must
   remain valid on that hybrid object.
10. **Uniformity over an infinite family asserted from finitely many instances
    - not found in the mathematics.**  The constants depend explicitly on
    (d_0) and the schedule.  The five evidence instances are not offered as
    the proof of their uniform formulas.
11. **Consequence sentences are claim surfaces - refuted.**  Both “so no
    instrument can force a low bank” and “route (i) is insufficient by itself”
    require the invalid object-gluing step.  Parts (a)--(e) do not entail
    either consequence as stated.
12. **Sequence quantifiers carry inventory bounds in the claim text - failed
    at the corollaries.**  The word schedules, pd anchors, and TENDING
    quantifiers are well inventoried, but “instrument” has no formal domain or
    continuity/locality bound.  Allowing global DIV*/H1 while replacing the
    tail after every finite prefix defeats the claimed universal
    classification.
13. **Reproducibility notes are claims - refuted.**  The unmodified command
    reproduced all five cases, all six leaf controls, the three true summary
    lines, and `RESULT PASS`.  Nevertheless, three independent false-leaf
    mutations remain return-code-zero and terminal-PASS because the final gate
    reads stale cached family summaries.
14. **Verdict words spelled in full - satisfied.**  This section and its
    radio messages use `refuted-as-stated` in full.
15. **Certified-bracket functions fail loudly - not applicable.**  The driver
    has no capped enclosure routine; its bounded threshold sweeps support
    exact proof-side inductions rather than returning brackets.
16. **A harness leg with no failing input is decoration - failed on the author
    final gate, satisfied by the independent harness.**  A false parity-word
    leaf, false variant certificate leaf, or false named control leaf can each
    coexist with author `RESULT PASS`.  The independent legs instead go red on
    the five named score, clearance, cylinder, bank, and saturation-boundary
    inputs.

The neighbouring dedupe-before-testing discipline in `approach_vetting` is
not implicated because no ensemble statistic is used.  The
evidence-tests-its-own-clauses discipline in `node_authoring` bites directly
at the stale cached author summaries.

## L614RECHECK (c) Weakest steps

1. **Score, clearance, and H1.**  For the linear ray,
   
   \[
   B_{r_{i+1}}-B_{r_i}=3(d_i+1)-5d_i-2=1-2d_i<0.
   \]
   
   For the variant this difference is (-d_i/2-2) when (d_i) is even and
   (-(d_i+1)/2) when it is odd.  At a later anchor (r_j), L577(B)'s
   clearance term is (B_{r_j}+2e_i), so strict score decrease places the
   maximum at (j=i+1) and gives (Q_i=3d_{i+1}-2).  Direct substitution
   proves (5d_i\ge Q_i) and the score telescope.  Because (d_i\to\infty),
   (Q_i\to\infty), so L577(E)'s TENDING equivalence supplies H1.  This step
   survived.
2. **DIV*, bank rise, and finite realization.**  In each block (P_N) rises
   by (3/2) on odd letters and drops once by (1/2); its successive endpoint
   values multiply by (3^{d_i}/2^{d_i+1}>1), with factors tending to
   infinity.  Thus (P_N\to\infty), and (S_N\ge0) gives DIV*.  THEOREM U at
   (g=1) rearranges to
   
   \[
   m_{i+1}-m_i
    ={(3^{d_i}-2^{d_{i+1}+1})m_i+1\over2^{d_{i+1}+1}}>0.
   \]
   
   Terminal oddness in the composed finite hop equations gives exactly the
   displayed class modulo (2^{A_W+1}); lifting that class proves clause (e).
   The disjoint checker found the `[4,5,6]` class by descending exhaustive
   enumeration instead: the unique residue is (9359\pmod {16384}), and its
   least lift above (10^6) has banks
   (1008783,1276741,2423813).  This step survived.
3. **The corollary quantifiers.**  Clause (e) proves
   
   \[
   \forall W\ \forall M\ \exists n_{W,M}
   \quad\text{(the first (W) blocks match (w) and avoid the floor (M))}.
   \]
   
   The corollaries need one actual positive integer orbit to which the global
   DIV*/H1 premise and the bank conclusion both apply, or else a theorem that
   every allowed instrument is finite-prefix-local.  Neither is supplied.
   Exchanging the changing family (n_{W,M}) for the infinite 2-adic limit
   (w) is the fatal unsupported step.

## L614RECHECK (d) Strongest attack

Let (A(n)) mean that the positive integer orbit of (n) has the global
DIV* and H1 tail, and let (L_M(n)) mean that it eventually lands at a bank
at most (M).  An actual-orbit instrument would prove an implication of the
form (A(n)\Rightarrow L_M(n)) on positive integers.  L614 does not produce a
positive integer countermodel to that implication.  It proves (A(w)) for a
symbolic infinite word (equivalently its 2-adic seed), and separately produces
integers (n_{W,M}) which match only a finite prefix and avoid (L_M) only
there.  Nothing says (A(n_{W,M})).  Indeed, the card itself says that whether
(\nu(w)) is a nonnegative integer is open.

This is not repaired by taking (W) beyond the index of a proposed landing:
DIV* and H1 are global tail predicates and are not determined by that prefix.
If (\nu(w)) is not a positive integer, the word is outside the domain of the
putative actual-orbit theorem and that implication could even be vacuously
true.  If the corollary is instead read over abstract words, an ordered
positive-integer bank landing is not defined for (w) without the missing
integrality.  Thus both readings fail.  The valid finite-prefix conclusion is
the narrower L600-style obstruction to **finite-window positional** forcing;
L614 expressly admits infinite-tail inputs and therefore cannot import that
locality for its stronger no-go.  COROLLARY 2 repeats the same gap when it says
that possession of the infinite-tail data closes route (i).

The evidence surface fails independently.  The unmodified frozen command

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  math/g1_tower/L614_supply_side_positional_saturation/evidence/main.py \
  --json result.json
```

printed five `ALL TRUE` cases, all stated certificates and controls true, and
`RESULT PASS`, with return code zero.  But the driver computes and stores
`r["all_true"]`, `d["all_certificates_hold"]`, and
`c["all_controls_fire"]` before its final gate.  Three copied-tree runs made,
one at a time, these live result mutations immediately before that gate:

```text
results[0]["raw_parity_word_is_exact"] = False
d["variant_base_cert"] = False
c["wrong_residue_breaks_word"] = False
```

Every run still returned zero, ended in `RESULT PASS`, and wrote overall JSON
`"result": "PASS"`; the same JSON records the mutated leaf as `false` and its
stale cached aggregate as `true`.  Hence the claim “exits 0 iff every check is
true and every control fires” is false on each of the case, certificate, and
control families.  This is a computed-result gating defect, not a claim that
the unmutated finite arithmetic is false.  The exact-arithmetic scope sentence
itself survived code inspection: all claim-bearing decisions use integers or
`Fraction`, with no float.

The preserved harness is
`.fractal/main.collatz.g1.verify_mint_recycle/report/harness/l614recheck/`.
Its README carries the exact extraction and rerun commands.  `check.py` is
structurally disjoint from the author: it exhausts every odd mantissa residue
in descending order for a finite cylinder rather than composing the author's
closed source-class recurrence, and it computes clearances by all-later-anchor
maxima.  It passed the positive leg, checked 628 hop identities on
(2^N-1,2^N-3,2^N-5) for (N=32,64,96), and each of its five named negative
controls returned one.  `audit_author_gating.py` reproduced all three stale
summary defects.  Every linked card, proof, evidence, import, and consumer
artifact resolved at the pin.

The earlier THETA2 consistency surfaces do not rescue or contradict a
surviving premise: LIFTBIT correctly labels the L614 linear ray as
**informing** its demand rather than supplying a premise, and the floating
L614-slack defect belongs to SURPLUS's separate checker.  The present audit
explains why the stronger L614 no-go cannot be consumed through that informs
link.

## L614RECHECK (e) Dependencies

The live ledger was read from committed parent bytes at
`e24c889429b39bf2fca01a5f1a312d8d18ce4a16`.  It records L30, L34, L326,
L379, L577, and L578 as `proved|1` with no stale marker.  Those rows carry the
finite parity-cylinder bijection, variant provenance, fenced archimedean
input, hop identity, anchor-clearance laws, and financing identities used in
the surviving derivations.

It records L600 and L601 as `proved|0`.  These are not incidental labels on
the L614 page.  COROLLARY 2 expressly consumes L600's trichotomy, and both
corollaries use L601 to identify the full route-(i) content with DIV*/H1 and
the residual obstruction with integrality of (\nu(w)).  The proof directly
re-derives enough of L600 LEMMA A and finite realization to support clauses
(d)--(e), but it does not re-derive L600's trichotomy.  Thus the whole-card
dependency check fails independently of the object-gluing error.

The batch reading is no better: THETA2 refuted L600's filed evidence surface,
and SUBKAPPA's plausible L601 referent was also filed refuted-as-stated.  A
surviving fragment of either does not make the cited claim pass the
batch-internal rule.  L598, L610, L612, and L613 are enumerated display
surfaces that the witness is said to satisfy, not load-bearing imported
theorems; L527 is the open target, not a premise.  There is no citation cycle.

## L614RECHECK Verdict

**refuted-as-stated.**  The two no-go corollaries make an invalid 2-adic
finite-prefix-to-integer transfer: the infinite word supplies DIV*/H1, while a
changing family of finite-prefix integer realizers supplies bank avoidance,
and no single actual orbit supplies both.  Independently, the final author
gate remains green after three false computed leaves, and the whole card
consumes two live dependency rows that do not satisfy the dependency contract.

The surviving fragments are clauses (a)--(e): the two explicit word schedules,
score and clearance formulas, H1 in TENDING form, DIV*, exact bank-rise
inequalities, and arbitrarily high finite-prefix realizations.  The unmutated
five-case computation and its exact integer/Fraction decisions also survive as
finite computations.  They do not entail either corollary or any statement
about the truth of L527.

## Batch ordering

RECURRENCE was verified before PDHORIZON, in the docket's binding order.
PDHORIZON does not consume RECURRENCE as a premise, so the former's verdict
does not inherit the latter's defects.  THETA2 followed and consumes neither
earlier row.  L604CARD was then checked against the RECURRENCE row's route page
as its mint-fidelity source, not as a mathematical premise.  The row-1 defects
(a depth-zero evidence omission, ungated counts, and an overbroad nested/H1
consequence) do not occur in L604's displayed seed-lift proof, but both rows
independently fail their evidence surfaces.

L605CARD was verified last.  It uses the same source page for mint fidelity and
genuinely consumes L604's seed floor, exact lift, and adjacent-gap lemma.  No
cycle arises because L604 was verified first.  Nevertheless, the batch citation
rule is not met: L604 is refuted-as-stated even though those mathematical
fragments survived.  All five docket rows are therefore discharged, in binding
order, with verdicts RECURRENCE refuted-as-stated, PDHORIZON
refuted-as-stated, THETA2 refuted-as-stated, L604CARD refuted-as-stated, and
L605CARD refuted-as-stated.

SUBKAPPA followed the five primary rows as the first spare.  The name-resolution
probe remained confined to the frozen ledger, L601 tree, and source
tape-infinitude lead.  Having found no named `sub_kappa` object, the audit then
treated L601 only as the commissioned plausible referent and filed
SUBKAPPA **refuted-as-stated** on the resolution and evidence surfaces.  It
does not consume any primary batch row as a premise.

MPLUSN followed as the second spare.  Its exact-name probe likewise failed to
resolve the commissioned `M-plus` component, while the tracking page supplied
the bridge N-family as a clearly labeled plausible referent.  MPLUSN is filed
**refuted-as-stated** on resolution, mathematical, dependency, citation, and
evidence surfaces.  It does not consume SUBKAPPA or any primary row as a
mathematical premise; the earlier tracking page is only a checked consumer
surface.

UNDERCUT followed as the third spare. It consumes the surviving L379/L577/L683
laws directly, not the earlier RECURRENCE row as a premise. It is filed
**refuted-as-stated** on mathematical and evidence surfaces: the as-written
sharpness sentence names an inadmissible equality case, and one advertised
mutation-control result is ungated. The cascade scope attack was withdrawn
after its target failed the inherited hypothesis. No cycle arises.

L614RECHECK followed as the fourth and final spare. It is filed
**refuted-as-stated** on consequence, 2-adic transport, evidence-gating, and
dependency surfaces. Its clauses (a)--(e) were checked independently and do
not consume UNDERCUT or any other spare. The corollaries' citation of L600 and
L601 creates no cycle, but neither cited row satisfies the batch dependency
rule. All five docket rows and all four spares are therefore filed; no row or
spare is handed up.
