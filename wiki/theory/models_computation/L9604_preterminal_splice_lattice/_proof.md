---
name: theory/models_computation/L9604_preterminal_splice_lattice/_proof
title: "Proof of L9604"
desc: "Full numerator algebra gives the signed lattice; ordinary integer spacing and affine phase comparisons give the finite caps."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# Proof of L9604

***

For a word V, write F_V(x)=(A_V x+d S_V)/Q_V, with A_V=3^k
and Q_V=2^p. The source supplies qn=am+ds. For the replacement word
U, write (A,S,Q) for its data. Solving

    m'=(AZ+dS)/Q,    qZ=am'+ds

gives, with Delta=qQ-aA and J=Qm-An-dS,

    Z=n-aJ/Delta,    m'=m-qJ/Delta.

Since gcd(a,Delta)=1, Z is integral if and only if Delta divides J.
For a literal integral seed prefix U:y->c, Qc=Ay+dS. Direct substitution
gives

    E=q(n-y)-a(m-c),
    d S_(UR)-Delta*y=Q E,
    Z=y+Q E/Delta.

The divisor Delta is odd, so gcd(Delta,Q)=1. Thus Delta|E is exactly
equivalent to target integrality; neither equation pays merely a common
factor with the source divisor.

An integral fixed point of a binary word with odd multiplier and odd
offset has every prescribed native parity. If a first intermediate value
had odd numerator over 2, further multiplication by odd numbers and addition
of integers would leave an odd numerator over a growing power of two.
It could not reach the integral endpoint. Consequently each branch has
integral output; the even branch requires an even input and the odd branch
requires an odd input. Positive offset preserves positivity from a positive
start. The phase inequalities below explicitly check positivity as well.

For each prefix of U of length j=0,...,|U|-1, take its data
(A_j,S_j,Q_j) and put

    C_j=(A_j n+dS_j)/Q_j,    B_j=A_j a/Q_j.

For each prefix of R of length j=0,...,|R|-1, put

    C_j=(A_j m+dS_j)/Q_j,    B_j=A_j q/Q_j.

These are all phases of UR, each equal to C_j-B_j h with B_j>0.
Therefore 0<phase<M for every phase is exactly

    max_j (C_j-M)/B_j < h < min_j C_j/B_j.

The comparison does not require h positive: retained phases may increase
while staying below the old complete maximum.

For a strictly capped integral output, h cannot be zero. Otherwise Z=n
and deterministic iteration makes the source and target cycles identical,
contradicting their different maxima. All source labels are in [1,M] and
target labels in [1,M-1]. Comparing the two ends of R therefore yields

    a|h|=|n-Z|<=M-1,    q|h|=|m-m'|<=M-1.

If t=E/Delta is a positive integer and U:y->c is ordinary with odd y>1,
then Z-y=Qt and m'-c=At, giving

    Qt<=M-1-y,    At<=M-1-c.

Here y>=3. Thus q<=M-1 and Q<=M-4, proving both length bounds.
At unit offset the target contains the odd label Z>y>=3 and cannot be
{1,2}. A repeated display of the same closed target has the same maximum
and least period, so its displayed length can exceed the source length.

No source-size theorem or external analytic estimate enters this proof.
Ordinary integrality is essential in the divisibility and spacing steps.
The algebra is map-general and by itself cannot rule out native control
cycles. The missing unit-source existence implication is not a consequence
of the finite length bounds.
