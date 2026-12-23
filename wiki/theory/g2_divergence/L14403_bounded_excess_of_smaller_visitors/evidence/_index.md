---
name: theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence
desc: |
  Construct all three finite tables for the restricted merger.
  Full mode replays the 65,227 base words on positive integer pairs.
tags: []
sources: []
created: 2026-12-23T03:00:42Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence

[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_index|..]]

[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py --quick
~~~

Allow several seconds. The program uses the repository tools,
Python integers and NumPy. It requires no data files. The array
indices and transition formulas use signed 64-bit integers with
operands bounded by 1000. The stored base entries use one byte
for twice the length plus a bit, at most 173.

Both modes check the finite obligations in
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_proof|§3 of the proof]].
The reverse search starts at equality in all six language states.
It retains the first bit and length for each reached triple of
exponent, offset and state. It requires all 4702, 15254 and
45271 requested offsets at exponents 7, 8 and 9, respectively,
with maximum lengths 62, 41 and 86. In full mode the program
recovers every word, solves for a positive input modulo two to
the word length and runs both actual paths. It checks the run
condition, strict increase above the reference start, equality
of endpoints and the exact odd-count difference. Quick mode
skips this second pass.

The forward tables retain a Boolean entry for every language
state, residue of $C$ modulo 32 and cell of width $1/40$ at
each level and power residue in the proof. Each round reads
only the preceding marks. For each allowed bit the program
intersects both lifts of the new residue, then the two extreme
cells and their rounded midpoint, covering the inclusive range
of at most three cells. It checks all 8640 requested bridge
cells after 26 rounds and the exact mask of 11475 successes
and 45 exceptional cells after 17 rounds for the decrease.
Finally it checks $3^{75}<2^{119}$ for the shorter deadline.

The finite tables supply words through the enclosure argument.
The exceptional residue, the passage to arbitrary exponents,
the projection of smaller visitors and the construction from
a hypothetical escape require the proof. These runs do not
test the existence of an escaping orbit.
