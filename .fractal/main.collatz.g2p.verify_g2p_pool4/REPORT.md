# Verification report — five-lot pooled docket

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool4`
- **Frozen branch:** `main.collatz.g2p`
- **Pinned commit:** `97dee8c3ceefca73a2079e4a4250a6d240d02449`
- **Frozen archive root:** `.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/`
- **Lot 1 frozen claim/proof pages read:**
  - `math/g2_divergence/L393_exact_factorization/_index.md`
  - `math/g2_divergence/L393_exact_factorization/_proof.md`
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`
- **Lot 1 frozen code/evidence tree read:**
  `math/g2_divergence/L393_exact_factorization/evidence/`, including
  `main.py`, `verify/_index.md`, and `verify/verify_l393_ab.py`.
- **Lot 2 frozen lead page read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index.md`.
- **Lot 2 frozen code/evidence tree read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/`,
  including `_index.md`, `main.py`, `mantissa_clock.py`,
  `q2_clock_ghost.py`, and `out/q2_branch.json`.
- **Lot 3 frozen lead page read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index.md`.
- **Lot 3 frozen code/evidence tree read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/`,
  including `_index.md`, `main.py`, `word_fence.py`,
  `cocycle_collapse.py`, and all four `out/*.json` artifacts.
- **Lot 3 frozen context read solely to resolve definitions and cited
  attributions:** the cards for `post_floor_residual`,
  `floor_forced_word_law`, `repetition_length_rigidity`,
  `aggregate_clearance_is_ledger_visible`, and `h2_cap_div`, plus
  `repetition_length_rigidity/evidence/{survivor_word.py,sharpened.py}`.
- **Lot 4 frozen lead pages read:**
  - `math/g2_divergence/div/L581_supercritical_count_escape/leads/diagonal_exposure_wall/_index.md`
  - `math/g2_divergence/div/L581_supercritical_count_escape/leads/anchored_cost_sign_separation/_index.md`
- **Lot 4 frozen code/evidence trees read:** both lead-local `evidence/`
  trees in full, including `main.py`, `exposure_zfloor_battery.py`,
  `pinch_scope_check.py`, `twin_separation.py`, and all three committed
  `out/*.json` artifacts.
- **Lot 4 frozen context read solely to resolve definitions and dependency
  attribution:** the L581 host card and proof and the `h2_cap_div` door card.
- **Lot 5 frozen claim/proof/evidence tree read:**
  `math/g2_divergence/div/L582_finite_word_convergent_completion/` —
  `_index.md`, `_proof.md`, `evidence/_index.md`, and `evidence/main.py`.
- **Lot 5 frozen verification record read:**
  `.fractal/main.collatz.g2p.verify_g2p_pool2/` — `REPORT.md` (Lot 5),
  `NODE.md`, `memory/isolation.md`, and
  `harness/l582/{README.md,verify_l582.py,completion_table.jsonl}`.
- **Lot 5 frozen grading-law and dependency context read:**
  `wiki/nodes/verify.md`, `wiki/anatomy.md`, and the L260 card. The original
  pooled-verifier freeze `dc7eab8c759a9aad567565a1301e03056373abae` was
  separately reconstructed by `git archive` solely to rerun its harness
  against the bytes it was written to judge.
- **Frozen verification contract read:** `wiki/nodes/verify.md`.
- **Frozen provenance source read only for the adopted harness's exact command:**
  `.fractal/main.collatz.verify_l393a/REPORT.md`, via `git show` at the pin.
- **Sanctioned live read:** `math/lemmas.md` from committed
  `main.collatz.g2p` bytes, via `git show`; no merge.

Clauses L393(c) and L393(d) were face-read only. They are not adjudicated or
consumed below.

All five lots now carry filed verdicts. Lot 5 adjudicates only the L582
verification **record** and its adoption; no conclusion below re-adjudicates
L582's mathematics or moves its ledger tier.

## Independence

1. **Committed-clean/no-merge check.** At EXECUTE entry, `git status` showed no
   tracked modification and only this verifier's own untracked seed directory.
   `MERGE_HEAD` was absent, and
   `git log --merges main.collatz.g2p..HEAD` printed no merge commit. The same
   outside-node status check after the harness runs printed nothing. At the
   next PREPARE, before Lot 2 work, `git status --porcelain` was empty,
   `MERGE_HEAD` remained absent, and the merge-log query remained empty. The
   later modifications are confined to this verifier's node seed. Lot 3
   PREPARE again printed an empty porcelain status, no `MERGE_HEAD`, and no
   merge commits between the parent and this branch; EXECUTE found only the
   PLAN/memory edits made inside this node. Lot 4 PREPARE again printed an
   empty porcelain status, no `MERGE_HEAD`, and no merge commits; EXECUTE
   began with only its PLAN and isolation-memory edits inside the verifier
   seed. Lot 5 PREPARE again found a committed-clean tree before its own
   PLAN/memory writes, no `MERGE_HEAD`, and no merge commit. EXECUTE's fresh
   recheck printed only those two node-local writes.
2. **Merge-base check.** `git merge-base HEAD main.collatz.g2p` printed
   `97dee8c3ceefca73a2079e4a4250a6d240d02449`, unchanged from PREPARE and
   exactly equal to the pin. The parent ref had advanced outward to
   `0745ba5658eb08bd22e338986502a5f69ae29144`; the verifier merge-base did not
   move. Lot 3 PREPARE and verdict-time EXECUTE both reproduced the same
   merge-base; the parent tip remained
   `0745ba5658eb08bd22e338986502a5f69ae29144`. Lot 4 PREPARE and EXECUTE
   reproduced the same literal merge-base and parent tip. Lot 5 PREPARE and
   EXECUTE again printed the literal merge-base
   `97dee8c3ceefca73a2079e4a4250a6d240d02449`; HEAD
   `5b11a5a980b8061b22e448fb6d5cde2bfe0007e8` contains only this verifier's
   prior commits.
3. **Pin-resolution check.** `git cat-file -t
   97dee8c3ceefca73a2079e4a4250a6d240d02449` printed `commit`.
   Lot 3 and Lot 4 PREPARE repeated the check successfully; Lot 4 EXECUTE's
   `git cat-file -e` check also succeeded. Lot 5 EXECUTE printed `commit` for
   the pin.
4. **Committed-byte extraction check.** A PREPARE extraction was archived, then
   `git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen` was run afresh.
   SHA-256 values of the L393 card, proof, both evidence programs, and
   `wiki/nodes/verify.md` matched independent `git show` streams byte for byte.
   All adjudicated artifact reads came from that archive or from `git show` at
   the pin, never from a subject working tree. Before the Lot 2 verdict, fresh
   SHA-256 comparisons between independent `git show` streams and archive
   files matched for its lead card, evidence card, and all three Python legs.
   For Lot 3, the card, evidence card, and three Python legs likewise matched
   independent `git show` streams; the card hash was
   `c7155ce823d261d5681a74b6e2fb78ca9dbc8e626e112b556941565a038ff3b8`.
   Lot 4 EXECUTE made a second fresh `git archive` extraction under
   `tmp/execute/frozen/`. The DEW and ACSS card hashes were respectively
   `a320e600265705f5cc3bc37179bfaffde4ee519e646d82f914e5ba1fe73bb048`
   and
   `9295b010a9516601dc1614eef291c2ea644608c45fda1652af49072840723c2e`;
   both author-source hashes were independently bound in the preserved
   harness. Lot 5 EXECUTE made a third fresh full extraction under
   `tmp/execute/frozen/`; the L582 card's archive SHA-256 and independent
   `git show` SHA-256 both printed
   `94d29652b284f62d4ceb8c1d691c3f295e499f950c92791dddb5295da4f15864`.
5. **Subscription independence.** PREPARE found and removed the two auto-wired
   parent subscriptions before consuming any message. PLAN and two EXECUTE
   checks printed the empty table `[]`; no subscription was added. Lot 2
   PREPARE, PLAN, and EXECUTE rechecks also printed `[]`. Lot 3 PREPARE, PLAN,
   and EXECUTE again printed `[]`; no subscription was added. Lot 4 PREPARE
   and EXECUTE repeated `[]`; no subscription was added. Lot 5 PREPARE and
   EXECUTE again printed `[]`; the table stayed empty through the final
   verdict.
6. **Inbox UUID log.** PREPARE, PLAN, and both EXECUTE metadata-only listings
   printed zero messages (`[]`). There are no UUIDs to log. No body was opened.
   Lot 2's PREPARE, PLAN, and EXECUTE metadata-only listings were likewise
   empty. Lot 3 PREPARE, PLAN, and EXECUTE also listed zero messages, so the
   UUID log remains empty and no body has been opened. Lot 4 PREPARE and
   EXECUTE again listed `0 unread (0 total)` with JSON `[]`; there are still
   no UUIDs, and no body has been opened. Lot 5's metadata-only final listing
   also printed `[]`. The complete docket UUID log is therefore empty.

## Harness index

All paths below are relative to the repository root. The captured printed
outputs are under
`.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/`.

1. **Frozen author evidence**
   (`.../tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/main.py`).
   Exact quick-mode rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence &&
     PYTHONPATH="$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/tools" \
       "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" \
       main.py --quick
   )
   ```

   Full mode is the same command with `--quick` omitted. Each printed twelve
   `[ok]` rows and `ALL CHECKS PASS (12 checks)`.

2. **Adopted pre-repair provenance harness**
   (`.../evidence/verify/verify_l393_ab.py`). Exact bounded rerun:

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python \
     .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py \
     --root . \
     --pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e \
     --seed-count 48 \
     --seed-max 20000 \
     --seed-state 39320260730 \
     --anchor-seed 31 \
     --odd-cap 96 \
     --t-step-cap 20000 \
     --w-max 12 \
     --log-sample-cap 64 \
     --log-terms-cap 100 \
     --log-target-denominator 1000000000000000000000000000000 \
     --dip-constant 3 \
     --mutation none
   ```

   It reproduced the documented hashes/counts and exited 0. All six advertised
   negative controls were also run and failed at their named checks; see
   `tmp/execute/adopted_harness_teeth.txt`.

3. **This verifier's structurally disjoint reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/independent_l393.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/independent_l393.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --max-depth 6 \
     --max-v 4 \
     --representatives 2 \
     --deep-word-count 64 \
     --deep-depth 40 \
     --word-state 39320260730 \
     --log-sample-cap 128 \
     --log-terms-cap 160 \
     --log-target-denominator 1000000000000000000000000000000 \
     --dip-constant 3 \
     --mutation none
   ```

   This route enumerates typed finite sets rather than occupancy masks, solves
   affine congruences from exponent words rather than iterating seeds forward,
   and uses a positive Mercator series with a proved geometric tail rather than
   the adopted harness's atanh enclosure. It checked 72,958 exact word-first
   rows and printed `ALL DISJOINT L393(a)+(b) CHECKS PASS`. Its seven failing
   inputs and exact substitution instructions are in
   `.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/README.md`; all seven
   were run, with printed results in
   `tmp/execute/independent_l393_teeth.txt`.

4. **Frozen Lot 2 clock/ghost author legs.** From the frozen evidence
   directory, the wrapper rerun was:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" main.py
   )
   ```

   It printed all 15 fixture rows,
   `Q2_BRANCH_CLOCK_IDENTITY_PASS`, and
   `PF_H2_MINUS_CORROBORATION_PASS`. The direct bounded rerun

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python \
     .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/q2_clock_ghost.py \
     --horizon 600 \
     --output .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/q2_branch_explicit.json
   ```

   reproduced the pinned JSON byte for byte. Captures:
   `tmp/execute/author_residual_main_fresh.txt` and
   `tmp/execute/author_q2_clock_ghost.txt`.

5. **Frozen Lot 2 mantissa author leg.** Exact rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" mantissa_clock.py
   )
   ```

   It printed 72,419 bounded-depth pairs, zero violations of the displayed
   bound, 72,419 violations of the dropped-factor mutant, and
   `MANTISSA_CLOCK_PASS`. Capture:
   `tmp/execute/author_mantissa_clock.txt`.

6. **This verifier's structurally disjoint Lot 2 reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/independent_residual.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/independent_residual.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --max-word-length 11 \
     --representatives 3 \
     --max-block-power 10 \
     --max-scale 64 \
     --max-width 64 \
     --mutation none
   ```

   It solves parity cylinders word-first and evaluates closed affine formulas
   rather than iterating seeds, searches ghost boundaries downward with
   integers rather than upward with a floating logarithm, enumerates Boolean
   models, and constructs exact sequence countermodels. It printed 12,282
   exact segment checks and `RESIDUAL_DISJOINT_PASS`, while exposing the
   instrument and width-zero defects. The seven concrete failing inputs are
   in `harness/residual/README.md`; all seven were run and exited nonzero at
   their named legs. Captures:
   `tmp/execute/independent_residual_normal.txt` and
   `tmp/execute/independent_residual_teeth.txt`.

7. **Frozen Lot 3 periodic-witness author legs.** Exact aggregate rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" main.py
   )
   ```

   It regenerated `fence_p60.json`, `fence_p120.json`, and
   `fence_p240.json` byte-identically. At each horizon its driver printed
   `NO_COUNTERMODEL_IN_THIS_FAMILY`; the wrapper then printed
   `POST_FLOOR_COUNTING_FENCE_PASS`. The direct fourth-artifact rerun was:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" \
       word_fence.py --m 3 --periods 60 --depth-cap 1 \
       --output "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/word_fence_fresh.json"
   )
   ```

   It again printed `NO_COUNTERMODEL_IN_THIS_FAMILY`, and the fresh JSON was
   byte-identical to committed `fence_m3_p60.json`. Captures:
   `tmp/execute/author_main.txt`, `author_word_fence.txt`,
   `author_out_{before,after}.sha256`, and `word_fence_compare.txt`.

8. **Frozen Lot 3 cocycle author leg.** Exact rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" cocycle_collapse.py
   )
   ```

   It printed 244 plus pairs, 8/8 complete telescoping chains, 44,787 genuine
   twin pairs, both sign mutations firing, and `COCYCLE_COLLAPSE_PASS`.
   Capture: `tmp/execute/author_cocycle.txt`.

9. **This verifier's structurally disjoint Lot 3 reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --periods 240 \
     --survivor-depth 18 \
     --max-run 12 \
     --mutation none
   ```

   This route uses closed periodic transfers, inverse affine congruences,
   per-bin dynamic programming, and bit-mask square detection rather than the
   author legs' forward schedule, incremental cylinder lift, and sampled
   orbits. It reproduced the last-tame table, exact cocycle identities,
   crossover table, and saturation valuation; enumerated 1,507 early-square
   survivors at code depth 18; and printed three explicit findings followed by
   `FENCE_DISJOINT_AUDIT_PASS`. Its nine mutations and the frozen-card hash
   tooth are specified in `harness/fence/README.md`; all nine mutations were
   run with bounded depth 12 and exited nonzero at their named sites. Captures:
   `tmp/execute/independent_fence_normal.txt`,
   `independent_fence_teeth.txt`, and `tooth_*.txt`.

10. **Frozen Lot 4 DEW author aggregate.** Exact supported-interpreter rerun:

    ```sh
    (
      cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen/math/g2_divergence/div/L581_supercritical_count_escape/leads/diagonal_exposure_wall/evidence &&
      "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python" main.py
    )
    ```

    The node-local venv is Python 3.13.12 with empty `pip freeze`, within the
    repository's declared Python range; its exact zero-dependency bootstrap
    is recorded in `harness/l581_leads/README.md`. The run printed 4,164
    late cells, 530 deep cells, zero identity/run/floor failures, minimum \(Z^+=1\),
    10,000 exposure cells with zero failures, both shallow witnesses, and
    `DIAGONAL_EXPOSURE_WALL_PASS`. Both regenerated JSON files were
    byte-identical to the committed artifacts. Capture:
    `tmp/execute/author_dew_main_venv.txt`. A preserved Python 3.9.6 failure
    on `int.bit_count` is an out-of-range interpreter control, not booked as
    a mathematical finding.

11. **Frozen Lot 4 ACSS author aggregate.** Exact rerun:

    ```sh
    (
      cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen/math/g2_divergence/div/L581_supercritical_count_escape/leads/anchored_cost_sign_separation/evidence &&
      "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python" main.py
    )
    ```

    It printed the pinned plus census
    `(late,deep,zero)=(38071,7717,0)`, mirror census
    `(33498,7008,2659)`, zero identity/run failures, the group verdict, and
    `ANCHORED_COST_SIGN_SEPARATION_PASS`. The regenerated JSON was
    byte-identical. Capture: `tmp/execute/author_acss_main_venv.txt`.

12. **This verifier's structurally disjoint Lot 4 reproduction**
    (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l581_leads/independent_leads.py`).
    Exact bounded rerun:

    ```sh
    .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python \
      .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l581_leads/independent_leads.py \
      --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen \
      --steps 48 --pinned-max-seed 4001 \
      --disjoint-min-seed 4003 --disjoint-max-seed 8001 \
      --group-max-depth 12 --exposure-depth 13 --mutation none
    ```

    It never calls either forward map: states come from the closed affine
    numerator, exposure is exhausted cylinder-first, and
    \(\langle3\rangle\bmod 2^d\) is fully enumerated rather than certified
    modulo 8. It checked 32,764 cylinders, reproduced both pinned censuses,
    found 2,600 zero-cost mirror cells on a disjoint seed interval (all at
    residue \(+1\)), and printed five statement findings followed by
    `EXPECTED_FINDINGS=5` and `L581_LEADS_DISJOINT_AUDIT_PASS`. Its nine
    mutations are specified in `harness/l581_leads/README.md`; all nine
    exited nonzero at their named sites. Captures:
    `tmp/execute/independent_leads_normal.txt`,
    `independent_leads_teeth_summary.txt`, and `tooth_*.txt`.

13. **Frozen L582 author evidence.** Exact rerun against the pooled verifier's
    original committed freeze:

    ```sh
    (
      cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/pooled_frozen/math/g2_divergence/div/L582_finite_word_convergent_completion/evidence &&
      "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv53_5/bin/python" main.py
    )
    ```

    It printed 502/502 finite-word completions, the \(O=3039\)
    primitive-root certificate, and `all L582 checks passed`. Capture:
    `tmp/execute/author_l582_main.txt`.

14. **Cited pooled L582 harness**
    (`.fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py`).
    After reconstructing its original freeze from committed bytes, the
    successful bounded rerun was:

    ```sh
    .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv53_5/bin/python \
      .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen/.fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py \
      --root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/pooled_frozen \
      --max-length 10 \
      --jsonl .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/completion_table_regenerated.jsonl
    ```

    It printed 9/9 grouped checks over 2,036 words. The regenerated table
    byte-matched the committed table at SHA-256
    `aa36d1fd8689fe03b6017ab76713f28b25851bc651b56c481105c2e1709fde77`.
    The `--max-length 6 --negative-control` run exited 1 at the carry
    mismatch. Separately, the README's literal command was run verbatim from a
    clean archive and exited 127 because its named `tmp/venv/bin/python` and
    `tmp/frozen` inputs are not committed; captures:
    `tmp/execute/readme_exact_rerun.*`,
    `pooled_harness_reconstructed.txt`, and
    `pooled_harness_negative_control.txt`.

15. **This verifier's structurally disjoint Lot 5 record audit**
    (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l582_record/audit_record.py`).
    Exact run:

    ```sh
    .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv53_5/bin/python \
      .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l582_record/audit_record.py \
      --repo-root . \
      --root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen \
      --commit 97dee8c3ceefca73a2079e4a4250a6d240d02449
    ```

    The fully self-contained archive/venv bootstrap is in the adjacent
    `README.md`. This route resolves references as Git objects, reconstructs
    every completion last-letter-first from its endpoint, and then directly
    replays the integer orbit; it does not build residue cylinders or BSGS
    tables. It printed 14 resolved references, 2,036/2,036 certificates, the
    three record findings, `EXPECTED_FINDINGS=3`, and
    `L582_RECORD_AUDIT_PASS`. Its four mutation teeth all exited 1 at their
    named gates. Captures: `tmp/execute/l582_record_audit_normal.txt`,
    `l582_record_teeth_summary.txt`, and `tooth_*.txt`.

## Lot 1 (L393(a)+(b) repaired) — restatement

Fix the shortcut map \(T\) and its odd-point Syracuse clock. For a divergent
positive orbit, put

\[
R_p=\frac{3^p}{2^{e_p}},\qquad
P_p=\prod_{j<p}\left(1+\frac1{3x_j}\right).
\]

There are two binary classifications:

- \(R_p\to\infty\), or \(\liminf_pR_p<\infty\) (the latter is cofinal
  tameness);
- \(\sum_j1/x_j<\infty\), or \(\sum_j1/x_j=\infty\).

Clause (a) says that the reciprocal-sum floor is exactly the simultaneous
emptiness of the two infinite-sum cells: the cofinally-tame cell
(`kill(DIV)`) and the \(R_p\to\infty\) cell (`kill(FD)`). These are disjoint
scopes.

Clause (b) says the cofinally-tame/finite-sum cell is empty. This is only the
direction “cofinal tameness implies infinite reciprocal sum” on divergent
orbits; it does not assert the converse. Consequently clause (b) lets the
narrow `kill(DIV)` cell be read as emptiness of the whole cofinally-tame side.
It is not used to prove the displayed factorization: the partition and the
three predicate definitions already prove that equivalence.

Quantitatively, if \(R_p\le 2^W\) and \(x_p\ge2^d\), then

\[
\sum_{j<p}\frac1{x_j}
\ge 3\log 2\,\bigl(d-W-\log_2x_0\bigr).
\]

The map is the positive shortcut \(T\)-map; \(p\) is the odd-point index, and a
fixed \(W\) precedes the infinitely-many quantifier.

## Lot 1 (L393(a)+(b) repaired) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not applicable.** The universal
   statements are proved by a partition identity and a pointwise
   transfer/boundedness argument. No density-one premise occurs.
2. **Induction presupposing termination — not applicable.** Neither proof uses
   induction on an orbit's stopping time. Divergent-orbit distinctness is
   imported explicitly from L325(a), not inferred from termination of sampled
   seeds.
3. **Probabilistic or averaging heuristic presented as proof — absent.** The
   deterministic LCG in one harness only chooses finite probes. No sampled
   frequency enters the proof.
4. **Circular use of a Collatz-equivalent statement — absent.** Clause (a) is
   propositional bookkeeping. Clause (b) assumes convergence only for the one
   hypothetical orbit placed in the fake cell, then applies L325(a),(c); it
   never assumes the global FLOOR assertion it is helping classify.
5. **Exceptional set dropped from a density argument — not applicable.** No
   density argument occurs.
6. **2-adic conjugacy misuse — not applicable to the adjudicated clauses.**
   Clause (c), where 2-adic material occurs, is outside this lot.
7. **Finite verification overclaimed — absent.** The frozen page describes
   reference-orbit scans as pointwise machine evidence. The universal result is
   carried by the written derivation, not by the depths or row counts.
8. **Relaxed/averaged convergence substituted for the orbit — absent.** All
   sums and products in the proof are those of the actual odd-point orbit.

### Named patterns

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate-class extension is classified.
10. **Infinite-family uniformity from finite instances — absent.** The
    \(W,p,d\) inequality is symbolic and pointwise. The finite evidence states
    its caps; it is not used to infer uniformity.
11. **Consequence sentences audited — survived.** In particular: the two
    factors are disjoint by the first-axis partition; the entire tame-side
    identification uses the fake-cell theorem; the displayed factorization
    uses neither direction of that theorem; and no sentence quietly invokes
    the unclaimed converse.
12. **Sequence inventory and quantifier bounds — survived.** The inventory is
    the odd-point sequence of one divergent positive orbit. Cofinal tameness
    supplies one fixed \(W\) with infinitely many indices. The proof does not
    exchange “some \(W\)” with “all \(W\)”.
13. **Reproducibility notes — survived rerun.** Quick and full author modes
    printed the same twelve successful checks. The adopted command reproduced
    1,568 dip-core checks and 64 certified log checks. Every advertised
    negative control failed at the named site.
14. **Full adjudication-token discipline — satisfied.** The report carries
    exactly one such token, in this lot's final section.
15. **Certified brackets fail loudly — survived.** The adopted atanh routine
    raised at a one-term cap. The independent positive-series routine did the
    same, rather than returning a cap artifact.
16. **Harness legs have failing inputs — survived.** Definition corruption,
    cell overlap, false dependence on clause (b), an affine recurrence
    corruption, an overlarge dip constant, bracket exhaustion, and changed
    frozen bytes all made the relevant leg nonzero.
17. **Generalize every catch — no instance to propagate.** The repaired
    attribution was queried independently on the statement, proof, current
    evidence, and adopted provenance. No surviving failure mode was found.

The two pointed disciplines were checked at their home rules. Merged-orbit
deduplication is not applicable because no ensemble significance claim is
made. The evidence-tests-its-own-clauses rule is met at the relevant granularity:
cell definitions/attribution, transfer, tame bound, dip core, constant, bracket
certification, and frozen-byte identity each have a demonstrated red input.
The finite legs remain support for, not a replacement for, the universal
distinctness/bounded-integer proof.

One limitation was not counted as a defect: after the repair, the adopted
provenance script and current `main.py` both contain a 16-cell Boolean table.
Thus the adopted table alone is not this pass's disjoint reproduction of the
repaired attribution. The frozen page accurately labels its hash leg as
pre-repair provenance, and the raw-\(T\)/atanh part remains algorithmically
different. This verifier therefore supplied and counted the independent
set-semantic/word-first/Mercator route instead.

## Lot 1 (L393(a)+(b) repaired) — weakest steps

### 1. Exhaustiveness and exact factorization

Let \(U\) be the class of divergent positive orbits. Let \(C\subseteq U\) be
the cofinally-tame orbits and \(F\subseteq U\) the finite-reciprocal-sum
orbits. Since \(R_p>0\),

\[
\neg(\liminf R_p<\infty)
\quad\Longleftrightarrow\quad
\liminf R_p=\infty
\quad\Longleftrightarrow\quad
R_p\to\infty.
\]

Thus \(C,C^c\) partition the first axis; positivity of the reciprocal terms
makes \(F,F^c\) the second partition. FLOOR is
\(U\cap F^c=\varnothing\), equivalently both
\(C\cap F^c\) and \(C^c\cap F^c\) are empty. Those are exactly the two
locally defined kills. This derivation uses only the partition and definitions.

If clause (b) gives \(C\cap F=\varnothing\), then
\(C=(C\cap F)\cup(C\cap F^c)=C\cap F^c\), so narrow `kill(DIV)` is equivalent
to \(C=\varnothing\). Conversely, the semantic world whose only occupied cell
is \(C\cap F\) satisfies FLOOR and both narrow kills while violating clause
(b). It is therefore a valid dependency countermodel: exactness does not
consume clause (b).

### 2. Empty fake cell and its quantifiers

Assume, for contradiction, that one divergent orbit has finite reciprocal sum
and is cofinally tame. Cofinal tameness fixes a single \(W\) and supplies
infinitely many \(p\) with \(R_p\le2^W\). L325(c) gives a finite \(P_\infty\)
and the exact identity

\[
x_p=x_0P_pR_p.
\]

Every such tame value therefore satisfies

\[
x_p\le x_0P_\infty2^W.
\]

L325(a) says a divergent orbit has pairwise distinct integer values. Only
finitely many positive integers lie below that fixed bound, contradicting the
infinite set of tame indices. This proves only the advertised direction.

### 3. The coefficient and inequality direction in the dip cost

At a \(W\)-tame index with \(x_p\ge2^d\), the same exact identity gives

\[
P_p=\frac{x_p}{x_0R_p}\ge\frac{2^{d-W}}{x_0}.
\]

For \(t_j=1/(3x_j)>0\), \(\log(1+t_j)\le t_j\); hence

\[
\log P_p\le\frac13\sum_{j<p}\frac1{x_j}.
\]

Monotonicity of \(\log\), followed by multiplication by \(3\), gives precisely
the displayed coefficient and direction. No division by a possibly zero
quantity occurs. If the displayed right side is negative, the inequality is
still valid and simply noninformative.

## Lot 1 (L393(a)+(b) repaired) — strongest attack

The strongest attack had four independent parts.

1. **Search for a third first-axis behavior.** Oscillation with unbounded peaks
   looked like the natural threat. It is already in the tame side whenever its
   liminf is finite; if its liminf is infinite, the definition of extended
   limit gives \(R_p\to\infty\). No third cell exists.
2. **Regression attack on the repaired attribution.** Every subset of a
   four-object semantic universe was evaluated from set predicates. The
   singleton fake-cell world makes clause (b) false while FLOOR, both narrow
   kills, and their equivalence remain true. Mutating the factorization to
   require fake-cell emptiness fails on exactly that world. The repaired prose
   and proof now make the same dependency distinction.
3. **Quantifier/constant attack on clause (b).** Word-first affine congruence
   realization generated 5,462 distinct exponent words, two representatives
   each, and 72,958 exact odd rows without a forward orbit iterator. Transfer,
   recurrence, and the strongest scanned integer choices of \(W,d\) all
   survived. A boundary word gave a positive right side; coefficient 100 was
   certified false there, while coefficient 3 survived an independently
   enclosed logarithm.
4. **Evidence-teeth attack.** Every advertised mutation of the frozen adopted
   harness and every negative control of the new disjoint harness was actually
   run. All failed nontrivially at the intended assertion; cap exhaustion was
   loud.

The attack did not produce a counterexample, a hidden converse, a circular
premise, or an unwatched repaired-attribution sentence. The finite computation
does not establish the theorem; it attacks the same vulnerable identities by
different primitives while the universal derivation above carries the proof.

## Lot 1 (L393(a)+(b) repaired) — dependency check

The scoped proof consumes one external row:

- **L325(a),(c)** supplies divergent-orbit distinctness,
  \(x_p=x_0P_pR_p\), finite reciprocal sum iff finite \(P_\infty\), and
  \(3\log P_p\le\sum_{j<p}1/x_j\). L325(e) supplies the compatible W-tame
  terminology/contrapositive, although the proof re-derives the needed
  odd-clock instance.

At filing time, the committed live ledger row for L325 is `proved`, tier 1,
with no stale standing mark. No L330/L341/L343/L346/L535 result is consumed by
clauses (a)+(b); those rows belong to the out-of-lot clauses. L581 is not cited,
so no dual reading is needed. There is no batch-internal dependency.

## Lot 1 (L393(a)+(b) repaired) — verdict

**refutation-failed**

The repaired attribution, exact factorization, one-way fake-cell theorem, and
quantified dip cost survived the exhibited attacks. This is a scoped Lot 1
finding at tier-0 report language; it makes no tier move and says nothing about
clauses (c) or (d).

## Lot 2 (post_floor_residual) — restatement

Write

\[
B(n,V):=\operatorname{Div}(n)\wedge H2_V(n),\qquad
E(n):=NT(n)\wedge(F)(n).
\]

The frozen lead makes five groups of assertions.

1. **Residual equivalence.** PF-H2-minus is
   \(\neg\exists n,V\,[B(n,V)\wedge E(n)]\). The page says this is equivalent
   to L528, \(\neg\exists n,V\,B(n,V)\), because L683 and L325(e) make both
   extra conjuncts automatic on divergent positive \(T\)-orbits.
2. **Instrument shape and ranked outs.** Starting from the bounded-depth
   \(pd\)-cell supply, a transfer is said to have exactly three exits:
   contradict \((F)\), contradict \(NT\), or force non-divergence. For the
   first exit the page claims that any cell currency must satisfy
   \(c(\mathrm{cell})\le K/x_{\mathrm{cell}}\), that divergence of the
   currency is therefore *equivalent* to nonsummability of the cells'
   reciprocal mass, and that this in turn is the scale condition
   \(n_j\gtrsim2^j\) infinitely often. It consequently calls this exit merely
   the FLOOR occupancy obligation in new notation and ranks non-divergence
   before failure of \(NT\). The six “what any proof must do” bullets are
   necessity claims attached to this instrument classification.
3. **Datum collapse.** For bounded endpoint depths
   \(d_{k_0},d_{k_1}\le V\), with
   \(m_k=(x_k+1)/2^{d_k}\),

   \[
   A=\frac{3^O}{2^{k_1-k_0}},\qquad
   P=\prod_{k_0\le j<k_1,\;x_j\ {\rm odd}}
        \left(1+\frac1{3x_j}\right),
   \]

   the page asserts

   \[
   2^{-(V+1)}A\le\frac{m_{k_1}}{m_{k_0}}
   \le2^{V+1}PA. \tag{1}
   \]

   On a divergent orbit, \(P\le P_\infty<\infty\), so a fixed-anchor bounded
   mantissa ratio is said to be the tame clock up to a fixed width shift. The
   accompanying table goes further: quantitative mantissa bounds and absolute
   orbit value are declared dead, and stabilization of least
   representatives is declared the sole surviving datum.
4. **Ghost law.** For the all-one L34 ghost,
   \(A(N)=(3/2)^N\); for every fixed width \(W\), its tame set

   \[
   \mathcal T_W=\{N\ge1:3^N\le2^{N+W}\}
   \]

   is finite and is said to have last element
   \(\lfloor W/(\log_2 3-1)\rfloor\). This is used only as a fence: the ghost
   satisfies \(NT\), so a successful mechanism still needs exact
   plus-integrality separation.
5. **(PACKAGE) filing rule.** The forced word package is intentionally not a
   conjunct of PF-H2-minus. Excluding only configurations that also satisfy
   (PACKAGE) is weaker; it implies L528 only after importing the tier-0
   implication from divergence to (PACKAGE). A proof using it must disclose
   that dependency.

The map throughout is the positive shortcut \(T\)-map. Times \(k\) and the
tame-clock exponent \(N\) are shortcut-clock positions, while \(p\) is used
only for successive odd points.

## Lot 2 (post_floor_residual) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not the main failure.** No density-one
   theorem is imported. The problem is stronger: the instrument paragraph
   upgrades nonsummability to order-\(2^j\) occupancy infinitely often, which
   is false even for an explicitly specified scale inventory.
2. **Induction presupposing termination — not applicable.** No stopping-time
   induction occurs.
3. **Probabilistic or averaging heuristic presented as proof — absent.** The
   failed occupancy inference is deterministic, not probabilistic.
4. **Circular use of a Collatz-equivalent statement — mixed.** Results 1 and 5
   avoid circularity: L683 and L325(e) are live tier-1 premises, and the
   package dependency is disclosed as conditional. Result 2 correctly warns
   that merely reproving nonsummability would restate the first exit, but its
   claimed pointwise necessity and two equivalences do not follow from that
   warning.
5. **Exceptional sets dropped from density arguments — not applicable.** No
   measure-zero exception is discarded. The sparse scale sequence
   \(n_j=\lceil2^j/j\rceil\) is instead a direct counterexample to the asserted
   count threshold.
6. **2-adic conjugacy misuse — not used in the surviving equivalence or
   bound.** The page appropriately says stabilization, not a bare infinite
   word, is required for a nonnegative integer. Its sweeping “sole survivor”
   classification is unsupported for a different reason.
7. **Finite verification overclaimed — failed on the ghost consequence.**
   The evidence says it verifies an exact last-tame-time law at widths
   \(0,\ldots,8\), but at width zero the set is empty. The program records a
   sentinel as though it were a member. The 72,419 mantissa pairs are
   accurately finite corroboration and are not the proof of (1).
8. **Relaxed/averaged convergence substituted for the orbit — absent.** The
   exact inequality and PF reduction concern actual orbits. The sequence
   countermodels below attack the claimed logical implications themselves,
   not Collatz orbit existence.

### Named patterns

9. **Model-class transport instead of entailment — not applicable.** No
   formal-system extension is classified.
10. **Infinite-family uniformity from finite instances — failed for the datum
    table.** Formula (1) is uniform by algebra, but neither the finite pairs nor
    constant-factor comparison proves that *all* quantitative datum is dead or
    that exactly three candidates exhaust a defined class. No candidate class
    or exhaustiveness lemma is stated.
11. **Consequence sentences audited — failed.** Three consequence surfaces
    fall independently:

    - \(c_j\le Ka_j\) gives only one implication, not equivalence;
    - divergent reciprocal scale mass does not force
      \(n_j\gtrsim2^j\) infinitely often;
    - \(\mathcal T_0=\varnothing\), so it has no last element \(0\).

    The equality \(x_{k_1}/x_{k_0}=AP\) also does not make absolute value
    disappear: \(P\) depends on the values, and a ratio does not determine
    either absolute endpoint.
12. **Sequence inventory and quantifier bounds — failed in two places.** The
    occupancy conclusion omits the possible inventory
    \(n_j\asymp2^j/j\). The mantissa/clock “infinitely many” equivalence is
    correct only when one bounded-depth \(k_0\) is fixed and \(k_1\) varies;
    if both pair endpoints move, \(NT\)'s fixed-tail-base quantifier does not
    follow. The page does not state that anchor in the consequence sentence.
13. **Reproducibility notes — refuted in part.** All three frozen programs
    reran and the regenerated JSON matched committed bytes. That reproduction
    confirms the defect: the printed ghost table says `0` at width zero even
    though its own list is empty. The mantissa count and dropped-factor
    negative control reproduced exactly.
14. **Full adjudication-token discipline — satisfied.** This lot has one
    formal token in its final section.
15. **Certified brackets fail loudly — not applicable.** The ghost program
    uses a floating logarithm only to propose an integer, then checks the two
    adjacent power inequalities exactly. No capped bracket is returned as
    certified. The independent route uses no floating point.
16. **Harness legs have failing inputs — failed for the frozen ghost
    boundary, repaired in the independent leg.** The author code makes
    `last = 0` whenever the tame list is empty, so the false width-zero
    last-element claim cannot make that leg red. The new reverse-boundary
    leg distinguishes `None` from \(0\); omitting width zero makes its
    `erase_ghost_boundary` tooth fail. Six other independent teeth and the
    changed-byte tooth also failed at their named sites.
17. **Generalize every catch — completed on this page's asserted
    surfaces.** The one-sided-implication error was tested both for cell
    currencies and scale counts; the missing-inventory/quantifier error was
    tested on the survivor table and fixed-base claim; and the empty-maximum
    error was checked against every reported ghost width. No other empty tame
    set appears at widths \(1,\ldots,64\).

The two pointed disciplines were also checked. Ensemble deduplication is not
applicable: no significance statistic is reported. The evidence-tests-its-own-
clauses discipline fails for the instrument theorem, exhaustive survivor
table, and filing logic: the frozen legs explicitly corroborate clock
alignment, (1), and the ghost only; they do not test those other universal
clauses. The independent Boolean and sequence legs supply attacks, not a
retroactive warrant for the frozen evidence.

## Lot 2 (post_floor_residual) — weakest steps

### 1. The two Boolean reductions

Let \(B=\operatorname{Div}\wedge H2\) and \(E=(F)\wedge NT\). L683 supplies
\(\operatorname{Div}\Rightarrow(F)\), and L325(e), under exactly L683's global
FLOOR hypothesis, supplies \(\operatorname{Div}\Rightarrow NT\). Hence
\(B\Rightarrow E\). Therefore

\[
\neg\exists B\quad\Longrightarrow\quad\neg\exists(B\wedge E),
\]

and conversely any \(B\)-witness is automatically a \(B\wedge E\)-witness.
This proves the PF-H2-minus equivalence. The independent harness exhausts the
ten admissible one-witness Boolean models. Removing the \(NT\) implication
produces \(B=(F)=1,NT=0\), where PF-H2-minus holds but L528 fails.

For (PACKAGE), put \(G=\mathrm{PACKAGE}\). Without \(B\Rightarrow G\),
\(B=E=1,G=0\) satisfies \(\neg(B\wedge E\wedge G)\) but not \(\neg B\).
With \(B\Rightarrow G\), the earlier \(B\Rightarrow E\) makes the two
exclusions equivalent. That is precisely why the page's filing rule must and
does keep the tier-0 dependency explicit.

### 2. The mantissa inequality and its exact scope

Directly,

\[
\frac{m_{k_1}}{m_{k_0}}
=\frac{x_{k_1}+1}{x_{k_0}+1}\,2^{d_{k_0}-d_{k_1}}
=AP\,
  \frac{1+1/x_{k_1}}{1+1/x_{k_0}}\,
  2^{d_{k_0}-d_{k_1}}.
\]

For positive integers \(x\), \(1\le1+1/x\le2\), so the quotient of the two
parenthesized factors lies in \([1/2,2]\). The endpoint-depth factor lies in
\([2^{-V},2^V]\). Thus

\[
2^{-(V+1)}AP\le\frac{m_{k_1}}{m_{k_0}}
\le2^{V+1}AP.
\]

Since \(P\ge1\), weakening only the lower bound gives exactly (1). On a
divergent orbit L683 and L325(c) give \(P\le P_\infty<\infty\). If one
bounded-depth \(k_0\) is fixed, bounded \(m_{k_1}/m_{k_0}\) implies bounded
\(A\) by the lower inequality, and bounded \(A\) implies bounded mantissa
ratio by the upper inequality. This justifies the boundedness/NT comparison
with a fixed width shift. It does not classify every quantitative statistic,
remove absolute scale, or allow \(k_0\) to vary silently.

### 3. The instrument and ghost boundary implications

Put \(a_j=1/x_j\). A bound \(0\le c_j\le Ka_j\) proves

\[
\sum_j a_j<\infty\quad\Longrightarrow\quad\sum_jc_j<\infty,
\]

whose contrapositive is useful. It does not prove the converse. For
\(a_j=1/j\), \(c_j=1/j^2\), domination holds, \(\sum a_j\) diverges by
dyadic blocks, and
\[
\sum_{j=2}^N\frac1{j^2}
\le\sum_{j=2}^N\frac1{j(j-1)}
=1-\frac1N
\]
shows \(\sum c_j<\infty\).

Likewise, let \(n_j=\lceil2^j/j\rceil\) cells occupy scale
\([2^j,2^{j+1})\). Their reciprocal mass is at least
\(n_j/2^{j+1}\ge1/(2j)\), so the total diverges, while

\[
\frac{n_j}{2^j}\le\frac1j+2^{-j}\longrightarrow0.
\]

For \(j\ge3\), this count is no larger than the inventory of odd integers in
the shell, so even the distinct-odd-value constraint does not repair the
inference.

Thus no fixed positive comparison \(n_j\gtrsim2^j\) occurs eventually or
infinitely often.

Finally, at \(W=0\), \(3^N>2^N\) for every \(N\ge1\). Hence
\(\mathcal T_0=\varnothing\), whereas the displayed floor is zero. The
identity becomes correct as

\[
\max(\mathcal T_W\cup\{0\})
=\left\lfloor\frac{W}{\log_2 3-1}\right\rfloor,
\]

or, for the literal last element of \(\mathcal T_W\), after assuming
\(W\ge1\).

## Lot 2 (post_floor_residual) — strongest attack

The strongest attack combined three disjoint routes.

1. **Exact logical countermodels.** The dominated-series and
   sparse-occupancy families above refute two claimed equivalences for every
   scale, without assuming a divergent Collatz orbit. A third construction
   shows that uniform pointwise domination is not even necessary for equal
   mass: for \(a_j=2^{-j}\), move the mass of each block
   \((2^{k-1},2^k]\) to its right endpoint. The block sums, hence the total
   sums, are identical, but at that endpoint

   \[
   \frac{c_{2^k}}{a_{2^k}}=2^{\,2^{k-1}}-1,
   \]

   so no fixed \(K\) exists. This attacks the page's “needs” quantifier, not
   merely the sufficiency proof. If a currency is required to be strictly
   positive at every cell, retain half of each \(a_j\) in place and regroup
   the other half; block totals remain equal and the endpoint ratios remain
   unbounded.
2. **Reverse ghost boundary.** Instead of using
   \(\log_2(3)\), the independent leg searches downward from \(2W\); the upper
   bound is exact because \(3^2>2^3\). It found no member at \(W=0\) and the
   stated positive-width boundaries through \(W=64\). The frozen program's
   line `tame[-1] if tame else 0` was thereby isolated as a sentinel-to-member
   substitution. The `erase_ghost_boundary` tooth fails if that witness is
   omitted.
3. **Word-first bound audit and datum falsification.** All parity words through
   length 11 were solved as residue cylinders; three representatives were
   evaluated from the affine formula, without a forward iterator. All 12,282
   rows satisfied (1) and \(x_{k_1}/x_{k_0}=AP\). The same run produced 4,094
   pairs of distinct absolute representatives with the same word and clock
   \(A\), directly demonstrating why that identity does not by itself
   eliminate absolute value. Dropping both \(2^{V+1}\) factors fails already
   at `word=(0,), x0=4`.

All three frozen evidence legs nevertheless reran exactly: the JSON was
byte-identical, and the mantissa leg reproduced its 72,419 rows. Thus the
findings are not a stale-output or environment artifact. They are errors in
the asserted inference, exhaustive classification, and width-zero wording
that the existing finite legs do not detect.

## Lot 2 (post_floor_residual) — dependency check

The check is filed per asserted result against committed
`main.collatz.g2p:math/lemmas.md` at verdict time.

1. **PF-H2-minus equivalence.** It consumes L683
   (\(\operatorname{Div}\Rightarrow(F)\)) and L325(e)
   (\(\operatorname{Div}\Rightarrow NT\) under L683's FLOOR hypothesis).
   Both rows are `proved`, tier 1, with no stale mark. L528 is the
   identification target, not a premise; it is correctly `open`.
2. **Instrument shape.** Its lawful FLOOR/NT ground is again L683 and L325(e),
   both tier 1. Those rows do not entail the failed pointwise-necessity,
   equivalence, or occupancy claims. The “must do” inventory additionally
   points to L582 (tier 1) and L260/L261 (tier 2), all non-stale, but those
   rows do not constitute an exhaustiveness theorem for proof instruments.
   The linked L581-ladder leads are tier-0 context and are not consumed here.
3. **Datum collapse.** The exact transfer and \(P_\infty\) bound consume L325(c)
   and L683, both tier 1 and non-stale. The residue-elimination sentence
   explicitly consumes L265(RL1), whose live row is `proved`, tier 0. Thus
   that part fails clause (e) if read as a verified asserted result; leads may
   record it at tier 0, but may not present it as tier-1-ground collapse.
   Independently, the exhaustive survivor conclusion is not entailed by any
   cited row.
4. **Ghost law.** The all-one calculation is elementary and consumes no claim
   row. Its defect is internal at \(W=0\).
5. **(PACKAGE) rule.** The unconditional filing logic consumes only result 1's
   tier-1 ground. The page correctly treats the forced-word law as a tier-0
   conditional premise rather than silently consuming it. The sentence about
   the counting-fence witnesses is an out-of-lot lead cross-reference and was
   not used to validate the rule.

The plus/minus nontransport observations are consistent with live L146/L147,
both `proved`, tier 1, without stale marks; no twin FLOOR theorem is consumed.
There is no L581 row citation in the five results, so the announced dual
reading does not change this lot's findings. There is no batch-internal
citation cycle.

## Lot 2 (post_floor_residual) — verdict

**refuted-as-stated**

Per-result disposition: the PF-H2-minus equivalence survives; the
instrument-shape theorem falls; inequality (1) survives but the exhaustive
datum-collapse/survivor conclusion falls; the ghost's finiteness and
positive-width boundary survive but its stated width-zero last-element law
falls; and the (PACKAGE) filing rule survives. One false asserted result is
enough for the lot-level finding. This is tier-0 report language for a lead,
not a ledger move.

## Lot 3 (post_floor_counting_fence) — restatement

The page records six result clusters, all in the positive shortcut-\(T\)
convention and all at lead tier 0.

1. **Periodic fence and five-clause witness.** The infinite parity word with
   period
   \[
   (1,1),(2,1),(2,1),(2,1),
   \qquad\text{equivalently }10(110)^3,
   \]
   is asserted to have: geometrically growing clock ratio
   \(A(N)=3^{O(N)}/2^N\); finite fixed-width tame sets; summable dyadic
   occupancy, in fact uniformly bounded occupancy counts; average odd-run
   length at least \(1/(\log_2 3-1)\); and depth-one pd times of positive
   density. The consequence is a model fence: the listed word-only
   FLOOR/H2 laws, even with positive-density H2, cannot by themselves prove
   PF-H2-minus.
2. **Forced-package coverage.** The same word is said to satisfy the
   word-visible forced package: every even gap is one, the anchor ledger
   \(\rho\) grows linearly, and the associated series have geometric
   majorants along every finite-cylinder realizer. Thus adding (PACKAGE)
   does not separate the word witness.
3. **Positive entropy and the barrier.** The enemy is asserted to be an
   exponential family, not one periodic accident. The Terras
   word-to-residue bijection then separates abundant length-\(N\) words from
   the much smaller inventory of bounded positive realizers. The page
   concludes that a successful residual proof must cross from word data to
   one fixed integer at unbounded precision; it also reports six
   deterministic pseudo-random examples.
4. **Residue scope.** At any odd point,
   \[
   v_2(x_j+1)=d
   \iff \text{the parity block from \(j\) is }1^d0
   \iff x_j\equiv2^d-1\pmod {2^{d+1}}.
   \]
   Hence furnishing every local \(x+1\) residue and compatible finite
   cylinders adds no information beyond the word.
5. **Cocycle subsumption.** For consecutive depth-one cells, with \(g\)
   intervening zeros and next-run length \(s\), \(x+1=2m\) obeys
   \[
   2^{g+s}m'=3^sm+3^{s-1}(2^g-1),
   \]
   while the \(3x-1\) twin has the opposite sign. Multiplication of
   \(m'=Am+b\), followed by L325's product ledger, gives
   \[
   \prod_{i<q}\left(1-\frac{b_i}{m_{i+1}}\right)
   =\frac{m_0(2m_q-1)}
          {m_q(2m_0-1)P_{0,q}}
   \ge \frac1{2P_\infty}.
   \]
   The precise vanishing-product instrument is therefore subsumed by the
   FLOOR ledger; no twin FLOOR conclusion is claimed.
6. **Repetition restriction and the fixed \(\{P,Q\}\) family.** The page
   imports the repetition demand
   \(L(j-1)\le\log_2\max(x_k,x_{k+L})\), gives four exact abandonment
   indices, and reports the \(P^{40}\) saturation
   \(v_2(x_{25}-x_0)=976\) against demand 975. It then says the law kills
   every witness code with unbounded repetitions, while also naming the
   explicit infinite law-affordable code
   \[
   c=PQQQPQPPPPPP\cdot P^3QP^4QP^5QP^6Q\cdots .
   \]
   Here \(P=B_3B_4\), \(Q=B_4B_3\), \(B_m=10(110)^m\). Every macroletter has
   length 25, 16 ones, and nine depth-one cells. The page places this as a
   subfamily of the earlier \(\{1,2\}\)-depth family, reports an
   early-square survivor fraction near \(0.55\%\), and claims family-wide
   (F) closure, including the measured \(N=600\) cap \(V_j\le47\).

## Lot 3 (post_floor_counting_fence) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — failed in the survivor paragraph.**
   A finite early-square survivor table plus one infinite branch is reported
   as an essentially full-entropy, law-surviving subfamily. The table counts
   sieve survivors, while the same paragraph admits that the sieve contains
   law-dead \(P\)-padded branches. No argument upgrades that finite/sieve
   inventory to all law-affordable survivors or a positive asymptotic
   fraction.
2. **Induction presupposing termination — not applicable.** The periodic
   and cocycle proofs use closed identities, not stopping-time induction. The
   finite survivor-tree extension was treated only as a bounded computation.
3. **Probabilistic or averaging heuristic presented as proof — failed only
   in the advertised support, not the entropy theorem.** Six unnamed
   “pseudo-random” schedules are not evidence of entropy or of absence of a
   measure-zero artefact. The fixed-length \(P/Q\) code does independently
   prove the core \(2^{\Omega(N)}\) statement, so the finite examples are
   unnecessary but their reproducibility claim remains unsupported.
4. **Circular use of a Collatz-equivalent statement — avoided in the exact
   results.** The page explicitly identifies “one fixed positive integer at
   every precision” as PF-H2-minus itself and does not use that bridge to
   prove the word fence. The broader “no counting proof, however lopsided”
   language is valid only for the stated word-model entailment class; read as
   a theorem about every possible counting argument, that class is undefined.
5. **Exceptional sets dropped from density arguments — failed in result 6.**
   The early-square survivor count includes law-dead branches; the explicit
   \(c\) proves only nonemptiness of the law-affordable set. Removing the
   law-dead part before asserting a \(0.55\%\) law-survivor fraction is a
   load-bearing, unperformed restriction.
6. **2-adic conjugacy misuse — avoided.** The page correctly distinguishes
   finite residue-cylinder realizers from one positive integer realizing the
   infinite word. Neither the periodic word nor \(c\) is called an orbit
   counterexample.
7. **Finite verification overclaimed — failed twice.** The finite survivor
   table does not prove full entropy rate. More concretely, the claimed
   family-wide \(N=600\) certificate \(V_j\le47\) is false: exhaustive
   per-bin dynamic programming finds a 24-macroletter code with \(V_3=48\).
8. **Relaxed/averaged convergence substituted for the actual orbit —
   avoided in the central scope.** The witness is deliberately a word model,
   and the page says it asserts nothing about orbits. The package statement is
   valid only as uniform finite-prefix majorants; it must not be read as the
   existence of an infinite positive realizer.

### Named patterns

9. **Model-class transport instead of entailment — partially failed.** The
   explicit word supplies a genuine countermodel to deductions from its five
   stated word predicates. That is an entailment argument. The stronger
   instrument sentences (“any proof must consume…”, “any bridge whose only
   Archimedean input…”) do not define a formal class of allowed premises and
   therefore do not follow merely from the countermodel or the lower bound on
   one product.
10. **Infinite-family uniformity from finite instances — failed.** The
    \(V_j\le47\) number was measured on unspecified “structurally different”
    codes, then placed in a family-wide closure sentence. The explicit code
    \(P^5Q^3P^{16}\) refutes it. The entropy-rate assertion likewise lacks an
    infinite-family proof for the law-affordable subset.
11. **Consequence sentences audited — failed.** Three independent
    consequence surfaces do not survive:

    - all committed author JSON says no countermodel exists, yet the wrapper
      announces the fence pass;
    - “kills every witness code with unbounded repetitions” contradicts the
      displayed \(c\), whose \(P\)-runs are unbounded and whose whole
      repetition inventory is then called law-affordable;
    - boundedness away from zero kills a product-to-zero mechanism, but does
      not by itself prove that every bridge using the product as an input is
      impossible.

12. **Sequence inventory and quantifier bounds — failed.** Repetition demand
    is relative to the value at the repetition start. “Unbounded
    repetitions” alone omits that supply coordinate: repetitions placed
    quadratically late can all be affordable, exactly as the page's own
    \(c\) illustrates. The \(0.55\%\) sentence also fails to name whether its
    inventory is sieve-surviving or law-affordable.
13. **Reproducibility notes — refuted.** Fresh frozen-byte reruns matched all
    four JSON artifacts, but each artifact has
    `countermodel_exists: false` and each direct driver run prints
    `NO_COUNTERMODEL_IN_THIS_FAMILY`. `main.py` does not read that field and
    still prints its pass marker. Neither the six pseudo-random schedules nor
    the \(V_j\le47\) sample has a named runnable leg in this evidence tree.
14. **Full adjudication-token discipline — satisfied.** This lot carries one
    formal token in its final section.
15. **Certified brackets fail loudly — not applicable.** The exact claims
    reduce to integer power comparisons. The author driver emits two display
    floats, but no capped enclosure is used as a proof; the independent leg
    replaces both thresholds by integer certificates.
16. **Harness legs have failing inputs — mixed.** The cocycle leg has two
    effective sign mutations, and the word driver has the \(m=2\) control.
    The aggregate fence leg nevertheless passes while its own driver verdict
    is false, so it has no effective failing input for the advertised
    “countermodel exists” output. The independent leg has nine demonstrated
    nonzero mutations plus a changed-card hash tooth.
17. **Generalize every catch — completed on the lot surface.** The
    finite-to-uniform, sieve-to-law, start-free repetition, and
    pass-regardless-output patterns were checked against all six result
    clusters. No second numerical family cap was found; the periodic
    \(m=3\) occupancy has a direct uniform bound independent of the finite
    horizon. This verifier owns no corpus row on which to run a promotion
    query.

The two pointed disciplines were also checked. Ensemble deduplication is not
applicable: no orbit-ensemble significance statistic is used. The
evidence-tests-its-own-clauses discipline fails: the frozen legs test the
periodic prefix and cocycle identities, but do not test positive entropy,
residue scope, forced-package coverage, the repetition table, the survivor
classification, or the \(P/Q\) family certificate.

## Lot 3 (post_floor_counting_fence) — weakest steps

### 1. The periodic and positive-entropy word constructions

For \(m=3\), one period is \(10(110)^3\), of length 11 with seven ones
and four maximal odd runs. Its clock multiplier is
\[
f=\frac{3^7}{2^{11}}=\frac{2187}{2048}>1,
\]
whereas \(m=2\) has \(3^5/2^8<1\). Thus at every fixed within-period
offset \(A=f^q a_r\to\infty\), proving NT. Since \(f^{11}\ge2\), at any
one of the seven odd offsets at most 11 period indices can lie in a fixed
dyadic bin. Hence \(V_j\le77\) for every \(j\); after finitely many negative
bins,
\[
\sum_j\frac{V_j}{2^j}\le 77\sum_{j\ge0}2^{-j}<\infty.
\]
The average run is \(7/4\), and
\[
\frac74>\frac1{\log_2 3-1}
\iff 3^7>2^{11}.
\]
Every one of the four run endpoints per period is a depth-one pd cell: the
nearest future depth-two arrival is two steps away and contributes
\(3\cdot2-2\cdot2=2<3\); later depths are still at most two. Thus the exact
density is \(4/11\).

For the entropy family, \(P\ne Q\) are fixed-length 25 words, each with 16
ones and nine runs. Every \(q\)-letter code therefore decodes uniquely,
giving exactly \(2^q\) words of length \(25q\), with common macro multiplier
\(3^{16}/2^{25}>1\) and depth-one pd density \(9/25\). The gap is one
throughout, and
\[
\Delta\rho=16(\log_2 3-1)-9>\frac{19}{53},
\]
equivalent to the recorded certificate \(3^{53}>2^{84}\). This proves the
core positive-entropy and geometric-ledger claims without six sampled
schedules.

The remaining finite-realizer package bounds follow from the same clock
growth, not from existence of an infinite realizer. On any realized prefix,
the exact positive-orbit ledger gives \(x_k=x_0A(k)P(k)\ge A(k)\). Hence
anchor reciprocals are bounded by a geometric sequence. With gap \(g=1\),
L379's inequalities give \(0<u_j<1/x_{r_{j+1}}\) and
\(2^{g_j}/A_j\le2u_j\), so the even-bank and carry series have the same
geometric majorant. This is uniform over finite cylinders and is the precise
word-level sense in which (PACKAGE) adds no separation.

### 2. The cocycle and its exact floor

Starting with \(x=2m-1\), one odd step gives \(3m-1\). After \(g\) even
steps and the first \(s-1\) odd steps of the next run, the next depth-one
cell \(x'=2m'-1\) satisfies
\[
2^{g+s}m'=3^sm+3^{s-1}(2^g-1).
\]
Replacing \(x=2m+1\) and \(3x+1\) by \(3x-1\) changes only the carry sign,
proving the twin formula. Write
\[
A_i=\frac{3^{s_i}}{2^{g_i+s_i}},\qquad
b_i=\frac{3^{s_i-1}(2^{g_i}-1)}{2^{g_i+s_i}}.
\]
Then \(A_im_i=m_{i+1}-b_i\), so multiplication telescopes:
\[
\prod A_i=\frac{m_q}{m_0}
 \prod_i\left(1-\frac{b_i}{m_{i+1}}\right).
\]
L325's exact ledger gives
\(\prod A_i=(2m_q-1)/((2m_0-1)P_{0,q})\), yielding identity (c).
For positive integer \(m_0,m_q\),
\[
\frac{m_0}{2m_0-1}>\frac12,\qquad
\frac{2m_q-1}{m_q}\ge1.
\]
Thus the correction product is at least \(1/(2P_{0,q})\), hence at least
\(1/(2P_\infty)\). This proves the exact identities and the vanishing-route
obstruction, but not the page's undefined universal claim about every
possible use of that bounded product.

### 3. The repetition restriction and its missing coordinate

For a \(j\)-fold repetition of a 25-letter, 16-one macroblock, the page's
affordability condition is exactly
\[
2^S3^{16j}\ge 2^{25j}2^{25(j-1)}.
\]
Checking this inequality at \(j-1\) and its strict failure at \(j\)
reproduces
\[
(S,j)=(64,4),(256,12),(1024,43),(10^6,40585).
\]
An inverse affine congruence for \(P^{40}\), rather than an orbit walk,
gives a 999-bit least residue and
\(v_2(x_{25}-x_0)=976\), one bit above demand 975.

The calculation also exposes the missing quantifier: the demand is compared
with value supply at the repetition's start, not with repetition length
alone. The displayed \(c\) has \(P\)-runs \(4,5,6,\ldots\) after its first
merged run, hence unbounded repetitions, while their start positions grow
quadratically. Calling that same code law-affordable directly contradicts
the unqualified universal kill sentence.

## Lot 3 (post_floor_counting_fence) — strongest attack

The strongest attack combined three exact, structurally independent catches.

1. **An explicit finite counterexample to the family certificate.** At the
   page's \(N=600\) horizon, take the 24-macroletter word
   \[
   P^5Q^3P^{16}
   =\texttt{PPPPPQQQPPPPPPPPPPPPPPPP}.
   \]
   Using the same bin convention as `word_fence.py`,
   \(\lfloor\log_2 A\rfloor\) after odd letters, it has \(V_3=48\), not at
   most 47. Since \(P\) and \(Q\) have the same macro-boundary multiplier,
   choices at different macro positions are independent for any fixed bin.
   Per-bin dynamic programming over all \(2^{24}\) codes proves 48 is the
   exact maximum and reconstructs the displayed maximizer. The direct
   reconstructed-word count agrees.
2. **A statement-level internal contradiction.** The sentence “kills every
   witness code with unbounded repetitions” and the later assertion that
   \(c=PQQQPQPPPPPP\cdot P^3QP^4QP^5Q\cdots\) is an infinite
   law-affordable survivor cannot both hold. The harness parses bounded
   prefixes of the literal formula and exposes runs through \(P^{12}\);
   the ellipsis formula itself supplies all later run lengths. No Collatz
   orbit assumption is involved.
3. **A pass-regardless author leg.** All four committed JSON artifacts
   contain `"countermodel_exists": false`; fresh byte-identical reruns print
   `NO_COUNTERMODEL_IN_THIS_FAMILY`. Inspection shows why:
   `word_fence.py` calls a row “good” only when its visit maximum is at most
   4, although the \(m=3\) rows have maxima 74 or 75. The aggregate wrapper
   never reads this Boolean; it checks only that the maxima stay flat and
   prints its pass marker. The mathematical bounded-occupancy witness
   survives with the direct bound 77, but the advertised evidence verdict
   does not test it coherently.

The independent normal command printed all three catches,
1,507/262,144 early-square survivors at depth 18, the exact cocycle and
crossover reproductions, and its audit-pass marker. All nine mutation inputs
then exited nonzero at their named checks. This is not a discrepancy caused
by stale committed output: the regenerated author JSON matched byte for byte.

## Lot 3 (post_floor_counting_fence) — dependency check

This check uses committed `main.collatz.g2p:math/lemmas.md` at verdict time
(parent tip `0745ba5658eb08bd22e338986502a5f69ae29144`) and is filed per
result.

1. **Periodic fence.** The page cites L265(RL1) for the run/depth
   dictionary. L265 is `proved`, tier 0, non-stale. That citation is lawful
   on a tier-0 lead but cannot support a tier-1 promotion. The dictionary and
   every other five-clause calculation were independently derived above, so
   the mathematical word result does not need to consume L265 in this audit.
2. **Forced package.** The named `floor_forced_word_law` object is itself a
   tier-0 lead, not a ledger row. Its underlying rows used here are L379,
   L325, and L683, all `proved`, tier 1, non-stale; nevertheless the composed
   package remains tier 0 exactly as the page discloses. Result 2 is therefore
   valid lead material, not promotion ground.
3. **Entropy/barrier.** The parity-cylinder bijection citation L260 is
   `proved`, tier 2, non-stale. L582's finite convergent completions are
   `proved`, tier 1, non-stale. The linked `h2_cap_div` door is roadmap
   context, not a premise. The positive-entropy construction was derived
   directly.
4. **Residue extension.** L265(RL1) is again tier 0; L582(iii)-(iv) is tier
   1. Thus the exact residue result is honest at lead level but would fail
   clause (e) if promoted as a verified claim while still consuming L265.
   The elementary closed formula independently proves the equivalence here.
5. **Cocycle.** Identity (c) consumes L325(c), and the uniform
   \(P_\infty\) floor consumes L683; both are `proved`, tier 1, non-stale.
   L146/L147, also `proved`, tier 1, agree with the twin sign reversal but
   are not needed for the displayed algebra.
6. **Repetition restriction.** The target page substantively consumes the
   tier-0 `repetition_length_rigidity` and
   `aggregate_clearance_is_ledger_visible` leads. L11 and L35, both
   `proved`, tier 1, support the basic repetition mechanism, but they do not
   prove the advertised survivor fraction or the full infinite
   law-affordability of \(c\). The latter remains a candidate proof plus
   bounded computation on the cited lead. Therefore result 6 fails the strict
   dependency clause in addition to its internal false sentences.

No asserted result cites the L581 row. The link through `h2_cap_div` is
contextual and consumes no L581 clause, so the announced in-flight dual
reading has no effect. There is no batch-internal citation cycle.

## Lot 3 (post_floor_counting_fence) — verdict

**refuted-as-stated**

Per-result disposition: the five-clause periodic word theorem survives, but
its frozen evidence verdict falls; the direct forced-package majorants
survive at tier-0 lead scope; the \(P/Q\) positive-entropy core survives,
while the six-schedule and law-survivor-rate support is unproved; the local
residue equivalence survives with its tier-0 dependency disclosed; cocycle
(a), the twin sign, identity (c), and the \(1/(2P)\) floor survive, while the
universal instrument consequence outruns them; and the witness-restriction
cluster falls on the unbounded-repetition contradiction, the explicit
\(V_3=48\) counterexample, the sieve/law inventory conflation, and its
tier-0 load-bearing lead. This is a finding on a lead, not a ledger move.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — restatement

Both subjects are tier-0 leads. They use the shortcut clock: \(w_j\) is the
parity before step \(j\), \(O_a=\sum_{j<a}w_j\), and
\(u_a=3^{-O_a}\in\mathbb Z_2\).

The DEW page asserts four result clusters.

1. **Exposure inertness (Statement A).** Its intended operational reading,
   recovered from the evidence, is
   \[
   e_N=\operatorname{bit}_N(q_N)\mathbin{\mathsf{xor}}w_N,\qquad
   \Delta^+[a,b)=\sum_{N=a}^{b-1}e_N,
   \]
   where \(q_N\) is the length-\(N\) parity-cylinder realizer. The asserted
   identity is \(e_N=\operatorname{bit}_N(n)\) for every \(N\). Hence every
   window starting at \(a\ge\operatorname{bitlen}(n)\) has zero diagonal
   charge, and the total exposure is \(\operatorname{popcount}(n)\). The
   durable card itself does **not** give the displayed operational
   definitions: it identifies \(\Delta^+\) only as a coordinate of a
   “retired position-aware supplier design.”
2. **Deep anchored floor (Statement B).** For a late anchor
   \(a\ge\operatorname{bitlen}(n)\), with
   \(d_a=v_2(x_a+1)\ge3\), the next \(d_a\) parities are all one and
   \[
   Z^+[a,a+d_a)
     =d_a-\operatorname{popcount}(u_a\bmod 2^{d_a})\ge1.
   \]
   Equality \(Z^+=0\) would force \(3^{O_a}\equiv-1\pmod{2^{d_a}}\),
   impossible for \(d_a\ge3\). The floor is tight, and the lateness
   hypothesis cannot simply be deleted.
3. **Scoped pinch.** Statements A and B hold together at every late
   \(d_a\ge3\) cell, so \(Z^+>0\) does not transfer to positive diagonal
   charge. Without the depth restriction the two exact late cells
   \((n,a,d,Z,\Delta)=(1,2,1,0,0)\) and \((25,6,2,0,0)\) refute positivity;
   \((27,18,4,1,0)\) is the deep control.
4. **Consequences.** The page walls BW-EXPOSE, calls BW-FRESH's count mode a
   bounded-multiplicity injection into the finite set bits of \(n\), and
   says the whole diagonal species has budget \(\operatorname{popcount}(n)\).
   It then calls \(Z^+\) an unbounded replacement currency and points to the
   sign-separation lead.

The ACSS page asserts three further clusters.

5. **Two-lane separation, with an omitted pole.** On the plus lane
   \(d_a=v_2(x_a+1)\); on the mirror \(3x-1\) lane
   \(d_a=v_2(x_a-1)\). The page quantifies over every \(n\) and every late
   \(a\) on both lanes, without a finite-depth exception. At a late
   finite-depth anchor the run is \(1^{d_a}\), and
   \[
   Z^+=d_a-\operatorname{popcount}(u_a),\qquad
   Z^-=d_a-\operatorname{popcount}(-u_a)
   \quad(\bmod 2^{d_a}).
   \]
   Consequently
   \[
   Z^+=0\iff3^{O_a}\equiv-1\pmod{2^{d_a}},\qquad
   Z^-=0\iff3^{O_a}\equiv+1\pmod{2^{d_a}}.
   \]
   On the mirror fixed point \(n=1\), however, \(x_a=1\) and
   \(d_a=v_2(0)=+\infty\) at every \(a\), so the displayed finite word and
   modulus are not defined. The author census explicitly skips this orbit.
6. **Group asymmetry.** At every depth \(d\ge3\), \(-1\notin\langle3\rangle
   \pmod{2^d}\), whereas \(+1\) is the identity. Thus the plus floor is
   exceptionless, while every mirror anchor with
   \(\operatorname{ord}_{2^d}(3)\mid O_a\) has zero cost. At depth three,
   this is exactly the even-\(O_a\) condition. The pinned finite census
   reports no plus zero and 2,659 mirror zeros.
7. **Currency consequences.** The comparison table labels diagonal exposure
   bounded and sign-blind, but labels the total \(Z^+\) budget “unbounded”
   and sign-sensitive. It then rules that a sign-blind statement “can never
   be a component of any KILL” and that any reactivation of the insurance
   program must build on \(Z^+\). The page separately disclaims any
   divergence kill, any L528 progress, and any claim that the local floor
   funds the residual.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — failed in the currency consequence,
   not in the exact identities.** The algebra proves the exposure and
   anchored formulas for every anchor satisfying their hypotheses. But a
   local floor at each deep anchor is upgraded to an unqualified “unbounded”
   total budget without proving that the relevant orbit has infinitely many
   deep anchors.
2. **Induction presupposing termination — not applicable.** The core
   arguments are finite affine identities and a finite-group calculation.
3. **Probabilistic or averaging heuristic presented as proof — avoided in
   the core.** “Thousands” in the mirror census is finite corroboration, not
   the proof of the iff; the exact group argument proves the iff. The census
   gives no proof of an infinite budget, however.
4. **Circular use of a Collatz-equivalent statement — avoided.** Neither
   core lead assumes divergence, FLOOR, PF-H2-minus, or L528. The broad
   currency rulings fail by over-entailment, not by circularity.
5. **Exceptional sets dropped from density arguments — failed at the domain
   boundary, not in a density estimate.** No density theorem is used, but the
   universal ACSS quantifier drops the mirror fixed point \(1\), where
   \(v_2(x_a-1)=+\infty\). The evidence silently excludes it. The other
   missing object is an inventory of deep anchors.
6. **2-adic conjugacy misuse — avoided.** The proof uses only finite bits of
   the actual integer orbit's cylinder realizer, with
   \(n<2^a\) supplying the no-carry step. It does not infer positivity from a
   generic 2-adic orbit.
7. **Finite verification overclaimed — failed at the omitted pole and in the
   consequence support.** The finite censuses reproduce on their actual
   finite-depth domain, and the group proof supplies the finite-depth
   plus/mirror separation. But the mirror code skips seed \(1\), so it does
   not gate the page's literal every-\(n\) statement. No finite horizon can
   establish the unqualified “total budget: unbounded” entry either.
8. **Relaxed or averaged convergence substituted for the actual orbit —
   not applicable.** Every census cell is an actual finite orbit cell, and
   no convergence conclusion is drawn.

### Named patterns

9. **Model-class transport instead of entailment — failed in the categorical
   sign-blind ruling.** Sign-blindness says a statement cannot distinguish
   the lanes *by itself*. It does not imply the statement cannot be used in a
   proof that also consumes a sign-sensitive premise. The two-point model
   \(S=(\mathrm T,\mathrm T)\), \(P=(\mathrm T,\mathrm F)\),
   \(K=S\land P=(\mathrm T,\mathrm F)\) is an entailment countermodel to
   “never a component.” This is also the boundary stated by the imported
   tier-1 L146 interpreted-\(c\) fence: a sign-blind \(c\)-free theorem can
   attach to the map's datum through an oriented diagram conjunct.
10. **Infinite-family uniformity from finite instances — failed in the
    unbounded-budget entry.** Statement B is conditional per cell. Neither
    the displayed census nor the theorem proves an infinite deep-cell
    inventory on an arbitrary orbit.
11. **Consequence sentences audited — failed three times.**

    - Statement A alone does not give BW-FRESH's missing bounded-multiplicity
      hypothesis.
    - A per-deep-cell \(Z^+\ge1\) floor does not give unbounded total
      \(Z^+\) on every orbit.
    - “Cannot supply the sign distinction alone” does not imply “can never
      be a component of any KILL”; still less does the comparison of two
      currencies prove every future insurance route must use \(Z^+\).

    The BW-EXPOSE wall and the \(\operatorname{popcount}(n)\) cap do follow
    under the evidence's operational exposure definition.
12. **Sequence quantifiers carry inventory bounds — failed.** The
    unbounded-budget claim omits “infinitely many \(d_a\ge3\) anchors.” The
    BW-FRESH conclusion omits the interval-family/multiplicity hypothesis.
    ACSS's every-anchor quantifier omits \(d_a<\infty\). DEW also omits a
    durable definition of the very sequence \(e_N\) and its interval
    aggregation.
13. **Reproducibility notes — survived on a supported interpreter.** Both
    frozen wrappers reran from archive bytes, printed their expected verdicts,
    and regenerated all three JSON artifacts byte-identically. The initial
    Python 3.9.6 `bit_count` failure is below the repository's declared
    Python floor and is not a result defect. The ACSS source's explicit
    fixed-point skip limits its pass to finite-depth mirror cells. The
    independent affine/group route reproduced every author count it targeted.
14. **Full adjudication-token discipline — satisfied.** This lot has one
    formal lot-level token in its final section.
15. **Certified brackets fail loudly — not applicable.** Every verdict is an
    integer congruence or count; no capped numerical enclosure occurs.
16. **Harness legs have failing inputs — satisfied for the checked
    mathematics, absent for the prose consequences.** The author DEW wrapper
    gates identity, run, floor, exposure, and both shallow assertions; ACSS
    gates both all-cell identities, run structure, plus nonvanishing, and
    mirror existence after skipping the fixed point. The independent route
    demonstrated nine nonzero
    mutations, including reversed exposure, the false \(d=2\) floor, the
    swapped lane target, truncated all-zero coverage, suppression of the
    fixed-point defect, and suppression of each consequence countermodel. No
    author leg checks the literal mirror pole, BW-FRESH multiplicity, an
    infinite \(Z\)-inventory, or the categorical KILL ruling.
17. **Generalize every catch — completed on both lead pages.** The
    local-to-total and sign-blind-to-unusable implications were checked across
    every consequence paragraph. The same defect appears in “any reactivation
    must build on \(Z^+\)”; no second local floor was promoted to an infinite
    budget elsewhere on these two pages.

The two pointed disciplines were also checked. Orbit-ensemble deduplication is
not applicable: the seed counts are not used for a significance statistic, and
the exact zero-failure statements are invariant under duplicate merged tails.
The evidence-tests-its-own-clauses discipline fails at the prose boundary:
the legs test the two core identities on their enumerated finite-depth domain,
the group consequence, and the shallow scope, but not the omitted mirror pole,
undefined DEW vocabulary, BW-FRESH multiplicity, unbounded total budget, or
the categorical sign-blind ruling.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — weakest steps

### 1. The exposure identity — and the missing definition

Let the lane sign be \(\varepsilon\in\{+1,-1\}\), and let the length-\(N\)
affine channel be
\[
2^N x_N=3^{O_N}n+\varepsilon c_N.
\]
With \(u_N=3^{-O_N}\), the cylinder realizer is
\[
q_N=-\varepsilon c_Nu_N
    =n-2^Nu_Nx_N\quad\text{in }\mathbb Z_2.
\]
Modulo \(2^{N+1}\), \(u_N\) is odd and
\(\operatorname{bit}_0(x_N)=w_N\). Since \(q_N-n\) is divisible by \(2^N\),
\[
\operatorname{bit}_N(q_N)
 =\operatorname{bit}_N(n)\mathbin{\mathsf{xor}}w_N.
\]
Thus the evidence definition
\(e_N=\operatorname{bit}_N(q_N)\mathbin{\mathsf{xor}}w_N\) gives
\(e_N=\operatorname{bit}_N(n)\) on both signs. Summing gives the
\(\operatorname{popcount}(n)\) budget and zero charge after the bitlength.
The derivation is exact and survived 32,764 cylinder-first checks.

What does not survive is statement self-containment. The frozen DEW page never
states the definition of \(e_N\) just used or says that
\(\Delta[a,b)=\sum_{N=a}^{b-1}e_N\); it points only to a retired design. The
identity proves a theorem once that missing definition is imported from code,
but it cannot define an unspecified currency retroactively.

### 2. The two anchored-cost formulas

At a late anchor \(n<2^a\), the same affine identity gives
\[
q_a=n+2^az_a,\qquad z_a=-u_ax_a.
\]
There is no carry into positions \(a+s\), so
\(\operatorname{bit}_{a+s}(q_a)=\operatorname{bit}_s(z_a)\).

On the plus lane \(x_a=2^dm-1\), hence \(z_a\equiv u_a\pmod{2^d}\).
On the mirror \(x_a=2^dm+1\), hence
\(z_a\equiv-u_a\pmod{2^d}\). In either case the following \(d\) parities are
all one. The Hamming defects are therefore exactly
\[
Z^+=d-\operatorname{popcount}(u_a),\qquad
Z^-=d-\operatorname{popcount}(-u_a).
\]
All signs, the no-carry hypothesis, and the finite-depth condition are used.

It follows that \(Z^+=0\) iff \(u_a=-1\), equivalently
\(3^{O_a}=-1\pmod{2^d}\), while \(Z^-=0\) iff \(u_a=1\), equivalently
\(3^{O_a}=1\pmod{2^d}\). Full subgroup enumeration for \(3\le d\le12\)
gave \(|\langle3\rangle|=2^{d-2}\),
\(-1\notin\langle3\rangle\), and
\(\langle-1\rangle\langle3\rangle=(\mathbb Z/2^d\mathbb Z)^\times\).
At \(d=3\), \(\operatorname{ord}_8(3)=2\), proving the even-\(O_a\) mirror
criterion in both directions.

This derivation requires finite \(d\). On the mirror orbit
\(1,1,1,\ldots\), every \(d_a=v_2(1-1)=+\infty\). Neither a finite word of
length \(d_a\), the integer \(2^{d_a}\), nor popcount modulo that integer is
defined. Thus the formulas survive exactly after adding
“\(d_a<\infty\)” (equivalently, excluding the mirror fixed point); the card's
literal every-\(n\), every-late-\(a\) quantifier does not.

### 3. Why the local floors do not imply the currency rulings

The plus orbit of \(n=1\) is \(1,2,1,2,\ldots\). Its finite depths are one at
the odd cells and zero at the even cells; there is no \(d\ge3\) anchor.
Consequently its total deep-run \(Z^+\) budget is zero. This does not refute
the conditional floor \(Z^+\ge1\) at a deep cell. It refutes the unqualified
reading of the table and exhibits the missing implication:
\[
\bigl(\forall a\in D,\ Z_a\ge1\bigr)
\not\Longrightarrow
\sum_{a\in D}Z_a=\infty
\quad\text{without }|D|=\infty.
\]

Likewise, under the evidence definition, \(n=1\) has \(e_0=1\) and
\(e_N=0\) for \(N\ge1\). Every interval \([0,b)\), \(b\ge1\), has positive
diagonal charge. Statement A alone therefore permits arbitrarily many
positive intervals through the same unique set bit; bounded multiplicity
requires a separate restriction on the allowed interval family.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — strongest attack

The strongest attack is four exact countermodels/domain checks plus a
definition audit.

1. **Missing object on DEW.** The frozen page contains the literal phrase
   “exposure coordinate of the retired position-aware supplier design,” but
   no equation defining either \(e_N\) or \(\Delta[a,b)\). Searches over the
   entire frozen tree found the operational equation only in this lead's
   evidence source. Thus the brick can be reconstructed and proved, but the
   durable assertion does not itself specify the object it walls routes with.
2. **Mirror fixed-point pole.** Direct affine generation gives
   \(T_-^a(1)=1\) for every \(a\), hence \(d_a=v_2(0)=+\infty\). ACSS's
   universal statement still forms a length-\(d_a\) finite word and reduces
   modulo \(2^{d_a}\); its author source instead skips seed \(1\). A
   finite-depth exception is load-bearing.
3. **BW-FRESH non-entailment.** For \(n=1\), the intervals
   \([0,1),[0,2),\ldots,[0,M)\) all have positive diagonal charge and all
   meet the same one-point exposed set. Since \(M\) is arbitrary, Statement A
   alone gives no uniform multiplicity bound. The missing family restriction
   is load-bearing.
4. **Bounded \(Z\)-budget witness.** The actual plus orbit
   \(1\leftrightarrow2\) has no deep cell and hence zero total deep-run
   \(Z^+\) budget. The repair is not to weaken Statement B; it is to qualify
   “unbounded” by an independently proved infinite deep-anchor inventory.
5. **Entailment countermodel to the sign ruling.** Let a sign-blind lemma
   \(S\) be true on both lanes and a sign-sensitive premise \(P\) true only on
   the plus lane. Then \(S\land P\) is plus-only, with \(S\) genuinely one of
   its components. This refutes the categorical component ban while
   preserving the valid conclusion that \(S\) cannot create the sign split by
   itself. L146's interpreted-\(c\) fence gives the corpus-level version of
   the same composition: a sign-blind arithmetic theorem may be attached by
   an oriented atom.

The preserved harness exhibits all five catches and binds both cards and both
author sources by SHA-256. Its disjoint mathematical route uses closed affine
states instead of either forward map, full subgroup enumeration instead of
the author's mod-8 certificate, and exhaustive cylinder words instead of seed
sampling. It reproduced the exact author counts, checked every one of the
2,659 pinned mirror zero cells and another 2,600 on a disjoint seed interval,
and then all nine mutation teeth failed nonzero at their named sites.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — dependency check

This check uses committed `main.collatz.g2p:math/lemmas.md` at verdict time
(parent tip `0745ba5658eb08bd22e338986502a5f69ae29144`) and is filed per
asserted cluster.

1. **DEW Statement A.** The displayed exposure identity is elementary from
   the affine cylinder equation and was re-derived without a ledger premise.
   The “retired design” is not a claim row or durable definition; that is the
   statement defect, not a dependency. The mirror extension likewise follows
   from the signed affine equation.
2. **DEW Statement B and the scoped pinch.** The card cites L265(RL1) for the
   depth/run law and L334(DL-2) for the same dynamics. Live L265 is `proved`,
   tier 0, non-stale; L334 is `proved`, tier 1, non-stale. A tier-0 lead may
   record the L265 input, but this dependency would block claim-row promotion.
   The run law and cost formula were independently derived here, so the
   arithmetic result itself does not need L265 for this audit. The finite
   group fact is elementary.
3. **DEW consequences.** BW-EXPOSE and BW-FRESH are names of retired
   instruments, not ledger rows; no durable page at the pin defines their
   full interval inventories. The sign-split sentence cites ACSS. Verification
   order is DEW's exact identity and ACSS's exact separation first, followed
   by both pages' consequence paragraphs; there is no batch-internal cycle.
4. **ACSS separation.** The page imports L146(P3), `proved`, tier 1,
   non-stale, for the signed affine channel; L260(T1), `proved`, tier 2,
   non-stale, for parity-cylinder realization; L265(RL1), tier 0, for the
   depth/run dictionary; and L334, tier 1, for the twin dynamics. L265 again
   prevents promotion while it is consumed, though the elementary derivation
   above avoids it. L147 is corroborating sign context, not required. None of
   these dependencies repairs the omitted mirror pole. Under the standard
   extended convention \(v_2(0)=+\infty\); if \(v_2(0)\) is instead left
   undefined, the unscoped finite formulas are even less well-formed.
5. **ACSS group asymmetry.** No external theorem is required beyond the
   separation formula: direct enumeration and the mod-8 proof both establish
   \(-1\notin\langle3\rangle\) for \(d\ge3\), while \(+1\) is the identity.
6. **ACSS currency consequences.** L321 is `proved`, tier 1, non-stale and
   supplies the plus-only strip obstruction being discussed. It does not
   entail that every component of a KILL must itself be sign-sensitive, nor
   that \(Z^+\) is the unique future currency. More directly, the live tier-1
   L146 statement expressly rejects the broader claim that sign-blind input is
   barred from every interpreted-\(c\) consequence: a sign-blind theorem may
   combine with the oriented diagram axiom. L310 is tier 0 and L338 tier 1,
   but both appear only as prior-art context, not premises of these rulings.

L260/L261 are tier 2; L146/L147, L321, L334, L338, and L582 are tier 1;
L265, L310, and L581 are tier 0; none of these rows is stale. Neither lead's
exact arithmetic consumes any L581 clause. The `h2_cap_div` link is instrument
context only, so the announced in-flight L581 dual reading is not triggered
for the core results. If the broad “any reactivation” ruling were instead
read as consuming the host theorem transitively, it would inherit L581's
tier-0/pending-refutation exposure and fail more strongly. There is no
batch-internal citation cycle.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — verdict

**refuted-as-stated**

Per-result disposition: DEW's exposure identity and
\(\operatorname{popcount}(n)\) cap survive under the evidence's operational
definition, but the card does not durably define that object; the exact deep
\(Z^+\) floor, its tightness, the shallow counterexamples, and the
depth-\(\ge3\) pinch survive; BW-EXPOSE survives under the same definition,
while the BW-FRESH bounded-multiplicity consequence does not follow from A
alone. ACSS's two signed cost formulas and both iff statements survive on
finite-depth anchors, as do the plus nonvanishing theorem, the depth-three
mirror criterion, and both finite censuses; its literal every-anchor surface
fails at the mirror fixed point. Its unqualified unbounded-total-budget table
and categorical sign-blind-component/mandatory-\(Z^+\) rulings also fall.
This is a finding on two tier-0 leads, not a ledger move.

## Lot 5 (L582 verification record) — restatement

This lot does not put L582's four mathematical clauses back on trial. It puts
the **adoption** on trial: the claim card's tier paragraph and checked roadmap
box, the evidence card's independent-leg entry, and the pooled report/harness
those surfaces cite.

In my own words, the frozen record asserts all of the following.

1. The isolated vehicle `main.collatz.g2p.verify_g2p_pool2` adjudicated the
   entire L582 statement frozen at
   `dc7eab8c759a9aad567565a1301e03056373abae`, returned
   **refutation-failed**, and thereby supplied the non-author pass on which the
   adopter moved the row to tier 1.
2. Its computation is structurally disjoint from the author evidence: the
   author enumerates words first, brute-forces each discrete logarithm, and
   descends each completion; the verifier enumerates residues first to build
   parity cylinders, uses baby-step/giant-step discrete logarithms, and evaluates
   the terminal D3 tail in closed form.
3. That verifier route checked all 2,036 nonzero words through length 10 and,
   unlike the author leg, exercised clause (iv)'s D3/pd preservation surface.
   The pooled report and `completion_table.jsonl` are the cited record.
4. The pooled verifier is one grader, and “the commissioning node's review
   seat” is said to have graded the non-author record and adjudicated the tier
   move.
5. The cited harness is “preserved runnable,” with its exact rerun recipe in
   the adjacent README. The evidence page treats it as the independent verify
   leg.
6. The card's tier-1 standing paragraph and checked Verify-leg roadmap box say
   that the adoption is complete and that tier 1 is the standing warranted by
   the tree.

The live ledger does indeed show L582 proved at tier 1, and those three standing
surfaces agree. The question here is whether the **record supporting that
adoption** satisfies the frozen grading law.

## Lot 5 (L582 verification record) — checklist

### Canonical failure modes

1. **“Almost all” quietly upgraded to “all” — survives at the record
   level.** The pooled report distinguishes its finite 2,036-word
   corroboration from the symbolic all-word argument; the card does not say the
   finite table alone proves universality.
2. **Induction presupposing termination — not applicable.** The subject is a
   grading/adoption record. It does not infer the verifier's termination or the
   row's truth from an induction.
3. **Probabilistic or averaging heuristic presented as proof — not
   applicable.** The adoption cites exact congruence/orbit evidence, not a
   heuristic pass rate.
4. **Circular use of a Collatz-equivalent statement — survives.** The only
   mathematical premise disclosed by the verifier is L260's finite
   word/residue bijection. The adoption does not invoke FLOOR or Collatz to
   certify its own grade.
5. **Exceptional sets dropped from density arguments — not applicable.** No
   density argument occurs in the adoption.
6. **2-adic conjugacy misuse — survives at the record level.** The cited report
   explicitly separates the finite cylinder check from positivity and direct
   integer simulation. I found no record sentence transporting a 2-adic
   conclusion to integers without that check.
7. **Finite verification cited as more than base-case coverage — survives.**
   The card says the harness covers 2,036 words through length 10 and attributes
   whole-statement survival to the adversarial report, not to extrapolation from
   those 2,036 rows. My independent replay confirmed the table's exact stated
   finite scope.
8. **Relaxed or averaged convergence standing in for the actual orbit —
   survives.** The record accurately says both programs use the shortcut map on
   actual integer prefixes and power-of-two endpoints.

### Named patterns

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-extension or certificate-class comparison is part of this adoption.
10. **Uniformity over an infinite family from finitely many instances —
    survives.** The finite harness fence is stated as length at most 10. The
    universal statement is attributed to the proof audit, with no uniform
    constant inferred from the table.
11. **Consequence sentences are claim surfaces — hit.** Two record
    consequences fail separate attack. First, “the preserved runnable harness
    is listed as a leg” does not amount to the required corpus-local adoption:
    there is no L582 `evidence/verify/` tree. Second, “the commissioning node's
    review seat graded” supplies no name or durable pass/void grading record for
    that second grader.
12. **Sequence quantifiers carry inventory bounds — survives.** The record's
    computational inventory is explicitly all nonzero words through length 10.
    The adoption record itself asserts no unfenced infinite-position census.
13. **Reproducibility notes are claims — hit.** From a fresh archive, the
    README's exact command exited 127 before starting Python because it names
    uncommitted `tmp/venv/bin/python` and `tmp/frozen` paths and supplies no
    bootstrap. Reconstructing those two inputs manually makes the committed
    program run green, but does not make the advertised literal recipe true.
14. **Verdict words spelled in full — survives.** The pooled report and card
    both use the unambiguous required word.
15. **Certified-bracket functions fail loudly — not applicable.** Neither the
    record audit nor its cited harness returns a capped enclosure.
16. **A harness leg with no failing input is decoration — survives.** The
    pooled `--negative-control` exited 1 at its injected carry error. This
    verifier's independent record leg exited 1 when the first table exponent
    was corrupted and when any of its three record findings was suppressed.
17. **Generalize every catch — applied across this lot's entire record.** The
    missing-adoption pattern was queried against the card, evidence page,
    complete L582 tree, pooled README, pooled report, and the adopting node's
    frozen audit/plan surfaces. It appears in three connected forms: absent
    `evidence/verify/` bundle, unnamed second grader/no durable grading record,
    and a literal recipe depending on uncommitted runtime paths.

The two pointed-elsewhere disciplines were also checked. Merged-orbit
deduplication is inapplicable: no statistical orbit ensemble is used. The
evidence-tests-every-clause discipline **bites the record**: the pooled report
correctly identifies the author's missing clause-(iv) leg and offers its own
red-capable replacement, but the adopter did not graduate that keeper leg into
L582's `evidence/verify/` home. Thus the current claim-local evidence tree still
lacks the adopted whole-statement leg the grading record says closes the gap.

## Lot 5 (L582 verification record) — weakest steps

### 1. The report-to-tier grading step

The frozen grading law requires the commissioning manager to grade the verifier
report **pass or void before** any tier assertion and to be named alongside the
verifier. Where the manager is the author, its parent must independently
re-check the seed exclusions and report contract, countersign the move, and the
card must name both graders.

The card names `main.collatz.g2p.verify_g2p_pool2`, but its entire second-grader
attribution is:

> the commissioning node's review seat graded that non-author record and
> adjudicated the move

No second vehicle/person/node label, countersigning parent, or durable pass/void
grading record follows. Git history shows the same `main.collatz.g2p` identity
minted L582 and made the tier move. The generic review-seat sentence therefore
does not exhibit the required independent countersign or even let a grader
identify who supposedly supplied it.

### 2. The durability/adoption step

The contract's chain is explicit:

\[
\text{verifier seed keeper}
\longrightarrow
\text{claim-local evidence/verify bundle}
\longrightarrow
\text{card's durable grading record}.
\]

At adoption, the bundle must contain the keeper leg, graded report (or its
verdict-bearing adopted form), and commissioning record. The complete frozen
L582 tree contains exactly four files:
`_index.md`, `_proof.md`, `evidence/_index.md`, and `evidence/main.py`.
There is no `evidence/verify/` directory at all. The evidence card instead
points outside the claim to the pooled node seed. That path happens to exist at
the docket pin, but it is precisely the teardown-sensitive node reference that
the grading law says may be a label and may not carry the warrant.

### 3. The reproducibility step

The pooled program itself is healthy when its environment is rebuilt:
reconstructing `dc7eab8c...`, supplying Python 3.13.12, and redirecting the
JSONL output reproduced 9/9 grouped checks and the committed digest exactly.
Its source also substantiates the record's disjointness description.

But the stated README recipe is not self-contained. In a clean archive it first
invokes `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python` and
passes `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen`; neither object
is committed, and the README contains neither a venv bootstrap nor a
`git archive` reconstruction. The exact command therefore fails before testing
anything. A verifier may repair a missing environment locally, but an adoption
record may not call that literal command reproducible.

## Lot 5 (L582 verification record) — strongest attack

I attacked the record from a clean committed extraction, not from the still-live
pooled node's runtime directory.

First I ran the cited README command verbatim. It exited 127 with:

```text
no such file or directory:
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python
```

Both that interpreter and the README's `tmp/frozen` root are absent from the
pinned commit. This directly refutes the record's “preserved runnable” claim in
the form actually advertised.

I then separated that record failure from the mathematics and from code rot. I
reconstructed the original `dc7eab8c...` freeze with `git archive`, ran the
committed pooled script under a fresh standard-library venv, and regenerated
`completion_table.jsonl`. It printed all 9 grouped passes over 2,036 words; the
regenerated file byte-matched the committed table at
`aa36d1fd8689fe03b6017ab76713f28b25851bc651b56c481105c2e1709fde77`.
Its negative control exited 1. The author leg also printed its advertised
502/502 and \(O=3039\) passes. Thus the finding is exactly a **record/adoption
defect**, not a backdoor adjudication of L582.

Finally, the preserved independent harness
`harness/l582_record/audit_record.py` used a third route:

- resolved 14 cited paths as Git objects at the pin;
- compared the author and pooled algorithms from source, confirming their
  stated structural disjointness;
- reconstructed every table seed backwards, last branch first, from its
  power-of-two endpoint;
- directly replayed all 2,036 integer prefixes and recomputed every stored
  carry, congruence, endpoint, prefix-D3, pd-position, and tail-score field; and
- queried the claim tree and card against the grading contract.

It printed all 2,036 certificate passes and exactly three findings:
`missing_corpus_local_adoption_bundle`, `unnamed_second_grader`, and
`unreproducible_literal_recipe`, then `L582_RECORD_AUDIT_PASS`. Four mutation
teeth exited nonzero. The strongest attack therefore survives every
reproduction: the cited computation is sound at its finite fence, while the
adoption record required to carry it is not contract-complete.

## Lot 5 (L582 verification record) — dependency check

At verdict filing,
`git show main.collatz.g2p:math/lemmas.md` resolved parent tip
`0745ba5658eb08bd22e338986502a5f69ae29144`; the saved snapshot has SHA-256
`69e03e80336107745d7d661cf0a5f34f353a45f36abfafdc9d78a5392a48c170`.

L260, the only declared and substantive mathematical premise in the L582
proof/report, stands `proved`, tier 2, with no stale mark. L582 stands `proved`,
tier 1, but is this lot's **record subject**, not a premise used to prove the
record complete. L528 and L568 occur only in significance/consumer context;
they are not premises of the verifier's L582 verdict. No L581 citation occurs,
so the in-flight dual reading is inapplicable.

Contract (e) therefore passes. The lot nevertheless fails on the independent
grading/adoption requirements above: a clean dependency cone cannot substitute
for a missing keeper/grading bundle.

## Lot 5 (L582 verification record) — verdict

**refuted-as-stated**

The adoption record is not contract-complete. It lacks the required
claim-local `evidence/verify/` bundle (keeper leg, durable graded report, and
commissioning record), does not name the second grader/countersigner, and its
advertised exact rerun command depends on uncommitted runtime paths and fails
from committed bytes. The tier paragraph and roadmap agree with the live row,
and the underlying pooled harness can be reconstructed green, but neither fact
repairs the record. This is a record-defect verdict only; L582's mathematics and
the commissioner's authority over its tier remain outside this lot.
