---
name: theory/g2_divergence/L4892_zero_defect_growth_ladder/evidence
title: "Growth and original-prefix controls"
desc: "Exact finite feedback windows, unequal-prefix subtraction, complete ordinary histories and native controls."
tags: []
sources: []
created: 2026-10-28T11:40:00Z
updated: 2026-10-28T11:52:23Z
---

# Growth and original-prefix controls

[[theory/g2_divergence/L4892_zero_defect_growth_ladder/_index|..]]

[[theory/g2_divergence/L4892_zero_defect_growth_ladder/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4892_zero_defect_growth_ladder/evidence/main.py

Expected runtime is under a minute. The entry point uses tools.Checker.
All mathematical checks use integers or exact fractions, with explicit
failure exceptions active under -O. Descriptive floating-point fields
are omitted from the comparison with assets/controls.json. No output
files are written.

The helper replays4096 blocks of the retained L4887 controller, reading
its evidence/assets/controller.json and its arithmetic helper
evidence/util/carry.py relative to the claim folders. It reconstructs
the three average-slow windows, exact entry differences and original
boundary residuals, and finite-horizon last exits. These finite exits
are diagnostics only: the full-future selector is proved analytically,
and the check makes no claim about unseen later returns.

The same entry point follows the fixed ordinary27,23547,17023 pairs
until recurrence, checking complete original prefixes, the exact
v2(X-Y) parity-agreement length when X!=Y, and the even-step boundary
identity. It checks the fast formal periodic control, the native3x-1
cycle and the reversed quinary discount. All expected exact values are
compared after recomputation. The controller is a formal input, not an
ordinary infinite orbit; its full infinite scope belongs to L4887.

This is author evidence. It supplies no independent tier, no review of
the phase premise, and no computational proof of an infinite ordinary
selection theorem.
