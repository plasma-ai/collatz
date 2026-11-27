---
name: theory/g0_cycles/L1100_fixed_conductor_residual_transport/_proof
title: "Prefix residual transport preserves the original divisibility: proof"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Prefix residual transport preserves the original divisibility: proof

***

For a valuation word w=(a_0,...,a_(K-1)), each a_i>=1, put
q_0=0, q_i=sum_(j<i) a_j, A=sum_i a_i, and

    rho_w=sum_(i=0)^(K-1) 3^(K-1-i)2^q_i,
    Delta_w=2^A-3^K.

Composition of x -> (3x+1)/2^a gives the periodic point
rho_w/Delta_w. Its odd-denominator rational trajectory has this actual
valuation word. It is an original positive integer cycle exactly when
Delta_w>0 and Delta_w divides rho_w. For the empty word, both rho and
Delta are zero. All proofs here have author standing only.

## Constant-block identity

Write f_c(x)=(3x+1)/c and let F_w be the composition in word order.
For any valuation word w define

    R_c(w)=(c-3)rho_w-Delta_w.

If w=a^L v and c=2^a, then

    R_c(w)=c^L R_c(v).                                  (R)

Indeed x_c=1/(c-3) is fixed by f_c, and

    R_c(w)=(c-3)2^A_w (F_w(x_c)-x_c).

Removing the first L maps leaves their fixed point unchanged and
removes c^L from 2^A_w. This proves (R), including an empty remainder.

Under a hypothetical nontrivial positive integer cycle, rho=Delta*n
with n>=3. Since Delta is odd, (R) implies

    Delta divides R_c(v),
    R_c(v)/Delta = ((c-3)n-1)/c^L, a nonzero integer.

There is a real first-step decrease:

    0<|R_c(v)|<rho,       0<|R_c(v)/Delta|<n.

For c>=4 this follows from 0<(c-3)n-1<c*n. For c=2 its absolute
value is (n+1)/2^L<n. Thus the first residual strictly shrinks.

What fails is an iterable, admissible residual class. When the next
block has denominator d different from c, the exact identity is

    R_c(b^L v)
      =d^L R_c(v)
       +(c-d)3^(K_v)(d^L-3^L)/(d-3),       d=2^b.        (E)

The correction term does not in general vanish modulo the original
Delta. One cannot infer Delta|R_c(v) from divisibility of the left
side by stripping the next block. The result is not the numerator
of a new positive Collatz cycle with its own conductor, either.
Nonunit pivots also need a second condition to recover the original
denominator; c=4 has a unit pivot and gives an exact converse for
the single divisibility test.

For a control, the positive integer 5x+1 odd cycle (17,43,27) has
valuation word (1,3,3). At the start 43 of its 8,8 block,

    ((8-5)*43-1)/8^2=2<43.

A first smaller integer residual plainly coexists with a nontrivial
cycle. This does not transfer an exclusion to 3x+1; it diagnoses why
closure, and not a first scalar decrease, is the missing inference.

## Prefix target transport

Write W=PV, with prefix shortcut length A_P and suffix odd count K_V.
The empty word has rho=Delta=0. Direct composition gives

    rho_W = 2^A_P rho_V + 3^K_V rho_P,
    Delta_W = 2^A_P Delta_V + 3^K_V Delta_P,
    R_c(W) = 2^A_P R_c(V) + 3^K_V R_c(P).              (C)

Keep D=Delta_W>0 throughout this operation. Let theta be an integer
and put

    R_c^theta(V) = theta[(c-3)rho_V-Delta_V].

The concatenation and congruence identities hold without a sign or
parity condition on theta. For positive rational-lattice controls,
specialize theta to a positive odd offset. An integral 3x+theta cycle
has n=theta*rho_W/D. Original integrality means theta=1, not merely
integrality after choosing some theta. Its initial residual quotient is

    Q_c(0)=(c-3)n-theta.

At cut P, define the congruence target, modulo the ORIGINAL D, by

    t_c(P) = -2^(-A_P) 3^K_V R_c^theta(P) mod D.         (CT)

This is the successive block update derived above. From (C),

    R_c^theta(V)-t_c(P)
      = 2^(-A_P)(c-3)theta*rho_W mod D.                (CD)

Consequently, at every cut,

    gcd(D,R_c^theta(V)-t_c(P))
      = gcd(D,(c-3)theta*rho_W).                        (CG)

For the unit pivot c=4 and theta=1 this recovers precisely the original
denominator obstruction. The update is invertible transport, not a
reduction of that obstruction. Different integral representatives of
t_c change a quotient by an integer; they do not change (CD).

The second pivot is algebraically dependent:

    R_8(V)-5R_4(V)=4 Delta_V,
    t_8(P)-5t_4(P)=4 theta Delta_V mod D.                (CP)

Indeed, substitute (CT) into the first identity and use the conductor
identity in (C). Therefore pivot 8 cannot supply an independent
congruence after pivot 4 is retained. Paired real inequalities could
still be stronger; (CP) does not rule those out.

At the empty suffix, t_4=-2^(-A_W)theta*rho_W mod D. Reaching target
zero there is equivalent to the original divisibility, with no new
terminal exclusion. A proof using these targets must add some other
arithmetic input.

**Standing:** (C)--(CP) proved. A smaller modulus, or a new admissible
integer-cycle object, is not supplied by them.

## Exact proportional contraction loses paired integrality

Before reducing the targets modulo D, their rational lifts are

    raw_t_c(P) = -3^K_V R_c^theta(P)/2^A_P.

By (C) the corresponding exact quotient is

    raw_Q_c(P) = [R_c^theta(V)-raw_t_c(P)]/D
               = Q_c(0)/2^A_P.                        (CQ)

This would contract perfectly, but generally leaves the integers.
In fact

    Q_8(0)-5Q_4(0)=4 theta.

For odd theta both quotients cannot be divisible by 8. Thus after
ANY prefix with A_P>=3, the two raw quotients cannot both be integers.
This includes theta=1. It is a direct failure of the proposed
paired homogeneous contraction, not a numerical observation.

**Standing:** exact paired integral contraction under these lifts is
impossible after three shortcut places. Integer target lifts repair
integrality, but must change the quotients;
[[theory/g0_cycles/L1101_paired_target_strict_descent/_index|L1101 tests their nonzero strict-descent property]].
