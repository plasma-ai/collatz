---
name: research/models_computation/finite_binary_carry_surgery/boundary_cancellation
title: "Boundary counts and exact logarithmic cancellation"
desc: "Odd-count and time boundary identities are exact; a literal unit prefix defeats local sign bounds and the logarithmic envelope supplies no additional inequality."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Boundary counts and exact logarithmic cancellation

***

Assume a least-maximum nonterminal unit integer cycle (n_i), with
maximum M, period p, odd count k and excess E=2k-p. Below M every
component of the actual bounded functional graph either exits or belongs
to the terminal cycle. Break the edge 1 to 2, and anchor each component at 1
or its vertex immediately before escape. Define O(x), tau(x) as the odd-step
and step counts to that anchor. The anchor counts are zero.

Along every remaining internal edge,

    O(x)-O(Tx)=x mod 2,  tau(x)-tau(Tx)=1.

For a_i=1+2(n_i mod 2), the shadow edge n_i-2 to n_(i+1)-a_i is
internal. It is never 1 to 2, because a source containing 3 reaches 1 by
explicit iteration and would be terminal. Summing and reindexing yields

    B_O=sum_i [O(n_i-2)-O(n_i-a_(i-1))]=k,
    B_tau=sum_i [tau(n_i-2)-tau(n_i-a_(i-1))]=p.

With F=2O-tau, this is B_F=E, precisely
[[theory/models_computation/L5209_minimal_cycle_seam_rank/_index|the minimality boundary identity]].
It is not an additional upper bound. The same minimality rank applies
to global-height seams: R(i,x)=pF(x)+pH_i-Ei drops E on a match,
zero on an insertion and E*L on a deletion of length L. Its defining
equalities alone cannot force a contradictory closed walk.

## A long unit prefix with positive boundary sums

The actual unit path from 27 to its first visit to 23 has 59 steps, 37 odd
inputs, minimum 23 and maximum 4616. Its endpoints differ by 4. The prefix
boundary formulas, with their necessary endpoint corrections, are

    B_O=k-O(n_0-2)+O(n_L-2),
    B_F=2k-L-F(n_0-2)+F(n_L-2).

Explicit terminating paths give O(25)=7, O(21)=1, F(25)=-2 and F(21)=-4.
Hence B_O=31 and B_F=13. At boundary value 2051 an odd-count jump is +56,
and at 1154 one is -48. Nonpositive prefix estimates and small consecutive
jump bounds therefore fail, even with all source labels above the terminal
values and nearby endpoints. This does not refute a bound restricted to
a hypothetical closed nonterminal unit source.

## The logarithmic repair is the same identity

Let Lambda(x) sum log_2(1+1/(3y)) over odd steps from x to its anchor.
Telescoping the step logarithms gives, with C equal to the anchor logarithm,

    F(x)=(2-log_2(3))*O(x)-log_2(x)-Lambda(x)+C.

Put x_i=n_i-2. Under the boundary operator above, component constants
cancel after cyclic summation: each shadow edge stays in its component.
The exact identities are

    B_log=p-k log_2(3)-sum_(odd i) log_2(1+1/(3x_i)),
    B_Lambda=sum_(odd i) log_2(1+1/(3x_i)).

The original cycle equation gives
p-k log_2(3)=sum_(odd i) log_2(1+1/(3n_i)). Thus B_log<0, since
x_i<n_i. Nevertheless substitution gives exactly

    B_F=(2-log_2(3))*k-B_log-B_Lambda=2k-p.

The favorable logarithmic sign cancels with the correction sum. This
calculation handles escaping components as well as the terminal component;
it assumes no universal convergence below M.

## Standing and remaining input

These deductions are author-recorded. The
[common evidence entry point](evidence/main.py) checks the finite unit
prefix and every terminating auxiliary path. The cancellation has the
displayed algebraic proof and uses no numerical logarithmic estimate.

A nonlocal inequality on this boundary sum, exploiting the entire closed
unit source beyond these identities, remains unknown. Such an inequality
would settle the cycle target through the held boundary identity. Local
monotonicity, prefix signs and this envelope do not supply it. The
[[research/models_computation/finite_binary_carry_surgery/cyclic_returns|simultaneous integer-return construction]]
remains a separate live route with its own exact congruence gap.
