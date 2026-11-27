---
name: theory/g1_tower/L12580_pd_window_zero_module/_proof
title: "Old-cap pd-window transfer can vanish cofinally \u2014 proof"
desc: |
  A literal bounded-mass H1 word has zero old-cap window lattices and uniformly bounded fresh positive forms.
tags: []
sources: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:26:28Z
---

# Old-cap pd-window transfer can vanish cofinally — proof

***

Put rho=2/3, N=2m-2 and

    A=P0+P1 X+P2 X^2,
    deg(P0,P1,P2)<=(m-1,m-2,m-2),
    A(z,F)=O(z^N),
    ||A||_w=sum_(j,a)|P_j[a]|rho^a.

Write Lambda_m for this native integral contact lattice, and gamma=log2(4/3).
For a binary word, a complete even block of length r after E earlier even
letters and at odd ordinal j contributes c_j=2^E(2^r-1); c_j=0 if no block
occurs there. These are its complete literal coefficients.

These are the native integral contact forms. The fixed positive cone means
(P0(rho),-P1(rho),P2(rho)) is coordinatewise nonnegative and nonzero.
It is sufficient for selection at every negative argument -C with C>0.

For orders m and m+Delta, let K_(m,Delta) retain the old caps but require
contact 2m-2+Delta. Multiplication by z^Delta maps it into the new native
module. This is precisely the class whose low Delta coefficients vanish.
The target here is a failure of this restriction, not of the full module.

For a binary word, depth is the remaining odd-run length, or zero at an
even position; its score at position t is 3 depth-2t. A pd position
maximizes this score over its future. H1 requires depths tending to infinity
at all sufficiently late pd positions. The
[[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|interior-pd formula]]
identifies the least pd depth in a deep run from the next-anchor clearance.
Its hypotheses and the clearance are checked below.

Begin with 1^8. At the end of deep run i let
U_i be the cumulative odd count, with U_1=8. Append

    (0 11)^(U_i) 0 1^(2U_i+2i+4),   i=1,2,... .        (LW)

Then U_(i+1)=5U_i+2i+4, all U_i are even, and m_i=U_i/2+1.
The middle has length G_i=3U_i+1 and the next deep run has length
r_(i+1)=2U_i+2i+4. Its clearance is

    Q_i=3r_(i+1)-2G_i=6i+10.

The middle's odd depths are two, and its maximum score relative to the
preceding exit is at most four. Deep-anchor scores strictly decrease:
p_(i+1)-p_i=Q_i-5r_i<0, and tend to minus infinity. Thus future maxima
are attained, exactly the deep runs supply pd anchors, and the minimum
pd depth in run i is ceil(Q_i/5), tending to infinity. This is full H1,
including the interior of every late pd run.

Let E_i be the even count at endpoint U_i and w_i=2^E_i rho^U_i.
The middle's deposit mass is

    w_i sum_(k=0)^U_i (2rho^2)^k <=9w_i,
    w_(i+1)=2 w_i (8/9)^U_i rho^r_(i+1).

The latter ratio is uniformly less than 1/2. Hence the complete real
mass S=sum c_j rho^j is finite. This is a literal word with arbitrarily
long zero blocks; no ordinary infinite positive realizer is asserted.

Fix one endpoint U=U_i, let P=F_<U and E=E_i, and put

    q=1-2z^2,
    p=qP+2^E z^U,
    R=p/q.

The middle gives F=R mod z^(3U+2). Moreover deg p=U, q and p are coprime,
and q(rho)=1/9>0, p(rho)>0. The coprimality follows from
p mod q=2^E z^U and gcd(q,z)=1.

Here Delta=m_(i+1)-m_i=2U+i+2. Suppose B is in K_(m_i,Delta). Its
required contact is U+Delta=3U+i+2, at least 3U+2. Therefore

    q^2 B(z,p/q)=0 mod z^(3U+2).

But the polynomial on the left has degree at most
m_i-2+2U=(5/2)U-1, so it is identically zero. Gauss divisibility gives
B=(qX-p)(h1 X+h0) with polynomial h0,h1 over Q. The old P0 cap is
U/2, whereas deg p=U, forcing h0=0. The old P1 cap then forces h1=0.
Thus K_(m_i,Delta)={0} at every successive endpoint.

This refutes a successive-window supplier restricted to forms divisible by the whole order increment. It does not refute the full supplier that allows new heads, or the statement restricted to actual H1 integers.

## Fresh heads give a uniformly bounded repair

The fresh form

    A_i=(qX-p)^2

has contact 2(3U+2)>=U_(i+1), since U_i>=2i, and native caps at m_(i+1), and lies in Q_+,
since p(rho),q(rho)>0. Its constant P2 head is one. Also

    ||A_i||_w <= ((17/9)(1+S)+w_i)^2,

uniformly in i. Every original integer coefficient is included. The
fixed-source consumer excludes an ordinary positive infinite realizer of
this particular formal family; it is not a counterexample to L527.

The argument is author-recorded. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence checks the finite constructions and exact arithmetic at their stated scope]].
