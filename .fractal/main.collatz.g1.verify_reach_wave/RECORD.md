124.3

Preflight: ACCEPTED. The governing mathematical instructions explicitly carry the claim-evidence ladder (proved statement / candidate proof / proof sketch with gaps / conditional result / heuristic / computational evidence / conjecture / failed approach distinctions, plus corpus tiers) and all seven terminal report labels (Proved, Disproved, Conditional, Partial result, Computational evidence, Candidate proof, No verified progress).

Radio-first sealed-inbox listing: `fractal radio messages --json` printed `0 unread (0 total)` and `[]`; no UUIDs arrived, hence no body was opened.

Plan read: `plans/2026-07-31T22:24:03.232Z-124.3-carrystrip_row_verdict.md`. Target is CARRYSTRIP only; L602CARD, L603CARD, FREEZONE are closed and WELDLOT plus spares remain open.

Fresh-run archive: every predecessor entry under `tmp/execute/` was moved into the newly created `tmp/execute/prev/pre_124_3_*` keeper; nothing was adopted.

Contract source read from committed bytes: `git show HEAD:wiki/nodes/verify.md`; the exact report-contract and canonical-checklist sections were read in full. Required (b) inventory is eight canonical bullets plus eight named patterns; the two neighbouring disciplines are pointed to their home rules, not restated as checklist rows.

Fresh frozen extraction completed with:
`git archive 954d33f7f03e144c53c212891828b36ecd614985 math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction | tar -x -C "$NODE_DIR/tmp/execute/pin_carrystrip_124_3"`.
Printed inventory: exactly five files, line counts 227 (`_index.md`), 40 (`evidence/_index.md`), 417 (`compatibility_transport_check.py`), 244 (`independent_transport_audit.py`), 64 (`main.py`). Subject bytes are under `tmp/execute/pin_carrystrip_124_3/`; no working-tree subject bytes were used.

Author evidence replay (fresh frozen bytes) completed. Exact command:
`nice -n 15 "$NODE_DIR/tmp/venv/bin/python" "$SUBJECT/evidence/main.py" "$NODE_DIR/tmp/execute/author_carrystrip_output_fresh"`.
Printed `AUTHOR_EXIT=0`, Python 3.13.12, empty `pip freeze`, both checker-ok lines, and `RESULT PASS`. Both preserved stdout logs and both JSON files were read. Primary counts: 283200 transports, 70441 demand pairs (135 positive wraps), 561988 post-tape anchors, 555988 consecutive hops, 4279904 H* pairs, 73 near anchors, zero two-near seeds, 9018 synthetic hops; all three primary mutation families fired. Independent counts: 266240 prefix transports, 1325462 post-tape anchors, 1315462 hops/headroom checks, 113 near anchors, zero two-near seeds; both independent mutation families fired. Captures: `tmp/execute/author_carrystrip_console.txt` and `tmp/execute/author_carrystrip_output_fresh/`.

Structurally disjoint reproduction completed. Exact command:
`nice -n 15 "$NODE_DIR/tmp/venv/bin/python" "$NODE_DIR/harness/CARRYSTRIP/disjoint_block_oracle.py"`.
It uses maximal odd/even block jumps (no inverse-cylinder/carry arrays, no one-step T loop) and reproduced the primary 6000-by-220 box exactly: 561988 post anchors, 73 near anchors, 555988 H checks, 4279904 H* checks, 555988 dropped-(2^g-1) failures. It also covered `2^N-1,-3,-5` for N=96,128 over 512 clocks and found no two-near case. Exact certificates `3^41<2^65`, `2^79<3^50`, gap `1/574`, and `553/1375>1/360` passed. Capture: `harness/CARRYSTRIP/out/disjoint_block_oracle.txt`, exit 0. Named failing input command with `--accept-dropped-term` rejected the dropped identity on 555988 hops and exited 1; capture `out/disjoint_block_oracle_control.txt`.

Proof-surface attack reproduced. Exact command:
`"$NODE_DIR/tmp/venv/bin/python" "$NODE_DIR/harness/CARRYSTRIP/proof_surface_audit.py" "$SUBJECT"`.
The page has two standalone `S` tokens: one names the odd-step series (paired with `S_N`), while the strip-closing scalar `S` is never defined; no scalar definition (`S=O_j-O_i`) occurs. The primary checker's printed scope points to `COMPATIBILITY_TRANSPORT.md`, absent from the five-file frozen row. The actual exceptional anchor `(seed,time,O,d)=(49,6,2,3)` satisfies `3^82<2^165`, while the displayed lower bound on "that survivor" is equivalent to the false reverse `3^82>=2^165`. Capture `harness/CARRYSTRIP/out/proof_surface_audit.txt`, exit 0. Named failing input `--require-complete-proof-surface` exited 1; capture `out/proof_surface_control.txt`.

Priority-10 parent findings radioed immediately after reproduction: `145CE2D9` (undefined scalar S/load-bearing strip proof), `720CA380` (checker scope names absent COMPATIBILITY_TRANSPORT.md), `500F259A` (survivor-face exact seed-49 witness/wording boundary). Outbound only; inbox seal unchanged.

Evidence-gating battery completed. Exact command:
`nice -n 15 "$NODE_DIR/tmp/venv/bin/python" "$NODE_DIR/harness/CARRYSTRIP/mutation_gate_test.py" "$SUBJECT/evidence" "$NODE_DIR/harness/CARRYSTRIP/work/mutations"`.
Four false computed outputs (primary transport count +1, independent prefix count +1, 3^41 certificate value +1, named mutation-control result +1) each remained GREEN/exit 0. Plain top-level FAIL, nonzero PASS, broken transport decision, and silenced omit-q control each went RED/exit 1. Top-level FAIL plus a nested `status: PASS` decoy remained GREEN, proving `main.py` checks a substring rather than top-level status. `BANNED_MOVE_REPRODUCED=true`, battery exit 0; capture `harness/CARRYSTRIP/out/mutation_gate_test.txt`. Named failing input `--require-advertised-gating` reran the first corrupt result, observed author main exit 0, and itself exited 1; capture `out/mutation_gate_control.txt`.

Priority-10 parent findings: `F2DF44CD` (ungated computed results), `71E65A37` (nested PASS decoy defeats aggregator). Outbound only.

Pointed-elsewhere disciplines read from committed HEAD bytes. The merged-orbit dedupe rule applies to statistical hypothesis testing over orbit ensembles; this row reports deterministic exact counts and no significance claim, so it is not triggered. The evidence-tests-its-own-clauses rule is triggered: the universal theorem has only finite evidence plus an absent named proof artifact, and computed output clauses remain green under corruption.

Initial dependency read: parent tip `c2693449b58b9efa2416ae4c698240e7d786e93f`; pinned and live statement pages for L308/L328/L379/L521/L577/L578/L600/L601 are byte-identical and contain no stale text. Ledger rows read L308/L328/L379/L521/L577/L578 `proved|1`, L600/L601 `proved|0`. Exact cited interfaces match: L308(TL3)(a), L521 LOCK, L578(a), L379/U, L577(D)/(E) with H1 TENDING, L328 all-q strict measure, L600 finite-window obstruction, L601 TIF*. The batch citation to FREEZONE formally fails because FREEZONE was refuted-as-stated; its exact closed-form strip fragment did independently reproduce. The whole-page composed-frontier consequence consumes L600; core-strip-only reading treats it as context, but mandatory whole-page/consequence-surface reading makes it load-bearing and fails (e). L601 is identification target only. Parent messages: `2F875496` (batch edge), `344B7AFE` (L600 dual reading).

Printed-scope audit completed. Exact command:
`"$NODE_DIR/tmp/venv/bin/python" "$NODE_DIR/harness/CARRYSTRIP/scope_audit.py" "$SUBJECT/evidence"`.
AST/source inventory found no float literals/calls; numeric `/` sites are Fraction ratios and all other `/` sites are Path joins. Thus the filed exact integer/Fraction arithmetic sentence survives. All five named internal controls have fail-loud assertions, and stdout logs are actually written. The same inventory confirms hardcoded checker PASS/return0 and the aggregator's non-JSON substring gate. Default exit 0; `--require-json-status-gate` exit 1. Captures `harness/CARRYSTRIP/out/scope_audit*.txt`.

Verdict-filing read: parent tip remained `c2693449b58b9efa2416ae4c698240e7d786e93f`; L308/L328/L379/L521/L577/L578 remained `proved|1`, L600/L601 remained `proved|0`; all eight statement pages remained byte-identical pin-to-live. Merge base remained `21a3ffc55c635152807a250fe426dfdf131ce3bf`; MERGE_HEAD absent; no merge commits; pin resolved. Subscriptions printed `[]`; inbox printed `0 unread (0 total)` and `[]`. `git status --short` listed changes only in this node's seed/home (REPORT, CARRYSTRIP harness, current plan); no `math/`, `wiki/`, or `helm/` path changed.

Report filing: six mandated CARRYSTRIP sections were inserted in order between FREEZONE and Batch ordering; Header and Independence now name the fourth subject, dependency reads, harness, fresh archive fact, and eight outbound finding UUIDs. Batch ordering records the failed FREEZONE edge and WELDLOT as open.

Additional evidence-clause finding: neither author checker asserts the exact lower bracket `2^79<3^50` needed for `(14/55)log2(3)>553/1375`; the primary prints the latter as a string and the independent checker substitutes `79/50`. `scope_audit.py --require-l328-lower-bracket` exited 1, while the disjoint oracle's direct power comparison passed. Priority-9 parent UUID: `45D217EC`. The Header/Independence radio inventory now carries eight CARRYSTRIP finding UUIDs.

Mechanical report pre-check: all six CARRYSTRIP headings occur exactly once in required order between FREEZONE and Batch ordering; all 16 canonical/named checklist labels occur in (b); the verdict word is spelled `refuted-as-stated`; no filing placeholder remains.

Delivered versus open

DELIVERED THIS PASS: CARRYSTRIP whole — frozen source and evidence read; author replay and both JSON/log outputs read; exact transport, anchor, headroom, strip, free-zone, L328, and circularity surfaces re-derived; computed-result and aggregator mutation battery executed; exact printed scope audited; structurally disjoint maximal-run block oracle executed with both saturation families; live dependencies and the batch-internal edge adjudicated; six report sections, Header/Independence additions, Batch ordering update, eight finding radios, and preserved runnable harness completed.

OPEN AFTER THIS PASS, in binding order: WELDLOT (both `weld_deficit_certificate` and `rooted_growth_certificate`). Only after WELDLOT discharges come the spares, in order: `sub_kappa_stratum_kill` terminating-tape quantifier audit; `collision_firing_boundary` M-plus/N lot; `undercut_clearance_dictionary` transcription lot; L614 surface re-check.

Rerun-variable key used above: `NODE_DIR=.fractal/main.collatz.g1.verify_reach_wave`; `SUBJECT=$NODE_DIR/tmp/execute/pin_carrystrip_124_3/math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction`; `H=$NODE_DIR/harness/CARRYSTRIP`; `PY=$NODE_DIR/tmp/venv/bin/python`. The harness README gives archive-fresh commands without relying on this key.
Gate run: `bash .fractal/main.collatz.g1.verify_reach_wave/scripts/test.sh` exited 0. Printed tail: `No issues found (430 notes).`, `No reference issues found.`, `lemmas.md is up to date.`, `steward gate battery: all green`, `TEST_EXIT=0`. The 430 wiki notes are advisory and this node edited no project wiki/corpus file. `bash .fractal/main.collatz.g1.verify_reach_wave/scripts/lint.sh` exited 0; it printed the standing memory-wiki advisory (`3 issues, 2 notes`), project wiki `No issues found.`, and `LINT_EXIT=0`.

Final delivered-versus-open: CARRYSTRIP is delivered to the plan's done-condition. WELDLOT remains next in binding order; all spares remain open after it, in the order already stated above.
