---
name: theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_proof
desc: "Window cancellation, positive growth, and the exact scope of the full-alphabet control."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_proof

***

Iterate the recurrence L times at each selected position and combine
with coefficients x_s. Every carry term cancels, giving

    q^L sum_s x_s Z_(s+L)=p^L W.

Both sums are integers. Coprimality gives q^L dividing W. This
step uses actual integral endpoints, not merely a formal carry word.

Combine repeated positions before defining T. Since
Z_(s+1)>=rho Z_s, every earlier term obeys
Z_s<=rho^(s-T)Z_T. Consequently

    (|C|-tau)Z_T <= |W| <= (|C|+tau)Z_T < 2|C|Z_T.

Under tau<|C| the first member is positive, so integer divisibility
gives q^L<=|W|. The middle inequality is weak: at p=9,q=8,c=1,
Z_0=8,a_0=0,L=1,T=0,C=1,tau=0, both its sides equal 8.
This is the actual native path 11->17->26->13 with word 110.
The final strict inequality is valid and sufficient.

Iteration from the original also gives

    Z_T <= rho^T Z_0 + cA/(p-q) (rho^T-1)
         <= (Z_0+cA/(p-q))rho^T.

Combining proves the statement. The original, last coefficient,
earlier-coefficient dominance cost and terminal position all occur
in the estimate.

For comparison with polynomial certificates, put F=sum a_s z^s,
beta=q/p, take an integer polynomial Q of degree at most D, and
let P consist of the coefficients of QF through degree D. Summing
the endpoint identities gives the exact expression

    p^D [pZ_0 Q(beta)+cP(beta)]
      = q^(D+1) sum_(j=0..D) Q_j Z_(D+1-j).

For N>D+1, vanishing of coefficients D+1 through N-1 of QF is a relation
among windows of length N-D-1 in the right-hand sum. This is the
window form of the source evaluation in
[[theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_index|the polynomial consumer]],
not a proof that the needed coefficients exist.

For the native normalization c=p-q and A=1, specialize to
D=3n, N=4n, n>=2, Q=C+z^n R with C>0. The last selected
position is T=3n+1, the window length is n-1, and, if H bounds
the coefficients of Q,

    tau<=H beta^n/(1-beta).

Thus such a certificate is impossible whenever both

    H/C < (1-beta)(p/q)^n,
    C < (q^4/p^3)^n/[2p(Z_0+1)].

The first condition pays dominance; the second pays the size
comparison. The size cost uses C rather than H, and no separate
sign test for P(beta) is needed. This sharpens the consumer,
but supplies neither inequality for a constructed binary relation.

For g_(s+1)=ceil(pg_s/q), every positive ordinary integer g_0
gives a strictly increasing infinite integer orbit. Its carries
qg_(s+1)-pg_s lie in {0,...,q-1}. Apply the proved implication
with c=1,A=q-1: no dominant certificate along this control can
satisfy the forbidden strict size condition. Thus hypotheses
shared by this control cannot alone construct such a certificate.

The control does not exclude binary-sensitive lifting. At p=9,q=8,
g_0=1, its first carry is 7, for which a(a-1)=42; binary carries
instead satisfy a(a-1)=0. No inexpensive nonlinear certificate is
supplied by this observation. Qualitative binary window generation
and quantitative integer lifting remain distinct questions.
