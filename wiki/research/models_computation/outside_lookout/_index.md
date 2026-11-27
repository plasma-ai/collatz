---
name: research/models_computation/outside_lookout
desc: |
  Exact tests of abelian stabilization and frieze mutation as operations on
  positive integer cycles; neither tested import supplies a cycle exclusion.
tags: []
sources: []
created: 2026-10-26T04:57:36Z
updated: 2026-10-26T04:57:36Z
---

# research/models_computation/outside_lookout

[[research/models_computation/_index|..]]

[[research/models_computation/outside_lookout/abelian_stabilization|abelian_stabilization]]: Cyclic abelian stabilization retains the unit offset, but the order of
unit input is exactly the rational cycle denominator, leaving the original
integer exclusion unresolved.

[[research/models_computation/outside_lookout/evidence/_index|evidence/]]: Re-runnable exact control cycles, abelian odometers and residuals,
signed frame changes, and a finite integral frieze mutation graph.

[[research/models_computation/outside_lookout/frieze_mutation|frieze_mutation]]: Exact unit-determinant Collatz blocks fail the extra divisibility and
positive gluing needed for the tested frieze construction; a unit after
mutation also need not label an original orbit entry.

***

The target is that every periodic orbit of the odd positive-integer map

\[
S(x)=\frac{3x+1}{2^{v_2(3x+1)}}
\]

is the fixed point 1. This is the whole nontrivial-cycle problem, not the
whole Collatz conjecture: a no-divergence argument would still be needed.

Two operations from other fields have exact tests here. Neither supplies a
supported new cycle-exclusion route in the form tested.

- [[research/models_computation/outside_lookout/abelian_stabilization|Legal
  abelian firing]] applies to a finite network built from a cyclic exponent
  list. The network halts even for the positive integral 5x+1 control cycles.
  Retaining unit input and the entire final state repairs the loss of
  arithmetic, but its return period is exactly the rational cycle's
  denominator. Requiring a nonzero residual for every nontrivial 3x+1 profile
  is the original cycle question in these coordinates.
- [[research/models_computation/outside_lookout/frieze_mutation|Integral
  frieze mutation]] has a genuine decreasing operation, but one Collatz
  diamond does not satisfy the other required divisibilities. The actual
  step 7 to 11 gives a peripheral mutation 12/7. Joining the complete cyclic
  matrices by nonnegative frame changes also fails. Even a valid positive
  integral frieze need not have a unit on the originally specified cluster.

These are scoped failures of the displayed transfers, not obstructions to
all uses of abelian networks or cluster algebras. The pages give the proposed
implications, repairs tested, and conditions that would reopen them. No
strictly weaker sufficient condition or independently reviewed result is
asserted. The calculations and arguments are author-recorded.

## Exact controls

For comparison use
\(S_{m,c}(x)=(mx+c)/2^{v_2(mx+c)}\), where \(c\in\{-1,1\}\).
The displayed lists are complete odd cycles; their last entry returns to
their first.

| Map | Odd cycle | Exact exponents |
| --- | --- | --- |
| 3x-1 | 5, 7 | 1, 2 |
| 3x-1 | 17, 25, 37, 55, 41, 61, 91 | 1, 1, 1, 2, 1, 1, 4 |
| 5x+1 | 13, 33, 83 | 1, 1, 5 |
| 5x+1 | 17, 43, 27 | 1, 3, 3 |
| 3x+1, rational | 19/5, 31/5, 49/5 | 1, 1, 3 |
| 3x+1, rational | 5/7, 11/7 | 1, 3 |

The rational rows are also exact cycles in the odd units of the 2-adic
integers. They retain the positive real values, unit offset, dyadic branch
divisors and full periodic itinerary, but are not positive integer orbits.
The first rational row has every value greater than 1.

[[research/models_computation/outside_lookout/evidence/_index|The executable
evidence]] reconstructs all these cycles from the maps, expands the four
integer controls to their complete shortcut cycles, and checks the two
operations on them. It also checks the trivial 3x+1 cycle and a genuine
positive integer prefix. The accompanying general deductions do not depend
on extending this finite sample to a universal statement.

The [[research/frontiers|recorded failures]] explain why formal affine data,
word counts and density estimates do not identify one integer realizer.
Here the specific tests retain the offset throughout: it is an external
unit input in the firing construction and a signed determinant in the
matrix construction. In each case the missing operation is identified
before drawing an all-cycles conclusion.
