---
name: theory/g2_divergence/L4827_full_lattice_nonorbit_control/_proof
title: "Proof of L4827"
desc: "Author proof of L4827: A single height-controlled non-orbit has a full shallow return lattice and divergent original and successor logarithmic masses."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:11:37Z
---

# Proof of L4827

***

Every prefix depth is at most two. The quadratic tail is 1 modulo 4, so its depth is exactly one. A depth-one time can fail the full-pd inequality only at h=1, since its allowance at h>=2 is at least two. A depth-zero time needs checking only at h=1,2. Direct inspection of these finite prefix tests proves that 0,1,3,4 are full pd; every tail time is full pd of depth one.

Each of the finitely many prefix and join pairs obeys 2(x_(t+1)+1)<=3(x_t+1). In the tail, write k=j+5>=5. The difference between the right and left sides is

    3(4k^2+2)-2(4(k+1)^2+2)=4k^2-16k-6>0.

The two equal zero displacements at starts 0,3 and the two equal unit displacements at starts 1,4 have lag one and belong to the original eligible support at cut six. The determinant of (1,0),(1,1) is one. Thus the full frequency lattice is Z^2.

For each fixed positive lag h, tail-to-tail differences are

    x_(t+h)-x_t=8h(t-19+5)+4h^2,

strictly increasing in t. There are at most 19 other starts. Hence every positive-lag multiplicity a(h,delta) is at most 20. Therefore

    integral |F_N|^4
      =N^2+2 sum_(h>0,delta)a(h,delta)^2
      <=N^2+40 sum_(h=1)^(N-1)(N-h)
      <=21N^2.

For Q_N, the tail states are T(4k^2+1)=6k^2+2. Their fixed-lag differences are again strictly increasing. There are still only 19 prefix starts, so the same fourth-moment bound holds. The time shift by one changes no norm. L4823 and E_N>=N^2 now imply for both polynomials

    M_N >= (N^2/E_N)log(1+E_N/N)>=log(1+N)/21.

In particular no bounded mass follows from the relaxed hypotheses, even though arbitrary trigonometric trials are allowed. More concretely, at N=4^200 the cutoff in L4820 is J=206. For R=ceil(log_4 bit_length(1))=0, a signed-tail allowance A<=1 would give sum_(r<J)w_r<=8 by the elementary identity of L4824. The variational mass bound applied directly to Q_N would then give M(Q_N)<=8 log4+4^(-6), but the lower bound is greater than (200/21)log4. These are incompatible. No original/successor endpoint comparison is used on this non-orbit.

The control fails forcing at its first transition. Thus the obstruction identifies exactly what a stronger same-source proof must use and does not contradict a supplier restricted to genuine H2 histories.
