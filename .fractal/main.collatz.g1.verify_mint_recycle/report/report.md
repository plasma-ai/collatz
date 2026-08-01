# Verify-steward report: RECURRENCE, PDHORIZON, and THETA2 rows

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
4. **Frozen read.** The named route, lead, card, and evidence trees and the
   pinned ledger were extracted with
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
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
     .fractal/main.collatz.g1.verify_mint_recycle/report/harness/recurrence/check_nested_hit_as_stated.py
   /Users/aturner/.pyenv/versions/plasma/bin/python3 \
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
PY=/Users/aturner/.pyenv/versions/plasma/bin/python3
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
does not inherit the latter's defects.  THETA2 followed and consumes neither
earlier row.  L604CARD and L605CARD remain undischarged and are explicitly
pending; no dependency cycle has been created.
