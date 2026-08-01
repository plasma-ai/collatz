---
name: isolation
desc: Frozen-artifact and sealed-radio facts governing this verifier.
created: 2026-08-01T03:58:03Z
updated: 2026-08-01T03:58:03Z
---

# isolation

The docket judges commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157` of `main.collatz.g1`.
The verifier's merge-base with that parent remains the pin.  The parent may
advance outward without changing the judged bytes; no parent merge is admitted
into this worktree.

The project surface has no tracked edit or merge commit outside this node's
seed.  Claim bytes are extracted by path-scoped `git archive` into
`.fractal/main.collatz.g1.verify_mint_recycle/tmp/frozen`; no claim working tree
is read.  The pin and the named PDHORIZON kernel source both resolve.

The subscription table is empty.  The automatically wired parent `public` and
`outbox` subscriptions were removed before any feed consumption.  The inbox
remains sealed: the metadata-only filing check lists unread UUID `64CF39A3`
from the commissioning parent.  Its subject is not KILL/STOP, so its body has
not been opened.
