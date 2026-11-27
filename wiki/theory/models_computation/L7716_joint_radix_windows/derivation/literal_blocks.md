---
name: theory/models_computation/L7716_joint_radix_windows/derivation/literal_blocks
title: "Compatible literal blocks on one integer"
desc: "Escalating odd runs keep finite binary budgets and chosen ternary component prefixes fixed at all measured endpoints."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Compatible literal blocks on one integer

***

This construction combines the
[[theory/models_computation/L7716_joint_radix_windows/derivation/concentration|uniform head estimates]] with
[[theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails|exact periodic-tail counts]].
Here 1 denotes an odd shortcut branch and 0 an even branch. The branch
word is always realized by one positive integer with its full parity guard.

Fix the finite union P of every valuation centre used by a proposed tuple.
Choose a positive integer o such that

```text
p_o=-1-2^o/3^o
```

is not in P; these points are distinct. Use the macroblock

```text
B_i = 1^o 0 1^(j_i) 0^(h_i).
```

A source that follows this block satisfies

```text
n_i == p_o (mod 2^(o+1+j_i)).
```

For all sufficiently large j_i, therefore,

```text
v2(n_i-p)=v2(p_o-p)       for every p in P.
```

These are exact, fixed values, including at successive *measured*
endpoints. Append one further fixed initial guard of the same form after
the last measured block to impose the same values at that last endpoint.
This guard is finite; alternatively a further long macroblock could be used.
Its length is counted in the initial precision K.

At the target of B_i the last j_i ternary digits satisfy

```text
2^(h_i) n_(i+1)+1 == 0 (mod 3^(j_i)).
```

They are a segment of the periodic ternary expansion of 1/2^(h_i), with
the exact phase determined by j_i. The possible phases are rotations of
one period, since the numerator is 3^(-j_i) modulo 2^(h_i). For each
fixed h_i, a boundary rotation changes a rate estimate only by a bounded
amount. The exact remainder count in the linked periodic-tail derivation makes the fixed-window law approach uniform as h grows.

For the min-plus class in the min-plus concentration derivation, the free-path rate rho_h on this period tends
to mu: the lower block bound uses g, the upper bound uses the reset bridge
and tau, and the partition is averaged over all block offsets. For the
deterministic machines in the deterministic concentration derivation, use A_ell and B_ell and average over all
offsets. As h grows, their periodic block means approach their uniform
means; those bracket mu ell within O(sqrt(ell)). Letting ell grow shows
that both extremal periodic rates tend to mu. This is uniform over all
starting states in C and cyclic digit phases. A particular period need
not make those states communicate with each other.

Reversing the digit period preserves its fixed-block counting law. The
same estimates therefore apply when a word machine reads from the least
significant end. The lower and upper head block estimates in the concentration derivation
are likewise insensitive to the reading direction.

The h_i can also keep all measured endpoints in one chosen canonical
ternary prefix interval. Let theta=log_3 2. Given any small eta>0, choose
a finite set of integers h>=h_min whose rotations h theta modulo one
form an eta-net. Such a finite set exists by irrationality of theta:
pigeonhole gives an arbitrarily small nonzero rotation, and finitely many
of its multiples cover the circle. Starting the list at h_min merely
rotates the net. After j_i is fixed, choose h_i from this finite set so that
the distance from K_i theta to an integer is at most eta, where K_i is
the cumulative number of native steps. Then multiplication by

```text
3^(J_i)/2^(K_i)
```

preserves a smaller interval strictly inside the desired prefix interval,
up to its ternary power. The affine offset is negligible uniformly because
the initial length L is much larger than K=O(s0). Shrinking that interval
once absorbs this offset. This gives the common prefix with actual integer
inequalities, not with an assumed equality of mantissas.

Choose n_0 in that interval with the entire parity word's residue modulo
2^K, and additionally n_0==1 mod 3. All its iterates are then positive
units, and n_0/2^K tends to infinity, so none of the checked steps encounters
the halt. If J_i and K_i are cumulative odd and total counts before endpoint
i, all realizations have the form

```text
n_i = r_i + 3^(J_i+1) 2^(K-K_i) t.
```

After stripping the fixed last J_i+1 ternary digits, its head is an AP
of modulus 2^(K-K_i), with interval width logarithm

```text
L-theta K_i+O(1).
```

The extra one trit accounts for n_0==1 mod 3; it avoids falsely applying
coprime-radix counting to a progression whose modulus still contains 3.
These are the heads to which the concentration estimates apply. One parameter t determines
every endpoint and all intervening states.

For a least-significant-first machine, a common low prefix can be imposed
at the same time. Choose a unit residue a modulo 3^r spelling a prefix
that enters its desired closed component. Powers of two run through all
units modulo 3^r: their order is 2*3^(r-1), since the binomial expansion
gives v3(2^(2*3^k)-1)=k+1 by induction. Thus choose h in one residue
class modulo 2*3^(r-1) so that -2^(-h)==a mod 3^r. Multiples of
theta along that arithmetic progression are still an irrational rotation,
so the finite-net selection of h also works with this restriction. Impose
n_0==a mod 3^r in the initial CRT choice. Every later measured endpoint
then has the same low prefix once j_i>=r. The head formula becomes

```text
n_i=r_i+3^(J_i+r) 2^(K-K_i)t,
log_3(head interval width)=L-theta K_i+O(1),
```

with fixed tail length J_i+r. In particular no factor of three is left in
the head modulus. For a tuple containing both reading directions, take
the product of machines separately for each direction, and impose both
its common high and its common low prefix. A least-significant-first path
reads the fixed tail before the head; this changes only the order of the
two cost bounds, not their sums. Its component is entered before the long
periodic portion, and remains closed thereafter.

## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
