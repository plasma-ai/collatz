---
name: theory/g0_cycles/L2372_word_realized_plus_factor_transport/_proof
desc: "Exact argument and scope for L2372."
tags: []
sources: []
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:25:00Z
---

# theory/g0_cycles/L2372_word_realized_plus_factor_transport/_proof

***

## Concatenation

The numerator identity is P_p(uv)=Y_v P_p(u)+X_u P_p(v). Hence

    P_p(Rv)-P_p(Lu)
      = V*k(X+Y)+X*k(U-V) = k(XU+YV).

Replacing the first plus by a minus gives k(XU-YV), proving closure of
minus pairs. These are identities between the supplied positive words;
no realization theorem is needed or inferred.

For the full word LR,

    P_p(LR)=Y P_p(L)+X[P_p(L)+k(X+Y)]
           =(X+Y)(P_p(L)+kX).

The rational forcing-one cycle with word LR therefore has

    y_0=(P_p(L)+kX)/(X-Y),
    y_n=(P_p(L)+kY)/(X-Y),
    y_0-y_n=k.

The midpoint formula follows by composing the first block. Thus cancellation
of X+Y does not imply equality of the two words or repetition of LR.

## Complete ordinary source

For p=3, write B=2^H. The complete paired sum and difference are

    S=f(B+1) P_3(LR)/(X^2-Y^2),
    W=f(B-1) K/(X^2+Y^2),
    K=eps_R Y J_L+X J_R.

The unsigned factorization reduces integrality of S exactly to the stated
qminus divisibility. Integrality of W is the stated qM divisibility.
For an admissible actual word, the inverse-grid theorem L2368 then gives
all positive odd integral phases, their exact valuations and closure.
The proof would be invalid for arbitrarily assigned P and J.

If an old repeated source uses L twice and the target retains L as its
left block, the old source gives qminus|P_3(L). Since X is a unit, the
new unsigned condition is exactly qminus|k. This is a restriction on the
one-block-retained construction. Changing both blocks need not satisfy it.

## Natural controls

At p=3,k=2, plus bases are

    L0=(1,1,5,2,1,3), R0=(6,2,1,1,1,2), clocks (6,13);
    L1=(1,1,1,1,1,3,2,2,1,3),
    R1=(3,1,1,3,1,1,2,1,1,2), clocks (10,16).

Their left numerators are 4225 and 90473, and their differences are
2(8192+729) and 2(65536+59049). Compatible minus generators are

    G_L=(1,1,1,1,5,1), G_R=(2,2,1,1,2,2), clocks (6,10);
    N_L=(2,1), N_R=(1,2), clocks (2,3).

For G the numerators 1145,1735 differ by 2(1024-729); for N they are
7,5 and differ by 2(8-9). N is also the identity from the negative
3x+1 cycle through -7,-5. It is not a positive-cycle premise.

The construction also works at p=5: plus words
(2,3,4,3,1,2),(3,7,1,2,1,1) have clocks (6,15),k=4, and minus words
(1,1,5),(1,3,3) have clocks (3,7), numerators 39,51 and difference
4(128-125). These are supplied by the positive cycles through 13 and 17.
Transport alone therefore does not separate multipliers; the required
ordinary forcing-one consumer and rank bound remain separate conditions.
