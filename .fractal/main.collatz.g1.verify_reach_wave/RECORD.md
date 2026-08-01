147.1

Math preflight: PASS. The governing instructions contain the claim ladder/tier discipline and all seven required outcome labels (Proved, Disproved, Conditional, Partial result, Computational evidence, Candidate proof, No verified progress).

Radio-first isolation check: inbox metadata returned `[]` (zero total/unread); no message body was opened. `fractal radio subs --json` returned `[]`.

Setup note: the first archive command hit zsh `nomatch` before creating this record; the corrected bounded command used `setopt nullglob`. Predecessor execute artifacts, if any, were archived without adoption under `tmp/execute/prev/124_4_predecessor_1/`; this pass begins from scratch.

Plan selected: `plans/2026-07-31T23:25:27.283Z-124.4-weldlot_row_verdict.md`; target is WELDLOT only. The stale row list in `steps/02-EXECUTE.md` is disregarded per the plan. Canonical audit checklist and report contract were read from `git show HEAD:wiki/nodes/verify.md`; a bounded copy is at `tmp/execute/verify_at_head.md`.

Fresh pin extraction completed from `954d33f7f03e144c53c212891828b36ecd614985` into `tmp/execute/pin_124_4/` by the exact two-directory `git archive` command. The first attempted refresh using `rm -rf` was rejected by tool safety before execution; a new, previously absent extraction root was used instead.

Started the mandatory heavy frontier replay from frozen sources with the sole scratch change `--shards 16` -> `--shards 4` to obey the worker cap. Exact command: `nice -n 15 env PYTHON_BIN=python3 bash tmp/execute/pin_124_4/.../evidence/full_frontier_cap4.sh tmp/execute/author_outputs/full_frontier`. Output is captured in `tmp/execute/author_outputs/full_frontier_session.log` plus per-run logs under the output directory. A session PID/ID is tracked; it will be read or terminated before step end.

Fresh fast author replays completed from the pin extraction; exact wrapper: `(cd <evidence-dir> && python3 <script>)`, with full printed logs and `EXIT=` sidecars under `tmp/execute/author_outputs/`.

- weld `evidence/main.py`: exit 0; printed all four frontier seeds, six FC certificates, demand/control lines for V=1..200, optimized deficits [0,6], final PASS.
- weld `evidence/fpt/main.py`: exit 0; printed 30,000 FACT-A seeds below 60001; only the below-300000 FPT census (5 seeds/4 witnesses); 21 threshold witness checks; the 5,837-pair DL-U check; four controls; final PASS.
- rooted `evidence/main.py`: exit 0; printed `PASS certificates=7 digit_loss_cases=72`.
- rooted `evidence/freeze.py`: exit 0; printed absorbing depth 68, even count 22079, width [33079,33220] through 120, controls=4.

Immediate stated-text discrepancy: rooted `evidence/_index.md` says `certificates.json` contains six exact certificates, while the checker prints and processes seven. This is a reproducibility/inventory mismatch to attack and report. The weld page's 3,000,000-seed 16/7/prefix census is not covered by `fpt/main.py`, whose printed scan ceiling is only 300,000; independent coverage is still required to decide whether the numbers are true despite the evidence-package gap.

Reproducing refutation finding radioed immediately to the commissioning parent at priority 10, UUID `4EB56D3D`: the pinned fpt checker falsely claims exact integer arithmetic while using verdict-bearing float division/comparisons, and the rooted evidence index says six certificates while the actual checker processes seven. No tier asserted.

Second reproducing refutation finding radioed at priority 10, UUID `7A93961F`: the weld prose claims a dedicated V=22 dry sweep through 232,000,000,000, while committed `full_frontier.sh` ends at 200,000,000,000 and `frontier_audit.py` explicitly reports only that boundary; the pinned evidence tree contains no 200b–232b driver/artifact.

Third reproducing refutation finding radioed at priority 10, UUID `E585BB71`: fpt's advertised exact-prefix-length-2 test is tautological. `max_threshold()` returns immediately at `seen == 2` and returns the current pd index; for record-post-tape seeds the first two pd anchors are the first two post-tape anchors, so the returned `plen` is identically 2 and never inspects a third compliant pd anchor. The subsequent `all(p == 2)` leg has no failing orbit input.

Preserved WELDLOT harness created under `harness/WELDLOT/`. `scope_audit.py` reproduced five filed-scope findings: fpt float divisions (AST lines 144,145,169,170), 232b-vs-200b frontier gap, absent density-table reproducer, six-vs-seven certificate inventory, and the hardcoded finite width cap used on the all-depth pigeonhole surface. Exact rerun: `python3 harness/WELDLOT/scope_audit.py <pin-leads-root>`; its `--require-clean-scope` named control exits 1. Captures: `harness/WELDLOT/out/scope_audit*.txt`.

The fast-checker mutation battery completed. Exact rerun: `nice -n 15 python3 harness/WELDLOT/mutation_gate_test.py <pin-leads-root> tmp/execute/mutations`. Unmodified weld main/fpt and rooted main/freeze exit 0; witness-digit, declared-depth, removed-crossing-zero, census-count, least-witness, FACT-A, FACT-B, anchor-clock, clearance, tape-inequality, width-identity, freeze-hypothesis, and control-enforcement mutations all exit nonzero. Capture: `harness/WELDLOT/out/mutation_gate_test.txt`. Thus ordinary false declarations gate correctly; the separate fpt prefix-length leg remains tautological and cannot test its advertised clause. The named `--accept-green-mutation` control exits nonzero.

The mandated rooted depth-1900 command, run exactly with `timeout 600` and `nice -n 15`, exited 124 after 600 seconds and produced no flushed stdout. Capture/sidecar: `tmp/execute/author_outputs/rooted_reverse_1900.{log,exit}`. This filed-timeout mismatch was radioed at priority 10, UUID `2B9D50CE`.

Decisive mathematical counterexample radioed at priority 10, UUID `94BBDED1`: seed 737 begins with parity prefix `10 10 11111 0`. The first two anchors form the claimed D=1, m=2 designed chain, but the later depth-5 anchor hijacks their future maxima; exact forward rows are `(r,d,Q,pd)=(0,1,9,false),(2,1,13,false),(4,5,4,true)`, contradicting the filed unconditional `Q=3D-2=1`, `N=3D=3` claim. The finite designed-chain consequence needs a continuation/no-hijack hypothesis.

Fresh-log inventory count: fpt stdout has 55 `[PASS]` lines and zero `[FAIL]`, contradicting `evidence/fpt/_index.md`'s advertised `53 checks with four firing controls`. Radioed at priority 10, UUID `FEC2AD3C`. Weld main printed 841 PASS check lines.

The first mandated exact-good beam command (depth 116, 40000 beam, 30/30 selection) also exited 124 at the filed 600-second timeout; its log contains no flushed stdout. The second beam command is now running under the same bound.

Structurally disjoint freeze reproduction completed to depth 80: `nice -n 15 python3 harness/WELDLOT/reverse_absolute.py --max-depth 80` exited 0 and printed `A_zero_from=58 absorbed=68 frozen_even=22079 width_range=[33090,33166]`. It retains explicit layer sets but propagates no D3/register value: every decision walks the stored forward-parent path and takes a fresh absolute-score suffix maximum, with the root future computed separately. Capture: `harness/WELDLOT/out/reverse_absolute.txt`. Named failing input `--accept-wrong-depth` exits 1 (`out/reverse_absolute_control.txt`). The planned depth-120 leg was trimmed to 80 while retaining the depth-68 boundary, as authorized.

The full disjoint odd-seed census `[1,3,000,000)` exited 0. It reproduced the 16 record-post-tape / 7 witness counts, least witnesses through V=10, all tested DL-U clauses, rooted certificates, seed-737 counterexample, saturation family, exact K-path arithmetic, and exact Fraction fit. It contradicted the page's prefix census under all three natural inventories (unique seeds at max threshold, all seed-threshold pairs, non-FPT pairs); exact printed dictionaries are in `harness/WELDLOT/out/disjoint_forward.txt`. Finding radioed at priority 10, UUID `A345E599`. Exact rerun: `nice -n 15 python3 harness/WELDLOT/disjoint_forward.py --census-limit 3000000`.

The cited Krasikov--Lagarias PDF path resolves at the pin (`git cat-file -e ...` printed `KL_PDF_PATH_AT_PIN=present`); its contents/proof were not read. The citation is scope-only because the rooted page explicitly files the guarded three-lift adaptation as a proof obligation.

Long utility outcomes completed: default 30/30 beam exited 124 at 600 seconds with no flushed output; the 50/10 beam exited 0 and wrote its depth-110 dry JSON. The contrast was radioed at priority 10, UUID `AE38A507`. Run-calculus and rs-small both exited 0. Thus mandatory utility exits are: run_calculus 0, rs-small 0, reverse-1900 124, beam-default 124, beam-small 0.

The bounded four-worker `full_frontier` replay was explicitly stopped after its fourth completed segment, before any fifth-segment result. It completed and printed: `[1,20000001)` at V=13 (10,000,000 odd, 0 hits, 0.755s); `[20000001,5000000000)` at V=13 (2,490,000,000 odd, 22 hits, 176.998s, least 173715739); `[5000000000,20000000000)` at V=16 (7,500,000,000 odd, 6 hits, 589.801s, least 11333377767); `[20000000000,60000000000)` at V=19 (20,000,000,000 odd, 1 hit, 1635.785s, seed 41308974939). The V=22 `[60000000000,100000000000)` log was created but has no result and is not claimed. Exact rerun remains the command recorded above; captures are `tmp/execute/author_outputs/full_frontier_session.log` and the four named JSON/log pairs. The foreground session received Ctrl-C and exited 1; no process was left running. REPORT part WELDLOT(d) now carries the exact completed extent and trim.

New decisive mathematical refutation: seed 775835 has bitlength 20 and first pd anchor at clock 20, hence is record-post-tape. At each V=1,2,3 its exact compliant pd prefix has length THREE, with all-post-tape rows `(r,d,Q)=(20,17,5),(42,5,4),(48,2,10)`. This refutes the page's universal sentence that every record-post-tape witness has compliant prefix exactly two. It also shows why the author checker is materially tautological: it returns the pd index immediately upon reaching the second post-tape anchor. Priority-10 parent radio UUID `1BE62014`. Exact one-seed rerun: `python3 - <<'PY' ... anchors(775835); prefix(...,V) ... PY` as reproduced in shell output; the preserved full-range rerun is `nice -n 15 python3 harness/WELDLOT/disjoint_forward.py --census-limit 3000000` after the harness correction below.

Adversarial correction to the independent census itself: its first version mislabeled the pd index of the second post-tape anchor as an actual prefix length, mirroring the author's bug. The harness was corrected to count actual `len(prefix(rows,V))`, separately count the second-post placement index, and assert actual record-post-tape prefix lengths. The correction immediately exposed seed 775835; no earlier prefix-census output is retained as warrant. A fresh full census was then required; its completed result follows.

Corrected full census completed, exact rerun `nice -n 15 timeout 600 python3 harness/WELDLOT/disjoint_forward.py --census-limit 3000000 > harness/WELDLOT/out/disjoint_forward.txt`; exit 0. It retains the valid 16 record-post-tape / 7 witness counts and least witnesses through V=10. Actual prefix violations are `(775835,V=1..3,len=3)`, `(1551659,V=1..3,len=3)`, `(2068893,V=1..3,len=3)`. The page table is diagnosed exactly as the threshold-zero second-post placement inventory `{2:7,3:2452,...,12:25}` with its 2-bin omitted. Actual prefix-at-max is `{2:4,3:1042,4:2979,5:4659,6:5251,7:3305,8:1648,9:722,10:319,11:145,12:70,13:40,14:28,15:15,16:1}`. Correction radio UUID `BDEC67E3` explicitly supersedes the mislabeled dictionary in earlier UUID A345E599; the earlier 16/7 and least-witness results remain valid.

The static full-frontier gate audit was strengthened and rerun: `python3 harness/WELDLOT/scope_audit.py <pin-leads-root>` exit 0 confirms the filed non-optimized path computes the source SHA-256, source-hash equality, odd count, shard contiguity, three skip-zero fields, hit-cap strictness, and Python hit replay, while `full_frontier.sh` uses `set -euo pipefail`. Updated capture `harness/WELDLOT/out/scope_audit.txt`; `--require-clean-scope` exits 1.

Final verdict-time dependency/isolation read: parent tip `c2693449b58b9efa2416ae4c698240e7d786e93f`; live rows unchanged (L308/L328/L577/L578 `proved|1`, L600/L601 `proved|0`, none stale). Merge base `21a3ffc55c635152807a250fe426dfdf131ce3bf`; MERGE_HEAD absent; no parent-to-HEAD merge commits. Subscriptions printed `[]`; inbox metadata printed `0 unread (0 total)` and `[]`, so no arrival UUID/body. Scoped status showed only this node tree and no math/wiki/helm edit.

Final mutation battery rerun after adding the concrete blindness probe: exact command `nice -n 15 timeout 600 python3 harness/WELDLOT/mutation_gate_test.py <pin-leads-root> tmp/execute/mutations_final2`; exit 0. Every ordinary false declaration went red, but widening the author's own FPT `LIMIT` to 800000 printed seed 775835 in the census while the exact-prefix-length-two line stayed PASS/exit 0. Capture: `harness/WELDLOT/out/mutation_gate_test.txt`. This is the concrete evidence-cannot-fail exhibit supporting the direct counterexample.
Named mutation control rerun: the same command with `--accept-green-mutation` reproduced the false-input blindness and exited 1, capture `harness/WELDLOT/out/mutation_gate_control.txt`.

Gate run: `bash .fractal/main.collatz.g1.verify_reach_wave/scripts/test.sh` exited 0; printed tail `No issues found (430 notes).`, `No reference issues found.`, `lemmas.md is up to date.`, `steward gate battery: all green`, `TEST_EXIT=0`. The 430 notes are standing corpus advisories and no math/wiki/helm file was edited. `bash .fractal/main.collatz.g1.verify_reach_wave/scripts/lint.sh` exited 0; it printed the standing memory-wiki advisory (`3 issues, 2 notes`), project wiki `No issues found.`, and `LINT_EXIT=0`.

Delivered versus open

DELIVERED THIS PASS: WELDLOT whole. Both pinned pages and every evidence/code surface were read from a fresh two-path archive; four fast author checks, five bounded utility commands, four completed full-frontier segments, the static frontier aggregator, and both named heavy trims were filed. The exact 3,000,000-seed forward-absolute census, two direct mathematical counterexample families, depth-80 explicit-forward reverse reproduction, saturation family, exact K/carry/Fraction arithmetic, full fast-checker mutation battery, concrete green false-input exhibit, scope audit, final live dependencies, six required report sections, Batch ordering, and all finding radios are complete. Report section: `REPORT.md`, WELDLOT (a)--Verdict. Preserved harness: `harness/WELDLOT/`; key exact reruns are in its README and outputs in `harness/WELDLOT/out/`.

OPEN AFTER THIS PASS: no docket row remains. Spares were out of scope and remain, in binding order: `sub_kappa_stratum_kill` terminating-tape quantifier audit; `collision_firing_boundary` M-plus/N promotion lot; `undercut_clearance_dictionary` transcription lot; L614 surface re-check. The report-ready priority-7 signal is intentionally deferred to the prescribed wind-down iteration, not silently omitted here.

Final done-condition status for this EXECUTE pass: WELDLOT delivered; report/harness/record complete; author heavy trims named; tests and lint exit 0; no process remains; only the four out-of-scope spares and next-step wind-down duties are open.

# Closeout execute — 147.1

- Math-layer preflight passed: the active instructions carry the claim ladder and all seven outcome labels.
- Radio-first metadata listing showed the sole arrival UUID `556F0849` (priority 6, commissioning parent); PREPARE had already read it after all five verdicts were filed. EXECUTE opened no inbox body. The subscription table printed `[]`.
- The post-verdict arrival and the four closeout PREPARE isolation results were added to `REPORT.md`'s Independence section, before the L602CARD block. No filed verdict text was changed.
- The four unreached spares were handed explicitly to the commissioning parent in binding order as radio UUID `60E7F063`: sub_kappa terminating-tape quantifier audit; M-plus/N promotion lot; undercut-clearance-dictionary transcription lot; L614 surface re-check.
- `memory/state.md` now records the five delivered rows, four completed audit-ledger entries, the Independence addendum, and the spares hand-up.
- WELDLOT's audit-ledger entry lands in this closeout's AUDIT seat. The priority-7 report-ready signal follows at COMMIT, after that independent audit.
- Closeout gate rerun: `bash .fractal/main.collatz.g1.verify_reach_wave/scripts/test.sh`; exit 0. Printed terminal lines: `No issues found (430 notes).`, `No reference issues found.`, `lemmas.md is up to date.`, and `steward gate battery: all green`. Full capture: `tmp/execute/test_output_147_1.txt`.

Delivered versus open

DELIVERED BY THIS EXECUTE SEAT: the Independence addendum in `REPORT.md`, explicit spares hand-up `60E7F063`, closeout `memory/state.md`, fresh `tmp/execute/RECORD.md`, and a freshly read green steward gate. This closeout is forbidden to make a new harness leg; the preserved audit target is `harness/WELDLOT/`, and its runnable legs and controls remain named in that directory's README. No docket row remains; all five report rows stand delivered.

OPEN AFTER EXECUTE: the next AUDIT seat must land the WELDLOT audit-ledger entry. COMMIT must then send the priority-7 report-ready signal, terminalize memory, drain saved radio, commit, and fire finish. The four spares are not silently open here: they were explicitly handed up, in binding order, as `60E7F063`.

Audit correction note (147.1 AUDIT seat): the two 600-second author legs
recorded above as exit-124 timeouts (reverse-1900, beam-default) COMPLETED
within their filed bounds at the audit's idle-box rerun, reproducing the
page's depth-1900 inventory (33,148 retained; no qualified witness) and the
beam's dry JSON — the first-rerun timeouts were load-borne (the concurrent
four-shard frontier replay), and REPORT.md's (b)13, (d), and verdict
sentence were corrected accordingly; the row verdict is unaffected.
