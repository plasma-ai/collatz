---
name: theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_proof
title: "Proof of the finite first-departure reduction"
desc: "Critical inverse cycles partition every native word; shadow efficiency bounds the remaining reserve and full word counts."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# Proof of the finite first-departure reduction

***

The generic assertion uses N>=6 divisible by 6, A=2N/3+2,
y=3^A-10 and positive R<2^N. All words use E(H)=2H-1 and
O(H)=2H/3 on positive integer shifted ranks, with the whole divisor
required. Here e is an integer upper bound for excess odd letters.

## 1. The complete first-departure partition

The native critical inverse cycle is OOE. After k complete cycles,

    H=2^(3k)*3^F-9, F=A-2k.

While F>=2, the two O steps and the following E have shifted shadows
-9,-6,-4,-9. At the first two phases E is the sole alternative letter.
At the third phase O is impossible while the remaining power of3 is
positive, since its shifted shadow is -4 mod3. The alternatives are:

    exit20: (OOE)^k E,
      H=2^d*3^f-19, d=3k+1, f=A-2k even >=2;
    exit14: (OOE)^k O E,
      H=2^d*3^f-13, d=3k+2, f=A-2k-1 odd >=1.

Both use A-f O letters. If no departure has occurred before all A
O letters are consumed, the word has reached

    H0=2^(N+2)-4

by (OOE)^(N/3) OO, of length N+2. All further choices belong to H0.
This partitions native WORDS; no colliding endpoint is pruned.

Every prefix on the critical path costs more than2^N. Indeed its
homogeneous leading term is at least8*2^N, 2^(N+5/2), or4*2^N,
respectively at its three phases, and the subtracted constants are
9,6,4. These inequalities hold already for N>=6. Thus an affordable
endpoint must occur in one of the stated departing subtrees or after H0.

## 2. Exact shadow efficiency at the two exits

For U(a)=a/2 on even a and (3a-1)/2 on odd a, completing all paths
from1..8 shows they avoid14, and the path from9 reaches14. Completing
all paths from1..19 shows they avoid20. Consequently every positive
ancestor of14 is >=9, and every positive ancestor of20 is >=20.
Every even ancestor is at least twice the corresponding minimum.
With z=a-1, telescoping along any finite path to the indicated anchor
gives, for p odd and q even letters,

    anchor20: (3/2)^p*(19/39)^q <=1;
    anchor14: (3/2)^p*(8/17)^q <=13/8.

The exact inequalities

    3^16*19^9 > 2^16*39^9,
    3^15*8^8 > 2^15*17^8

imply q>9p/16 for anchor20 when p>0 (q>=0 when p=0),
and q>8p/15-1 for anchor14. No claim about general U convergence is used.

At a positive full state H=2^d*3^f-z0 from either exit, these ordinary
shadow estimates apply until and including its f-th further O. The
homogeneous term is still an integer multiple of3 before every such O,
so full integrality forces shadow integrality. Beyond that boundary,
only the FULL positive rank will be used.

For every word with p O and q E, the all-O-then-all-E ordering minimizes
the affine output. Its leading term is L=2^(d+p+q)*3^(f-p), and

    H_out >= L-2^q*((2/3)^p*z0+1)+1.

For p<=f the relative loss is at most (z0+1)/2^(d+f).
Here d+f>=A+1>=7 and z0<=19, so it is <1/2, without any E cap.
Using 3^16>2^25 and3^15>2^23 yields throughout these prefixes

    exit20: H_out >2^(d+25f/16-1)=2^(N+3+f/16);
    exit14: H_out >2^(d+23f/15-2)=2^(N+3/2+f/30).

The first estimate includes p=0 by its direct leading comparison.
After the f-th O, each further O multiplies the full positive rank
by2/3 and each E increases it. Since3^10<2^16, at most e further O
letters lose fewer than3e/5 binary bits.

## 3. Finite window and full even-letter bound

Fix an integer e>=0 and consider ANY affordable native donor at y
whose entire inverse word has at most A+e O letters. The partition
and Section 2 imply that a first departure can only have

    exit20: 5f+240 <48e;
    exit14: f+45 <18e.                                (D1)

In particular f<10e and f<18e respectively. For e=0 neither exit is
possible, and no further O is available after H0; hence every donor
at y must have strictly more than A odd letters. This conclusion is
local to this y and unchanged price; it is not a claim about all sources.

Suppose now e>=1 and N>=10e+3. After the exit the remaining O budget
is p<=f+e. Within the window (D1),

    d+f=N+4-f/2  (exit20),
    d+f=N+7/2-f/2 (exit14),

is at least e+6. The same holds at H0 with d=N+2,f=0,z0=4.
For p<=f+e, the relative loss in the reordering lower bound is

    <= (z0+(3/2)^e)/2^(d+f)
    <= (19+2^e)/2^(d+f) <1/2.

Thus, even after the shadow reserve is exhausted,

    H_out >2^(d+q+f-(3/5)e-1).

Affordability H_out<R<2^N forces

    q < f/2+(3/5)e-3       (exit20),
    q < f/2+(3/5)e-5/2     (exit14),
    q < (3/5)e-1           (H0).

For a safe common search cap it suffices to keep

    0<=p<=f+e, 0<=q<=floor(f/2+3e/5).                (D2)

The correct f parity and (D1) leave finitely many entry roots, at most
O(e); each has a remaining word of length O(e), independent of N.
The original N and its actual ternary unit are retained in the full
divisibility and price tests. This is a complete finite DECISION
problem for the stated fixed excess. It does not bound the excess
needed by a payer or supply one for every original. Increasing e
without a quantified selection law is still an open search.

There is a useful exact improvement for the search, without another
asymptotic estimate. Every payer from a departure must pass its f-th O,
since every earlier prefix costs more than2^N. Its final E count is
therefore at least the least integer q_min satisfying respectively

    3^f*19^q_min <=2^f*39^q_min       (exit20),
    3^f*8^(q_min+1) <=13*2^f*17^q_min (exit14).        (D3)

At any searched prefix with q even steps, combining the forced minimum
max(q,q_min) with every remaining permitted O gives an optimistic
leading price. The exact signed constant height bound in the program
justifies pruning if even that lower price exceeds the original R.
No assumed maximal native O run is used by this count lower bound.


## Endpoint compilation and the fixed-input conclusion

The [endpoint argument](endpoint_compiler.md) proves the complete bounded
ordinary enumeration and specifies the full post-reserve carry test.
For the exact original in the card, all root price and positivity guards
pass. The finite computation at e=32 exhausts the roots and all candidate
carry states with no canonical endpoint below R. It is rerun by the
shared evidence rather than inferred from a saved success record.
The same code recovers an actual partial-O payer on a distinct calibration
input; that input is not substituted into the negative computation.

## An odd-reserve interface is different

For a different entrance y'=3^B-10 with B=2N/3+1 odd, the critical
boundary is 2^(N+1)-6 after (OOE)^(N/3)O, not 2^(N+2)-4.
Its exit20 roots have odd f and delta=(5-3f)/2; its exit14 roots have
even f>=2 and delta=2-3f/2, still with z=19 and 13. These identities
follow from the same displayed cycle identity and are checked at seven
literal positive N. They do not transfer the even-reserve price windows,
source guards, original-price comparison or either head clock to another
entrance. Each such application needs its own derivation.

## Verification record and controls

This proof and its finite computational clause are author-recorded. No
external convergence theorem for the positive 3x-1 map is consumed:
only explicitly completed small orbits establish the two ancestor minima.
The critical cycle is retained, not contradicted. The 5x+1 map has different
affine constants. Ordinary integer shadows and their distinctness are
used only through reserve; the full actual source unit governs every
later divisor. There is no statement about rational or 2-adic survivors.
