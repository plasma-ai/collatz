---
name: theory/models_computation/L5120_short_block_integer_rigidity/evidence
title: "Short-block classification evidence"
desc: "Claim-local entry point for the complete Boolean-rule exhaustion and shared exact control checks."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# Short-block classification evidence

[[theory/models_computation/L5120_short_block_integer_rigidity/_index|..]]

[[theory/models_computation/L5120_short_block_integer_rigidity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5120_short_block_integer_rigidity/evidence/main.py

This entry point runs the
[[research/models_computation/integer_geometry_transfers/evidence/_index|shared exact checker]],
whose helpers and embedded inputs remain in the repository. Its complete
width-two, width-three, and width-four truth-table exhaustion supplies
L5120's finite part. Width one follows by padding. The proof's itinerary
identities establish the global converse and explain the finite reduction.

Runtime is a few seconds. No saved output, external data, or network is
used; failure guards remain active under Python -O. The accompanying
control tests carry their own finite scope and are not independent review.
