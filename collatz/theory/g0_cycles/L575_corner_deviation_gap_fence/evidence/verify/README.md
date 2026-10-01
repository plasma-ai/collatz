---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/README
title: L575 independent verification harness
desc: Rerun instructions for the independent L575 verifier -- the harness audits a frozen commit, imports no author module in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-strength attack, and re-runs the frozen author evidence from committed bytes.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-09-05T00:54:50Z
---

# L575 independent verification harness

***

This harness audits the repaired L575 statement frozen at commit
`cc80536bce517002b68f5ef7319a0ccdbaa940da`.

Run from the repository root:

```sh
python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py
python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py --controls
```

Both commands use only the Python standard library. The mathematical legs use
exact integer arithmetic, never floating point. They independently simulate the
odd Syracuse map, enumerate cell translations, and recompute the corner floors;
they do not import or invoke either author utility. The author-evidence leg is
deliberately separate: it extracts the claim tree from the pinned Git object and
runs its entry point solely to check reproducibility.

Control mode runs the real checks and then supplies a distinct corrupt input to
every leg. Each expected rejection prints `CONTROL FLIPPED`; the command exits
zero only if every real check passes and every control is observed to fail. The
initially proposed `X* + 1` corner-cap mutation is also evaluated and reported
as decorative: it changes none of the relevant integer floors. The actual
corner-cap control uses `floor(X*/2)`, which changes all four recomputed cap
signatures.

The separate strongest-attack leg reproduces the frozen statement-strength
failure:

```sh
python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/statement_strength_attack.py
python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/statement_strength_attack.py --controls
```

Here exit zero means that the refutation was reproduced: the pinned utility
documentation says Theorem G “needs” (s_2\\ge150), while exact integer
arithmetic over the certified bracket gives the exact threshold (139). Control
mode corrects that sentence in an in-memory fixture and confirms that the attack
then stops firing.

The author-rerun leg expects exactly 27 PASS rows at its frozen revision.
The separate `corner_rescope/` harness audits revision
`42d65f4366d45736499f7c469a453643ab532b87`, which includes the planted 4c
regression and therefore has 28 PASS rows. These are distinct audited inputs.
