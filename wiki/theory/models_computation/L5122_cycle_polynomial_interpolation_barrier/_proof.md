---
name: theory/models_computation/L5122_cycle_polynomial_interpolation_barrier/_proof
title: "A required odd run prevents local interpolation"
desc: "Positive integer descent forces consecutive odd steps, whose ending even label contradicts reduction modulo three."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# A required odd run prevents local interpolation

If C={1,2}, the polynomial F(X)=3-X interpolates both successors and
lies in Z_3[X]. For any F in Z_3[X], F(x)-F(y) is divisible by x-y
in Z_3. Hence polynomial interpolation implies that congruence modulo
three is preserved by the successors on C.

Suppose now that C is nontrivial. It cannot contain 1, since the forward
orbit of 1 is {1,2}. All its labels are positive integers greater than
one. There is an odd label, since an all-even positive cycle would
strictly decrease at every step.

If there were no two consecutive odd shortcut steps, each odd-to-odd
transition would be x -> (3x+1)/2^a with a>=2. Every such step would
strictly decrease its original label, because

\[
\frac{3x+1}{2^a}\leq\frac{3x+1}{4}<x\qquad(x>1).
\]

This is impossible around the finite odd cycle. Thus a run of at least
two consecutive odd labels occurs. It must end at an even label, since
the odd branch strictly increases every positive value and cannot alone
form a cycle.

Let y be the second odd label of this run and z the even label ending
the run. Both are images of odd labels. Consequently y and z are both
2 modulo 3, by the literal formula (3x+1)/2. But y is odd, so T(y)
is again 2 modulo 3, whereas z is even, so T(z)=z/2 is 1 modulo 3.
Thus congruent original labels have incongruent successors.

Every nontrivial C therefore fails the residue condition. This proves
all three equivalences. In particular, the universal demand that every
positive integer cycle admit the interpolant is equivalent to exclusion
of nontrivial cycles; it is not a proved supply theorem. Positivity and
integer membership enter at x>1, while the multiplier and literal unit
enter both the strict inequality and the residue computation.
