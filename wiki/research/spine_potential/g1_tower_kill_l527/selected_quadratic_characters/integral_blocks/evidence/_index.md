---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence
title: Integral-block evidence
desc: Exact replay of integral lifts, selected cap prices, positive cone paths, finite tail-cone infeasibility and dual controls.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T12:21:46Z
---

# Integral-block evidence

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/main.py
```

The default and `--quick` modes check the same finite domain. The computation
uses Python exact integers and rational arithmetic with python-flint HNF,
determinants and LLL on one thread, plus z3-solver integer linear arithmetic. Allow about fifteen minutes on one core for the complete replay. Every obligation uses
the shared Checker and remains active under `python -O`.

The evidence supports the finite clauses and controls in L12573-L12577 and the
finite constructions accompanying open L12578 and the controls of L12579. Their infinite deductions have
written proofs. No finite ordinary realizer is substituted for a fixed
infinite H1 orbit, and no LLL output is called a selected minimum.

`assets/cap_blocks.json` holds the complete selected representatives, exact
norms and integer source ideals for the m3 control and all seven C28 cap
lattices. The checker reconstructs each full integral lattice and source
image, then checks every retained witness and the rigorous ratio brackets.
`assets/prefix_square_paths.json` holds all 42 representatives in the three
complete cap paths at m=5,14,26. Their one ordinary 295-bit source is rebuilt
from the explicit literal word; contact, every cap, all coefficients and the
original cleared value are checked. The same source is kept across all cuts.
These are accepted exact inputs from finite integer-lattice construction,
not cached success summaries; replay needs no LLL search for these paths.

`assets/update_controls.json` retains the three C28 input records from
`wiki/theory/g1_tower/L12571_saturated_update_certificates/evidence/assets/updates.json`.
Their cheap forms, captured jets, full extra-contact repair and actual head
lifts are replayed directly. The full image ideals are recomputed, so no
success label is consumed. The source m56 prefix includes an eventual-cycle
suffix; no divergent asymptotic mass bound is inferred from it.

The remaining inputs are explicit integer families or deterministic word
generators in `util/`. They check the exact minimum-350 witness and its
complete-fiber parameterization; unbounded unrestricted local distortion;
the exact pd-window identity and literal alignment controls; the sparse
nonliteral C=3 control; and complete zero source images on the native,
signed and quinary roots. Random finite consistency screens have fixed seeds
and never replace the infinite arguments. Disposable reports go only into
ignored `output/`. All inputs resolve relative to this owner.


`assets/positive_cone_paths.json` contains all 42 fixed-axis cone forms for the three complete cap paths and one native C28,m56 form. Every coefficient, cap, contact, point sign, full norm and original source integer is replayed. The three P10 endpoint allowances are recomputed; these cuts belong to the formal H1 extension, not an asserted infinite H1 continuation of the finite realizer.

`assets/tail_cone_lifts.json` holds three full tail-cone representatives, and `assets/tail_cone_witness.json` holds a feasible m14 form below norm 64. The evaluated image prices and original coefficient norms are checked separately. The retained SMT problem in `assets/tail_cone_allowance.smt2` is reconstructed from the entire saturated m14 contact lattice and its formulas compared exactly before solving. Its UNSAT result uses Z3 at author computational standing, with no independently checked proof object. A timeout or unknown result fails; no success is inferred from an exhausted limit. The unsettled norm-32 search supplies no premise.

The exact dual leg recomputes Gram inverses and unimodular dual candidates for starts 27 and 837799 at m12,20,28. Strictly shorter explicit vectors disprove finite shortest-dual identifications; equality with a shortest reduced-basis candidate never asserts global shortestness. The analytic determinant and nested-realizer arguments are written in the owning geometry note and are not inferred from these finite tests.


The complete-fiber leg also supports the finite clauses and constructions of
L12580-L12585. `util/fiber_families.py` defines the exact long-window,
critical-clock, fixed-seed and two-point inputs. `util/fiber_retention.py`
checks them and all assets named `fiber_*.json`. The rounding assets retain
the complete original arrays, a balanced integer lift, the entire integer
zero kernel, a common rational denominator and the fractional correction
numerators. Exact Smith factors prove ambient saturation; the full native
image rank proves the kernel is complete. Exact coordinate second moments
and integer square-root ceilings reproduce the full-price certificates.
The discovery searches, floating screening and lattice reductions are not
needed to replay these certificates.

`fiber_transfer_windows.json` retains complete old-cap kernel bases and
original endpoint forms. Exact Gram pivots give all-nonzero lower bounds;
empty modules remain infinite. `fiber_critical_clock.json` retains full
quadratic witnesses and primitive square-family forms. The linear square
module is reconstructed as a saturated one-dimensional integer kernel.
`fiber_two_point_pairs.json` retains two captured quadratic pairs and their
exact price and resultant data. `fiber_image_indices.json` specifies all
eight complete finite HNF/Smith image tests. Other exact families, including
the C4099 exhaustive price box and positive-source kernel identity, are
reconstructed from their displayed mathematical parameters.

These are author-generated exact mathematical inputs, verified by the
checker independently of their discovery output. Infinite H1, bounded-mass
and nonrationality claims rely on the written proofs, not on finite future
maxima. The full fixed-source supplier remains open.

The checker requires the exact stated case lists and pair dimensions.
Missing, duplicated, reordered or substituted cases fail the replay rather
than silently reducing its mathematical coverage.


## Source plateaux, full corrections and clearance

`util/clearance_retention.py` supports L12586-L12593 at author standing.
It reconstructs eleven complete ordinary source lattices, checks every basis
vector's plateau and original integer, and certifies the infinite valuation
tail cutoff. The CW/CT rules are computed directly; modular full column rank
checks complete old-cap absence on the stated initial windows. Their infinite
claims follow from the written degree and clock arguments.

`clearance_words.json` holds the exact finite binary arrays and designated
starts for the dense, sparse, seed2 and thin-clearance controls. These arrays
define the finite inputs; no private random state or scratch module is needed.
The thin word is also reconstructed from its exact rule and checked against
its input. The first six integer feasibility cases bridge the all-index
inequalities in L12590.

The nine `clearance_head_*.json` files retain eight graph witnesses and the
projection-only comparison, each with all coefficients, the unchanged source
or full point image, all chosen heads, and the complete integer zero kernel.
They contain exact rational projection and correction data. Integer kernel
translation makes the stored lift short without changing its fiber. Replay
checks full contact, source identity, saturation, modular dimension, projection,
full correction cost, weak LLL inequalities and the graph/native volume ratio.
The C3 zero-source-image case is rebuilt and remains infinity.

The `clearance_windows_*.json` files retain complete endpoint and transfer
forms and rational lower bounds. Exact native HNF and unimodular LLL are
recomputed to certify the lower bounds; no discovery search for a selected
form is required. `clearance_gains_*.json` retains squared rational gain
comparisons, always from an old all-nonzero lower bound and a new full upper
witness. Every intervening pd anchor is charged. The thin comparisons use the
entire graph cost and check eta=1/50 by integer exponentiation.

The two `clearance_shifted_squares_*.json` files specify every monomial shift
in each finite square cap box. Replay reconstructs its complete integral linear
kernel, verifies its zero/one rank and primitive content, and checks the exact
square price and irreducible full-form discriminant. Four head-balance cases
are recomputed from the full native determinants and exact rank-two head image.
No upper basis maximum is used as a last-minimum lower bound.

The new exact leg takes a few minutes, primarily complete native lattice
construction. Default and quick retain identical coverage. All required arrays
are ordinary small text inputs; discovery timing, cached pass summaries and
private paths are excluded. These computations neither prove the infinite
selected estimate L12591 nor confer independent verification.


The optional `produce.py` constructs new full head/source fibers with the
paid graph metric. For example, run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/produce.py seed2 23 37 --graph
```

It uses exact HNF and single-threaded LLL, then a finite basis/pair search;
it reports only upper witnesses. The head cutoff is m-oldm, so oldm is a
splitting parameter, not necessarily a previous pd order. Actual sources use
`x<positive start>`; retained literal controls use their exact word arrays.
`--graph` charges correction residues during selection. Without the flag,
the projection-only comparison is available. Candidates go to ignored `output/` by default; `--output-dir` chooses explicit
working storage. `main.py` neither runs this discovery entry point nor trusts its
success reports. Necessary accepted witnesses belong in `assets/`.


## Native order bases and saturation

`util/order_retention.py` supports L12595-L12597 and the finite native order-basis continuation. The `assets/order_*.json` files retain37 exact degree/rank/index cases,33 complete selected coefficient arrays and fixed sources, four rational coordinate identities, six integral-update profiles and eight exact construction comparisons. The checker reconstructs the rational shifted basis, all permitted monomial shifts, the entire native rational rank and the integer Smith index. It then checks selected witnesses directly, without repeating their discovery LLL search, and checks every coefficient in the four rational saturation identities. Floating log displays carry no decisions.

The paired-contact rank identity is tested on all37 cases. Tropical controls reconstruct their literal matrices and enumerate every permutation, while the ordinary prefix is recomputed from start27. The native cycle has a selected m3 control and complete captured m4,m5,m6,m20 controls. Integral Bezout updates keep the unit determinant and every contact row; their degree profiles expose cap loss. All checks remain active under `python -O`. The extra leg takes a few minutes, depending on the exact Smith computations. It proves no cofinal selected-price bound and confers no independent tier.
