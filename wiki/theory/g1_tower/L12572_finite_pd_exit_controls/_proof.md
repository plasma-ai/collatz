---
name: theory/g1_tower/L12572_finite_pd_exit_controls/_proof
title: Finite present-dominated exit controls — proof
desc: "A full finite census of true present-dominated shallow exits and deduplicated transitions, with exact maxima and no asymptotic inference."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite present-dominated exit controls — proof

***

Use T(x)=(3x+1)/2 for odd x and x/2 for even x, and v(x)=v2(x+1).
A time t is present-dominated when
3v(x_t)>=3v(x_(t+s))-2s for every s>=0. For a trajectory reaching the
1--2 cycle, define D(x)=max_(s>=0)(3v(T^s x)-2s). Then

$$
 D(x)=\max\{3v(x),D(Tx)-2\},\qquad D(1)=3,\quad D(2)=1.
$$

Thus x is present-dominated exactly when D(x)=3v(x). For V=2,4,8,
h_V(x)=0 at a present-dominated state with v(x)<=V, and otherwise
h_V(x)=1+h_V(Tx). These are exact recurrences over a full terminating
orbit, not finite-lookahead approximations to a future maximum.

## Complete finite calculation

The evidence program visits every 1<=x<2^24, follows each previously
unresolved path to a known path, and fills these recurrences backwards.
It checks overflow and fails on an unresolved path. All inputs reach the
cycle; the maximum visited state is 30,171,305,459,816. There are
30,576,561 computed transitions, including repeated uncached tails needed
for the event census. This number is an implementation statistic, not a
count of distinct integers.

| V | maximizing x | h_V(x) | displayed h/log2 x | exact bit-length maximum |
| --- | --- | --- | --- | --- |
| 2 | 16147297 | 59 | 2.4640016308 | 59/24 |
| 4 | 378043 | 37 | 1.9969569813 | 37/19 |
| 8 | 459759 | 33 | 1.7543376259 | 33/19 |

Bit-length ratios are compared by integer cross-products. If b is the
bit length and R the attained maximum bit-length ratio, then
h/log2 x <= h/(b-1). Hence h/(b-1)<R discards an input from the
logarithmic maximum. Only 3,13,5 candidates remain. Compare two positive
candidates (x,h),(y,k) by the exact criterion y^h>x^k, which is
equivalent to h/log x>k/log y. Direct full-orbit reconstruction separately
checks the displayed winning times. Floating logarithms are displays only.

## Deduplicated post-run events

Deduplicate an event by its integer state, across all visited orbits.
There are 104,328 encountered present-dominated states of depth at least 8.
After the complete initial odd run, take the first true present-dominated
state and record its depth v' and the gap g from the end of that run.
The next depth is below 8 in 101,884 cases and at least 8 in 2,444 cases.
All 2,444 latter gaps satisfy 2g<=3v'. The largest observed gap is 21,
from state 1,225,983. The complete (g,v') counts are in `assets/census.json`.

The collar relation is largely definitional: the first future
present-dominated point realizes the discounted future maximum. It is
not evidence of independence between residue conditions. The ratio
2444/104328 cannot be used as an individual-orbit probability. No
uniform logarithmic bound, deterministic exclusion of sustained deep
behavior, or H1 counterexample is inferred from this finite domain.

**Verification.** Author-recorded. Run
`uv run --no-sync python wiki/theory/g1_tower/L12572_finite_pd_exit_controls/evidence/main.py`.
It compiles the retained C++17 source, repeats the full census, compares
exact output, and independently ranks and replays the extrema with Python
integers. Required runtime and memory are in the evidence contract.
