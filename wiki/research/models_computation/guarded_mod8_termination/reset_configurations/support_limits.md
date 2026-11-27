---
name: research/models_computation/guarded_mod8_termination/reset_configurations/support_limits
desc: "Fixed-modulus finite-chain limits do not identify actual guarded endpoints or control a growing modulus; killed boundaries remain separate."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# research/models_computation/guarded_mod8_termination/reset_configurations/support_limits

## Exact finite-state statements and their limits

### The true finite-state statements

For a fixed odd modulus q and a fixed finite reader, append the arithmetic
state x -> 2x+b modulo q and any length class. Fair bits give a finite
Markov chain. Decompose it into transient states and closed irreducible
classes. Transient mass decays exponentially; on each closed class the
law converges along its period classes to the stationary law, with the
appropriate absorption weight. Conditioning on an attainable residue
with positive limiting probability gives the corresponding ratio. This
proves positive limiting masses exactly on that support, at FIXED q.

Likewise, if W0 returns a specified Lambda-state, repeat it enough times
to make its length even and a multiple of every positional period. Then
repeat the resulting word W1 a multiple of all accumulated group orders
and of 3^M. The group coordinates return. If t=|W1| is even, LTE gives

    v3((2^(kt)-1)/(2^t-1))=v3(k),

so its inserted value is zero modulo 3^M and 2^(kt)=1 modulo 3^M.
At an insertion position above bit zero the parity is unchanged as well.
This proves IC for that returning state. Recurrence is only a way to
obtain W0, not permission to choose an arbitrary nonreturning word.

### Two failures in its proposed application

1. The full wall numeral is not a fair word conditioned only on its top
   bit, parity, and value modulo 3^M. For the K6 endpoints the first two
   parities are 11, so every endpoint is 3 modulo 4. A four-state reader
   of value modulo 4 therefore outputs 3 with probability one. Fair
   canonical odd words conditioned on any fixed odd modulus have
   residues 1 and 3 modulo 4 with limiting probabilities 1/2 each.
   The claimed actual-word PF identification is false. One must first
   analyze the variable TOP and then append the fixed rational suffix.

2. The variable top in L1222 is `q_j=6 a^(Rj) V+c_j`, with `a=3^k`.
   Its progression modulus contains `3^(kRj+1)`. Thus M grows linearly
   with R, even though the quotient's exponent v in L1221 is fixed.
   The assertion that the fixed-M argument suffices because v is
   fixed confuses those different exponents. Finite-chain convergence
   supplies no uniform bound for n=O(RL), M=kRj+1.
   [[theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_index|L1228 supplies an exponential twist bound and full-fiber repair]]; a general Lambda-reader does
   not yet have one here. Taking a vastly larger top length is not an
   automatic repair: the count-discrepancy error must remain small
   compared with the R-sized drift.

Finally, IC concerns the returning state supplied to it. A crossing may
enter a different internal Lambda-state from the state reached by the
actual prefix. There need not be any nonempty word fixing both. The
last-bit reset automaton itself, with 0 and 1 acting as constant maps,
has no nonempty simultaneous return for its two distinct states.
L1228 avoids this false inference by allowing motion within the proved
compatible fiber. A general Rees reader still needs its corresponding
support-closure argument, or a different nonnegative expansion.

## Rank-one base example

The three-state example A0=(012), A1=constant 0 is a complete deterministic
unambiguous component. Its monoid consists of the three powers of A0
and the three constants. Its minimum rank is 1. Its minimal ideal is
the three constants, with TRIVIAL maximal groups, not C3. Its state
after a 1 is the length of the subsequent zero run modulo 3. The
stationary probabilities are `(4/7,2/7,1/7)`, not uniform. Arbitrarily
long zero runs avoid the minimal ideal, exactly as intended by the test.

The simplest one-crossing tests do not fail:

- From a scalar permutation block with both digits 1 into this component,
  write t_b for the crossing row and beta for the terminal vector. On
  every word ending in 1, all crossings before the final position have
  contribution `row_sum(t_b)*beta_0`, since the final diagonal 1 resets
  every entrance state to 0. The final crossing has contribution
  `t_1 beta`. This is an EXACT linear count formula regardless of all
  intervening zero-run lengths.
- In the reverse direction, canonical leading 1 resets every initial
  state. The remaining value is exactly a nonnegative combination of
  counts `(previous reset state, next bit)`, plus the fixed first-bit
  term. The top rates are `2/7,1/7,1/14` per bit in states 0,1,2.
  On the actual K6 tail the six counts are
  `(155928,155927,77963,77965,38982,38981)` per 545746 bits.
  Every bracket is positive; the least rational lower bound is
  `41198823/955055500`. The finite-state prefix estimate applies, and
  no terminal reader matching is needed because the endpoint block is
  scalar. Thus this specified crossing has the desired comparison.

These formulas explain why this test cannot decide the general cocycle
question. They do not show that every long non-K contribution vanishes
at highest degree. Individual waiting lengths can all contribute at
the same degree; in this test their SUM collapses by the rank-one reset.
For multiple nonlocal components a nonnegative summed kernel is the
appropriate candidate, rather than assuming a fixed two-bit formula.



## Unbounded killed boundaries

In L1217 the heavy diagonal is H0=2S, H1=0. Its products on 0^r have
weight 2^r. Even its Boolean support monoid contains zero. Thus neither
unkillability nor the bounded-product hypothesis holds. On its actual
SCCs (the swapped pair and the fixed phase) the word 1 still kills
internally; killing is NOT necessarily an exit from that component.
The nonzero-minimum-ideal hypothesis of
[[theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_index|L1229's unkillable factorization]] is absent.

The literal support-intersection test is easy and positive. The first
crossing 1 takes a_0 to h_0. An odd number r of internal zeros takes it
to h_1 with weight 2^r. The final crossing 1 takes h_1 to the accepting
b_1. Thus the word `1 0^r 1` has this positive accepted path. For odd
r>=7 it represents `n=2^(r+1)+1`, a unit modulo 3; the first five
shortcut values have residues 1,2,1,2,1 modulo 8. It is an actual finite
guarded positive numeral, and its size can exceed any H. The internal
word 1 still kills the heavy diagonal, despite the crossing uses of 1.

This establishes a concrete boundary witness for that automaton, not a
common configuration at all endpoints of a comparison wall. L1217's
fixed-carry buffer argument already supplies the stronger relevant
multi-endpoint statement for this example. Its iid weighted macro mass
is 1/24 per zero-run length, so the bounded-killed resolvent diverges;
[[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226 explicitly excludes these unbounded products]]. The general killed-boundary input remains:
find a common accepted boundary template on the actual arithmetic
support and a positive relevant coefficient before applying any
interior comparison. Finite support intersection for a specified word
does not prove its availability on every needed actual endpoint.
