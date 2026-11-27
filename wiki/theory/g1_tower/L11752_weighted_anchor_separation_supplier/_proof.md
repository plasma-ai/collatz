---
name: theory/g1_tower/L11752_weighted_anchor_separation_supplier/_proof
desc: "A sublinear logarithmic evaluated-anchor loss supplies paid separation; a weighted integer-image or continued-fraction bound suffices."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T09:45:00Z
---

# theory/g1_tower/L11752_weighted_anchor_separation_supplier/_proof

***

Use the one-flip trace source and full lattice of
[[theory/g1_tower/L11745_one_flip_partner_defect/_index|the complete covolume bound]].
Throughout, T=4^k-1, c=(T-1)/2, h=c+2k+21, R_k=4k+42,
A=2^(2k+25), B=a^(2k+18), a in {3,5}, and w=A/B.
Use N,M,E_h,g_U from [[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|the full-triple quotient theorem]].
The notation H(k,C) denotes the exact bound of
[[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the cheap-space theorem]].
TC4 below refers to the full quotient inequality in the linked L11751 proof.
All cofinal asymptotics below are along the same unbounded set of k.
The positive part of a logarithm can be used in every height hypothesis;
N/M>7/8, so this makes no asymptotic difference.

## Cofinal supplier with an adaptive residual budget

Let U be a shortest nonzero contact in the TRIPLE norm at grade h. A zero
evaluation would give U=DV with V in K_(h-1) and N(V)<N(U), impossible.
The full pair covolume bound and norm comparison give log2 N(U)=O(T).

For any integer C with 1<=C<=k+19, Minkowski's argument in L11744 supplies
j=R_k-C independent contacts with triple log norms <=H(k,C)+O(log T).
A j-dimensional such space can be chosen to include U: retain j-1 of the
supplied vectors independent together with U. Its polynomial rank is two,
and the common residual degree is at most C. Since some component of U
is a unit in Q[X]_(D), the determinant identity

    U_j det(V_i,V_l)=V_(i,j) det(U,V_l)-V_(l,j) det(U,V_i)

shows that the minimum D multiplicity among crosses with U is the common
cross multiplicity of this space. Thus some supplied V has multiplicity
0<=t<=C. At t=0 the paid pair is already obtained; otherwise TC4 applies.

It therefore suffices, cofinally, to have such an O(T)-height anchor with

    log2(g_U N(U)/M(U)) = o(kT).                    (WA)

For clarity, this is much weaker than a strict O(k)-scale
contraction guard. Choose C(k) tending to infinity sufficiently slowly that
C(k)[T+log2(g_U N(U)/M(U))]=o(kT), with C(k)<=k+19. Then
H(k,C)=O(kT/(C+1))+O(k^2)=o(kT), and TC4 gives log2 N(W)=o(kT).
The original complete pair norms are no larger. More generally, a directly
supplied anchor with log2 N(U)=o(kT) and WA suffices: choose C also slowly
enough that C log2 N(U)=o(kT). Then H(k,C) eventually dominates its height,
so it can still be included in the selected space. Shortestness is only one
way to ensure a cheap nonzero evaluation. In this general form the
strict contraction guard implies WA (the triple/pair norm comparison costs
only O(log T)), while WA permits a much larger evaluated-content loss.

The same-source bad anchors (1+X)V do not refute WA. Their compulsory
factor A+B costs O(k), while the strict contraction inequality needed a
specific bound smaller than B-A. No universal WA assertion is proved here.

## An equivalent primitive-line quantity and an isotropic sufficient input

Keep N_G=B^(T-1)G(w) and

    Omega={(x,y,z) in Z^3: x N_G=A^T y+B^T z},
    L_B(x,y,z)=max(|x|,B|y|,B|z|),
    lambda_Omega=min_(P in Omega, P!=0) L_B(P).

For P_U=E_h(U)/g_U the identity

    g_U N(U)/M(U)=N(U) B^h/L_B(P_U)                 (TC5)

is EXACT. Thus the evaluated-content and small-evaluation losses combine
into one primitive-direction height. In particular the source-specific
estimate

    max(0,log2(B^h/lambda_Omega))=o(kT)              (IG)

implies WA and hence L11749. It would suffice to prove a loss O(T), or to
bound only P_U for one selected cheap anchor. IG controls ALL Omega points,
including ones with expensive or unavailable grade-h lifts, so it is only
a sufficient condition; no converse from L11749 is known.

The natural weighted determinant scale is B^((T+1)/2); its log differs
from log B^h by (2k+20)log B=O(k^2), which is harmless here. The finite
test is exact Gauss reduction of Omega in coordinates (x,By,Bz), followed
by ||P||_infinity>=||P||_2/sqrt(3). It is an isotropic shortest-vector
question, distinct from a thin near-vertical exclusion box.

IG is false for arbitrary bounded sign sources: G=1+X+...+X^(T-1)
gives the primitive point (B-A,-1,1), with L_B=B. Its loss is
(h-1)log B=Theta(kT). Thus bounded coefficients alone cannot supply IG.
This control has low-grade contacts and is not the trace source.

The exact open link is IG for the one-flip trace source, or WA for one
cheap anchor. Low formal-contact grade exclusion over Q or F_2 does not
by itself convert a small ordinary integer Omega point into a polynomial
contact of the forbidden grade. Such a conversion, with all carries paid,
has not been proved. Finite index two of the full evaluated image does not
bound the norm of the required lift either.

## Exact continued-fraction supplier and its standing

Put N=B^T and mu=N_G A^(-T) modulo N, in [1,N-1]. It is a unit modulo N
because the last sign of G is a unit modulo B. Let a_max be the maximum
partial quotient of the finite regular continued fraction mu/N.
For any 0<q<N, the standard consecutive-convergent basis argument gives

    q min_(p in Z)|mu q-Np| >= N/(a_max+2).

Here is a proof of the approximation input. For x=mu/N choose consecutive
regular convergents p_i/q_i,p_(i+1)/q_(i+1) with q_i<=q<q_(i+1).
Choose the later denominator if the initial two denominators coincide.
Their signed errors have opposite signs, except that the next error is
zero when that convergent is final. The two integer vectors form a
unimodular basis. Write (p,q)=a(p_i,q_i)+b(p_(i+1),q_(i+1)).
If a,b have opposite nonzero signs, the error has absolute value at least
|q_i x-p_i|. Both coefficients positive would give q>=q_(i+1), and
both negative would give q<0. If one coefficient is zero, the same bound
or a contradiction follows immediately. Thus |qx-p|>=|q_i x-p_i|.
For the rational complete quotient alpha_(i+1),

    q_i |q_i x-p_i|=1/(alpha_(i+1)+q_(i-1)/q_i)>=1/(a_max+2).

Multiply by q/q_i>=1. The final convergent denominator N is excluded
by q<N, so every error used is nonzero. This proves the displayed
inequality for all integer p, including unreduced fractions.

For an Omega point, y=mu x modulo N. If 0<|x|<N, the preceding inequality
and max(|x|,B|y|)^2>=B|xy| show

    lambda_Omega >= sqrt(B^(T+1)/(a_max+2)).          (CF)

If |x|>=N or x=0, the same bound is immediate; the x=0 nonzero points
have |y|>=N. Therefore

    log2(B^h/lambda_Omega)
       <=(2k+20)log2 B + (1/2)log2(a_max+2).

The source-specific estimate log2(a_max+2)=o(kT) would suffice for IG,
WA and the original paid separation. It is NOT proved cofinally. Bounding
all partial quotients is stronger than bounding only the relevant shortest
point, and has no established converse from L11749.
