---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/finite_tests
desc: "Exact affordable forward certificates, trap and clock corrections, and scoped failures of deterministic Lyapunov and digit-statistic repairs."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: 2026-10-28T21:45:58Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/finite_tests

***

## Native certificates and local facts

The assets retain (j,t,d) for every j from 0 through 399. The checker
reconstructs source and donor parity words from powers modulo 2^(t+2),
and checks equality of the final coefficients and constants. The last
retained payment is j=187 at (6165,-107). Every donor satisfies
1<=A+d<N-1 and has its positive head priced below unchanged R.
These are finite certificates, not necessarily earliest times over the
entire affordable bank and not a uniform payment theorem.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/_index|Complete short-clock searches]]
certify the earliest formal times for six of these originals and exclude
earlier literal meetings when both elapsed clocks are short. The remaining
certificates retain their witness-only scope.

The only nonabsorbed preimages of the formal state (0,0) are
(e,c,p)=(1,1,1) and (-1,-1,0), by direct substitution into the native
update. They have H=3, but the whole bank need only have minimum H<=3.
For j=37, A=4765430065322 and N=7148145097980, at clock 128
the source is even, d=7 has (-1,-1), and d=9 has (0,-2). The first
formal merger is at 129 while the preceding bank minimum is at most 2.
The checker covers every |d|<=129; larger |d| cannot reach e=0 by 129.
Thus the equality minimum H=3 before the first merger is false even
for an actual original. Conversely H<=2 at three consecutive clocks
for a fixed pair forces it already absorbed at the first: otherwise
e=0 and c is one of +/-1,+/-2, which leaves that box within two steps.

For Y=1 modulo 4, the terminals 3^m*Y-1 and 3^(m+1)*Y-1 agree after
two terminal clocks exactly when m is odd. Their original heads have
different clocks: head 2^B-1 reaches its terminal in B steps. Heads
1 and 3 have second iterates 1 and 8, so two terminal steps cannot
be replaced by two head steps. Head clocks B+2 and B+3 still give
a valid asynchronous merger. Selecting an odd offset first in a scan
is a tie convention, not a restriction on all merging offsets.

The five retained first-center originals at k=4,5,7,11,19 have exact
valuations 128,130,130,131,129 and payments (1135,13),(341,41),
(420,41),(341,37),(793,43). Their exact j values are retained assets.
They obey k=2+v2(A-2) and keep the original donor price.

## Deterministic Lyapunov repair

The Haar proof's potential V=log(256+|e|)+sqrt(|c|/(u+v))/(256+|e|)^4
is not monotone on a prescribed original. At j=0,d=1, the actual odd
step from terminal clock 2 sends (0,21) to (-1,31). The log increase
log(257/256) exceeds sqrt(21/2)/256^4, even if the new carry term is
discarded. This exact transition refutes deterministic monotonicity of
this V; it does not refute a block-average charge or every bank bound.
Such a repair still needs a pointwise bound on the actual excess
outward event choices, not the expectation under fair source bits.

## Finite digit discriminator

For j in {0,1,2,3,17,68,187,399}, compare the 2048 low digits of
3^A with a finite path that copies each digit except when it would
formally merge with a donor |d|<=128. Choosing the other digit gives
eight nonmerging finite paths. The respective changes number
6,4,6,10,5,0,0,9. On positions 4 through 2047, one-counts change by
at most four, transition counts by at most eight, and longest constant
run by at most one. Assets retain the actual and comparator residues
and the changed positions; the checker replays the entire finite bank.

These low-order statistics provide no tested separator. The comparator
is only a finite 2-adic word: it is neither a power nor an infinite
positive survivor. No Hausdorff-dimension conclusion follows. A stronger
arithmetic discriminator would have to use the exact finite exponent
and force an affordable native payment; no such implication is proved.

## Controls and interpretation

The common evidence replays disjoint positive 3x-1 and 5x+1 cycles.
The Haar argument transfers to 3x-1 via c->-c, so its null exceptions
can contain positive cycle sources. For 5x+1 the contraction fails.
The source's first four bits in the original chart are forced OOOO;
only the remaining Haar bits are fair. Accessibility control words
and finite digit comparators deliberately choose bits and never stand
for the actual future of a prescribed positive integer.
