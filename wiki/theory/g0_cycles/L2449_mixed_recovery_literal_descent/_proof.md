---
name: theory/g0_cycles/L2449_mixed_recovery_literal_descent/_proof
desc: "Exact complete window identities, full-conductor integrality and a strict primitive exit comparison."
tags: []
sources: []
created: 2026-10-27T18:19:39Z
updated: 2026-10-27T18:19:39Z
---

# theory/g0_cycles/L2449_mixed_recovery_literal_descent/_proof

For a positive exponent word w=(a_0,...,a_(K-1)), let A=sum a_i and
f_w(x)=(3^K x+N(w))/2^A, with letters applied from left to right.
The recurrence for appending a letter is

    N(w,a)=3N(w)+2^A,   A(w,a)=A+a,   N(empty)=0.

The conductor is Delta=2^A-3^K. A positive periodic source has Delta>0.
Every N(w) for a nonempty positive word is positive and odd.

## Complete window identities

Use the words in the statement and put

    R=(2,1,1,2,1,2,2,1,2,1,4,1,1,2,1,2,1,8,1),
    T2=(1,1,2,5),1^3,2,1^12,R,
    T3=(1,1,2,5),1^6,3,1^11,R.

Commas between words denote concatenation. Put H=(9x-11)/8,
M2=(x+2)/3 and M3=(x+3)/2. Direct affine composition, or the
displayed numerator recurrence, gives

    H f_P = f_(2,1) H,             H f_Q = f_(1,1,3) H,
    M2 f_(P J P^2 Q) = f_(1,1,2,5,1,1,1,2) H,
    M3 f_(P J P^3 Q) = f_(1,1,2,5,1,1,1,1,1,1,3) H,
    H f_V = f_(1^12 R) M2 = f_(1^11 R) M3.

Thus H f_B2=f_T2 H and H f_B3=f_T3 H. The middle states are
used only inside the two windows; every window boundary has the same H.
Their ordinary guarded path construction is also given in the
[[research/g0_cycles/integral_return_folding/defect_transport/_index|state
account]]. For the theorem, complete affine identities and cyclic
integrality suffice; no additional open-path guard is assumed.

| Source | Target | K | A | Source exits | Target exits |
| --- | --- | --- | --- | --- | --- |
| P | (2,1) | 2 | 3 | 1 | 1 |
| Q | (1,1,3) | 3 | 5 | 2 | 1 |
| B2 | T2 | 39 | 62 | 23 | 12 |
| B3 | T3 | 41 | 65 | 24 | 12 |

Each target is a complete positive exponent word with the same separate
K,A as its source. Replacing the blocks in the assumed complete cyclic
parsing therefore produces a whole target t with the same K,A and

    H f_w=f_t H,       8N(t)=9N(w)-11Delta.        (1)

Exits add over blocks. At least one saving block is assumed, so
t has strictly fewer presented exits than the primitive source w.

## Ordinary closure and primitive descent

The source is one positive integer cycle, so Delta divides N(w).
Since Delta is odd and coprime to three, (1) implies Delta divides
N(t). The fixed point N(t)/Delta is consequently a positive odd
integer. If t begins with a and t' is its cyclic rotation by one
letter, the numerator recurrence gives

    2^a N(t')=3N(t)+Delta.

Since Delta is odd, divisibility passes to N(t'). Applying this to
every rotation makes every target odd vertex a positive integer.
The affine branch equations then give the prescribed exact valuations:
each quotient is odd, so no additional power of two is omitted.
This is the point where a single ordinary closed source is essential;
a legal open path or a positive rational fixed point does not suffice.

Every source macro has A<2K, so the complete word and its target do
also. The only positive odd fixed point of the accelerated 3x+1 map
is 1 with exponent 2: from (2^a-3)x=1, positivity and integrality
force x=1 and a=2. A presentation of its cycle has A=2K. The
constructed target is therefore nontrivial. Its primitive root has
no more exits than the presented target and hence strictly fewer than
the original primitive source. This proves the statement.

## Scope and controls

A least-exit countercycle cannot admit this parsing. The theorem does
not provide a parsing for every source or claim that the displayed
positive rational fixed points are integer cycles. It allows several
nonoverlapping B2/B3 windows, but makes no assertion about an arbitrary
overlap or the unbounded j=1 family.

The numerator identities here use multiplier 3, forcing +1 and H.
Under forcing -1 the affine offsets change sign and the nontrivial
base-cycle comparison is different. Multiplier 5 changes the identities.
The positive 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13
and 17 remain literal controls. No path ordering, alias-free coding,
height ceiling or bounded post-cut continuation is used.
