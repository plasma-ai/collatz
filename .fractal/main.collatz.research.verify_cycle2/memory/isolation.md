# Isolation record

First-iteration (110.1) PREPARE isolation facts, each read from command
output:

- Merge-base `HEAD` vs `main.collatz.research` (first recording, iteration
  110.1): `481aa091a36a0ab7c77f9bca3de595b024b3ff88` — equals the seed pin.
  Every later iteration compares against this literal hash.
- Worktree committed-clean: `git status` → "nothing to commit, working tree
  clean"; no `.git/MERGE_HEAD`; `git log --merges main.collatz.research..HEAD`
  printed nothing.
- Seed pin resolves: `git cat-file -e 481aa091a36a0ab7c77f9bca3de595b024b3ff88`
  exit 0.
- Seed integrity: `grep -rn '{{' <steps/>` printed nothing (exit 1).
- Subscription table EMPTY: `fractal radio subs` printed header row only —
  nothing auto-wired, nothing to unsubscribe.
- Inbox at PREPARE 110.1: `fractal radio messages` → 0 unread, 0 total — no
  arrival UUIDs to log yet. Seal kept: nothing opened, nothing replied.
