---
name: theory/g0_cycles/L2456_complete_long_binary_fold/_proof
desc: "The complete author argument, precise coverage and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2456_complete_long_binary_fold/_proof

***

Put B_k=1(10)^k, O=1, Z=10. An exit is a cyclic occurrence of 10.
The affine states are

    a(x)=(7x+5)/3, b(x)=(7x+2)/9.

## Complete rows and cyclic state assignment

The following table lists every source macro and both possible entry
states. Each row means sigma_next F_source=F_target sigma_entry.

| Source | Target from a | Target from b | Next |
| --- | --- | --- | --- |
| B_1 | 011 | 111 | a |
| B_k, k>=2 | 01100(10)^(k-2) | 11100(10)^(k-2) | b |
| O B_3 | 01011110 | 11011110 | a |
| O B_k, k>=4 | 0101111000(10)^(k-4) | 1101111000(10)^(k-4) | b |

The k=1,2,3,4 base rows are exact affine identities. The loop
b Z ->10,b proves the two infinite row families for every k;
the proof does not extrapolate from a cutoff. The evidence checks
the base identities, this loop and the complete boundary rules.

Assign the state before a macro to be a when its predecessor is
B_1 or O B_3, and b otherwise. Every row ends in the assigned state
of the next macro. This is a complete one-turn cyclic state law for
arbitrary mixtures and run lengths.

## Exact exit saving

Source macros start with1 and end with0, so no source exit crosses
a macro boundary. Their exit counts are k. A target ends with1
exactly for B_1 and starts with0 exactly from a. Consequently a
target boundary exit occurs exactly after B_1. Internal target
counts are 0 for B_1, k-1 for B_k with k>=2,2 for O B_3, and
k-2 for O B_k with k>=4. Summing gives exactly

    saving=#(B_k,k>=2)+#(O B_3)+2#(O B_k,k>=4).

If the saving vanishes the source consists only of B_1 copies,
whose conductor8^n-9^n is negative. Thus a positive source saves
at least one exit. The entire grammar is covered; O B_1, O B_2
and multiple consecutive O symbols are outside its alphabet.

## One source turn and ordinary transfer

For a literal bit word v of length A and K ones, write
F_v(x)=(3^K x+N(v))/2^A and Delta=2^A-3^K. Closing a state
chain sigma_(i+1) F_source=F_target sigma_i in one source turn
forces the same total K and A: state slopes change by 3^(f-e)
and return to their starting value. Its constant identity is

    N(target)=alpha N(source)+beta Delta,

where sigma_0(x)=alpha*x+beta has coefficients in Z[1/3].
The actual ordinary source has Delta dividing N(source), and
gcd(Delta,6)=1. Its target value is both in Z[1/3] and a rational
with denominator dividing Delta, so it is an integer. Every target
intermediate vertex is likewise integral: its denominator can divide
only powers of six and the same conductor. The word supplies its
literal parity at every step. Since Delta>0 and its numerator is
positive, the whole target cycle is positive.

Every source macro here has A<2K, and summing preserves that strict
inequality. The target therefore cannot be a repetition of the trivial
10 cycle. Taking its primitive root cannot increase its number of
presented exits. A strict saving contradicts selection of a nontrivial
ordinary source with least primitive exit count. A periodic extension
used only to read a short cyclic context does not repeat the actual
source turn or manufacture a rank saving.

## Controls and standing

The negative P=110 cycle has zero saving and is not excluded.
Changing the multiplier changes the affine constant in these rows;
the mu7 row does not intertwine the corresponding multiplier-five
branches. The positive 3x-1 cycles through 5 and 17 and positive 5x+1
cycles through 13 and 17 are retained in the evidence. The ordinary
conductor and positive-source sign are essential to the descent.
No ordering of unfurled paths or bounded open-path coalescence is used.

**Verification record.** Complete author argument and exact finite
row/boundary evidence. No independent review is recorded.
