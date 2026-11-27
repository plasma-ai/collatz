---
name: theory/g0_cycles/L2285_ordered_balanced_return_paths
desc: "An exact family of guarded integer returns preserves five incoming steps, both endpoint orders and total balance, but has 31361 unequal joins."
tags: []
sources: []
id: L2285
statement: "There is a primitive nonintegral rational 3x+1 odd cycle with K=79335, E=125743 and exactly 32927 hole visits at H=32, together with one ordinary integer first-return path for each visit, such that every path follows the candidate's complete return word, has its five prescribed incoming odd steps, and shares every incoming and outgoing dyadic binade and hole guard. The integer sources and targets separately have the corresponding rational orders, with minimum successive gaps 46656 and 52488, and their sums are equal. Nevertheless 31361 of the cyclic target-to-next-source joins are unequal. Thus these fixed-depth guards, both orders and aggregate balance do not imply endpointwise gluing."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:17:12Z
---

# theory/g0_cycles/L2285_ordered_balanced_return_paths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/_proof|_proof]]: A mechanical P/R word, nearest guarded representatives and three exact shifts produce a balanced family with unequal joins.

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/_index|evidence/]]: Complete exact reconstruction of the compact ordered and balanced integer-path countercontrol, including every five-step predecessor and unequal join.

***

The [_proof.md](_proof.md) gives a compact mechanical word and a
deterministic integer selection rule. `evidence/main.py` reconstructs
the rational orbit and checks every integer path, predecessor, guard,
order and join using exact arithmetic. This is an author-recorded
finite construction, with no independent verification claimed.

The statement concerns a cyclically indexed family of actual integer
paths. It does not give an orbit of one integer. The unequal joins are
precisely the missing condition. The construction does not pass every
long-context test and does not refute an exclusion using depth growing
with height or period.

[[theory/g0_cycles/L2284_guarded_boundary_gluing/_index|L2284]]
explains how sufficient-depth compatibility would force exact gluing.
The present witness refutes the proposed shallow substitute for that
condition. Its role in the whole-target sketch is described in
[[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|the absolute-context analysis]].

## How to verify

From the repository root, run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/main.py`.
The check uses the standard library and `tools.Checker`, with exact
integers and small rational guard endpoints. It retains one common
denominator for the large rational orbit. Allow a few minutes and
about 2 GiB of memory. It reads no external data and writes no files.
The explicit arithmetic recipe is the input; a cached output is not
evidence. All obligations remain active under optimization.

## Roadmap

The finite countercontrol is complete. It leaves strict exclusion for
one closed integer orbit, and all sufficient-depth tests, unresolved.
