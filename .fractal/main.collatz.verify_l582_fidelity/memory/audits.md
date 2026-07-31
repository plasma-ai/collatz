---
name: audits
desc: The attached AUDIT seat's per-iteration verdicts on the central product.
tags: []
sources: []
created: 2026-07-31T08:21:21Z
updated: 2026-07-31T08:21:21Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T08:21:21Z — 94.1

**Central product:** `REPORT.md` at the node directory root — the
whole-statement fidelity audit of L582's kernel statement, verdict
`fidelity-confirmed`, with carrier `harness/audit_l582.py` and pointer
`RECORD.md`.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, concretely: (1) the report meets the verify.md contract whole —
header block with vehicle/freeze/rooted read surface, (a) restatement with
explicit quantifiers, (b) all eight canonical modes and all eight named
patterns filed item by item with not-applicable as a verdict, (c) three
weakest steps re-derived, (d) strongest attack exhibited with exact
integers, (e) live-ledger dependency check, Independence with the four
isolation facts as command output; verdict words spelled in full per point
and overall. (2) The load-bearing evidence reproduces fresh: I re-ran
`python3 .fractal/main.collatz.verify_l582_fidelity/harness/audit_l582.py
--root . --pin 5b452fa9fb5e61463189df82519fdd0ab2ec0603` in my own scratch
(`tmp/audit/harness_rerun.txt`) — output is byte-identical to the report's
quoted block and to EXECUTE's preserved artifact, `OVERALL=PASS` with
identical exact counts (1077 words, 3231 exponents, 9468 positions, 6849 pd
cases, largest E = 32814). (3) I independently verified the byte-level
claims against pinned bytes: `Statement.lean` carries the `1 ≤ wordK u`
guard in partI, both E-fences in partIII AND partIV, the exact tail values,
both certificate implications, and the terminal-one inequality;
`def statement` sits at the cited line 95; the manifest entry matches the
commissioning deck's sha256/pretty/module/depends/axioms via my own JSON
extractor; the L260 `wordC`/`RealizesWord`/`TInt`/`collatzT` quotes match;
the pinned L582 ledger row's four clauses correspond clause-for-clause.
(4) The two report-killers came up empty: the strongest attack is a real
counterexample (u=10, E=2: displayed D₁(0)=0, first tail term D₁(1)=1>0,
hand-recomputed exact) and every harness leg is red-capable — negative
controls (all-zero word gcd=3, base 4 mod 9 order 3) and six source-mutation
legs that I read in the harness code and confirmed actually delete tokens
and detect the deletion. (5) Live ledger at audit time (parent head
`fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3`, same as the report's (e) read):
L582 g2_divergence/proved/tier 1, L260 wall/proved/tier 2, L315
spine_potential/proved/tier 2, zero stale marks — matches the report.
`RECORD.md` points at the verdict section and carrier with the exact rerun
command. Subscriptions empty, inbox 0/0, merge-base unmoved at the pin.

SURVIVED means not refuted by this pass, never "verified"; tier moves stay
the ledger's on the commissioner's grade.

Audited-state token (recorded beside the exact command text, run after all
writes):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l582_fidelity/.fractal/main.collatz.verify_l582_fidelity/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l582_fidelity/.fractal/main.collatz.verify_l582_fidelity/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
the corpus surface outside memory and the node tree carries no tracked diff
and no untracked file, exactly the no-corpus-write fence; `NODE_DIR` was set
to this node's directory when the command ran, so `${NODE_DIR%/*}` excluded
the `.fractal` parent).

***
