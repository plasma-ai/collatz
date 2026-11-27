---
name: theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_proof
title: "A far rational cycle passes every integer spacing bound: witness"
desc: "The exact parity word, rational point, and complete pairwise verification contract."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# A far rational cycle passes every integer spacing bound: witness

***

Use the parity word

```text
1101110011000111100010101111101111111010111001111100001110101101001101110
```

It has A=73, K=46. Compose the specified branches, retaining their positive
unit offset. For odd positions q_i in increasing order the fixed point is

    n=(sum_i 3^(K-1-i)2^q_i)/(2^A-3^K)
     =231059512426128012955133/581794846086789331463.

The denominator is odd and prime to 3. The direct reconstruction checks the
specified parity at every step, exact return, 73 distinct states, the reduced
denominator, and the stated positive minimum at index 24. The cell is far:
73*29-46*46=1 and 2^46>3^29.

For each of the 73*72/2=2628 unordered pairs, find the maximal common
forward parity length r and maximal common backward length r', counting o
ones in the latter. Compare the exact fraction
`abs(x_j-x_k)/(2^r*3^o)` with the claimed bound. The minimum is attained at
indices 31 and 69 with (r,r',o)=(3,0,0), and equals

    667536653470799287211/581794846086789331463 > 1.

Maximal contexts give the strongest constraint for that pair, so the check
also covers every shorter matching context. The asset
`wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json`
retains the word and exact expected values. The independent-of-search replay
in that collection's `evidence/util/spacing_controls.py` computes the complete
pair set afresh; its entry point is the card's `evidence/main.py`.

For comparison, the integer spacing implication itself is valid. Matching
r forward branches gives divisibility of the difference by 2^r, since the
coefficient multiplying it is odd. Matching r' backward branches with o odd
steps gives divisibility by 3^o. For integer states the coprime factors
combine and a nonzero difference has absolute value at least 2^r*3^o.
On a rational cycle of reduced denominator D, the same calculation gives
only membership in `(2^r*3^o/D) Z`. This witness satisfies the stronger real
bound nevertheless. Replacing integer membership by its real consequence
loses information that positivity and the far choice do not restore.
