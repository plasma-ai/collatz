---
name: theory/models_computation/L9606_signed_splice_normal_form/_proof
title: "Proof of L9606"
desc: "The source arc identity yields the whole target divisor; denominator persistence gives native parities, and a maximum cut covers every smaller target."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Proof of L9606

***

For a binary word V use F_V(x)=(A_V x+dS_V)/Q_V, where
A_V=3^(ones(V)) and Q_V=2^|V|. Composition in reading order gives
S_UR=aS+Qs. The actual retained arc supplies qn=am+ds. Therefore

    Delta*n-aJ=(qQ-aA)n-a(Qm-An-dS)=d(aS+Qs).

Since Delta is odd and coprime to a, Delta|J if and only if Delta|dS_UR.
In that case Z=n-aJ/Delta=dS_UR/Delta is the integral fixed point.
An intermediate uncancelled denominator 2^v cannot disappear under
subsequent maps with odd slope numerators and integer offsets: its numerator
remains odd before the next division by two. Thus integral start and finish
force integral intermediate phases. At each branch the integrality of the
next phase forces exactly the indicated native parity. This is an ordinary
integer argument, not a rational- or 2-adic-density assertion.

Putting h=J/Delta gives

    Q(m-qh)=A(n-ah)+dS,
    q(n-ah)=a(m-qh)+ds.

The two expressions are the replacement path and the retained return. For
a prefix with data (A_j,S_j,Q_j), a phase on U is

    C_j=(A_j n+dS_j)/Q_j,  B_j=A_j a/Q_j,

and a phase on R is

    C_j=(A_j m+dS_j)/Q_j,  B_j=A_j q/Q_j.

Include the starting phase of each letter and omit the duplicate final
phase. Each B_j is positive, so 0<C_j-B_jh<M is precisely the interval in
the statement. These are L9604's phase identities, with no sign restriction
on h. If U:y->c is an ordinary literal prefix, Qc=Ay+dS and direct expansion
gives QE=Delta(n-y)-aJ. Since gcd(Q,Delta)=gcd(a,Delta)=1,
Delta|E if and only if Delta|J. Then

    Z=y+Qt,  m'=c+At,  t=E/Delta.

Nothing in this identity forces t positive. Changing the seed for a fixed
U changes its representation cost and t, but not Delta|J or the target.

For the coverage statement, positive offset implies that every odd phase
increases and every even phase decreases. Hence the source maximum M is
even and R=0 is the actual arc M->M/2. It is proper, since a positive
cycle has length at least two. A target minimum z is odd; its predecessor
cannot be an odd phase, since that predecessor would be (2z-d)/3<z.
Its predecessor is consequently 2z. Write the target word at z as U0.
It has Delta=2Q-A>0 and dS=Delta*z. The chosen source cut gives

    J=Delta*(M/2)-dS=Delta*(M/2-z),
    h=M/2-z>0,

because 2z<=M'<M. The decoded word is exactly the target and satisfies
every cap. Conversely any accepted splice is a smaller cycle by the same
identities. No source-to-word existence implication has been used.

At d=1, a rotation of (10)^r has exactly the fixed phases 1,2. Conversely
the ordinary cycle containing 1 is {1,2} by direct iteration, and its
displayed words are precisely these rotations. Excluding them is therefore
an exact nonterminality test even when t<=0. For d>1 the corresponding
alternating word has phases d,2d; it is a calibration predicate, not a
claim that these are the only native cycles containing 1.

Finally, if gcd(D_V,d)=1 and D_V divides dS_V, then D_V divides S_V.
The unit fixed point is integral and the same denominator argument applies
at every phase. Dividing the native cycle by d then gives an ordinary unit
cycle. Without coprimality, dividing by d does not preserve ordinary
integrality. All native examples used here keep their actual conductors.
