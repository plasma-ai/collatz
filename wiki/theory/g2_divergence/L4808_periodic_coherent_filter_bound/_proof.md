---
name: theory/g2_divergence/L4808_periodic_coherent_filter_bound/_proof
title: "The coherent filter bound holds on every bounded history \u2014 proof"
desc: "A finite period filter belongs to the prescribed shallow-lag support and bounds its cost by (K+2p+1)2^-r, retaining every terminal factor."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# The coherent filter bound holds on every bounded history — proof

This proves [[theory/g2_divergence/L4808_periodic_coherent_filter_bound/_index|L4808]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## A finite filter on the eventual cycle

Use the trial support S_(N,r), cost Lambda and minimum b_(N,r) defined in L4807. A full shallow anchor and H2(V) have the definitions on that card and proof. The argument applies to positive integer histories of T_a,c with odd a>=3 and c=1 or -1.

Let K be the preperiod and p the period of such a history. Every preperiod
state is distinct from every other preperiod state and every cycle state;
the p cycle states are distinct. The H2(V) assumption supplies at least one
full shallow anchor in each cycle period. Fix r and write lambda=4^(-r).

If 2^r>=p and N>=K+2p+2^r, put L=floor(2^r/p) and use

    Q_L(z)=1-(1+z+...+z^L)/(L+1),
    q_L(s)=Q_L(s^p)=(1-s^p) h_L(s^p),
    h_L(z)=sum_(j=0)^(L-1) (L-j)/(L+1) z^j.

Every frequency jp,1<=j<=L, is available in S_(N,r): two full shallow
anchors in the tail have that lag and zero state difference. Thus this is
a valid trial in the specified family, not a new trial granted knowledge
of a different orbit.

Direct orthogonality gives

    ||1-q_L||^2=1/(L+1),
    ||q_L||^2=L/(L+1),
    ||h_L||^2=L(2L+1)/(6(L+1))<=L/3.

The prefix and each cycle state occupy disjoint spatial monomials. On a
cycle state the finite time sum is D_m(s^p), with its actual finite m, and

    D_m(z) Q_L(z)=(1-z^m) h_L(z).

The coefficients of h_L are nonnegative, so
||(1-z^m)h_L||^2<=2||h_L||^2, including m=0. Every terminal factor
1-z^m is retained. It follows, for the original prefix at that N, that

    ||F_N q_L||^2<=K+(2p/3)L,
    Lambda_(N,lambda)(q_L)
         <=(p+2/3)2^(-r)+K4^(-r).

If N<K+2p+2^r, the constant trial gives
b<=N*4^(-r)<(K+2p)4^(-r)+2^(-r). If 2^r<p, use b<=1<=p2^(-r).
These cases prove the uniform finite inequality

    b_(N,r)<=(K+2p+1)2^(-r)  for all N,r.                  (P17)

This proof also allows signed positive cycles and quinary positive cycles.
It neither assumes nor proves boundedness of an unknown ternary source;
using its K,p in the open case would be circular. It establishes that the
specific family proposed in (P12) admits the required mechanism on the
complete controls, including arbitrary finite transients.

The shared evidence checks the actual graph product F_N q_L,
its exact energy, support membership at full-pd anchors and (P17), at
N=16,64,256 and r=0,...,8. Its 216 rational checks cover sources 1,16,18,27,
(4^8-1)/3,2^14, the signed cycle at 5, and the quinary cycle at 13. Their
(K,p) are respectively (0,2),(3,2),(13,2),(69,2),(15,2),(13,2),(0,3),(0,7).
This is a proof-backed control test, not evidence for an unbounded history.
