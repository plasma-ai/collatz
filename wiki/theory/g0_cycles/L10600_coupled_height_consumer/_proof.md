---
name: theory/g0_cycles/L10600_coupled_height_consumer/_proof
desc: "Finite-level height corrections have exact linear admission, edge and maximum guards; two source-selected levels produce closed native and retained rational returns."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10600_coupled_height_consumer/_proof

***

For any forcing q, scalar composition gives

    (Gq)_0=(b/D) sum_i W_i q_i.

The same formula at each phase has positive weights. Applying it to the
positive source x=G1 shows b/D>0, hence every entry of G is positive.
The inverse exists because 2^A is even and m^K is odd. No nonsingularity
of the matrix of source rotations is assumed.

The finite-level identity is exact:

    2^(p_i-t_i)=q_i(1-f_i/2^w),
    r=G2^h=u-Bf.

Dividing Lr=b2^h by 2^h_i gives 2^v_i y_(i+1)=m y_i+b, with the
seam included. Positivity follows from G>0. The strict maximum conditions
are precisely r_i<M2^h_i, rearranged as in the statement.

Write C_h=sum W_i2^h_i. Since the prefix sums of v are S_i+h_i-h_0,
the root is b C_h/(D2^h_0). The ordinary carry of any positive word is
odd and D is odd, so all phases have odd numerators and odd denominators.
Thus Qy_0 is integral exactly when D divides bQ C_h, equivalently d|C_h.
The literal rows propagate this integrality to every phase: their only
possible new denominator is a power of two, whereas the cyclic formula has
odd denominator. Each Qy_i is odd by the rotated carry formula. Hence
the displayed positive v_i are exact 2-adic valuations for multiplier m
and forcing bQ on Qy. Multiplication of C_h by 2^w is invertible modulo
the odd d and gives the stated linear congruence. No prime power has been
discarded except through the explicit gcd with bQ.

The unique cyclic solution repeats exactly when its exponent word does;
its primitive period therefore divides K. A strict maximum drop gives a
strict lexicographic drop in (primitive odd period, maximum) relative to a
primitive original source. Applications additionally exclude the trivial
target; it is not excluded by the linear inequalities alone.

For the first finite witness, the 3x+5 source word is

    e=(1,1,1,1,3,1,1,1,1,2,2,4,1,2,1,2,2).

Its actual phases, starting at 347, are

    (347,523,787,1183,1777,667,1003,1507,2263,3397,
     2549,1913,359,541,407,613,461).

Form the balanced columns H of L10599, take the coordinatewise minimum
of columns 0 and 5, normalize its minimum to zero, and add two. This gives

    p=(3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,2),
    t=(0,0,0,0,0,1,1,1,1,0,1,1,2,1,2,2,2),
    h=(3,3,3,3,3,1,2,2,2,3,2,2,1,2,1,1,0).

Here D=5077565, d=1015513, C_p=2594147096,
sum W_i q_i f_i=4299758592 and C_h=1519207448. The identity
5 C_h=D*8*187 proves admission. Direct substitution gives

    v=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5),
    y=(187,283,427,643,967,1453,1091,1639,2461,1847,
       2773,2081,781,587,883,1327,1993).

All rows and the seam hold, the phases are positive odd integers, and
2773<3397. The primitive period is 17. The base and the once-lowered
profile have residues 526894 and 595088 modulo d, although both already
have maximum below 3397. The two levels must be joined atomically.

For the retained rational source e=(1^12,2,3,7), take the normalized minimum
of balanced columns 0 and 4 and add two:

    p=(2,2,2,2,2,2,2,2,2,3,4,4,4,4,4),
    t=(2,2,2,2,0,0,0,0,0,1,1,1,0,1,2),
    h=(0,0,0,0,2,2,2,2,2,2,3,3,4,3,2).

Here D=2428309=13*186793, Q=13, C_p=62583212,
sum W_i q_i f_i=152453316 and C_h=24469883=131*186793.
The literal result is

    v=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5),
    y=(131,203,311,473,179,275,419,635,959,1445,
       1087,1637,1231,1853,1393)/13.

Its maximum 1853/13 is below the original 2188171493/2428309.
Every displayed edge is checked by integer multiplication after scaling
by 13. The actual original source phases also satisfy

    y_0=-13561*x_7+100198*x_11-86610*x_13-26*x_14=131/13.

This is the class of L10593; the construction supplies a source-selected
height certificate rather than a new cycle class. The prime 186793 is
cancelled but conductor 13 remains. This is not an ordinary unit target.

The finite constructor receives only the source word, multiplier, forcing
and conductor allowance. It enumerates one- and two-column source minima
and joins t in {0,1,2}^K modulo the full d, before checking edges and all
rank inequalities and decoding. It finds the native witness at its 21st
distinct base and the retained witness at its 18th. These counts describe
that ordering, not a uniform support or depth theorem. Exact scalar replay
checks the Green-matrix output, valuations, primitive periods and seams.
