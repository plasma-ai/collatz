---
name: research/g0_cycles/higher_support_literal_descent/source_completion/evidence
desc: "Optimization-safe replay of cyclic source seeds, complete literal targets, finite bounds, exact controls and declared populations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:12:25Z
---

# research/g0_cycles/higher_support_literal_descent/source_completion/evidence

[[research/g0_cycles/higher_support_literal_descent/source_completion/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py` from the repository root. The full deterministic check uses exact integers and rational arithmetic, plus the installed SymPy dependency for positive-window elimination. It runs in minutes, writes no files, and returns a nonzero status if any obligation fails. The shared Checker prints every group result. Universal claims have separate written proofs; executable author checks do not award independent standing.

Exact inputs are `assets/populations.json` (781 declared reduced source words and 107 offset source/forcing pairs), `assets/windows.json` (the two target/carry certificates), and the explicit source/control and target lists in `util/completion_common.py` and `util/completion_checks.py`. The existing `source_lattices/evidence/assets/lifts.json` supplies the eight-phase certificate named `eight_coefficient_local_span13`. These are mathematical input witnesses, not cached success reports. The bounded offset censuses and ordinary anchor paths are recomputed from their complete ranges; no trajectory cache is required.

The helpers in the existing `source_refinement/evidence/util/` supply exact native grids, root bounds and actual-prefix decoding. The window check reuses the existing `source_lattices/evidence/util/` literal transport verifier. All imports resolve from tree paths. New helpers retain explicit checks under `python -O` and classify each accepted or rejected primitive return against its original source rank.

The entry point checks the three-phase full-count conductor cancellation, the eight-phase repair, incident-edge obstruction and ordinary prefix, the complete 31/59 cycle censuses, every unit anchor through J17, positive endpoint and rank-envelope controls, all declared three/four-support root graphs, both correlated window certificates, reduced-cell availability, minimum-complement tests, twenty matched-native random trials and 5819 bounded root-only component tests. The latter tests leave their universal terminal-component claim open. No finite population is promoted to an ordinary-source nonemptiness theorem.
