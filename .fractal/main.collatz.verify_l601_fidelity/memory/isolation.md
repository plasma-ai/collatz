---
name: isolation
desc: PREPARE isolation record — the four blind checks, recorded hashes, and the parked seed-pin defect.
created: 2026-07-31T04:55:59Z
updated: 2026-07-31T04:55:59Z
---

# isolation

The blind's four checks, read from command output (feed the report's
Independence section verbatim from here):

1. **Committed-clean / no merge.** `git status`: clean except the untracked
   `.fractal/main.collatz.verify_l601_fidelity/` (this node's own directory).
   No `MERGE_HEAD`. `git log --merges main.collatz..HEAD` prints nothing.
2. **Merge-base (recorded on first iteration; later iterations compare
   literal hashes):**
   `git merge-base HEAD main.collatz` = `e6870cdc2986eeecde8f1314de3e7c2674313b85`
   (= HEAD at recording time).
3. **Seed pin and archive.**
   `git cat-file -e
   e6870cdc2986eeecde8f1314de3e7c2674313b85^{commit}` succeeds.
   `git archive` from that pin extracted the card, `Statement.lean`,
   `Fidelity.lean`, and `Manifest.json`; separate path-exact archives extracted
   the cited L527 statement and card. No working-tree mathematical surface was
   read as the artifact.
4. **Subscriptions.** `fractal radio subs --json` prints `[]`.

## Later-iteration re-checks

Each PREPARE re-runs all four checks and compares the merge-base literally.
Latest re-check (85.2): all four green; merge-base unchanged at
`e6870cdc2986eeecde8f1314de3e7c2674313b85`; worktree committed-clean with no
merge commits; both pins resolve; subscriptions `[]`; no new inbox arrivals.

## Pin resolution

Commissioning-parent directive `C076897E` identifies the PREPARE template's
`363fde28...` literal as a stale seed defect and confirms
`e6870cdc2986eeecde8f1314de3e7c2674313b85` as the authoritative commission
freeze. The directive explicitly preserves the blind and contains no verdict
expectation or mathematical artifact content. The report records the UUID and
resolution.
