---
name: theory/g0_cycles/L2602_initial_mixed_residual_area/_proof
desc: Dependence forces a six-residue gap alphabet; the actual minimum and its neighboring ranks contradict every positive-unit case.
tags: []
sources: []
created: 2026-10-27T20:20:00Z
updated: 2026-10-27T20:20:00Z
---

# theory/g0_cycles/L2602_initial_mixed_residual_area/_proof

***

Let distinct positive rational values y_i form one connected cycle

    2^e_i y_(i+1) = 3 y_i + 1,   e_i >= 1,

with every y_i > 1 and with the indicated odd 2-adic valuations. Every value has odd reduced numerator and denominator. Their common
reduced denominator q is prime to six. Let sigma put the actual values in
increasing order. Write

    h0_sigma(j) = 3 + 2j,
    a_0 = (y_sigma(0)-3)/2,
    a_j = (y_sigma(j)-y_sigma(j-1))/2 - 1  (j >= 1),
    (P v)_sigma(j) = sum_(k<=j) v_k,
    (A v)_i = 2^e_i v_(i+1) - 3v_i,
    B = A P.

For an integer p prime to q, rho_p is the least nonnegative rational residue.
Suppose every rank floor at modulus 12 survives, equivalently

    a_j >= rho_6(a_j)  for every j.

Define

    a^(2) = (a-rho_2(a))/2,
    a^(3) = (a-rho_3(a))/3,
    F2 = B a^(2),   F3 = B a^(3).

Then F2 and F3 are linearly independent over the reals. In particular the
integer Gram determinant

    J_1 = ||F2||^2 ||F3||^2 - <F2,F3>^2

is strictly positive. The claim includes a hypothetical ordinary integer
cycle; it does not assume q>1.

## Reduction to one scalar

The determinant of A is nonzero, since 2^E != 3^K; P is invertible. Thus it
suffices to prove independence of a^(2) and a^(3). Each is nonnegative by
the floor hypothesis.

The two F vectors are integral: for p=2,3 put
h_p=h0+2P*rho_p(a). Since h_p and y agree modulo 2p, the integer
vector A*h_p-1 is divisible by 2p. The equation A*y=1 gives
F_p=(1-A*h_p)/(2p). Thus their Gram determinant is an integer.

Put N=min y. Its outgoing exponent is one: any exponent at least two would
give a successor at most (3N+1)/4 < N. In particular N is 3 modulo 4.
Every cycle value is nonzero modulo 3, by its incoming unit equation. Hence

    rho_2(a_0)=0,   rho_3(a_0) in {1,2},
    n_0 := rho_6(a_0) in {2,4}.

All congruences here are in the rationals with denominator prime to six.
The floor hypothesis gives a_0>=n_0, so N>=7.

If a^(2)=0, then a_0 is 0 or 1, a contradiction. If a^(3)=0, then a_0<=2,
so a_0=2 and N=7. The literal odd orbit 7->11->17->13->5 contradicts N
being the minimum of a closed source. Thus both vectors are nonzero.

If they are dependent, write a^(2)=lambda*a^(3), with lambda>0. Let
u=rho_2(a), v=rho_3(a). Then

    (3-2lambda)a = 3u-2lambda*v.

Its first coordinate, with u_0=0, v_0>0 and a_0>0, forces lambda>3/2.
Set beta=2lambda/(2lambda-3)>1. We have

    a = (1-beta)u + beta*v.

Writing n=rho_6(a), the six possibilities are

| n | (u,v) | a |
|---|---|---|
| 0 | (0,0) | 0 |
| 1 | (1,1) | 1 |
| 2 | (0,2) | 2 beta |
| 3 | (1,0) | 1-beta |
| 4 | (0,1) | beta |
| 5 | (1,2) | 1+beta |

The floor inequality a>=n forbids n=3. Either n=4 or n=5 also requires
beta>=4 and beta=4 modulo 6. At the first coordinate, a_0 is beta or
2beta. In the latter case beta=1 modulo 3. These residues of beta are
well-defined: beta=a_0, or beta=a_0/2 with a_0 even in the 2-adic sense.

Every adjacent physical rank gap is therefore one of

    2, 4, 2+2beta, 2+4beta, 4+2beta.                 (1)

The last three are at least 2+2beta. The gap 2+2beta can occur only if
beta>=4 and beta=4 modulo 6.

## Case a_0=beta

Here beta>=4, N=3+2beta>=11, and N=11 modulo 12. Its actual successor is

    S=(3N+1)/2 = N+beta+2.

Since beta+2<2beta+2, the next larger rank must be N+2 or N+4. The latter
is divisible by three, impossible. The former is 1 modulo 4, so its own
outgoing exponent is at least two. Its successor is at most

    (3(N+2)+1)/4 = (3N+7)/4 < N,

another contradiction.

## Case a_0=2beta

Now N=3+4beta, beta=1 modulo 3, N=7 modulo 12, and

    S=(3N+1)/2 = N+2beta+2.

If 1<beta<4, the n=4 and n=5 gap types are unavailable. The only gaps no
larger than S-N are 2 and 4; traversing the actual ranks from N to S
therefore makes 2beta+2 an even integer. Thus beta is an integer. No
integer strictly between 1 and 4 is 1 modulo 3, a contradiction.

If beta=4, then N=19, but 19->29->11 contradicts minimality.

Suppose beta>4, hence N>19. A first gap of two gives N+2 divisible by
three. A first gap of four gives X=N+4<S. From X the next gap cannot be
one of the large types in (1), since its distance to S is only 2beta-2.
A next gap of four gives N+8 divisible by three. A next gap of two gives
Z=N+6, which is 1 modulo 4, so

    U(Z) <= (3N+19)/4 < N.

Consequently neither small first gap is possible. The next larger rank must
be S itself, separated by 2beta+2. This gap requires beta=4 modulo 6.
It follows that S=5+6beta is 1 modulo 4, so its successor is smaller than S.
There is no source value strictly between N and S. Its successor must be N:

    2^e (3+4beta) = 16+18beta,    e>=2.

For e=2 this gives beta=-2. For e>=3 it gives

    beta = (16-3*2^e)/(4*2^e-18) < 0.

Both contradict beta>4. This finishes the proof.

## Exact scope and controls

The actual minimum, all actual intermediate ranks, and both incident unit
equations are used. Congruence information by itself is insufficient: the
argument uses the actual inequalities U(N+2)<N and U(N+6)<N, and it uses
the absence of an intermediate source rank to force U(S)=N.

For the literal offset-five cycle (19,31,49), word (1,1,3), the integer
rank excesses are (8,5,8). They give

    a^(2)=(4,2,4), a^(3)=(2,1,2),
    F2=(0,2,2), F3=(0,1,1), J_1=0.

This is exactly beta=4, N=19. The step 19->29->11 is specific to the
positive unit and does not describe the offset-five source. Its normalized
unit rational cycle fails the modulus-12 rank floors, so it is not a
counterexample to the lemma. For the 3x-1 controls, the minimum's mod-4
condition and affine inequalities change. For the 5x+1 controls the minimum
need not have exponent one, and all the factor-three inequalities change.
The trivial unit cycle does not satisfy the lower bound three.

No extension to d>1 is proved. There the residual rank vector is
(a-rho_d(a))/d, and the physical lower profile is no longer 3+2j. Applying
the same initial-scale argument to it would silently replace the literal
unit rows by nonconstant forcing. The unresolved task is to prevent a first
loss of Gram positivity under actual refinements while the full floor
system survives.
