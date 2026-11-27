---
name: theory/g2_divergence/L9440_sourceful_binary_first_carries/_proof
title: "Proof: Sourceful small-coordinate relations can leave the seed zero line"
desc: "Literal positive shortcut macro histories exhibit sourceful equal-mass zero relations with a nonzero next defect, including a fixed witness with every coefficient below 128."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# Proof: Sourceful small-coordinate relations can leave the seed zero line

***

## The three-state construction

The macro recurrence is equivalent to y_i=Q a_i+s_i and
y_(i+1)=P a_i+s_i. Since y_i>1, a_0 and a_1 are positive. Moreover,

    y_1-y_0=D a_0,  y_2-y_1=D a_1,
    Q a_1-P a_0=s_0-s_1.

The last equation gives gcd(a_0,a_1)=1, so the stated gamma is
primitive. Its state evaluation is zero by the difference identities.
Its polynomial value is

    Q^2 gamma(P/Q)
      =(P-Q)(P a_0-Q a_1)=D(s_1-s_0).

The first binary defect is
X_0=a_1 s_0-(a_0+a_1)s_1+a_0 s_2.
For s_0s_1=01 this is -a_1-a_0(1-s_2)<0; for 10 it is
a_1+a_0 s_2>0. Integrality forces Q to divide X_0.
Therefore Q N_1=-D X_0 is nonzero.

For the legal word 010 one example is

    y_0=29744512, z_0=x_0+1=9311324,
    (y_0,y_1,y_2,y_3)=(29744512,56468097,107201152,203514687),
    gamma=(441157,-673536,232379).

It has X_0=-673536 and N_1=605130. The complete initial z pair is
115(1,-9311324). The shifted raw pair is (27945,137062748484),
with entire gcd 27 and primitive pair (1035,5076398092).
Its nonzero evaluation has 2-adic precision 24.

## Fixed coefficient-box witness

The exact word, original y and z sources, and coefficient vector
are retained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/witness|witness page]]
and its JSON input. Direct substitution, replaying all 336 shortcut
branches, gives the second clause of the statement.

Writing T=47, its complete source is

    A_0=sum gamma_i P^i Q^(T-i)=-970030584975.

The complete initial pair is A_0(1,-z_0), with content |A_0|.
After one shift A_1=P A_0=-235717432148925, the entire gcd is 9,
and the primitive evaluation has precision 339. The witness page
gives the full height and direct evaluation identity. The
checker takes the fixed vector as input; it does not rerun
lattice reduction or assert optimality.

Source nonvanishing alone does not preserve a zero relation.
Bounding each coefficient below Q does not preserve it either.
These local examples impose no infinite DIV/H2 hypothesis or
long zero-innovation window. They do not refute a supplier with
those additional requirements or a selected coefficient budget.
