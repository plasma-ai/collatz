---
name: theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence
title: "Ordinary rebuilding witness evidence"
desc: "A frozen original and its full parity word, exact entry endpoints and prefix multipliers, connector replay, original and inverse floors, and certified positive periodic tails."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:30Z
---

# Ordinary rebuilding witness evidence

[[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/_index|..]]

[[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/main.py`.
Full and quick modes have the same finite coverage and take a few seconds
or less. `tools.Checker` and explicit failures make a failed obligation
return nonzero also under optimized Python. Arithmetic is exact.

The required input `assets/witness.json` holds the single ordinary
original, the whole 96-letter output word, four exact entry rows with
X,Y,P,Q and source residues, and the three output and input connectors.
The connectors were found by a finite search in 0<=a<=2. Their search
queues and success reports are not inputs. The utility replays each
connector and then the one fixed original, comparing all four rows to
actual iteration. It checks every displayed parity, original floor and
lag, rather than only the endpoints. The consecutive-odd inverse floor
is checked at original times 0 through 97.

The second input is the explicit integer 5535. The program checks its
entry and complete preceding lag, both floors through the companion run,
and the original binary-lift recurrence with r,X,Y,P,Q retained.
All source digits beyond bit 12 are checked to be zero. The deep entry
therefore belongs to that actual source after its source residue is fixed.

Both ordinary pairs are followed to a repeated full triple with the
usual positive two-cycle in both coordinates. The large witness has
741 transient states and period two. Its maximum complete normalized
price is recomputed, not read from a cached success. Cap exhaustion fails.

The implementation reuses only elementary constructors, pair transitions
and the finite iterator from
`wiki/theory/g2_divergence/L4874_half_source_normalized_price/evidence/util/checks.py`.
It does not assume the open all-source price. No independent verification,
full inverse-tree minimality, divergent realization or infinite rebuilding
sequence is claimed.
