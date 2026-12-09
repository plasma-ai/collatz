---
name: theory/g1_tower/L3830_integral_phase_reversal/_proof
desc: A parity-cylinder construction and a uniform future height fence prove the finite phase reversal family.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3830_integral_phase_reversal/_proof

All logarithms are base two; alpha=log2(3). Use the score and pd
conventions on the [claim card](_index.md). Put

    g=2*3^(D+s-1),   d=(2g+D)/3,
    w=1^D 0 1^D 0^g 1^d 0.

The integer d is positive since three divides D and g. Each finite
binary word of length n has exactly one shortcut parity residue modulo
2^n. One elementary induction proves this: the two lifts of a residue
modulo 2^n differ by 2^n, so after its n prescribed steps their images
differ by an odd number and have opposite next parity. Start with the
unique residue modulo two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The residue here is nonzero because the first
letter is one. Its least positive representative x_0 is below 2^|w|.
Every state is a positive integer, so the complete prescribed word is
realized by one orbit.

The three odd runs begin at

    c_0=0,   c_1=D+1,   c_2=2D+1+g.

The zero after each run fixes its exact depth, giving depths D,D,d and
scores

    3D,   D-2,   -3D-2.                              (1)

Inside an odd run y=x+1 maps to 3y/2, so its depth decreases by one and
its score by five per step. Every zero letter has depth zero. The score
of the first even gap is below D-2, and those of the second even gap
are at most -4D-2, below -3D-2.

To control the unprescribed future, let e=2D+1+g+d be the third exit and
O=2D+d the number of odd letters before it. The x-coordinate affine
formula is

    2^e x_e=3^O x_0+C.

Each of the odd-letter contributions to C is at most its corresponding
2^t times 3^(O-1), so 0<C<3^(O-1)2^e. Since x_0<2^(e+1),
y_e=x_e+1<4*3^O. Both positive y-maps satisfy y_next<=(3/2)y, hence for
every u>=0,

    score(e+u) <= 3 log y_(e+u)-2(e+u)
               < 3alpha O+6-2e+(3alpha-5)u
               < (98D-2g)/15+4 < -3D-2.             (2)

Here alpha<8/5 follows from 3^5<2^8, and 3alpha-5<0. The final
inequality is equivalent to 2g>143D+90. At D=6,s=0 it reads 972>948;
increasing s increases the left side, and increasing D by three
multiplies it by 27 while adding only 429 to the right side.

Equations (1)--(2) prove global pd status. No other maximal odd run
starts between these three anchors, so they are consecutive canonical
pd anchors. If e_i=c_i+d_i, define the clearance to the next anchor as
Q_i=3d_(i+1)-2(c_(i+1)-e_i). It is 3D-2 and D respectively. An interior
position of remaining depth h in the preceding odd run is pd only if

    5h >= Q_i.

Even positions in these gaps are not pd because the next anchor has
larger score. Thus every pd depth before c_2 is at least ceil(D/5).

In the y-chart an even letter maps y to (y+1)/2. The two gaps contain
only even letters, of lengths one and g. Their complete affine tolls
are therefore A_0=1 and A_1=2^g-1. If B_i=y_(e_i) and
m_i=y_(c_i)/2^d_i, their identities are

    2^(D+1)m_1=B_0+1,
    2^(g+d)m_2=B_1+(2^g-1),   B_1=3^D m_1.

The two toll terms in the complete exit-bank relation have raw phases
D+d and d. Finally

    v3(2^g-1)=v3(4^(3^(D+s-1))-1)=D+s.

For an elementary verification, v3(4-1)=1, and if z=1+3^r u with
r>=1 and 3 not dividing u, expansion of z^3-1 gives valuation r+1.
Iterate D+s-1 times. The actual toll phases are consequently D+d and
D+d+s. No assertion about the limit of these different finite orbits
is used.
