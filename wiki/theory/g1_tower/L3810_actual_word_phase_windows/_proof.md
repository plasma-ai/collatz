---
name: theory/g1_tower/L3810_actual_word_phase_windows/_proof
desc: Consecutive complete reset words retain phase conservation and bound large ternary jumps by the preceding clock.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3810_actual_word_phase_windows/_proof

***

Use a=log2(3), rho=49/1000, phi=951/1000. At a selected maximal odd run put

    x+1=2^d 3^w m,    gcd(m,6)=1,    zeta=d+w.

Its post-run shifted state is 3^zeta m. A complete segment to the next
selected anchor has length G, odd count o and positive word toll A. It
starts and ends with an even letter. When the normalized D is positive,

    2^K m_next=3^D m+C,
    K=G+d_next,  D=zeta+o-w_next,  C=A/3^w_next.       (1)

Indeed D>0 means w_next<zeta+o. Valuation of the unnormalized identity
then forces v3(A)=w_next. No non-absorption assumption is needed on the
interior raw edges of a group.

For a consecutive group [l,r], take

    G_group=sum_(l..r)G_i+sum_(l+1..r)d_i,
    o_group=sum_(l..r)o_i+sum_(l+1..r)d_i.

Thus K_group=sum K_i, and the segment is the original word including its
intervening selected runs. Applying (1) to this whole segment proves the
group law directly.

L3786 merges adjacent toll blocks and absorbs an initial union of blocks.
L3794 records their raw boundary indices in its finite-branching forest.
An infinite branch fixes its absorbed index J and its successive boundaries.
Its banks are the outside parts of the original banks there; the unique
least ternary phase gives (1). Its first zeta is
d_J+v3(m_J^raw), a finite value of the original integer. It is not chosen
afresh at later endpoints. L3786 still pays the bounded absorption and source
price. The coupling is therefore retained under L3794's existing lower-orbit premises;
neither those premises nor L3797 are proved by this argument.

## Phase inequalities

For any complete segment,

    max(2^(G-1),3^o) <= A <= 3^(G-1),
    A < 2^G(3/2)^o.                                  (2)

The first even letter contributes 3^o, the last contributes 2^(G-1).
The upper 3^(G-1) follows inductively from A_1=1: an odd update multiplies
by three; an even update adds 2^g<=2*3^(g-1) at g>=1. The other upper
bound is the geometric sum over the subsequent even-letter counts.

Let n_even(e)=G_e-o_e count all even letters. For e>=1, (1)-(2) imply

    D_e=K_e+zeta_e-zeta_(e+1)-n_even(e), n_even(e)>=1, (3)
    C_(e-1)<=3^(K_(e-1)-zeta_e-1),                    (4)
    a*zeta_e>=K_(e-1)-log2 C_(e-1)+(a-1)d_e-1.        (5)

Equation (3) is exact phase balance, including shallow runs. Equation (4)
follows from the upper toll bound. Equation (5) is the lower toll bound in (2) after
restoring w_e=zeta_e-d_e.

For X_e=aD_e-log2 C_e, retaining the first even toll gives

    a*zeta_e-n_even(e) < X_e <= a*zeta_e,             (6)
    X_e<=a*(K_(e-1)-1)-log2 C_(e-1).                 (7)

No shallow odd-count correction is needed in this upper bound.
Under the previous edge's floor, (5) gives a*zeta_e>=rho K_(e-1)-1.
Since w_(e+1)<=K_e-2, we obtain the useful two-sided comparison

    (rho/a)K_(e-1)-K_e+2-1/a <= D_e
                                      <= K_(e-1)+K_e-3.       (8)

Consequently, along a subsequence of floor edges with growing clocks,

    D_e/K_e -> infinity iff K_e/K_(e-1) -> 0.         (9)

Unbounded ratios have the corresponding subsequence equivalence. A mere
fixed-factor drop is weaker. The actual orbit from 123 has consecutive
normalized edges 2^6*5=3^2*35+5 and 2^3*17=3^3*5+1: its clock halves
while D/K=1. More generally finite words with depths (2r,2r,r) and one
even letter between runs have drop ratio tending to 1/2 and ternary ratio
tending to 2, with positive integer realizers supplied by the parity residue.
These are finite changing-source controls. They correct the fixed-factor
interpretation of "exactly drops"; (9) is the valid quantified statement.



**Verification scope.** Author-recorded proof. The finite checks replay actual words and consecutive groups; they do not prove an infinite-path exclusion.
