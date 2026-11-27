---
name: research/models_computation/annular_gluing/coupled_payment/evidence
title: "Coupled payment evidence"
desc: "Exact executable checks of integral exchanges, finite solvency, prefix families, carry words, counterexamples and native cycles."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T08:54:25Z
---

# Coupled payment evidence

[[research/models_computation/annular_gluing/coupled_payment/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/annular_gluing/coupled_payment/evidence/main.py

The full run typically takes a few minutes and uses less than 1 GiB on the declared ranges. It
uses exact integers and rational numbers, writes no cached
verdict, prints named checks, and exits nonzero on failure. The same explicit
checks remain active under Python optimization. The optional --quick run
reduces the mixed-word depth from 20 to 12 and the small-original scan from
65536 to 1024; it is not the full declared computation. The quadratic, cubic,
core, critical-word and theorem-critical structured checks retain their full ranges
even with --quick. The exploratory WC scan reduces from 2^24 to 2^20 and
the fresh-body clock scan from 2^26 to 2^20 with --quick.

The driver reconstructs the fixture paths from the originals and specifications
in assets/spec.json. That file holds witness inputs and expected exact values,
not a successful execution record. The constructive word and coefficient
inputs for the interaction checks are specified below and in their helper.

## Scope

- Conditional-reserve examples: 34 complete paths and 10575 odd steps;
  all actual compatible centers, exchanges, liabilities and cleared net
  inequalities are checked. The paths start from six specified originals,
  renewed-burst originals k=1..24, and 112 source residues at depths
  8,16,32,64. Escrow consumers are checked symbolically, with numerical
  correction checks at 27 and 41.
- Prefix-family checks: the 19 small originals used by the linear-window
  proof, renewed bursts k=1..24, literal 112 repeats r=1..32, and every
  mixed period of 1..7 blocks repeated 2..6 times (1270 sources and 61520
  odd steps).
- Mixed switching: all 2097150 words of lengths 1..20; the minimum positive
  odd source at each length is found by exact residue enumeration and its
  native valuation word is independently replayed. This is a finite screen
  of the open source inequality.
- Excursion continuation: the same 34 paths are covered by 1379 exact
  certificates, using a horizon chosen from current data before subsequent
  states are inspected. New minima receive a separate actual solvency check.
- Rounded greedy recurrence and sufficient inequality J: all 32767 odd
  originals 3<=m<65536. This finite scan checks, rather than assumes, their
  termination within the explicit computation cap.
- Counterexamples: the fixed-window bank at 6631675, the clock price and
  both rounding signs at 27, first-descent reset at 63, and the interrupted
  source coupon at 27.
- Native controls: repeated laps of 3n-1 through 5 and 17 and 5n+1 through
  13 and 17, including nonzero final D, finite-bank failure, greedy failure
  and expiry of the continuation policy.

Claim entry points delegate to selected groups of this driver:
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] runs the joint and control groups;
[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_index|L9284]] runs the family group;
[[theory/models_computation/annular_gluing/L9285_uniform_original_solvency/_index|L9285]] runs the joint, continuation,
switching, greedy and control groups;
[[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/_index|L9286]] runs the counterexample group.
The full research entry point runs every group.

These checks verify the specified finite statements and witness arithmetic.
The finite scan and coefficient checks together support L9290 only through its
proved reduction. They do not prove universal solvency, arbitrary carry survival,
or Collatz termination, and confer no independent verification tier.


## Interaction and stopped-certificate checks

The additional implementation is util/interaction_checks.py. Its word,
core, horizon and carry-defect inputs are defined constructively there;
no discovery output or private file is needed. The only dependencies are
Python's standard library, the repository's Checker/evidence_parser,
and the adjacent payment_checks helper and retained fixture specification.
All comparisons use integers or exact fractions. A computation cap or
failed comparison is a nonzero result, including under python -O.

| Group | Exact coverage | Claim entry points |
| --- | --- | --- |
| quadratic | All positive compositions for lengths 1 through 8 with 1<2^A/3^T<=2, repeats 2,3,4; 4335 sources and 99789 prefixes; six switched chains and the 402-row quadratic core threshold | L9287 |
| cubic_scan | Every odd 3<=p<2^20 through first descent; 524287 originals, 1825738 steps, each CCP comparison and the least normalized CP witness | L9289, L9290, L9292 |
| cubic_fixtures | All 34 fixture entries and 1379 record-low segments; actual scale transport, one 4m^3 bank, and coefficient checks for every mass at least 3 | L9288, L9289, L9292 |
| horizon | F1 and F3 for every time 1 through 2965 at N=2^20; first sufficient-bound failures 2301 and 2966 | L9290 |
| critical_words | Maximal-carry and every eligible single-defect word at times 2301 and 2966, 1346 and 1735 words; least-source polynomial and native replay of the smallest source plus its next lift | L9289 |
| interaction_controls | Four native control cycles and the exact rational 41-cycle, with its two-word integer approximation | L9287, L9289 |
| return_failures | Actual returns 27--12-->31, 41--21-->47, first descent 63 to 61, and false homogeneous cubic price at 7 | L9287, L9288, L9292, L9294 |
| digit_failure | Counterfamily k=2 through 32, all fifteen rational images and their positive children, 5455 exact carry transitions | L9293 |
| stopped | All 403 finite-core rows; MC/MCT fixture policies with 1379/1276 certificates; 19 small stopped windows; renewal witnesses; 31629 pre-core margin prefixes from originals 65 through 4095 | L9291 |
| envelope_examples | Exact integer-bank ceilings, necessary terminal singleton, carried 63 to 61 tail and minimal bank at 65 | L9291 |

Each named group fails if its forced coverage counts or pinned witness
values disagree. The core checks prove whole scale ranges by comparing
affine coefficients. The critical words prove whole positive-lift families
only via the monotonic polynomial argument stated in the research page;
they do not cover arbitrary defects. Parameterized word and consumer
claims depend on their written proofs, not on enumeration alone. The
small-original cubic scan, in isolation, remains finite evidence for the
open CP and CCP proposals.


## Structured-payment checks

The retained implementation is in util/adaptive_horizon.py,
util/burst_native.py, util/simple_payment.py, util/periodic_payment.py,
util/burst_coefficients.py, util/burst_packing.py, util/endpoint_carry.py,
util/burst_clock.py and the selection adapter util/structured_checks.py.
It uses Python integers and fractions only, plus the shared Checker and
argument parser. Discovery of horizon thresholds is exact binary search;
no floating-point logarithm certifies a comparison. Coefficient powers,
continued-fraction intervals, rational orbit valuations and complete native
words are rebuilt from the inputs specified below. The routines write no
verdict files. All failed inequalities, exhausted caps and uncovered ranges
raise errors that the entry point propagates to a nonzero exit, also under
Python optimization.

| Group | Retained exact input and checked scope | Selected by |
| --- | --- | --- |
| adaptive_horizons | Both threshold tests for every t=1..6000 and the predecessor of each least source; 600-term rational logarithm intervals, 220 certified CF digits and every source staircase interval in [2^30,2^731); 13 specified exceptional sources; all 74256 one/two-block words of lengths 1..16 and exits 2..18; rational 3631-cycle; 30 whole-original bank fixtures | L9295 |
| simple_payment | All r=0..128, tail patterns (2), (3), (2,3), (5,2,2), (12,2,3,2), least complete-word source and its next positive lift, excluding source 1; 1289 sources and 133333 prefixes; small native sources, constant-carry failures and four CCP controls | L9296 |
| periodic_payment | Infinite-k base and propagation inequalities; all 1<=k<64 and 1<=s<=k+3 in the two-unit-drop coefficient filter; k=1..128, the five falling patterns, least complete-word source and next lift, 1280 sources and 180066 native steps | L9299 |
| burst_examples | All pairs of bursts (ell,b) in {(2,2),(3,2),(4,3),(6,4),(7,5),(12,8)}, repeats k1 in {1,2,7,16}, k2 in {1,3,10}, three falling patterns: 1296 sources and 88968 steps; deterministic 240 five-run words, 47752 steps; exact native E>7 and rational WC failures | L9297, L9299 |
| burst_packing | All C_ell through 52 and 256, exact infinite-series tail ratio and gamma bound, endpoint bounds 75 and 77; all 131071 odd sources below 2^18 through their maximal complete expanding body, 52604 bursts | L9298 |
| five_run_payment | Infinite-source cutoff comparisons at 2^512 and propagation; exact coefficient rectangles (ell,t) up to (20480,222723), (1600,17403), (1240,13488), using every integer exponent in each range and rational maxima; native WC through 2^20, all 524287 odd originals | L9299 |
| weighted_carry | Every odd 3<=p<2^24 through first descent, 8388607 sources; WC inequality, largest E/d, close endpoints and duration exceptions; periodic close-drop test k=1..2000 at the first coefficient crossing and next three tail lengths | L9300 |
| expanding_clock | Every odd 3<=p<2^26 through its first nonexpanding burst, 33554431 sources; 2^T<=(p+1)^3, 30 fixture originals, coefficient overlap on 27, variation identity, bounded-carry controls | L9301 |

L9296 and L9299 additionally run the existing cubic_scan group: every
native odd source below 2^20 with every CP/CCP prefix comparison. This is
L9299's small-source CP premise from L9290, distinct from its WC cutoff.
The full research entry point includes all these groups. Claim entry points
run precisely the selections listed, with the cubic-scan addition just stated.

The five-run fixtures use the burst list (2,2),(3,2),(7,5),(12,8),(53,32).
For 0<=i<240 and 0<=j<5, select index
(floor(i/5^(j mod 3))+2j) mod 5 and repeat count 1+(i+3j) mod 4.
Append 2T+3 valuations from the i mod 4 choice of falling pattern
(2),(3),(2,3),(5,2,2), then compute the least positive odd source
of the whole word. All actual exchanges use that same source and its
transported coefficients. The two-run families similarly append 3(T+1)
falling valuations before computing their least complete-word source.
These samples check native realization and exact payment, not the
unbounded-parameter reduction.

The thirty original-bank and clock fixtures are 27,41, all
(2^(6k+2)-13)/9 for 1<=k<=24, and (-19/11 mod 2^d) for
d=8,16,32,64. The full-bank check follows each to 1, using one initial
4m^3 bank for every prefix including the terminal singleton. The clock
check follows only its initial expanding body. No separate CRT originals
are concatenated into a supposed successive return.

The relevant proofs are
[[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_proof|the horizon reduction]],
[[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_proof|the disjoint-interval carry bound]],
and [[theory/models_computation/annular_gluing/L9299_five_run_price/_proof|the five-run infinite-range and coefficient reduction]].
The latter two consume the published Rhin logarithm bound at its recorded
claims-checked/proof-not-verified standing; the executable checks do not
prove that imported theorem. The broad WC and GSC3 scans remain finite
evidence for open claims, even though the smaller native WC cutoff is a
load-bearing finite step in the five-run theorem. No check supplies the
missing arbitrary-body clock or overlapping-exchange budget.
