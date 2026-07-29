---
name: audits
desc: Audit ledger — one entry per iteration, verdict on the iteration central product.
tags: []
sources: []
created: 2026-07-29T18:30:58Z
updated: 2026-07-29T18:30:58Z
---

# audits

## claude-fable-5 — 2026-07-29T20:14:01Z — 14.3

**Central product:** the L428-repair and L580 sections of
`$NODE_DIR/REPORT.md` ((a)–(e) and verdicts, both `refuted-as-stated`), the
closing `## Batch ordering` section completing the five-row report, the
tracked harnesses `harness/L428_repair/` and `harness/L580/`, the findings
radioed to the commissioning parent (outbound UUIDs `877694FD`, `3B1FE6B6`),
and the priority-7 report-ready signal (outbound UUID `4F464D76`) with all
five verdicts in the subject.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts fresh:

- Contract check: the report now carries exactly the 33 mandated level-2
  headings in docket order, closing with `## Batch ordering`; both new (b)
  checklists file all sixteen items mapping 1:1 onto the frozen charter's
  sixteen bullets (counted fresh from `git show <pin>:wiki/nodes/verify.md`);
  verdict words spelled in full (fifteen `refuted-as-stated`, no
  abbreviation); no tier word anywhere (scan clean); Header and Independence
  complete, and all six outbound sends (five priority-8 findings, one
  priority-7 report-ready) exist in `fractal radio sent` with matching
  subjects, priorities, and UUIDs. Inbox 0 total at every listing;
  subscriptions empty; no merge commit on the branch.
- The L428-repair verdict's dispositive exhibit reproduces on my own routes,
  disjoint from both the author's and EXECUTE's code. Textual: `git show` at
  the pin (never the extraction) confirms the card's warning sentence
  ("…on any index set — is strictly weaker than H1 … both failures are
  machine-witnessed") and the ladder's own admission ("Both constructions
  refute **inferences** over schedules. Neither exhibits a `T`-orbit and
  neither claims one … What they establish is that over the structural
  laws…"), so the actual-orbit strictness overclaim stands on committed
  bytes. Arithmetic: my definition-direct schedule computation at
  `tmp/audit/audit_14_3_checks.py` (fresh run, output read) verified every
  quoted formula — r_i = 3(i−1)i/2, Q_i = max(0, 3−i), ΔS = 3−6i on schedule
  1 (52 trusted depth-0 pd exits past block 2), Q_i = 3i / 3i+1 on schedule
  2 with shallow anchors eventually non-pd and the leg-(E) 5a >= Q criterion
  consistent — and its gap-mutation control broke the formula (not
  decoration).
- The L580 verdict's dispositive exhibit reproduces on my own route:
  `git show <pin>` prints the card's source line promising "(frozen copy
  sha256 verified at import: see _proof.md)"; a fresh 64-hex grep over every
  file of the frozen L580 tree printed nothing; and `git ls-tree -r` at the
  pin shows the diophantine library carries Evertse 2014/2023 and
  Evertse–Schlickewei–Schmidt 2002 but no 1984 Compositio paper. The
  false-source-carriage finding stands on committed bytes.
- Report-killer hunt: (1) every claimed attack IS exhibited — both
  dispositive exhibits reproduced above; (2) no decoration — both harnesses
  re-ran fresh at their exact recorded commands (outputs read: L428 zero
  algebraic failures, twelve saturation skeletons, six named mutation
  failing inputs matching the report's list; L580 chain counts 139/187/284,
  610 projective tuples, twelve skeletons, six named mutation failing
  inputs, citation-carriage leg printing `promised_on_card=true`,
  `sha256_values_in_proof=[]`, `missing_promised_carrier=true` with its
  would-fail input named).
- (e) checks: my own tail-column parse of
  `git show main.collatz.g1:math/lemmas.md` matches the report's tables
  (outside load-bearing rows at numeric value 1; docket rows at 0; L428
  open); parent head `3ec9fe34b2b56ee0f835951dd44ffe1f04e273ed` matches
  EXECUTE's recorded read; the dual whole-row/fragment reading is filed for
  the batch-internal L577/L579 citations exactly as the commissioning terms
  require.
- Scope check against the 14.3 plan: deliverables landed whole; fences held
  (tracked modifications are REPORT.md and node memory only; untracked
  additions are the two harness directories and the plan file; no edit
  outside the node tree, no merge, no subscription, no inbox read).
- Named robustness note, non-blocking (no label is false): the L580
  harness's recorded rerun command points `--frozen-root` at the untracked
  scratch extraction `tmp/execute/frozen`, and its README does not itself
  restate the `git archive` recreation command (it is recorded in the
  report's Independence section and in RECORD.md). The command reproduced
  fresh at audit time; a future grader on a clean clone must compose the two
  recorded commands.

**Fingerprint (audited-state token, recorded after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
here: every 14.3 change lives under the node tree or the memory wiki, both
excluded, so the corpus claim-bearing surface is untouched, as the fences
require. Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## claude-fable-5 — 2026-07-29T19:23:28Z — 14.2

**Central product:** the harness-tracking repair (keeper harnesses relocated
to tracked `$NODE_DIR/harness/L577|L578|L579/`, REPORT.md paths rewritten)
plus the L578 and L579 sections of `$NODE_DIR/REPORT.md` ((a)–(e) and
verdicts), both `refuted-as-stated`, with findings radioed to the
commissioning parent (outbound UUIDs `D62BD85A`, `1A81D908`).

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts fresh:

- Contract check: the twenty level-2 headings are present, exact, and in
  docket order with nothing extra (no premature `## Batch ordering`); both
  (b) checklists file all sixteen items mapping 1:1 onto the frozen
  charter's eight canonical modes + eight named patterns (read verbatim from
  the frozen extraction); verdict words spelled in full; no tier word
  anywhere (scan clean); header and independence updated (three outbound
  UUIDs, zero inbox arrivals, subs `[]`, pin/extraction facts).
- The L578 verdict's load-bearing exhibit reproduces on a THIRD route: my
  definition-direct raw-orbit computation at
  `tmp/audit/audit_14_2_checks.py` (fresh run, output read) confirms seed 1
  yields a positive-clearance witness window with Q=1, tau=E=1, O=0, and
  finds 55,290 such O=0 windows among 55,465 positive-Q windows scanned.
  Frozen bytes confirm the textual ground: L134(iii) carries `k_S = a_S >=
  1`, L63(ii) files `E_p = 0 at k_p = 0` as a separate branch, and L578's
  card (line 52) and proof (line 81) write `log2 O` with no O >= 1 fence.
  The author-evidence caveats also confirm in frozen bytes: `or True` at
  `evidence/main.py` line 173 and the all-values (not odd-values) `>= 6`
  floor guard at line 169.
- The L579 verdict's exhibits verify exactly in my same fresh script:
  3^200 < 2^317 and 317^50 < 3^21·200^50 (hence alpha = log_3(log_2 3) <
  21/50; I additionally bracketed 2/5 < alpha via 2^19 < 3^12 and
  (19/12)^5 > 9), and D_0(G,1) = G/(L3−1) > (5/3)G > (21/50)G with the
  report's 250/63 ratio exact. Frozen bytes confirm the `~ 0.42` sentences
  on card lines 50 and 62 and proof line 105, and the proof's "with
  explicit `c`" (line 109) with no c displayed anywhere.
- Report-killer hunt: (1) every claimed attack IS exhibited — both
  refutation exhibits reproduced above, independent of author and EXECUTE
  code; (2) no decoration legs — all three keeper harnesses re-ran fresh at
  their exact recorded commands from their tracked paths (exit 0, PASS
  lines, twelve saturation skeletons), and every mutation leg printed a
  named failing input (L578: seeds 27/1/1/1915/1/27/27 across seven
  mutations plus the documented monotone rejection of 5tau→4tau; L579: six
  named failures on both carry signs; L577 keeper: named failures incl. the
  2^g−1 → 2^g+1 skeleton mutation at seed 2^32−1). The author's
  tautological leg is filed as a finding, not credited.
- Scope check against the 14.2 plan: deliverables 1–3 landed whole;
  fences held (no edits outside `$NODE_DIR`, no merge, no subscription, no
  inbox read, live reads limited to the parent-branch ledger and radio).
  L578's dual-reading dependency note is present as the plan required.

**Fingerprint (audited-state token, recorded after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash: every
14.2 change lives under the node tree or memory wiki, both excluded, so the
corpus claim-bearing surface is untouched, as the fences require. Exact
command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## claude-fable-5 — 2026-07-29T18:30:58Z — 14.1

**Central product:** the L577 sections of `$NODE_DIR/REPORT.md` (Header,
Independence, (a)–(e), Verdict) carrying the per-claim verdict
`refuted-as-stated`, with the preserved harness at `tmp/harness/L577/` and the
finding radioed to the commissioning parent (outbound UUID `51236B77`).

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
from artifacts fresh:

- Contract check, clause by clause: the eight mandated level-2 headings are
  present and exact, and nothing else sits at level 2; (a) restates with
  quantifiers exact; (b) files all sixteen checklist items (eight canonical
  modes + eight named patterns), each with an explicit verdict; (c) re-derives
  three weakest steps (I checked the 5a−2e score algebra and the F=R equality
  gap myself — correct); (d) exhibits the attack with commands and printed
  output rather than asserting it; (e) reads the live ledger only via
  `git show main.collatz.g1:math/lemmas.md` and classifies L527/L528 as
  identification targets with the two kernel lemmas read from frozen Lean
  bytes. Verdict word spelled in full. No tier asserted anywhere (scan clean).
- The verdict's load-bearing exhibit reproduces on a THIRD route: my own
  definition-direct suffix-max computation at
  `tmp/audit/tie_check_27.py` (fresh run, printed output read) confirms
  seed 27, anchor r=18 (x=175, d=4, e=22), r'=23 (d'=1, g=1): Q_r=1 equals the
  reset demand max(0,3d'−2g)=1 while simultaneously Q_{r'}=5=Q_r+2(d'+g) — the
  recursion holds, both branch descriptions hold, so the frozen proof sentence
  "so exactly one of two things happens" (`_proof.md`, confirmed verbatim in
  committed bytes at the pin) is false on a certified instance; the card's own
  leg (C) heading advertises the exclusivity ("CARRY/RESET DICHOTOMY"), and
  the checklist's consequence-sentences-are-claim-surfaces rule makes that
  clause independently refutable. The refuted-as-stated label is correctly
  scoped: the verdict paragraph states that the recursion, (A)/(B)/(D), and
  the load-bearing leg (E) equivalence survived.
- Report-killer hunt: (1) the claimed attack IS exhibited — reproduced by me
  above and present as the harness's `carry_reset_tie` witness; (2) the
  harness is not decoration — fresh re-run at its exact recorded command
  printed the twelve saturation skeletons (N=32,64,128,256), mutation
  controls with concrete wrong values (e.g. seed 2^32−1 under the
  2^g−1 → 2^g+1 mutation), and named boundary witnesses; its PASS line covers
  the inclusive identities, not the refuted exclusivity prose, matching the
  record's own caveat.
- The author-evidence explanation checks: frozen `evidence/main.py`'s C2 leg
  guards the carry equality by `if q > max(0, 3*dp - 2*g)` (strict), so it
  never tests exclusivity — the report's account of why the author's fourteen
  PASS lines missed the defect is accurate, and the fresh author re-run counts
  match the committed JSON.
- Tracked corpus surface untouched: `git diff HEAD` empty; the only
  untracked path is this node's own seed tree. Inbox 0 total at every listing;
  subscriptions empty; the one outbound send is the sanctioned priority-8
  finding.

No label correction required in tracked files (none were touched). The next
PLAN proceeds to docket row 2 (L578); note for the batch: L578/L580/L428-repair
cite L577 batch-internally, and L577's verdict here is refuted-as-stated on the
leg (C) exclusivity clause only — the (e) ordering rule will need the surviving
legs stated precisely when later rows cite them.

**Fingerprint (recorded after all writes, command as run):**

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_clearance_chain/.fractal/main.collatz.g1.verify_clearance_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
correct here: the tracked project diff is empty and no untracked project file
exists outside the excluded node tree, i.e. the corpus surface is untouched).

***
