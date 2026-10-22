---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/inverse_policy
desc: |
  A terminal-aware greedy inverse rule retains actual integer quotients
  but loses a real smaller join. A finite inductive set proves failure
  at every inverse depth, without a numerical stopping cutoff.
tags: []
sources: []
created: 2026-10-21T09:11:27Z
updated: 2026-10-21T09:11:27Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/inverse_policy

The target is the [original-source join](_index.md). All arguments on this
page are author-recorded. The counterexample concerns the stated controller,
not full H1 availability.

## Constructed transitions

For a positive odd integer `x` not divisible by three, put

```text
a_0(x)=1 if x=2 mod 3, and 2 if x=1 mod 3,
p_0(x)=(2^(a_0(x))*x-1)/3,
p_j(x)=4^j*p_0(x)+(4^j-1)/3,                    j>=0.
```

These are exactly the odd predecessors of `x` under the accelerated odd
map `U(y)=(3y+1)/2^(v_2(3y+1))`. The corresponding shortcut word is
`1 0^(a_0+2j-1)`. Each quotient is the actual integer quotient, with the
literal subtraction of one retained.

Define `G(x)` to be the smallest `p_j(x)` not divisible by three. It is
`p_0(x)` unless that is divisible by three, in which case it is
`p_1(x)=4p_0(x)+1`. Thus it always exists, uses exponent at most four,
and remains a positive odd ternary unit. This is a constructed transition,
not a statement that the state space is finite or that the state decreases.

For a fixed original bound `n`, the terminal-aware greedy controller at `x`
first accepts if `x<n` or `p_0(x)<n`. Only if neither holds does it move to
`G(x)` and repeat. The first test allows an empty continuation. The second
accepts a terminal predecessor divisible by three: excluding those seeds
would be an avoidable loss. Such a predecessor cannot support another odd
inverse, since all its doubled ancestors remain divisible by three.

This controller permits arbitrarily many nonperiodic inverse choices. Its
claimed local supplier would say that, whenever a smaller seed reaches this
actual endpoint, the controller eventually finds one. That supplier is false.

## A finite invariant proves an all-length failure

Take original source `n=63` and actual endpoint

```text
T^39(63)=911=T^41(27).                              (1)
```

The literal words and carries are retained in
`evidence/assets/witnesses.json`. Every source state through time 39 is at
least 63. The source has initial depth six and is divisible by three, so
its direct ancestors are only its repeated doubles. In particular the join
in (1) is at a later source endpoint, not a smaller direct predecessor of
63. The initial state 63 is pd against its entire terminating future, as
checked through the two-cycle. Neither seed satisfies H1.

Here is an all-length certificate for the controller's failure. Let `W` be
the finite set in `evidence/assets/witnesses.json`, under `greedy_invariant`.
The checker establishes these exact properties:

1. `W` contains every positive odd ternary unit `x` with `x<63` or
   `p_0(x)<63`.
2. For every positive odd `y` in `W`, if `G(U(y))=y`, then `U(y)` belongs
   to `W`.
3. `911` does not belong to `W`.

Property 1 has a finite reduction: `p_0(x)<63` implies
`x<=(3*62+1)/2`; thus its full domain is checked, not sampled. Property 2
is a finite closure check on the retained set. For an odd endpoint,
`G(x)=y` implies `U(y)=x`, since the odd part of `3y+1=2^a x` is exactly
`x`. Therefore if `x` lies outside `W`, then `G(x)` also lies outside `W`.
Otherwise property 2 would put `x` in `W`.

Starting at 911, every greedy iterate consequently stays outside `W` and
every terminal test fails. This proves failure for every number of inverse
steps. It neither relies on detecting a cycle nor treats a non-hit before
a cutoff as an absence theorem. Meanwhile (1) is an actual smaller join
with changed source and candidate times.

The set was discovered by following successful small terminal states forward
under `U` while the edge remains selected by `G`. Its discovery is not the
certificate: the three displayed properties are checked directly from the
retained integer set.

## Post-mortem

The controller minimizes the next positive inverse state and avoids dead
multiple-of-three intermediates. Both operations are locally meaningful, but
numeric order does not preserve the phase needed by a later inverse. A larger
intermediate can have a smaller ancestor unavailable through the chosen lower
one. The terminal-aware repair avoids the trivial error of discarding a small
multiple of three and still fails at (1).

This refutes preservation of existing joins at a specified actual endpoint.
It does not prove that the greedy rule fails at every endpoint of this source,
or that a whole-H1 argument cannot force a successful earlier endpoint. It
also does not exhibit a natural H1 seed. The appropriate retry is to retain
phase information when comparing states, not to extend the depth of the same
greedy run. [Phase transport](phase_transport.md) gives that retry's exact
odd-count horizon and its own counterfamily.
