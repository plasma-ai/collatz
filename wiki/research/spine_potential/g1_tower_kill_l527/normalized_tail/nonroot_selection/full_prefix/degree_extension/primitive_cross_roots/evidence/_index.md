---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/evidence
desc: Exact retained Padé coefficient pairs verify four primitive Newton certificates with full prefixes and both controls, independently of their lattice search.
created: 2026-10-28T22:45:07Z
updated: 2026-10-28T22:45:07Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/evidence/produce.py|produce.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/evidence/main.py`
from the repository root. The default checks all four cases,
T=255 with extra degrees2,15 and T=1023 with extra degrees2,31.
It normally takes less than a minute and uses exact Python integers
and rationals. Explicit Checker failures remain active under
Python -O. There is no reduced quick domain.

The retained `assets/pairs.json` contains the integer coefficients
of the two displayed pairs in each case. The verifier reconstructs
the finite fields and entire prior source; checks every contact
coefficient, complete polynomial gcd and cross coefficient;
and independently compares block composition with shortcut-step
composition. It removes every specialized coefficient gcd and
checks the exact value valuation, the strict bound on the unseen
tail and integer enclosures for the reported margins. The same
root and contact checks run for a=3,eta=-1 and a=5,eta=1. No
cached success is consumed.

The pairs were obtained from the full integer kernel using HNF
with its unimodular transformation, followed by LLL at delta=3/4.
The optional `produce.py --output <working-path>` reproduces
that deterministic discovery and writes proposed inputs only to
the named working path. It requires python-flint and normally
takes about three minutes. `main.py --input <working-path>`
checks a proposal before it is retained. Acceptance depends on
the exact witness properties, not on reproducing an LLL basis or
claiming those vectors minimize any height.

The owner page explains the logical scope: these are finite
certificates for a formal source, with no all-order size bound,
integer realization or conclusion about L527.
