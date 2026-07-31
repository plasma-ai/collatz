---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with reason, and the
  audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-31T06:21:12Z
updated: 2026-07-31T06:21:12Z
---

# audits

## 79.1

Model: Claude Fable 5 (claude-fable-5), REVIEW step 7, iteration 1.
Timestamp: Fri Jul 31 06:20:45 UTC 2026

**Central claim audited**: the degenerate-tree lemma (audit item 2, the
docket's central product) with its repaired coefficient bound — for the
route's 5-monomial equation (E) under uniform bounds y ≤ B, |s| ≤ S,
every s = 0 or ESS-degenerate solution lies in the explicit prefix
K ≤ g(B,S) = max{7, 2G(max{B,S})}; beyond it the normalized equation is
a nondegenerate 4-variable unit equation in one fixed rank-6 subgroup of
(Q*)^4, so L611's A(4,6) = exp(24^12·7) applies, giving ≤ 8BS·A(4,6)
nondegenerate events; with the companion conductor-growth candidate,
S = B(1+2^c) repairs the route's false |s| ≤ B+2^c bound.

**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
Reason: (i) I independently re-derived the load-bearing steps from (E)
before filing — the 5 = 2+3 exhaustiveness split (pairs are the whole
tree), the M1+M3 pair-alone-realizable-everywhere closure through its
complementary triple (D | y via gcd(D,3) = 1), the M2+M4 exponent bound
via q = ⌈K/2⌉, the (3) prefix derivation from L328 with the
min{u/2, 1/2} branch and the valid 133/10→143/10 weakening, the rank-6
pivot structure, the injection by 2/3-valuations, the 8BS coefficient
census, and G's finiteness pivot (holds at K = 13, fails at K = 12) —
all correct; (ii) fresh re-run of the staged repaired leg
(promote/evidence/degenerate_tree/main.py, output to tmp/review/)
printed the claim line exactly: 10/10 branches certified, rank = 6,
A(4,6) = exp(24^12·7), 44 full-spine pairs with exact tenth-power bound
(3), 323 exact grid events at S = B(1+2^c), 13 degenerate, exit 0;
(iii) my own from-scratch script reproduced the V1 counterexample
(D′ = 5, D = 13, y = 1, s = −7, in-window, (E) = 0 exactly, old bound
violated, repaired bound holds) and the exponent 24^12·7 =
255642432052396032. Three independent passes (ATTACK, CONVERGE's blind
re-derivation of all ten closures, RESOLVE's 38/38 fact battery) agree
with mine everywhere.

Records intake: all three records stamped 79.1; CONVERGENCE.md model
stamp claude-opus-5 matches the 04-CONVERGE.md pin; RESOLUTION.md model
stamp claude-fable-5 matches the 05-RESOLVE.md pin. One record
incompleteness (not a failure): RESOLUTION.md's appended
aggregator-end-to-end verdict section is empty — the background run was
still in flight at record close and its log holds only the baseline
leg's output. Covered here: REVIEW re-ran the aggregator end-to-end
from the tracked home as the filing gate (see fingerprint addendum).

**Fingerprint addendum** (landed at the COMMIT seat of the same
iteration and thread: the REVIEW session ended while its background
aggregator run was in flight, orphaning both tasks before the token
could land; the aggregator was re-run end-to-end from the tracked home
at COMMIT — `ESS WINDOW AGGREGATOR PASS`, exit 0, all seven legs'
claim lines printed, crosscheck digest 8ab253d3… reproduced — with
`--output-dir` pointed at node scratch, so the claim-bearing surface
is byte-identical to the state this entry's verdict audited; verified
by `git status` file-set comparison before hashing). Command run, from
the worktree root, exactly:

```bash
NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ess_window/.fractal/main.collatz.g2p.ess_window" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ess_window/.fractal/main.collatz.g2p.ess_window/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ess_window/.fractal/main.collatz.g2p.ess_window/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `aedba9fc2a0ac6aba7af766d19d138cbd0fb4aad`
