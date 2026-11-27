---
name: theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing/_proof
title: "Boundary carries and native residues certify nonvanishing — proof"
desc: "Proof of boundary carries and native residues certify nonvanishing."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Boundary carries and native residues certify nonvanishing — proof

The coordinates satisfy B Y_(i+1)=A Y_i+Md epsilon_i and
Y_i+d<=rho^i(Y0+d), with M and d odd. Window cancellation gives
B^w|Z0. The triangle inequality gives |Z0|<=H rho^D(Y0+d).

For the native residue test, Y_i=M y_i+c0 implies
Z0=c0 sum c_m modulo M. The exact Euclidean algorithm gives
gcd(2934293422202152993,17888026328)=1. Therefore condition (a)
forces Z0 nonzero and proves its bound. Integrality of the literal y_i
is essential; an arbitrary rational quotient does not have this residue.

For the carry test, iterate the recurrence through the w zero boundaries
and then u further boundaries. The exact identity is

    B^(w+u)Z_(w+u)=A^(w+u)Z0+Md B^w T_u.

If s=v2(T_u)<63u, the last term has valuation 63w+s below the
valuation of the left side. Since A,M,d are odd, the other term must
have exactly the same valuation to cancel it. This proves
v2(Z0)=63w+s. No coefficient ceiling has been used.

## Limits and counterexamples to stronger shortcuts

Shifting a window relation produces b0 e_(w-1), where
b0=sum c_m epsilon_(m+w). A unit boundary can lift the last coordinate,
and repeated shifts lift all coordinates with the crude bound
H(1+H)^(w-1), using the code through D+2w-1. This is not a uniformly
affordable bound. L8074 supplies arbitrary high boundary powers of two,
with a subsequent carry repair and coefficient sum one.

Nonzero boundary does not imply eventual carry escape. Set h0=1,
epsilon_i=h_i mod2, and 2h_(i+1)=3h_i+3epsilon_i. All h_i are positive
integers. With w=4 and
c=(0,0,-1,1,-1,-1,1,0,0,0), its first four window sums vanish and
sum c_m h_m=-6+9-15-24+36=0, while b0=-2. The same identity with
A=3,B=2,delta=3 forces 2^u|T_u for every u. This refutes automatic
escape for a chosen kernel vector, not the native affordable supplier.

The residue detector is also not available at every width. In a
one-zero periodic word of period p, all width-p windows have weight
p-1. Every relation then has coefficient sum zero. Changing width
repairs this obstruction in the field family of L8074.

Finally the same native A,B,c0,d admit an infinite positive path when
the alphabet is enlarged: choose y0=1 and
epsilon_i=-(A y_i+c0)d^(-1) mod B in {0,...,B-1}. The y recurrence
stays integral and positive and retains Y_i=c0 mod M. Its correct
height bound is Y_i+d(B-1)<=rho^i[Y0+d(B-1)]. The evidence checks
both detectors there and keeps their nonpositive paid margins.
