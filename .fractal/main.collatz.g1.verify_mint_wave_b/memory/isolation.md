---
name: isolation
desc: Current isolation baseline and blind-verification boundary facts.
tags: []
sources: []
created: 2026-07-30T03:44:55Z
updated: 2026-07-30T03:44:55Z
---

# isolation

The immutable merge-base reference is
`70354aa19b6aa4987e52373e1a79f5f6dce4df49`, obtained from
`git merge-base HEAD main.collatz.g1`. The verifier branch began at that hash,
which is also the frozen artifact pin. Parent movement is harmless only while
this literal merge-base remains unchanged and no parent byte enters the branch.

The claim-bearing project surface remains the pinned surface. Before the
node-scope baseline commit, `git status --porcelain` names only
`.fractal/main.collatz.g1.verify_mint_wave_b/`; no tracked claim byte differs
from HEAD. `MERGE_HEAD` is absent, an exact conflict-marker scan prints nothing,
and `git log --merges main.collatz.g1..HEAD` prints nothing.

The pin resolves as a commit. A full `git archive` extraction from it contains
7,172 tar entries and 4,494 regular files; its SHA-256 is
`07792a07d490397282b03c4509ab1272eb6861986453d226c50adbc36123069c`.
The earlier scratch count of 4,495 included the extraction-local `.pin`
marker, which is not a tar member. All claim, proof, and author-evidence reads
come from that extraction.

The subscription table is empty. The sealed inbox contains unread UUID
`8CCBCD98`, a commissioning message rather than KILL/STOP; its body remains
unopened. The seed-integrity brace grep prints nothing.

***
