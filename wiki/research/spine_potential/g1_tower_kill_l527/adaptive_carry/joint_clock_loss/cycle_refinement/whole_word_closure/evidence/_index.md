---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence
desc: Replay of 291 integer cycles, rational counterexamples, exact closure minima and finite strict-run censuses.
tags: []
sources: []
created: 2026-10-28T02:12:43Z
updated: 2026-10-28T02:19:11Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/produce_model.py|produce_model.py]]: ...

***

Run the full entry point from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/main.py

It exits nonzero on any failed check and prints ALL CHECKS PASS only when
all declared coverage passes. It also runs under Python optimization:

    uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/main.py

No required check uses a removable Python assertion. A full run under a
4 GiB ceiling took about 12 seconds; runtime depends on the machine.
The four finite run censuses dominate its linear work. All arithmetic is CPU-only.
The --quick flag omits only the four strict-run censuses through 10,000,000
and prints that reduced scope explicitly.

## Inputs and checks

Each integer-cycle asset stores the exact ordered triples of odd exponent,
binary exponent and toll. Large integers use decimal strings. Banks are
uniquely reconstructed from signed full-cycle closure, then every edge,
positive bank, exponent floor, natural unit and return is checked.
Mean intervals use rational logarithm enclosures: truncate large arguments
to 129 leading bits, bracket the discarded tail, then apply the repository
integer atanh-series enclosure to the endpoints.

| asset | cycle records | additional checked property |
|---|---:|---|
| assets/attack_cycles.json | 66 | five complete fixed-word boundary minima and 61 targeted witnesses |
| assets/word_splices.json | 27 | complete bank minimization at the selected boundary exponents |
| assets/free_closures.json | 29 | minimum positive unit closing toll, with no anchor-bank restriction |
| assets/radix_branches.json | 48 | paid and fully bounded outputs; original radix comparison periods |
| assets/radix_controls.json | 16 | the same distinctions for negative three and natural five |
| assets/two_toll_minima.json | 24 | complete two-toll minima at fixed other data |
| assets/spread_minima.json | 60 | complete separated-pair minima and their stated finite product inequality |
| assets/cluster_minima.json | 21 | twelve one-toll and nine two-toll minima; exact clustered product inequality |

The 291 records may represent coincident cycles; the count is coverage of
saved inputs, not a claim of distinct cycles. All 93 stated two-toll minima
are recomputed by complete modular rectangle search. Its cap reports a
failure rather than accepting an incomplete minimum. Separately, 295 small
modular minima are compared with direct enumeration and 1000 rectangle
counts are checked.

The nine inputs in assets/rational_inputs.json reconstruct the rational
families and check every bank, local unit, edge, real lower bound and
nonintegrality in those finite cases. The false real-constraint collapse
is checked literally. Five interior words are checked against their exact
fixed-point coordinates at six repetition counts.

The 29 inputs in assets/constant_products.json recompute complete
fixed-exponent product minima, including the two explicit stationary-rule
counterexamples. The four inputs in assets/constant_runs.json recompute
strict legal and profitable run maxima and their attaining paths through
starting bank 10,000,000. The gap-one exception to the clustered theorem
is replayed at period 200.

## Dependency and scope

The util modules are local support, not additional evidence entry points.
They use the declared repository Checker, evidence_parser and exact log
enclosure, and the existing cycle_refinement/evidence/util/arithmetic.py
for two-boundary optimization and the original radix construction.
No input comes from a temporary directory, revision identifier or external
service. The ancillary produce_model.py only prints heuristic estimates;
it is not part of the exact verifier and carries no proof conclusion.

The evidence certifies the saved witnesses and the declared fixed-data
minima. It does not reproduce floating beam selection or certify global
optimality over exponent menus, word shapes, periods or banks in an
unfixed family. It is not an independent mathematical review and gives
neither a uniform supplier bound nor an unbounded integer family.
