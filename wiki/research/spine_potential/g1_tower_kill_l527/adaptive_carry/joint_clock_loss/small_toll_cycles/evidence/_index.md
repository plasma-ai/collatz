---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence
desc: Replay exact witnesses, all declared finite search exclusions and maxima, arithmetic cross-checks, and common-power controls for small-toll generalized cycles.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:21:11Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence/main.py|main.py]]: ...

***

From the repository root, with its prepared Python environment, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence/main.py
```

The default run takes about ten minutes on one CPU. It requires the repository
package and NetworkX, supplied by the repository's evidence dependencies.
All arithmetic deciding admissibility, divisibility, loss ranking, and
reported decimal bounds is integer or rational arithmetic. The evidence is
immune to Python optimization and exits nonzero on a failed obligation.

The [manifest](assets/manifest.json) names fifteen finite search inputs.
Each JSON file includes its multiplier, sign, coprimality modulus, exponent
and toll ceilings, and bank ceiling when one is imposed. Its rows contain the
complete exact extremal edge lists, rationally certified mean enclosures,
empty cases, and finite census counters. These are mathematical inputs to a
fresh check, not cached success output. `main.py` checks the complete declared
collection and every exponent, cutoff, and period row before replaying it.

The checked clauses are:

- Every recorded witness consists of positive integer banks and tolls in its
  precise coprimality domain, closes exactly, and satisfies every edge equation
  and all stated bounds.
- The two-edge and three-edge elimination searches reproduce their full finite
  exclusion counters and exact maxima, with no bank cutoff.
- The two finite-bank graph searches reproduce every graph-domain exclusion,
  each exact maximum, and every rooted closed-walk count through length six.
  Repetitions are allowed. The additional nonconstant maximum means at least
  two different banks, not minimal period equal to the stated length.
- Small alternative enumerations agree with the two-edge congruence search,
  graph generation, and dynamic-programming maxima and counts. These use
  direct coefficient loops, direct ordered bank pairs, and depth-first walks.
- The directed integer-squaring logarithm enclosures agree with separate
  rational-series enclosures on the stated arithmetic checks. A deliberately
  changed toll fails the exact edge-equation guard.
- The [power-lift fixtures](assets/power_lifts.json) reconstruct all lifted
  banks and tolls and check the difference-of-powers lower charge. The natural
  domains use powers 1,2,4,8,16,32,64. The literal multiplier-five domain prime
  to six uses powers 1,3,5,9,17,33,65; its even-power exclusion by divisibility
  by three is checked separately.

`--quick` checks all retained witnesses, the small alternative enumerations,
and the power lifts, but omits every full search replay. It therefore does
not freshly establish the finite exclusion counts or optimality assertions.
It takes a few seconds. Default execution is the full check.

`util/two_edge.py` and `util/graph_search.py` also expose discovery commands
with an explicitly required `--out` path. Their output is a candidate data
file, not a verification warrant. `util/three_edge.py` exposes the exact
three-edge enumerator consumed by `main.py`. No run reads a private archive,
a frozen revision, or a machine-local input path.

The mathematical owner explains the completeness of each finite search.
These checks establish neither a uniform bound outside those finite boxes
nor an unbounded family, and do not identify generalized cycles with actual
Collatz cycles. The linked claim L8380 has an elementary proof; its finite
samples are not the proof. All retained evidence is author work, with no
independent verification tier claimed.
