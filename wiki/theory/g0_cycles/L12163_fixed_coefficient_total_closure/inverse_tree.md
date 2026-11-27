---
name: theory/g0_cycles/L12163_fixed_coefficient_total_closure/inverse_tree
desc: "Exact restricted-lattice inverse enumeration, with reduced denominator depth and a complete finite first-hit reduction."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12163_fixed_coefficient_total_closure/inverse_tree

***

This is an alternative reduction on the restricted lattice
$\gamma=H/3^{21}$ with integer H. It is not a premise imposing that
lattice in the denominator-free [proof](_proof.md).

Once the two anchors occur, a correction has denominator dividing
$3^{21}$. Suppose its first-hit excess is at most E. After 21 odd
steps it is a negative odd integer; if it hit -1 earlier, pad with ones.
Let n be this terminal integer. Formula (2) of the proof gives
$-2^E\le n\le-1$ (also valid at E=0), and its own first-hit excess
$e_n$ is at most E. Conversely every permitted terminal n and positive
21-word of excess at most $E-e_n$ yields such a correction by inverse
iteration. Every inverse word is legal because its endpoint is odd.

Enumerate all odd n in that interval, compute their first hit or stop
when excess exceeds E, and reverse every 21-word within the remaining
budget. At denominator depth d the exact reverse step is

$$
a/3^d\longmapsto(2^ka-3^d)/3^{d+1},\qquad k\ge1.
$$

At depth 21 write the numerator as a. The first anchor determines

$$
H=(27781\cdot3^{21}-251a)/16.
$$

Check integrality, positivity and the prescribed valuation range of H;
then test $a+6\cdot3^{21}$ for the companion, the label-zero words,
and the eventual images given by the correctly split shadow lemma.
The reduction exhausts the specified denominator lattice, including
first hits before step 21; it never samples source cycles.

The default evidence replays the full E=5 inverse tree and its exact
first-hit checks. Its separate carry checks exhaust the unbounded-depth
classification and make the larger inverse trees unnecessary for the
theorem. The optional `evidence/util/inverse_tree.cpp` implements the
restricted enumeration with E and the slope-valuation range as arguments.
To reproduce its larger alternative calculations, compile into working
storage and run `9 5 9` or `14 10 36 all`; the latter writes every
paired candidate to standard output. The last argument is an output
selection, not a sampling limit. Keep binaries and output in ignored
storage. Large enumeration is an alternative calculation, not required
to replay the short complete carry proof.

For $v\ge37$ one must use the excess-15 overflow case. On this
restricted lattice, the first anchor's magnitude bounds
$H\le3^{21}(27781+251C_{15})/16$. Writing $H=2^{37}q$ leaves
$1\le q\le26215$ before any further valuation restriction.
The denominator-free proof handles this range directly with its forced
25-step prefix. The nonempty-suffix formula is invalid there.
