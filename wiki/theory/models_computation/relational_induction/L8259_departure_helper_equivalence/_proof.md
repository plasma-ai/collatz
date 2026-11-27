---
name: theory/models_computation/relational_induction/L8259_departure_helper_equivalence/_proof
desc: "Strong induction gives both directions and identifies the exact scope of local helper descent."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8259_departure_helper_equivalence/_proof

***

Words act from left to right under E(x)=x/2 on even integers and
O(x)=(3x+1)/2 on odd integers. A word with length d, k odd letters,
and carry c has affine map (3^k x+c)/2^d.

Write P(Y) for co-orbiting of 3Y-17 and 4Y-17. If every positive integer
converges then P(Y) holds for each Y>=6, because both starts are positive.
Conversely assume all these P(Y), and induct strongly on a positive N.
Even N>1 halves to a smaller positive integer. If N=1 modulo 4 and N>1,
the two native steps OE give (3N+1)/4<N. If N=3 modulo 4 and N>=7,
put Y=(N+17)/4>=6. P(Y) joins N to (3N-17)/4, a positive integer
smaller than N. The remaining bases 1 and 3 explicitly reach 1. This
proves convergence. Co-orbit transitivity uses the deterministic forward
trajectory and permits different meeting clocks.

The same induction shows that P(t), 6<=t<Y, proves convergence of every
positive N<4Y-17. A native descent of the upper start below 4Y-17 is
therefore a valid clause in this separate helper induction. A smaller
same-orientation P(t) return already has upper endpoint 4t-17 below
that threshold; a swapped return has upper endpoint 3t-17 below it.
These returns add no case beyond upper physical descent.

For symbolic word identities on an entire parameter progression, write
(i,p) and (j,q) for lower and upper clock/odd count. Comparing the two
coefficients forces q=p+1,j=i+2 for a merger; p=q,i=j for a
same-orientation P return; and q=p+2,j=i+4 for a swapped P return.
Carries and guards are still necessary. A finite search of this calculus
is not a proof of universal P.

The threshold 4Y-17 cannot replace an earlier original induction price.
The helper fails under the controls: for 3x-1, Y=6 gives starts 1 and 7
in disjoint cycles {1} and {5,7,10}; for 5x+1, Y=9 gives 10 and 19
in disjoint cycles {13,26,33,52,83,104,208} and {1,2,3,4,8}.
The OE step in the proof uses the +1 carry and the multiplier 3.
Verification is author-recorded, with the controls replayed by the evidence.
