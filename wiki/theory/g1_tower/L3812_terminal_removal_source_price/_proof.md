---
name: theory/g1_tower/L3812_terminal_removal_source_price/_proof
desc: Exact terminal toll removal with a fixed nonpositive source center cannot give a cofinal fractional height saving.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3812_terminal_removal_source_price/_proof

***

Let N_t=sum_(i<t)K_i, S_t=sum_(i<t)D_i, M=m_0 and
U_t=2^N_t m_t/3^S_t. For a reduced rational q=u/d put H(q)=max(|u|,d),
and let out(n) be its absolute part prime to six. For positive shifted
endpoints A=M+q0 and F=m_j+qj, choose a common denominator l, put
V=lA, Z=lF, R=2^N_j Z-3^S_j V, and divide both 3^S_j V and R by
their full gcd. Write Q for the residual after this division and
W=(M+1)H(q0)H(qj)out(Q). Exact R=0 is excluded. The choice of l
has no effect on Q or W.

Take any complete normalized path with positive banks prime to six and
D_i,K_i>=1, C_i positive and prime to six. Let 1<=e<j. Write its suffix as

    2^L m_j=3^T m_e+B,
    L=N_j-N_e, T=S_j-S_e.

The composed B is prime to six. Choose a source center q0=u/b in lowest
terms, b>0, and put alpha=bM+u>0. Remove the whole suffix toll with

    qj=-B/2^L,       m_j+qj=3^T m_e/2^L>0.          (19)

Its reduced denominator is exactly 2^L, so H(qj)>=2^L, even when the
composed B exceeds 2^L. Put v=v2(alpha), w=v3(b), and
g_e=gcd(out(alpha),m_e). If

    N_e>v,             S_e+v3(alpha)>w,              (20)

then the final primitive residual is exactly

    Q=[b 2^N_e m_e-3^S_e alpha]/[2^v 3^w g_e].     (21)

It is prime to six; it may have either sign, and Q=0 is excluded.

Proof: use the common denominator b2^L, which may be nonminimal since a
common scaling cancels from the final gcd. The main term and residual have
the common factor 2^L 3^T. The remaining terms are 3^S_e alpha and
b2^N_e m_e-3^S_e alpha. Since gcd(alpha,b)=1 and m_e is prime to six,
(20) fixes the residual's valuations at v and w. Its common factor away
from six is exactly gcd(out(alpha),m_e). This proves (21). In particular,
the primitive outside content has not been replaced by raw support size.

Let A=M+q0=alpha/b. Since

    |b2^N_e m_e-3^S_e alpha|
       =b2^N_e m_e |1-A/U_e|,

and 2^v g_e<=alpha, 3^w<=b and alpha<=(M+1)H(q0), (21) gives

    W >= 2^N_j m_e |1-A/U_e|.                       (22)

The two exceptional valuation cases also have exact prices:

* If N_e<=v, then alpha>=2^N_e and
  W>=(M+1)H(q0)2^L>=2^N_j.
* Otherwise, if the ternary condition in (20) fails, coprimality gives
  3^S_e|b, and

      W >= (M+1)3^S_e 2^L
        =2^N_j (M+1)m_e/U_e.                       (23)

On a path with E_j=o(N_j), U_e=M2^E_e and 0<=E_e<=E_j=o(N_j).
Thus (23) cannot give a fixed-fraction cofinal saving either. These facts
use only the two endpoint heights, not an illicit product of refresh costs.

**Consequence, proved at author scope.** For any one fixed rational q0<=0
with M+q0>0, all nondegenerate choices (19), at arbitrarily chosen cuts on
one unchanged infinite positive integer path, satisfy

    W >= c(M,q0,path) 2^N_j,       c>0.             (24)

For q0<0, the nonsaturated case uses
1-A/U_e>=-q0/M. For q0=0, e>=1 gives
1-M/U_e>=(U_1-M)/U_1>0. The binary saturated case already has c=1.
For the ternary saturated case, b is fixed and D_i>=1 bounds e, so its
finitely many U_e supply a positive constant in (23). This also covers
bounded cut indices. No growth hypothesis for K_i is needed for (24).

This closes a specific repair of the two-edge balanced correction: keep its negative source correction
and compose the terminal cancellation through any number of later resets.
The pair's Q=1 on its first two edges is not a persistent fractional saving.
The fixed original source, not an ensemble of successively larger M, is
essential to the constant in (24).

For completeness, if q0 is any fixed rational, the same proof works unless
the increasing sequence U_e has the finite limit A=M+q0. Nondegenerate
bounded cuts again give positive constants; on unbounded cuts the relative
error in (22) tends to a nonzero constant unless A=lim U_e. The equality
exception can occur only for q0>0. No irrationality of lim U_e, or even its
finiteness, is proved here.

**Verification scope.** Author-recorded exact algebra. Both denominators are cleared before the gcd. Signed cancellations and fresh endpoint centers outside (19) are not excluded by (24).
