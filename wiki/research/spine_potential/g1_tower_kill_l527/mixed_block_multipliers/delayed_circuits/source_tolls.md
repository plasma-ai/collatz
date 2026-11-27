---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/source_tolls
title: Source tolls and the missing converse
desc: Ordered toll identities and explicit coloop witnesses show why prime reuse remains necessary rather than sufficient for the cumulative price.
tags: []
sources: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T06:39:14Z
---

# Source tolls and the missing converse

For odd A>=3 and c in {-1,1}, put v=(A-2)x+c>0. A head is the initial state or the state immediately after an even step. Write its mark as v=2^d m with m odd. All heads below belong to one original positive integer. Let H denote the complete cumulative price condition stated on the parent page.

Write the j-th head as v_(t_j)=2^(d_j)m_j, m_j odd. Its odd run followed by
one even step gives exactly

    t_(j+1)=t_j+d_j+1,
    2^(d_(j+1)+1)m_(j+1)=A^(d_j)m_j+c.                  (CH)

Thus consecutive head marks are coprime for c=+/-1. In the native case,
3 does not divide m_(j+1) if d_j>=1. This retains the sign and the unswitched even-step toll.

For j<k initialize C=1,Q=0,D=1 and at step i update

    C <- A^(d_i) C,
    Q <- A^(d_i) Q+c D,
    D <- D 2^(d_(i+1)+1),

with old values on the right. Induction gives

    D m_k=C m_j+Q.                                      (TD)

Q depends only on d_(j+1),...,d_(k-1) and c, not the endpoint depths. For
any odd prime p, conditional on p|m_j, equation TD gives p|m_k iff p|Q;
for the projected native coordinates retain only p>=5. For k<j use the
toll with the ordered endpoints (k,j), not an undefined reversed toll.
At lag one Q=c, and at lag two

    Q=c[A^b+2^(b+1)],  b=d_(j+1).

These are proved identities for the actual source. Exact checks covered all
406,595,1326,2346 pairs at sources27,97,871,65535 and cuts70,80,120,140.
All passed, including pairs without shared factors. The source65535 is the
single source 2^16-1, not an infinite family treated as one source.

### What the sign can and cannot do

For a fixed depth word and A, the recurrence gives Q_c=c Q_1. Therefore
Q_-1=-Q_+1 and their prime supports are identical. The assertion that the sign itself changes which primes divide a fixed-word toll is false. Its repair must retain the actual marks and admissible original
sources, which differ between the signed and positive systems. No
sign-only toll-divisor gain is available.

Time period and head period must also be distinguished. The signed cycle
through5 has state period3 and head period1; the signed cycle through17
has state period11 and head period4; the quinary cycle through13 has state
period7 and head period4. It is Q_(j,j+H), with H the number of heads per
state period, that is divisible by every prime of m_j because the head mark
repeats. Substituting a state period for H is not valid in general. The
periodic additive multipliers remain 1-s^p for the state period p; their
complete bounds are 2+2p (including24 for the signed17 cycle).

## 3. The implication to prime reuse is one-way

Let K_J count the full-cut projected coloops of L11123. Let U_J count heads
with at least one prime p>=5 absent from every other mark at that cut. Then

    U_J<=K_J,
    bounded cofinal M => bounded cofinal K_J => bounded cofinal U_J. (1)

TD expresses U_J exactly by failure of toll divisibility. This proves the
forward implication to the proposed private-prime condition P'. It does not prove P' sufficient for
(H), or even sufficient for bounded K_J. The latter missing linear-algebra
step P'' is substantive; even closing it would leave the upper mass bound
missing. Identifying the cumulative mass supplier with P' is unsupported.

An actual complete-prefix witness shows that shared support is not enough
for a head to stop being a coloop. For n=27 at cut N=40, the heads
(t,d,m) are

    (0,2,7), (3,5,1), (9,1,61), (11,2,23), (14,3,13),
    (18,4,11), (23,1,223), (25,0,335), (26,3,21),
    (30,2,71), (33,6,5).

The last mark5 shares its only projected prime with335=5*67. It is still
a coloop: any linear combination of the other head vectors with nonzero
5-coordinate must use the335 vector, introducing a67-coordinate that no
other vector can cancel. All exponents in this pair are one. The toll
between them is

    Q_(7,10)=3^(3+2)+2^4*3^2+2^(3+2+2)=515=5*103.

Thus the required divisibility occurs, but the needed dependence does not.
At this cut U=7 and K=8. At n=65535, N=140, U=26 and K=33. The counts
exclude prime3, as required by the projected lattice.

These finite native witnesses refute pointwise identification of U and K.
They are not counterexamples to an eventual H1 implication, since these
sources converge. The latter implication is unproved, not declared false.

There is a further missing bridge after P''. On independent prime circles
consider pairs of character vectors e_i,2e_i. There are no coloops, but,
allowing arbitrary unit time factors on the two terms of each pair,

    E|sum_i (alpha_i z_i+beta_i z_i^2)|^2=2r,
    E|sum_i (alpha_i z_i+beta_i z_i^2)|^4=8r^2-2r.

Each summand has mean and second algebraic moment zero, second absolute
moment2 and fourth moment6. Expanding proves the formulas. The same
second-moment event argument as L11123 yields mass at least
log(1+r)/8. Hence absence of coloops alone supplies no analytic upper
bound. This is a character-model diagnostic, not a Collatz/H1 counterexample.

## 4. Attack on depth-forced toll reuse

The strongest easy version of the proposed depth-to-toll mechanism already
fails algebraically. In the native lag-two toll, for p=5,

    3^b+2^(b+1) = 2^b[(-1)^b+2] mod5,

which never vanishes. A5-factor of m_j therefore cannot recur at lag two,
regardless of how large the intermediate depth becomes. At lag three,
with intermediate depths b,d,

    Q/2^(b+d) = (-1)^(b+d)+2(-1)^d+4 mod5.

It vanishes exactly when b is odd and d is even. The source27 witness
above realizes this allowed lag-three pattern (b,d)=(3,2). These statements
were checked over complete residue classes and proved by the formulas.
Large depth alone creates neither prime5 reappearance nor a favorable sign.

For a general fixed p not dividing2A, the toll update modulo p depends on
the depths through their residues modulo orders of2 and A. One can use
this finite modular description to filter candidate return relations;
letting depths grow does not itself change those residues. All-level H1
at the actual n might constrain their occurrence, but no such restriction
is established here. The exact missing input is a source-conditioned law
for those residue patterns and their full valuation relations, strong
enough to pay the signed residual price. An unconditioned modular average
would not be that law.

Two other proposed shortcuts fail:

- Growing m does not by itself require growing prime support (5^r is an
  elementary diagnostic). CH plus additional arithmetic could imply such
  a result, but size alone does not.
- Every toll does not have a new primitive prime divisor. With all
  intermediate depths zero, Q_(j,j+L)=2^L-1. At L=6 this is63, whose primes3
  and7 already occur at L=2 and3. These zero-depth windows occur on actual
  even prefixes, for example the prefix from128.

The suggested fixed-S unit finiteness theorem is not imported. Even its
stated proposed consequence, leaving every finite prime set, would not
imply K_J tends to infinity: paired vectors e_i,2e_i introduce arbitrarily
many primes while removing each old coloop. Consecutive coprimality does
not fix that linear-algebra implication: arrange distinct primes in chunks
p_1,p_2,p_1^2,p_2^2,p_3,p_4,p_3^2,p_4^2,... . Adjacent entries are coprime,
and at completed chunks K=0. This is not an orbit, and is used only to
identify the missing implication. A larger prime census would not repair that missing implication.

The attempted toll-only supplier is open at the missing source-conditioned
law, with the unconditional local large-depth version false. It does not
exclude the retained all-level same-source construction.
