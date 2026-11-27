---
name: theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/evidence
title: "Complete cycle-prefix and final-wait exclusion at two packet sources: evidence"
desc: "Exact arithmetic and reproducible witnesses for the stated mathematical scope."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# Complete cycle-prefix and final-wait exclusion at two packet sources: evidence

[[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/_index|..]]

[[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/evidence/main.py|main.py]]: ...

***

`main.py` reconstructs both entire negative prefix closures and
every unrestricted final-wait lift, checks the stated counts and no-payer
outcomes, and fails if either defensive limit is reached. It also
reconstructs the positive fixture, compares its three normalized words
with `assets/positive_words.json`, and replays their divisibility,
canonical normalization, original price and full physical affine identity.
All four complete control cycles are checked separately.

The exact algorithms live in `util/languages.py` in the declared
numerical-completion evidence home; they use ordinary integer modular
arithmetic, never materialize 2^N, and read no cached negative results.
Expected runtime is under a minute and memory below 2 GiB. Run from
the repository root as on the claim card. The two-wait bounded-first-delay
experiment is a separate research diagnostic, not this claim.
