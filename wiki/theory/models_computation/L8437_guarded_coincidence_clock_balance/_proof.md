---
name: theory/models_computation/L8437_guarded_coincidence_clock_balance/_proof
desc: "Multiplying transport and point-switch slopes proves the clock ledger; explicit carries and native rows verify the changed-type construction."
tags: []
sources: []
created: 2026-10-28T10:35:19Z
updated: 2026-10-28T10:35:19Z
---

# theory/models_computation/L8437_guarded_coincidence_clock_balance/_proof

## Identity transport and point coincidence

Write T_W(x)=(3^k*x+q*c_W)/2^n for a formal word W.
A transport taking n input clocks with k odd steps and m output
clocks with h odd steps satisfies the full affine identity

    T_V composed with F_old = F_new composed with T_U.

Comparing slopes gives rho_new/rho_old=2^(n-m)*3^(h-k).
The equality of constant terms remains a separate obligation.

A zero-clock switch need only satisfy

    -aq+rho*(x+aq) = -bq+sigma*(x+bq)

at the same actual source row x. For rho!=sigma this is the exact guard

    x/q = [(1-rho)*a-(1-sigma)*b]/(rho-sigma).

It is not an identity on all x. No new residue representative is
permitted. For equal slopes and distinct centers the coincidence is
possible only at slope one; such a switch has zero credit.

Around a closed chart walk the product of all successive slope
ratios is one. Take the valuations at 2 and 3. Transports contribute
N_in-N_out and K_out-K_in, respectively, whereas switches contribute
sum u and sum v. Thus

    N_out-N_in = sum u,
    K_out-K_in = -sum v,
    E_out-E_in = sum(-u-2v),        E=2K-N.

Every other prime valuation of the total switch product is zero,
since transports have no other prime content. This proves the law
without requiring each switch credit to be nonnegative.

## Complete changed-type certificate

Set q=5 and use the native source rows

    187,283,427,643,967,1453,2182,1091,1639,
    2461,3694,1847,2773,4162,2081,3124,1562,781,
    1174,587,883,1327,1993,2992,1496,748,374.

Its word is W=111111011101101001011110000, of type (27,17).
It returns to 187 under the literal native T_5. The proposed output
cycle is (19,31,49,76,38), also under literal T_5. Define

    F0(x) = (x-7q)/8,       center -q,    slope 1/8;
    F1(x) = (3x-13q)/16,    center -q,    slope 3/16;
    F2(x) = (x-25q)/2,      center -25q,  slope 1/2.

The center -25 is a native phase of the negative unit cycle through
-17. At source row 187, F0 gives 19. Hold the input still and take one
native output odd step: T_1 composed with F0=F1 as affine functions,
and the output is 31. Switch from F1 to F2 at this same source row;
both give 31. The guard is exactly x/q=187/5.

Finally take the entire input word W and the 29 output steps

    U = (11001)^5 1100

from 31 to 19. Their carry integers are

    c_W = 189900931,        c_U = 1239440455.

Both sides of T_U composed with F2=F0 composed with T_W have slope
3^17/2^30. Equality of their constant terms reduces to

    2*c_U - 25*3^17 = c_W - 7*2^27 = -749623165.

Thus the final return is an affine identity, not just an endpoint
coincidence. All intermediate output rows belong to the displayed
native output cycle and are positive ordinary integers at most
76<4162. The input returns once and the output six times, giving
total types (27,17) and (30,18). The sole switch jump is 8/3, so
(u,v)=(3,-1) and its credit is -1. Input excess 7 pays output excess 6.

The source is an offset-five cycle, not an ordinary unit cycle.
The guard 187/5 cannot occur at an ordinary unit input. Nevertheless
the example refutes a type-preservation rule that would treat every
pointwise coincidence as an affine identity. Its output maximum is
below the source minimum, so it also lies outside the fixed positive
phase-mean class.

## Literal unit guards

At the original ordinary row x=4079 the following hold exactly:

    -1  + (4079+1)/24       = -61 + (4079+61)/18 = 169;
    -17 + 9*(4079+17)/256   = -25 + (4079+25)/27 = 127.

All centers are native negative phases. The jumps are 4/3 and
256/243, with credits 0 and 2. Both outputs are positive ordinary
integers computed from that same original unit source row.
These equalities assert no compatible transport attachment, cyclic
closure, or cancellation of the separate 139 closing defect.

## Nonterminality and controls

If an ordinary unit source is nonterminal, every odd row is at least
3. Multiplying its native step ratios gives

    2^N = product_(odd rows x) (3+1/x) < 4^K.

Hence its excess 2K-N is positive. A complete schedule leaving
E_out>0 cannot produce a repeat of the terminal cycle, whose excess
is zero. This is a sufficient cumulative budget condition, not a
claim that the source supplies such a schedule.

The valuation identity itself is algebraic and does not exclude
cycles of 3x-1 or 5x+1. At multiplier five the second valuation is
at five and the relevant budget must be reconsidered. Negative
offsets change positivity and height arguments. Rational unit
cycles and offset-scaled cycles can satisfy the clock law; their
existence is consistent with this conditional statement.
