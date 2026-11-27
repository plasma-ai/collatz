---
name: theory/g1_tower/L12590_logarithmic_clearance_word/_proof
title: "A literal H1 word with logarithmic clearance \u2014 proof"
desc: |
  An infinite bounded-mass word has nearly tight depth clocks, linear deep depths, quadratic endpoint growth and only logarithmic clearance.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# A literal H1 word with logarithmic clearance — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

The following construction supplies a word with a smaller clearance scale. Take this finite prefix, which has 76 odd and 28 even letters and ends in zero:

    10110010111101101111011011110110111011101111011101111011011110111011011101110111011101101110111011011110

Append a deep run of 12 ones. The prefix satisfies
`2^(12+28+76)9<=3^76` and has the stopping-rule overshoot less than
4beta-1<1+beta: it is the first crossing obtained by successively appending
110, 1110 or 11110 to 10110010. The exact evidence checks this prefix.
The choices of middle-block order below may be arbitrary; the retained finite
witnesses specify one such choice. At transition i>=1 put

    d_i=12+i, q_i=6+ceil(log2(i+1)), G_i=floor((3d_i-q_i)/2).

Given the previous endpoint U,E, choose the least A>=0 such that

    3^(U+A) >= 2^(d_i+E+G_i+U)(i+3)^2,                       (TC)

and put B=G_i-A. The middle is one zero followed by A blocks 1 0^e,
e in {1,2}, with total B zeros. Append the next deep run 1^d_i.
The order of these one/two-even blocks is arbitrary; the finite test uses
a deterministic shuffle. Then Q_i=3d_i-2G_i is q_i or q_i+1, so Q_i grows
only logarithmically while the deep depths grow linearly.

Here is an all-index feasibility check, not an extrapolation from the
24 stored stages. Write a=1+beta and l_i=2log2(i+3). At the endpoint before
transition i, induction from minimality in (TC) gives

    beta U-E=a(d_i-1)+l_(i-1)+theta, 0<=theta<a.

For the initial endpoint the same assertion follows from the stopping rule:
each preparatory block raises beta j-E by at most 4beta-1<a. Set
Delta l=l_i-l_(i-1), so 0<Delta l<1. The least integer A satisfies

    (G_i-beta d_i+Delta l)/a < A
       < (G_i-beta d_i+Delta l)/a+2.

Exact integer comparisons `3^125>2^198` and `3^200<2^317` give
0.584<beta<0.585. For i>=7, d_i>=19 and q_i<=d_i/2. The upper estimate yields

    (1-beta)G_i-2beta d_i+2Delta l+5a
       < 9.925-0.544d_i <0,

and hence 2A+1<=G_i. The lower estimate and G_i>=5d_i/4-1 yield

    (2-beta)G_i-3beta d_i+a
       >= (5/2-17beta/4)d_i+2beta-1 >0,

and hence G_i<=3A+1. Also A>=1. Thus A+1<=B<=2A+1, exactly the condition
needed to build the middle. The first six cases, checked as integers, are
(A,B)=(7,9),(6,11),(8,10),(7,12),(8,13),(9,13). This proves infinite
feasibility for the stored initial word. The inequality q_i<=d_i/2 follows
from ceil(log2(i+1))<=i/2 for i>=6; check i=6,7 and then each power-of-two
interval (2^(h-2)>=h for h>=4).

Minimality in (TC) puts the next anchor clock in

    -2log2(i+3)-a < kappa <= -2log2(i+3).

Every middle run has depth one, with score at most 1 relative to the previous
endpoint, while the next anchor has score Q_i>=7. The deep-anchor scores
strictly decrease since Q_i<5(d_i-1). The pd depths within the previous
deep run are therefore exactly those >=ceil(Q_i/5). This proves full H1,
including all sufficiently late pd times, not just the designated anchors.

The literal mass is bounded. Indeed B<beta(G_i+d_i)/a<0.925d_i, whereas
beta U-E>=a(d_i-1). Thus at every middle prefix

    beta U-E-B > d_i/2-2.

The total mass of that entire middle is at most 2^(E+B)rho^U, hence at most
4*2^(-d_i/2). The sum converges. Middle depths are one and their clocks are
bounded by 3-d_i/2; clocks decrease through every deep run. This gives the
complete clock and mass controls, together with the literal cumulative
powers-of-two law. It is a formal word, not an ordinary infinite orbit.

Asymptotically A_i=((3/2-beta)/(1+beta))d_i+O(log i), so
U_i is of order i^2, S_i is of order i log i, and S_i/U_i tends to zero.
Thus a clearance saving in (AC) need not be a fixed linear saving in m.

The shared evidence retains the exact displayed initial word and checks the first six integer feasibility cases, the finite pd structure and the stated logarithmic rational bounds. The inequalities above, rather than those finite checks, prove existence at every stage. No ordinary realization is used or asserted.
