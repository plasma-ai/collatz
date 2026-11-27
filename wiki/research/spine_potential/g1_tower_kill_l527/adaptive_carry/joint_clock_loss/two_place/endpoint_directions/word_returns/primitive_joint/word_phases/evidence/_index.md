---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence
desc: "Portable exact checks of complete words, source residues, component clocks, normalized controls, moving forms and compatible centers."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:46:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/main.py

The default is the full deterministic check. Its twelve probes run
sequentially; a typical run takes tens of seconds. Integer and Fraction
arithmetic carry every guard; floating logarithms rank witnesses and
display diagnostics. All guards use the shared Checker and remain active
under python -O. The same command with `python -O` tests that mode.
Failure of any probe or of a required domain count gives a nonzero exit.
The entry point reruns the computations before reading their newly written
output; it never accepts a cached success report. The only dependencies
are the repository Python environment and the retained inputs named below.

## Inputs and coverage

The original integer ramp, shallow-burst and small-seed histories are
read from `wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/assets/words.json`.
The checker replays every specified shortcut letter, restores raw banks
from the retained ternary phases, and checks all endpoint equations.
The finite-center algebra and complete rational cover are reused from
`wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/util/`.

The remaining domains and exact seeds are explicit in the retained code:

| Probe under util/ | Full domain and checked property |
|---|---|
| skeleton_checks.py | 41,472 three-bank integer tuples, 41,483 terminal zero subcollections, and the free-S and whole-clock-loss counterfamilies; exact deficiency, price and norm inequalities. |
| phase_tests.py | All odd seeds below 4096, the seven stated small controls, and twelve deterministic random odd seeds at each of 64,128,256,512,1024 bits (generator seed 38102), with duplicates removed: 2,111 full trajectories to 1; 225,122 overlapping steps, 52,202 pd anchors, 32,550 non-pd-exit gaps and 99,790 contiguous windows. Exact C=2,c=0 U-phase comparisons at epsilon=1/100, and an exact C=1,c=0 failure. Raw-word extrema and injectivity through G=14. |
| residue_tests.py | All first/last-even words for K=8,10,12,16,20,24,28 and d in the distinct values 2,5,11,K-1 satisfying the specified local pd inequalities: 116,805 accepted source codes in 27 nonempty rows, with direct integer replay. These are local pd conditions, not a global infinite certificate. |
| smooth_controls.py | The exact stated L1457 greedy decompositions for N=16,32,64,128,256, every possible source choice on their raw toll-one face, and admitted 1-cycle and seed-seven controls. Other decompositions and regroupings are outside the test. |
| extra_places.py | Complete low-price rational-center covers on the retained 27 word at cuts 012,013,023, thresholds 17,129,145, with excluded primes 2,3,7,11,107. The minima are 8,32,8. The imported outside-part functions are changed only in that probe's separate process. |
| moving_pencil.py | 126 full-prefix primitive points/forms and repaired general-position families, and 145 normalized local one-height bounds; whole-prefix natural and grouped prices retain the original source and one full gcd. |
| word_phase.py | All 131,072 first/last-even words through G=18, with attained extrema for every odd count; full positive trajectories certify the small and depth-64 normalized toll-13 witnesses and their actual global pd statuses. |
| sharp_tolls.py | 64 compatible linear-depth prefixes, six doubled-depth prefixes, and local greedy words at terminal depths 64,256,1024,4096,16384. Exact toll and pd inequalities, least-source compatibility and full finite-word replay. |
| pd_completion.py | The admitted seven-clock word and the first 1,2,4,8 greedy prefixes. Exact ternary digit lifting finds k and verifies the completion congruence. Huge powers are kept symbolic; only the small instance is expanded and replayed. |
| burst_centers.py | Both retained two-stretch ramp and shallow-burst controls: all 6,306 and 212 unit-fraction middle centers respectively, all endpoint/interpolation comparisons, the full outside-content bound and its all-rational interval lower price; five rational mixture parameters at four depths. |
| coupling.py | The five retained 27/ramp/burst skeletons, with common denominator at most 16, source numerator of absolute value at most 8, other numerators of absolute value at most 256 and residual outside parts at most 256. Recomputes both extendible first-link and joint rules using complete prices. Both recover 16,128,144 on the 27 words and the natural zero-center prices on the two other controls. |
| skeleton_witnesses.py | Eight exact integer tuples in assets/skeleton_witnesses.json. Recomputes residuals, primitive vectors, V and H, nondegeneracy and the exact H<=2^N*3^(2N) bound. The five two-link witness prices are 2,4,10,46,10. No global or complete-domain minimizer claim is made. |

Every output is disposable under ignored `output/`. Required witnesses
are either in the retained original-word input or explicit, exactly
reconstructible constants and prescriptions in the code, apart from the
eight skeleton tuples retained explicitly in `assets/skeleton_witnesses.json`.
Those tuples came from a bounded smooth-residual discovery search; the
checker verifies the witnesses directly and does not use its floating
filter or cached verdict. No held source
PDF or transcription is copied into this evidence tree.

## Limits and proof connection

The universal component inequalities and finite completion are proved in
L12056–L12057. L12058 proves the sharp asymptotic toll exponent by explicit
inequalities; the numerical examples are not its proof. The moving-target
coherent-field and little-o hypotheses are proved only in their stated
conditional regimes, not certified by these changing-source controls.
No finite test gives a cofinal price supplier, arbitrary-length PC_h(b),
an infinite positive H1 orbit, or a proof of L527.
