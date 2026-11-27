---
name: theory/models_computation/source_elimination/L12887_original_bank_separation/_proof
title: "Original-bank payment separates identical finite histories: proof"
desc: "A smaller OOE predecessor pays one huge ordinary input; a distinct input preserves the tested binary history but escapes clock-zero payment and the complete stated finite inverse bank."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Original-bank payment separates identical finite histories: proof

***

The ordinary family and its entrance are derived in the linked
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/traces|entrance and trace page]].
All uses of payment here are conditional on strong induction on the
unchanged original n. They do not assert an unconditional certificate
that each new smaller q converges.

## Ternary guard and the paying word

Put D=243*2^3940, so N=527+D*t. The elementary ternary lifting
formula gives v3(2^D-1)=1+v3(D/2)=6. Binomial expansion modulo
3^8 therefore shows that n(t) is affine in t modulo 9. Exact modular
powers give the constant 8 and coefficient -1. These two finite
integer equalities, as well as all nine residues, are recomputed by the
evidence entry point; the enormous integer 2^N is never expanded.

For an odd n=4 modulo 9, n>=13 and

```text
q=(8n-5)/9,
q --O--> (4n-1)/3 --O--> 2n --E--> n.
```

Each intermediate is integral with the displayed parity, q is positive
and odd, and q<n because 8n-5<9n. This proves a conditional induction
clause for every positive odd t=4 modulo 9. At t=7429 the formula is

```text
q=(4096*2^N-12677)/6561,
n=58 modulo 729.
```

The original clocks are source 0 and head 3. This head differs from
the distinguished p=2^(N-1)-1 used in the paired continuation.

## A different input with the same finite binary history

The binary isometry proved in
[[theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_proof|L12883's ordinary-guard calculation]] gives
v(t*)=v(7429) modulo 2^2048 for t*=7429+2^2048. Thus the same
2048 native letters on each side and the same corresponding affine
identities hold on this different ordinary input. The ternary formula
instead gives n(t*)=0 modulo 9, since 2^2048=4 modulo 9 and
7429=4 modulo 9.

Every predecessor of a positive multiple of 3 under shortcut 3x+1 is
its double. An odd predecessor would require 3q+1=2x, impossible
modulo 3. Doubling preserves divisibility by 3, so induction on the
inverse length gives exactly 2^j*n(t*), j>=0. None is smaller.
This is an all-length statement only at source clock zero. It does
not exclude a paid merger at a later source value.

## Complete finite inverse bank

The finite statement is a direct exact enumeration with a small
re-runnable implementation in evidence/util/full_bank.py under the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|shared evidence owner]].
Represent every state as the reduced triple (A,B,D) for
(A*2^N+B)/D. Forward parity is obtained by reduction modulo 2D.
At an integral inverse state x, the full set of immediate predecessors
is 2x and, only if x=2 modulo 3, (2x-1)/3. The latter is then a
positive odd integer. Its congruence is computed modulo 3D at the
full specified exponent N.

Enumerate both choices to depth 16 separately at each original source
clock 0,...,16. Equal affine triples are deduplicated at their first
appearance, retaining the shortest inverse length; every outgoing
branch was already considered from a shorter path, so this loses no
endpoint reachable within the bound. Price comparisons are exact:
subtract n=(512*2^N-1129)/729, compare slopes and constants, and
certify their resulting sign uniformly for N>=527. Every encountered
nonzero slope has that sign already at N=527 and then moves farther
from zero. Equal slopes are compared by the constant. Positivity is
certified by the same lower exponent. The checker fails if one of
these sign certificates is unavailable.

For t* all 17 source cuts and every inverse depth 1,...,16 are
exhausted, with no smaller positive donor and no source-only decrease.
The entry point checks that all widths were actually produced; it
does not read cached output. As a positive control, the same algorithm
recovers the OOE donor at depth 3 and source clock 0 for t=7429,
then replays every parity and its full affine equality. This finite
enumeration decides the stated bounded constructor only.

## Total odd work from an original at the late cuts

For a word with o odd letters taking a positive q<n to X, use
O(x)+1=(3/2)*(x+1) and E(x)+1<=x+1. Thus

```text
X+1 <= (3/2)^o*(q+1) <= (3/2)^o*n.
```

At the paired entrance X=1+v with
v=3^2479*(3^Delta-1)/2^3942. Every following positive native step
is at least a halving, so at source cut i<=2048,

```text
X_i > 3^(Delta+2479)/2^(3943+i),
n < 2^(Delta+527),
X_i/n > (3/2)^(Delta-5000).
```

For the last inequality it suffices that 3^7479>2^9470+i, uniformly
implied by 3^7479>2^11518. This finite integer inequality is checked
exactly. Combining the two displays forces o>Delta-5000.

This counts all odd letters from q. It is not an additional price
after a paid head's retained prefix, and it does not invalidate the
distinguished head, which already has a long prefix. It rules out
fresh complete short-word donors in that late window. Variable-length
words, later source cuts and originally paid long histories remain
available to the unresolved general constructor.

**Integrality and controls.** The two exponents specify two ordinary
positive integers, not one 2-adic trajectory. Native divisibility, the
integer inequality q<n and the full original word are indispensable.
OOE has affine map (9q+5)/8 specifically for 3x+1; changing the map
changes its guard and constant. The control cycles do not inherit a
universal paid predecessor clause from this calculation.
