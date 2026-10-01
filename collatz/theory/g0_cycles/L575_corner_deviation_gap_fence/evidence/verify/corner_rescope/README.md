---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/README
title: L575 independent verification harness
desc: Rerun instructions and leg inventory for the batch subject-1 harness preserved for L575.
tags: []
sources: []
created: 2026-07-30T14:04:31Z
updated: 2026-09-05T00:54:50Z
---

# L575 independent verification harness

***

This harness judges frozen commit
`42d65f4366d45736499f7c469a453643ab532b87`. Run from the repository
root. Prepare an isolated Python interpreter; there are no third-party
dependencies:

```sh
python3 -m venv tmp/venv
tmp/venv/bin/python --version
```

Then run:

```sh
tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/verify.py \
  --repo-root .

tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/verify.py \
  --repo-root . --controls

tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/reproducibility_attack.py \
  --repo-root .

tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/reproducibility_attack.py \
  --repo-root . --controls

tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/twin_consequence_attack.py \
  --repo-root .

tmp/venv/bin/python \
  collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/twin_consequence_attack.py \
  --repo-root . --controls
```

The independent legs use Python exact integers only. No floating-point value
enters a verdict. Leg 3 is explicitly not independent mathematics: it alone
extracts and executes the author’s frozen `evidence/main.py` to audit the
advertised PASS-row count.

## Legs and controls

1. **Exact G2 endpoints.** Opposite endpoints of
   `floor(T) < T < floor(T)+1` prove failure at `s_2=138`, success at
   `s_2=139`, and attainment for the one-term `J=2` sum. Control: assert
   threshold 140.
2. **Strict 4c guard.** The verifier recomputes `144/135/151` and requires
   violation detection at `lhs >= exact_rhs`. Control: reinstate the stale
   `+2^(s+m)` shift.
3. **Frozen author rerun.** The entry point must exit zero, print its all-leg
   marker, and print exactly 28 `PASS` rows. Control: alter one captured PASS
   row before the exit-determining parser reads it.
4. **Window-floor cap.** Dyadic-class intersection with the exact integer
   window proves `s_1 <= 72` and the unique equality integer; removing the
   lower floor admits `n+1=2^73`. Control: remove the floor while retaining
   the asserted cap 72.
5. **Core cap reproduction.** Descending parameter enumeration plus monotone
   binary search over dyadic exponents gives `114`, `186`, `49`, `138`,
   `2397`, and `328389`. Control: replace `X*` by `floor(X*/2)`.

The fifth route is structurally disjoint from both author legs: the first
author leg uses `Fraction` plus upward one-step power searches; the second uses
integer upward one-step searches. This verifier uses no author output and no
author function, searches exponents by bisection, and enumerates parameter
ranges in descending order. It also does not reuse the earlier batch’s
bit-length cap primitive.

`reproducibility_attack.py` is the secondary verdict-bearing attack exhibit.
It reads `evidence/main.py` from the pinned Git archive, reruns that pinned
entry point, and compares the advertised `15+12` inventory with the 28 printed
PASS rows. Its control repairs 12 to 13 in memory and requires the mismatch to
disappear.

`twin_consequence_attack.py` exhibits the mathematical consequence-sentence
refutation. On the positive `3x-1` twin, the exact cycle
`5 --a=1--> 7 --a=2--> 5` has first deviation 2, while
`v_2(5+1)=1`; moreover its first letter is 1 at residue 1 modulo 4, not
residue 3. The correct negation transport replaces `x+1` by `x-1` and
residue 3 by residue 1. Its control makes exactly that in-memory correction
and requires the attacked “verbatim” phrase to disappear.
