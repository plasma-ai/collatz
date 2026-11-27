---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/return_windows
title: "Real return windows and the three-return determinant"
desc: "The primitive three-return relation cancels the original power and retains a wide bank commutator for non-overlapping occurrences."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Real return windows and the three-return determinant

***

**Standing.** Author-derived identities and scoped failures. No general
prohibition on simultaneous power-sensitive constructions is asserted.

For an infinite P5 itinerary, let rho_j in I=[8/11,4] be its real inverse
value. With Lambda_j=3^O_j/2^T_j and C=z0+rho0,

```text
z_j=Lambda_j*C-rho_j,
rho_(j+1)=lambda_(w_j)*rho_j-1/2.
```

If every z_j is in D, its window has length 36/11<4 and contains the unique
4Z point z_j. The finite statement requires every included endpoint in D.
Including an exit endpoint is false: z0=4, one depth-two block,
z1=5, rho1=8/11 give C0=56/11 and C1=63/11. The endpoint is not in 4Z.
Checking only departure endpoints does not verify an exit endpoint.

There is a two-completion equivalence with this restricted domain. The inverse
maps for 3x+1 have real attractor [-4,-8/11]. A rational 2-adic point with
odd denominator has a forward orbit on a fixed real lattice, so boundedness
forces eventual periodicity. Also z_j=Lambda_j*C-rho_j gives divergence
in absolute value when C!=0. Periodic points and inverse images lie in the
real interval. Thus X intersect Z_{>=4} empty remains equivalent to positive
integer P5 exclusion, without proving it.

Controls: the 3x-1 real attractor is the reflected positive
interval, not the same negative interval. Its positive integer fixed point
z=4 has C=0 in the signed coordinate. Rational bounded periodic points are
not limited to the integer fixed point; -8/11 is the all-three 3x+1 example.
For 5x+1, [8/109,4/17] is the real attractor's **convex hull**, not the
attractor: the two images have gap (8/85,20/109). The width 300/1853 is
still a valid hull width.

## Three occurrences of one factor

The two-window formula is correct. A wide ambient interval only blocks a
uniqueness deduction from that width alone. Test three occurrences of the
same factor P at i<j<k of one root. The two return words have data
(t1,o1,E1),(t2,o2,E2). Put

```text
p1=3^o1, p2=3^o2, q1=2^t1, q2=2^t2,
Q1=p1-q1, Q2=p2-q2, g=gcd(Q1,Q2),
(a0,a1,a2)=(p1*Q2,-(p1*p2-q1*q2),q2*Q1)/g.
```

This triple is primitive and annihilates both (1,1,1) and
(1,p1/q1,p1*p2/(q1*q2)). To check primitivity, a common divisor of the
unnormalized first and third coordinates has no factor two or three,
and its remaining part divides both Q1 and Q2. Thus the common gcd is g.

Write data(P)=(T_P,O_P,E_P), and let r_P be its ordinary initial
residue modulo 2^T_P. At each occurrence h, put
y_h=r_P+2^T_P*G_h and C_h=y_h+rho_h. The factor identity gives
rho_h=E_P/3^O_P+(2^T_P/3^O_P)*rho_after, where rho_after is in I.
Thus a single constant
alpha=(r_P+E_P/3^O_P)/2^T_P+(8/11)*3^(-O_P)
works for all three normalized windows:

```text
C_h/2^T_P=G_h+alpha+delta_h,
G_h integers, 0<=delta_h<=w_P=(36/11)*3^(-O_P),
```

the integer D=sum a_h G_h satisfies

```text
|D|<=(-a1)*w_P,
D=(Q1*E2-Q2*E1)/(g*2^T_P).                  (3)
```

The second identity follows by substituting the two exact affine returns.
It is a bank commutator with no original root or power. It is not a second
independent congruence. If the first occurrences do not overlap, o1>=O_P,
and

```text
-a1=p1*(Q2/g)+q2*(Q1/g)>=p1>=3^O_P.
```

The primitive triple's symmetric window still has half-width at least 36/11.
Charging the entire gcd does not rescue it. Overlap can shorten the window
but introduces the repetition regime.

All 1,585 tested triple relations satisfy (3), including 1,574 non-overlap
width checks. The algebra transports to either sign and the quinary base;
it excludes none of their literal histories.

**Exact failure.** The third return and full gcd do not supply a narrow enough determinant window. The exact failure is that canceling the common real scale also
cancels the original power. This is a statement about that determinant.
[[theory/g2_divergence/L4760_weighted_cut_lattice/_index|The weighted cut lattice]] keeps a nonzero power coefficient in a different metric.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|exact evidence]] verifies all 1,585 triple relations and the 1,574 non-overlap width checks. It replays the signed cycle and quinary controls.
