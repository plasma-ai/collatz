---
name: theory/g2_divergence/L4331_unbounded_pd_residual_content/_proof
title: Unbounded residual content at shallow positive pd anchors — proof
desc: |
  Exact argument, hypotheses, integrality and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Unbounded residual content at shallow positive pd anchors — proof

***


The shifted ternary branches are 3z/2 at an even state (symbol 1) and
(z+1)/2 at an odd state (symbol 0). A time s is pd when
3v2(z_t)-2(t-s)<=3v2(z_s) for every t>=s.

Fix r>=3, m=2^r-3 and P=ord_m(2). Since 3=2^r modulo m,
both 2^P and 3^P equal one modulo m. Also P>=4: none of the possible
odd moduli 2^r-3>=5 divides 2^j-1 for j=1,2,3.
For the specified word, direct prefix recurrence gives the first three
exits and relative data of L4329 as follows:

    a_0=3, b_0=-2, d=1, M=2^(r+1),
    C_1=3, D_1=1, C_2=3^P,
    D_2=3^(P-1)+2^(2P+1)*(3^(P-1)-2^(P-1)).      (1)

Here the first following zero run is r+1 and u_0=r+2. Reduction of
(1) modulo m gives D_2=3^(-1)+2*(3^(-1)-2^(-1))=0. Since s=b_0/2=-1,

    J_1/2=m,
    J_2/2=D_2*(-C_2+(M/2)*D_2).

Therefore gcd(J_1,J_2)/2=m exactly. This is the full residual g0;
it is not merely a three-primary estimate.

## Ordinary positive completions and the whole future

Let T=r+3P+2 and let a_T=3^(P+1), E_T be the exact prefix data of
the word. Because the word ends with a nonempty one-run, E_T is
divisible by three. Choose K in the class

    2^K = E_T*2^(-T)-1 mod a_T,
    z=(2^T*(2^K+1)-E_T)/a_T.                     (2)

The right side of the congruence is a unit modulo three. Expanding (1+3b)^3 proves v3(4^(3^j)-1)=j+1 by induction.
Thus two has order 2*3^(e-1) modulo 3^e, the number of its units,
so all units are powers of two. Thus there are arbitrarily large
K in a single exponent class and (2) is a positive integer for large K.
Backward prefix reconstruction is integral at each step: its numerator
contains the appropriate power of three, since a_T divides the initial
numerator and every intervening power of two is a unit modulo three.
Reversing a 1 step makes the previous state even; reversing a 0 step
makes it odd. Thus (2) realizes the word, ending at 2^K+1. This is an
ordinary positive orbit, not only a parity cylinder over the 2-adics.

The following K zero steps are explicit states 2^(K-j)+1 for 0<=j<K;
they lead to 2 and thereafter the positive cycle 2,3. The anchors 0 and
r+2 have depth one. The only later nonzero depth peak outside those
initial one-runs is P-1, at time r+2P+3. Relative to the second anchor,
its score is 3(P-1)-2(1+2P)=-P-5<3. Scores decrease along each
one-run; zero-run states have depth zero. The terminal cycle has depth
at most one and is later than both anchors. These observations prove
the pd inequality for the entire future at both anchors.

## Exact witnesses and scope

For r=3, P=4, the exits are (1,6,17) and a source is
(2^17*(2^135+1)-443070)/243. For r=4, P=12, the exits are (1,7,42)
and a source is (2^42*(2^885735+1)-380420296066782)/1594323.
The evidence reconstructs their short prefixes and proves the long tail
by the displayed formula, without simulating its many zero steps.

This refutes an unconditional small-residual inference from shallow pd
anchors. It does not refute eventual small residual, useful selection,
or a different joint bound on one DIV+H2 orbit. Varying convergent
sources cannot supply that counterexample. Ternary divisibility and
ordinary positive completions are explicit here; no analytic estimate
or real convergence argument supplies a nonzero certificate.
