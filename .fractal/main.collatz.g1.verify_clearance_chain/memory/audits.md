---
name: audits
desc: Audit ledger — one entry per iteration, verdict on the iteration central product.
tags: []
sources: []
created: 2026-07-29T18:30:58Z
updated: 2026-07-29T18:30:58Z
---

# audits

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
