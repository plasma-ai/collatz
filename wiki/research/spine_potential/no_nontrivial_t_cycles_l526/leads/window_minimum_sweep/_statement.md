---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_statement
desc: |
  The full cost argument: the identity that collapses g1's residue
  branch into the census, the measured first-descent statistics on
  the live window, the exact cost comparison against the floor
  raise, and the bar a successor residue theorem must clear.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T21:30:14Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_statement

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_index|..]]

***

Ladder label: computational evidence (a measured cost estimate with
an exact identity behind it); tier 0. Map convention: the shortcut
map T / odd Syracuse map, letters = 2-adic exponents.

## The identity that collapses the branches

The corner_integrality_path map's g1 offers two ways to close: the
in-tree residue statement, or the external floor raise to X*.
Completing the residue route needs a census of candidate low
patterns, and the identity
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575]](i) says
what that census is: for odd n in the corner window (where
n + 1 < 2^74 < 2^A meets L575's valuation hypothesis),

    v_2(n Delta - 3^K) = v_2(n + 1),

and v_2(n+1) is exactly the first deviation level s_1 of n's own
orbit word: n's word opens with v_2(n+1) - 1 letters 1 before its
first letter >= 2. **The forced first deviation level of a candidate n is
read off n's orbit, and the "2-adic decoder" that reconstructs a
candidate's low pattern is nothing but iterating the Syracuse map on
n.** The floor-adic decoder is not a new instrument beside the census
-- it IS the census, the same object
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]] already runs on the
bottom 2^58 slice (1042488102 first-order candidates there). The
residue branch and the sweep branch are one computation seen from two
sides; this is recorded as a rename self-kill so the one computation
is not counted twice.

## The measurement

Uniform random odd n in the certified live window
(floor(T) + 2^58, X*] = (11235289921469172969045,
17233559145553948757361]; for each, iterate the odd Syracuse map and
stop at first descent below n (a cycle minimum's orbit never
descends below itself). 200000 samples, fixed seed, deterministic:

| quantity | measured |
|---|---|
| cycles found | 0 (a nonempty list here would be the kill) |
| samples surviving a 4000-step cap | 0 |
| mean odd steps to death | 3.4956 |
| P(death at step 1) | 0.501595 |
| P(survive past step 16) | 0.030990 |
| deepest deaths observed | 97, 100, 104, 113, 114, 116 |

Survival decays geometrically (lambda ~ 0.832 per odd step), so the
4000-step cap is never approached in practice. Worst-case caution
(the m92_residue door's orbit-length note stands): the sweep is a
necessary-condition test -- any n that fails to descend within the
cap is reported as a survivor for the next instrument, never silently
dropped; a true cycle minimum would run at the cycle's own length
scale before returning.

## The cost, exactly

Live population: 2999134612042387894158 odd minima -- L370's
corner-interval count 2999278727230463750030 (which includes the
boundary integer X*) minus L369's cleared 2^57 odd integers.

    window minimum sweep:  2999134612042387894158 * 3.4956
                        ~  1.048e22  ~  2^73.2   odd steps,

each step one multiply-add plus a v_2 on an operand starting at ~74
bits (a deep survivor's operand grows like n (3/2)^j, ~132 bits at
step 100, but P(>16) = 3.1%, so the mean operand stays near 74
bits).

The floor raise to X*
([[theory/g0_cycles/L230_w92_closing_price/_index|L230]]) must test the odd
integers of (2^71, X*] the same way: (X* - 2^71 + 1)/2 =
7436187952059563075257 ~ 7.44e21 candidates ~ 3.15 x 2^71; at the
same measured mean that is ~2.6e22 ~ 2^74.5 odd steps.

**Verdict: the window-restricted sweep is ~2.5x cheaper than the
floor raise** (2999134612042387894158 / 7436187952059563075257 =
0.403...), needs no new mathematics, and reaches the same conclusion
for m = 92 under the same hypotheses (L229's C2/C7/C8 + Theorem
21'). Two honest riders: (a) the raise yields a strictly stronger
artifact -- a blanket no-cycle floor at X*, the object
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s h_2e74_purchase
door consumes -- while the sweep yields exactly g1; (b) the
recorded_ideation_kills_corner door's rough scale for "the brute
sweep" (2^73.87) sits between the two measured costs and is
superseded by this measurement on both sides.

## What this does to the residue branch

It resets the branch's cost target rather than killing it. A residue
statement is worth building exactly to the extent that it removes
integers cheaper than 3.5 odd steps each. The bar, in the door's own
units:

> A corner residue theorem earns its keep iff it excludes a positive
> fraction of the 2999134612042387894158 live odd minima at a cost
> below 3.5 x (that fraction) x 2.999e21 odd steps.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]] and
[[theory/g0_cycles/L574_corner_unit_interval_certificate/_index|L574]]
exclude zero integers and score zero on it; their value is
structural (the conductor mechanism, the fence, the anticorrelation
verdict). Any successor family is checked against
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575]]'s design
fence first, then against this bar.

## How to verify

`python3 evidence/main.py` (~40 s, standard library only; fixed seed
20260729, byte-identical rerun). Its printed output is the result:
the histogram, the mean, the deepest deaths, the exact live
population, and the cost arithmetic.
