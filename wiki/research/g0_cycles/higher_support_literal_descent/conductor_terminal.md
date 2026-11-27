---
name: research/g0_cycles/higher_support_literal_descent/conductor_terminal
desc: "A spaced rational terminal refutes rational-uniform descent while leaving ordinary-conditioned selection open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/conductor_terminal

***

Let H_sp mean minimum phase at least one and consecutive sorted gaps at
least two. Let rank mean (primitive odd period, maximum), and nontrivial
mean a cycle not containing one. The proposal R says every nontrivial
positive rational 3x+1 cycle satisfying H_sp has a nontrivial lower-rank
cycle whose conductor divides its own. It would imply L526 by application
to a least hypothetical ordinary cycle, but
[[theory/g0_cycles/L2550_spaced_conductor_terminal/_index|the spaced conductor terminal]]
refutes R at the balanced (29,46) word. The proposed alternative T1, a
same-counts smaller maximum or a conductor divisor 2^a-3 with a>=3, fails
there as well: balanced minimax excludes the first, and exact divisibility
checks exclude the second.

The polynomial obstruction extends through degree 103073. Unrestricted
polynomial degree permits arbitrary powers of the two conductor primes;
a divisor-only census cannot exclude them. The earliest prime-square host
has (k,a)=(2,8452000), with conductor supported on those primes at most
39409^2, which forces a<=61 by the literal product identity. All 58 least
square hosts at k<=29 similarly fail. Later progression lifts can change
valuations and remain outside this finite test.

Common smooth-core coprimality does not distinguish this rational terminal:
the identity window B_0=1, B_t=0 otherwise has core one, zero carries and
identity labels. Its target is unchanged. A changed admissible target is
the missing condition. The ordinary-only positive-window selector remains
open; the rational counterexample does not leave rounding as the only branch.

## Full cancellation without nontrivial return

For the ceiling-word ordering let q be the conductor and N_i=q*x_i.
Take distinct nonzero A=(N_i*N_j-N_k*N_l)/q when integral, and phase gaps
B=N_s-N_t. There are 1925 A and 406 B values. Sorting by absolute value
and keeping the first witness on ties, test the first 128 A and 64 B at
heights 0 through 64. The nearest-CRT rule uses q|A+t*B and 2^h|A+t*B,
then takes odd parts, divides by q and retains positive seeds below the
source maximum. The 8192 pairs yield 149 ordinary seeds: 77 reach one
within the bound and 72 escape it. No nontrivial bounded return is supplied.
For example seed 27 comes from A=4947802324992, B=19791209299968,
products (4,15)-(3,16), gap (15,3); it reaches 593 after 16 odd steps.
This is a bounded pair/height test, not all-height exhaustion on this source.

All-height ordinary controls retain the trapping failure
37->55->41->61->91 for 3x-1, and its negative conjugate. The offset-59
return of period 11 and maximum 139 is below source maximum 559, but its
period exceeds original source period 6. The 5x+1 return through (1,3) is
trivial even though its odd period is two. The executable evidence linked
on L2550 reconstructs every stated probe and its controls.

## Remaining proof obligation

The [[research/g0_cycles/higher_support_literal_descent/_index|least-source sketch]]
still needs a changed nontrivial positive ordinary literal target of smaller
original rank. Same-counts positive windows, arbitrary-count polynomial
transport and nearest-CRT seeds have separate existence gaps. Integrality
must be used in an existence argument, not only in a conditional transport
consumer. Neither these rational obstructions nor successful arithmetic
cancellation proves such a selector impossible on ordinary inputs.
