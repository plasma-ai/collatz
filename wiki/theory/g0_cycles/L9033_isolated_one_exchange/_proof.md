---
name: theory/g0_cycles/L9033_isolated_one_exchange/_proof
desc: "An isolated-one target with exact gcd factor and a strict ordinary rank charge."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9033_isolated_one_exchange/_proof

***

Use the excess-unit columns and primitive-rank transfer in the
[[research/g0_cycles/recursive_denominator_targets/algebra|full numerator algebra]].
The number E of twos exceeds K/2 because D>0. There is a one because
A<2K. A maximal two-run has length at least two, so rotate to y=122u.
Put x=rot_1(y), z=rot_2(y).

For E>=3 let c_0<...<c_(E-3) be the two-columns of u and c_(-1)=-1.
Absence of adjacent ones gives c_0 in {0,1}, gaps in {1,2}, and
c_(E-3)=K-4. At ranks 1<=e<=E-2 the column functions are

    Y(e)=3+c_(e-2), X(e)=2+c_(e-2), Z(e)=1+c_(e-1).

At rank zero Y=1 and X=Z=0. At rank E-1, Y=Z=K-1 and X=K-2.
At every rank Z equals X or Y. Define T as the other column. Then
T(0)=1, T(E-1)=K-2 and, with gamma_e=c_(e-1)-c_(e-2),

    T(e)=c_(e-1)+2[gamma_e=1] (1<=e<=E-2).

The interior successive differences are
gamma_(e+1)+2[gamma_(e+1)=1]-2[gamma_e=1], all nonnegative.
A repeat occurs if c_0=1, consecutive gaps are (1,2), or gamma_(E-2)=1.
If none occurred, c_0=0 would force gamma_1=1; no (1,2) would force
all gaps to equal one, contradicting the last condition. Thus T is a
nondecreasing configuration with a repeated column, giving a positive
nonbinary target and fewer than E blocks. For E=2 the only rotated
word is 122, with target 131.

The columnwise equality gives Psi(t)=Psi(y)+Psi(x)-Psi(z).
The rational states satisfy x_x=(3x_y+1)/2 and x_z=(9x_y+5)/8,
so x_t=(11x_y-1)/8. The full numerator identity and the general gcd
formula with q=8,p=11 prove the claim. Ordinary closure and primitive
reduction give the strict rank charge.

Exact gcd equality without the factor is false: y=(1,2,2,2,2,2,1,2)
has (N,D)=(26485,9823),g=1. Its target (1,2,2,2,3,1,2,1)
has numerator 35189 and gcd 11. This rational qualification does not
invalidate the ordinary descent.

[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|L2926]] already
covers this language by another construction. The present result supplies
the explicit exchange and complete gcd factor, not extra source coverage.
