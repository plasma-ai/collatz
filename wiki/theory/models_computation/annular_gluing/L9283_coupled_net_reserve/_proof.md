---
name: theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_proof
title: "Proof of the conditional coupled reserve"
desc: "Exact center compatibility, integer liability settlement, annular debit payment, and the whole-orbit conditional consumer."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Proof of the conditional coupled reserve

***

## Original data and integral compatibility

Keep one positive odd m. Write n_0=m, a_t=v2(3n_t+1), A_0=C_0=0,
A_(t+1)=A_t+a_t, C_(t+1)=3C_t+2^A_t, and

\[
2^{A_t}n_t=3^tm+C_t,\qquad
x_t=2^{A_t}/3^t,\qquad S_t=x_tn_t=m+C_t/3^t.
\]

Thus S_(t+1)-S_t=x_t/3>0. Put D_t=2^A_t-C_t-3^t. A positive odd c_0
gives the negative starting point -c_0. It follows the actual first t
valuations exactly when

\[
2^{A_t+1}\mid M,\qquad M=m+c_0>m.
\]

Indeed each valuation word specifies one odd residue modulo 2^(A_t+1).
Equivalently, for all s<=t,

\[
c_s=M3^s/2^{A_s}-n_s
\]

is odd integral and obeys 3c_s-1=2^a_s c_(s+1). Starting from c_0>=1,
this native comparison transport preserves positivity. Conversely, oddness
of n_t+c_t=M3^t/2^A_t as an even integer forces the displayed divisibility.
The corresponding two forms are

\[
2^{A_s}(c_s+1)=3^s(c_0+1)+D_s,\qquad
2^{A_s}(n_s-1)=3^s(m-1)-D_s.
\]

Both use the same original c_0. Pair resultants follow by elimination of
that original; they are not an independent income term. In particular
D_(t+1)=3D_t+2^A_t(2^a_t-4), so for a subword from s to t,
3^s D_t-3^t D_s=3^s 2^A_s D_[s,t).

## Lifting an integer net reserve

Let H_s be the integers in the statement, and set h_s=H_s/x_s-n_s>=1.
The surplus label h_s can be rational: it is not a comparison center.
For a step t to t+1 choose

\[
U=2^{A_{t+1}+1},\qquad
M=U\left\lceil\frac{\max(m+1,H_t,H_{t+1})}{U}\right\rceil.
\]

The c_s above, for s=t,t+1, are positive odd and compatible through the
same original prefix. They satisfy c_s>=h_s because M>=H_s. Define

\[
Q_s=M-H_s=x_s(c_s-h_s).
\]

Q_s is a nonnegative integer and

\[
Q_s\le x_s(c_s-1).
\]

Thus the liability is payable entirely from comparison-center mass. The
remaining asset is H_s>=S_s+x_s; no actual-orbit mass is used to settle an
unrecorded debt. A change of M at a common endpoint changes Q by exactly
the same amount. During native transport with fixed M,

\[
Q_{t+1}-Q_t=H_t-H_{t+1}
 \ge 1+8(j(n_{t+1})-j(n_t)).
\]

Therefore V_s=8j(n_s)+M-Q_s=8j(n_s)+H_s decreases by at least one.
Initial mass may be any even M_0>=max(m+1,H_0), with Q_0=M_0-H_0.
When H_0=10m, take M_0=10m and Q_0=0.

This proof works for any integer H sequence satisfying the stated
inequalities. It is a representation lemma, not a proof of their global
availability. In particular a large gross center with a large matched
liability does not establish a positive net reserve.

## Exact escrow consumer

Use the finite-chart definitions of
[[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]], including
F(J)=2^(J+1)-2, beta(p)=L(p)+F(j(q(p))), and
d(p)=tau(p)+beta(E(p))-beta(p). All relevant paths in this paragraph lie
inside the successfully funded prefix. Put

\[
P(v)=v+F(\lfloor v/8\rfloor),\qquad
R(p)=P(V_p)-\beta(p).
\]

If q(p) is reached after L steps and has annular index J, then
V_p>=L+V_q>=L+8J. Hence floor(V_p/8)>=J and P(V_p)>=L+F(J)=beta(p).
This proves R(p)>=0. Across a completed chart of duration tau,
V_p-V_E>=tau, and monotonicity of F gives P(V_p)-P(V_E)>=tau. Subtracting
the two escrow values yields

\[
R(p)-R(E(p))\ge\tau(p)+\beta(E(p))-\beta(p)=d(p).
\]

Every signed debit, including each positive return, is charged once. The
initial correction is at most P(B), where B=8j(m)+H_0. Its possibly large
size is allowed; availability of the net reserve is the substantive premise.

## All prefixes and endpoint bounds

For every successful prefix,

\[
t+8j(n_t)<B,
\]

since V_t>=8j(n_t)+S_t+x_t>8j(n_t). This includes censored charts, unfinished
climbs and exterior endpoints. If successful funding holds for all
preterminal prefixes, no infinite path or nonterminal cycle is possible,
because t cannot remain below finite B.

Raw liabilities are bounded too under that same global premise. Set
J_0=floor(B/8). Then n_t<2^(J_0+1), every a_t<=J_0+2, and
A_t<=B(J_0+2). Since H_t<=V_t<=B, the chosen masses satisfy

\[
M\le\max(m+1,B)+2^{B(J_0+2)+1}.
\]

Also Q<=M and c_t<=M3^B. These conditional finite bounds cover final
comparison centers and liabilities, rather than discarding them through
cancellation.

Conversely, on a finite terminating orbit choose an integer H_0 exceeding
the finite maximum of
t+8(j(n_t)-j(m))+S_t+x_t, including the terminal endpoint, and set
H_t=H_0-t-8(j(n_t)-j(m)). The hypotheses hold. Thus existence of some finite
initial net bank for every odd m is equivalent to every positive integer
reaching 1; even originals first undergo finitely many halvings. The
particular choice H_0=10m is not proved by this equivalence.

## Controls and standing

For an+b replace 3 by a and use the signed carry C. The compatible native
comparison map is a*c-b, and D=2^A-C-a^t. The same accounting algebra
cannot pay an infinite positive native cycle: V decreases by one while
solvency requires V>0. The four retained controls exhaust finite banks,
despite their nonzero final D values. No upward skip-free assertion for
native five is used. All integral centers belong to one actual original;
rational shadows or separately chosen source residues do not supply it.

The complete conditional argument is author-recorded. Its finite executable
checks are supporting examples, not an independent verification or a proof
of the missing uniform solvency premise.
