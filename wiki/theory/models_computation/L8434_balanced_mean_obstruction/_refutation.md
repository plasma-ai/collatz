---
name: theory/models_computation/L8434_balanced_mean_obstruction/_refutation
desc: "A complete minimal-sync interpolation of a balanced source also gives a two-way obstruction to uniform strict orders."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8434_balanced_mean_obstruction/_refutation

At q=5 take X=(23,37,58,29,46), of balanced word 11010.
For lengths 1 through 4 its cyclic factor odd-count ranges are,
respectively, {0,1}, {1,2}, {1,2}, {2,3}; balance follows for
every length by removing complete periods.

Use origin 2, source shift 3 and weights 3:4. The two input words
are U=01011 and V=11010. Their accumulated odd-count differences
at clocks 1 through 5 are (-1,-1,-1,-1,0). Thus the complete
five-letter block is a minimal synchronization segment. Its carries
are 58 and 23, and output W=01110 has carry 38:

    3*58+4*23 = 7*38.

The complete output starts at (3*58+4*23)/7=38 and is
(38,19,31,49,76), with word 01110. It is a different positive
ordinary integer cycle. The source determinant is 2^5-3^3=5,
coprime to the mean denominator 7. This refutes the statement.

There is also a valid merged schedule at origin 0, shift 1 and
weights 3:4, using common 1 followed by 1010/0101 ->1001.
That four-letter block has an internal synchronization at clock 2,
so this second presentation is not a minimal-segment witness.

There is also a determinant-paid reverse arrow from the cycle
(19,31,49,76,38), with weights 2:1 on consecutive phases, to X.
Its denominator is 3. Thus the two cycles admit paid arrows in
both directions, with maxima 76 to 58 and 58 to 76. No strict
order can decrease under every nontrivial paid mean surgery
uniformly over positive offsets. This does not refute a selected
unit-specific order. Dividing both cycles by 5 gives rational
unit controls, not ordinary integer unit inputs.
