---
name: research/models_computation/finite_binary_carry_surgery/seam_failures
desc: "Precise limits of fixed-word and sparse seams, a failed local compensation walk, and carry chains that do not determine endpoints."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# research/models_computation/finite_binary_carry_surgery/seam_failures

Use the notation of
[[theory/models_computation/L5200_finite_carry_cylinder/_index|L5200's finite diagram]].
These are limitations of specified operations, not a refutation of the
positive-integer cycle target.

## Fixed parity and untouched rows

A parity word of length p with k odd letters has affine map
F_w(z)=(m^k z+B_w)/2^p. For odd m>=3 the denominator 2^p-m^k
is nonzero, so its cyclic fixed point is unique. A column operation
that keeps the bottom parities cannot change the labels of a valid cycle.
Repeated zero columns do exist, including above {1,2}; deleting only
zero padding does nothing.

For an operation that deletes columns above the bottom, lowers retained
high digits by h>0, and permutes their times, use the total binary mass
sum_t n_t. It strictly decreases if a nonzero digit is deleted or lowered.
This contradicts fixed-word uniqueness. A time twist need not lower each
individual mixed row, so a per-row monotonicity argument is unnecessary.

If two cycles of a deterministic map share a label, they are the same
orbit. Consequently every strict maximum descent changes every old row
label; preserving even one whole row prevents it.

For one antidiagonal strip deletion, delete d consecutive phases of
u=t+j, periodically in time, leaving period P=p-d. If source labels are
below 2^L and P>=L, the kept stretch has length at least L. Its first new
row uses consecutive old antidiagonals for j=0,...,L-1; every higher
digit is zero. This row equals an old label. Such a strip cannot produce
a different cycle. The argument bounds this one-strip operation, not
the total period of an arbitrary selector with many jumps.

## Separate matching versus compensation

With the selector construction of
[[theory/models_computation/L5201_compensated_carry_reassembly/_index|L5201]],
matching each old outgoing carry chain to the next selected incoming
chain, and keeping every active multiplier, is sufficient. For an isolated
seam from old antidiagonal u1 to u2, this says
D_(u1)=D_(u2), and every changed multiplier acts only on a zero digit.
In the one-seam window, the latter condition is
e_(u1-i)=e_(u2-i) or n_(u2-i)<2^i for the transplanted high parts.
The zero top makes such vanishing meaningful.

Separate carry and multiplier agreement is not the exact local condition.
An old tile with multiplier 1, input bit 1, incoming carry 0, output
bit 1 and outgoing carry 0 is valid. Changing its multiplier to 3 and
outgoing carry to 1 gives another valid tile with the other data fixed.
This refutes a local necessity claim. It does not exhibit a different
complete cyclic output, nor prove that global cyclicity never forces
separate agreement.

Pairwise candidate edges can be computed before testing their older
parities. For a proposed edge u->v and j>=1, define

    R_j=A_u(j-1)+2D_v(j+1)-D_u(j).

If A_u(j)=0 require R_j=0. If A_u(j)=1 require R_j in {1,m};
its value specifies whether the new parity at depth j must be even or odd.
The bottom requires 2D_v(1)=(m+s)A_u(0).
All these requirements must agree with one globally selected history.

For the 3x-1 cycle ordered as

    17,25,37,55,82,41,61,91,136,68,34,

the edge 0->8 passes these pairwise tests. The selector (0,8,9,10)
fails nonetheless: on edge 8->9 the depth-2 requirement is odd, but
the selected older phase is 10, whose label 34 is even.
This is an exact failure of local compatibility as an existence supplier.

## A carry chain needs its parity history

The finite positive integer trajectory windows

    7,11,17,26,13,20,10,5,8,4
    9,14,7,11,17,26,13,20,10

have the same incoming antidiagonal segment
D=(0,1,0,0,1,0,0,0) at their right ends. All displayed labels are below
2^8, so the reconstruction starts at an actual zero high quotient.
Yet their endpoints are 4 and 10. The preceding multiplier at a
zero-carry position differs. These are open time windows, not a
counterexample assuming a single closed source orbit.

Even cross-cycle uniqueness of D fails in a positive offset family.
For 3x+55, the complete cycles are

    41,89,161,269,431,674,337,533,827,1268,634,317,503,782,
    391,614,307,488,244,122,61,119,206,103,182,91,164,82

and

    65,125,215,350,175,290,145,245,395,620,310,155,260,130.

Their chains at 634 and 310 are both D=(0,16,8,3,0,3,0,2).
Thus a reconstruction that drops the parity history is false on this
broader cyclic domain. No universal within-cycle injectivity theorem
is proved here.

## Scope of counting

A least cycle with maximum M<2^L has p<=M. Counting all ternary carry
strings of length comparable to L does not force a repeated chain among
those p phases. This rejects that ambient-alphabet pigeonhole argument.
It does not exclude a stronger theorem using an arithmetically restricted
alphabet or another global invariant.
