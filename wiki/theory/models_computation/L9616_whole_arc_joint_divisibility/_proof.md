---
name: theory/models_computation/L9616_whole_arc_joint_divisibility/_proof
title: "Argument for L9616"
desc: "whole-arc transmission and coupled cofactor payment."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9616

***

## Complete transmission

Assume d is positive and odd. For a word w let A_w=3^(number of ones),
Q_w=2^(length), and define
S_w by F_w(x)=(A_w*x+d*S_w)/Q_w. Concatenation is in reading order.
For w=BR and v=CR,

    S_w=A_R*S_B+Q_B*S_R,
    S_v=A_R*S_C+Q_C*S_R,
    Q_B*S_v-Q_C*S_w=A_R*(Q_B*S_C-Q_C*S_B).

If G is coprime to6, then Q_B and A_R are units modulo G. With
G|S_w this proves the claimed equivalence, including prime powers.
The complete divisor hypotheses also give
A_B*Q_C=A_C*Q_B modulo G, so the two pieces have the same slope.
Transmission of the intercept is a separate condition. Neither identity
pays the part of a target divisor outside G.

For C1 R1 C2 R2 put (a_i,s_i,q_i)=(A_Ci,S_Ci,Q_Ci) and
(b_i,t_i,r_i)=(A_Ri,S_Ri,Q_Ri). Direct composition gives

    S=b2*a2*b1*s1+b2*a2*q1*t1+b2*q1*r1*s2+q1*r1*q2*t2.

Assume the edited word has at least one odd step. The full native
condition is Delta|d*S, equivalently N|S, where
Delta=Q_v-A_v>0 and N=Delta/gcd(Delta,d). In fixed local classes
write s_i=s_i0+G*e_i and suppose the base numerator S0 is divisible by G.
Then

    S/G=S0/G+(b2*a2*b1)*e1+(b2*q1*r1)*e2.

Since G|N, N|S is exactly (N/G)|(S/G). No coprimality between
G and N/G is needed. Solving the entire affine congruence permits
cancellation between the two changes; requiring each term separately
vanish can lose valid outputs. All phase caps remain separate tests.

## A fully paid shared factor is insufficient

Take B=1101111, C=001010, R=1100010010010111. The complete data are

    source (A,S,Q)=(4782969,37185853,8388608), D=3605639=79*45641,
    target (A,S,Q)=(59049,15742172,4194304), Delta=4135255=79*52345.

At offset d=45641 the source has positive ordinary phases, minimum 107351
and maximum 6831016. Both local affine coefficients match modulo 79.
The target has positive rational phases with extrema

    minimum=555040201/52345,
    maximum=9094790788/52345 < 6831016.

But (S_target/79) modulo 52345 is 42233, and gcd(d,Delta)=1.
The target is not integral. The local checker reconstructs all phases and
native parities from the literal words; no omitted high phase is assumed.
This refutes full transmission inferred from common-factor payment and
rational contraction. It is a native-offset example, not a counterexample
to a claim conditioned on a complete unit source.
