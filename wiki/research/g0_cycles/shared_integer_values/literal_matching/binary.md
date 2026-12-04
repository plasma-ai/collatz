---
name: research/g0_cycles/shared_integer_values/literal_matching/binary
desc: Literal Boolean transport retains every phase; a terminating dominating state defeats monotone support, while signed charges remain detectors.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/literal_matching/binary

***

[[theory/g0_cycles/L8665_literal_binary_transport/_index|L8665]] gives
a deterministic machine with E+K bits for the same cyclic unit rows.
It reaches zero exactly when their positive rational solution is an
ordinary integer cycle. This is an explicit setting for an initial-state
inequality, not a proof of nontermination.

## A monotone separator fails

Consider a real-valued function F on all states, coordinatewise
nondecreasing in their bits, constant on every transition, with F(0)=0
and F(unit)>0. Such an F cannot exist for the word below:

```text
z=(27,41,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593),
e=(1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,6).
```

This is a connected integer floor return, with K=17, E=27, D>0 and
all ceiling caps. Every row is literal except
3*593+1=64*27+52. Its actual unit successor is 445. The corresponding
unit rational solution is strictly above z at every phase, starting
at 246146159/5077565. It is not an integer unit cycle.

In the binary machine, initialize every current bit and carry to one.
For a remainder R at row i, insert its column-j bit into the older
buffer bit of phase i+1 at delay e_i-j, for 1<=j<e_i. These older
bits represent the output-side remainder in that same row. The
resulting state dominates the unit state coordinatewise. Its future
current bits are exactly the binary digits of z, and its full state
vanishes within 16 transitions.

For an explicit encoding, place the current bit in the least significant
position of each phase buffer, concatenate buffers in phase order, and
then append the carries. The unit state is 17592177049281; the
dominating terminating state is 17592177049303. The
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence]]
reconstructs every digit, not just these encodings.

Transition invariance gives F(dominating)=F(0)=0, while monotonicity
would give F(dominating)>=F(unit)>0. This contradiction defeats exactly
the proposed monotone separator. It does not defeat a signed or
source-sensitive inequality on a smaller reachable set.

## The signed repair detects the denominator

L8665's integer charge J satisfies 2J(next)=J-D b'_0. For any odd
divisor d of D, the residue of J is divided by two at each transition.
In the domination example d=5 gives initial unit charge two and
dominating-state charge zero. The signed charge therefore distinguishes
this pair without ignoring the matched phases.

At precision p, J=(C-Dr_p)/2^p. If D divides C, every charge modulo a
divisor of D vanishes initially. The charge does not supply a new
constraint excluding the integer branch. A separator obtained by
enumerating the entire zero basin likewise still needs a uniform reason
the unit state is outside it.

All states of the machines for words (1,1,3), (1,1,1,4) and (1,2,1,3)
are checked: their state counts are 256, 2048 and 2048, and their
initial charges are respectively 2 modulo 5, 9 modulo 47 and 19
modulo 47. Complete GF(2) systems for invariant multilinear polynomials
give least separating degrees 6, 10 and 10. Every smaller degree is
tested. The word (2) admits no separator because its initial state
actually reaches zero. These finite degree calculations do not rule
out an adaptive signed construction.

## Controls

The digit recurrence is compared against independent rational
composition for 1^4 2^6, (1,1,1,4), the seven capped transients and
all 428 positive-gap necklaces of lengths two through eight with
E<2K and minimum rational value greater than one. Clearing the first
two rational words uses their actual offsets 499 and 47. The signed,
multiplier-five, offset-five and offset-59 integer cycles are tested
with their actual forcing and multiplier. Each extinguishes in its
own native addition equations.
