---
name: theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction/_refutation
desc: "Syntactic heavy-wall relevance does not imply an obstruction on unit integers. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction/_refutation

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

### An explicit nine-state automaton

Use layers a, h, b, each with states indexed by r modulo 3. For a bit
e, write q=2r+e modulo 3. The nonzero transitions are:

    a_r --e, weight 1--> a_q
    b_r --e, weight 1--> b_q
    h_r --0, weight 2--> h_(2r)
    a_r --1, weight 1--> h_(2r+1)
    h_r --1, weight 1--> b_(2r+1).

Start at a_0 and accept only b_c. There is no internal h transition
on 1. For every canonical word w the value is exactly

    Y_c(w) = 1_[value(w)=c modulo 3] Z_int(w),

where Z_int is the sum of 2^k over zero runs between consecutive ones,
including length-zero runs. Each contributing path chooses its entry
1 and the very next 1 as its exit; the modulo-3 tracker is deterministic
on every layer, proving the formula.

Both outer layers are unkillable permutation SCCs with bounded internal
products. The middle SCCs are {h_0} and {h_1,h_2}, killed by 1; at h_0
the loop 0 has weight 2. The actions r -> 2r and r -> 2r+1 generate a
noncommutative group. This is an arithmetic support obstruction, not an
absence of noncommutative test examples.

### Literal candidate: FALSE

Take c=0 and U identically zero. Every n in Omega_H has Y_0(n)=0,
so the pair is lexicographically weak on every required step.

Nevertheless h_0 is deep on entry and exit and satisfies the stated
wall relevance condition. For any k>=1 and every sufficiently large
even S the word

    11 0^k 100 1^(S-3) 011

has an accepted path through h_0: stay in a on the first 1, enter h_0
on the second 1, read the heavy zero loop, and exit into b on the next
1. Its residue is 0 modulo 3. The word is in the exact syntactic wall
form required by (Rel), in one eventual suffix period class. Entry
and exit use the unkillable outer SCCs.

For example k=12,S=10 gives n=100668411 and Y_0(n)=4110. This is a
counterexample to the stated implication, because its
(Rel) does not require a unit-compatible accepted numeral. It is not
a termination certificate and does not conflict with L1211's stronger
actual joint-marker assumption.

### Unit-compatible repair: OPEN, and its supplied proof is false

Take c=2 instead. The words

    11 0^k 110 1^(S-3) 011

have the same deep heavy path, are 2 modulo 3, and belong to Omega_H
when S is sufficiently large and their size exceeds H. For k=12,S=10,
n=100670459 and Y_2(n)=4109. This supplies the stronger unit-compatible
wall relevance.

But every endpoint with j>=1 in the proposed family

    n_j = 3^(a j) 2^(s+(3a/2)(L-j)) t - 5

is 1 modulo 3. Hence Y_2(n_j)=0 for every choice of the random tails,
padding, t, L, and repetition counts. Its claimed positive acceptance
probability is exactly zero.

The failed step is the inference from marginal uniformity of a short
output word to a uniform conditional probability that it routes the
actual occupied state into the required state. The occupied state
depends on the remaining digits and can enforce the same congruence
as the carry. Independent input tail blocks do not make these routing
events independent. Averaging cannot turn their zero marginals into
positive ones.

Strong connectivity alone also does not provide a common route length
from all occupied states. In a two-state SCC where both letters swap
the states, the lengths from the two states to a chosen exit have
opposite parity. A fixed-length bottom word cannot route both. A
period class has to be feasible in the actual joint construction;
dividing a probability by the period does not prove feasibility.

This refutes the supplied proof after the natural unit repair. It does
not refute every possible unit-relevant version of the theorem: a
different guarded family or a different phase can move the modulo-3
target class. Its exact remaining obligation is to obtain positive
conditional accepted support in compatible arithmetic fibers for
arbitrarily long chains, rather than infer it from graph reachability.
