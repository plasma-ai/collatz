---
name: theory/g1_tower/L11764_fixed_top_contact_supplier/_proof
desc: "Two fixed top fibers supply root separation exactly when their complete pointwise prices are sublinear."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/g1_tower/L11764_fixed_top_contact_supplier/_proof

***

Let k>=3, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b, and R_k=2b.
Fix a primitive alpha in F_(2^(2k)), set s_i=(-1)^Tr(alpha^i), and flip
only s_c to obtain epsilon_i. Put G=sum_(i=0)^(T-1) epsilon_i X^i.
The complete lattice K_n consists of integer pairs U=(Q,R) satisfying
QG-R divisible by X^T and grade(U)=max(deg Q,deg R+1)<=n. Every norm
includes all coefficients of BOTH Q and R. Write
E_U=(QG-R)/X^T and Delta(U,V)=(Q_U R_V-R_U Q_V)/X^T.
The clock is w=A/B, A=2^(2k+25), B=a^(2k+18), a in {3,5}.

## The two fibers

Assume the full fixed top image pi_h(K_h), pi_h(U)=(q_h,r_(h-1)),
equals P_2={(x,y):x=y mod2}. Choose integral lifts v_1,v_2 of (1,1)
and (0,2). Their fibers are v_i+L with L=K_(h-1), in the same padded
complete metric. The full-rank argument of [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758]] gives
rank L=4k+40. Every pair of representatives has leading cross coefficient
2, hence separates at BOTH clocks by [[theory/g1_tower/L11762_contact_boundary_reversal/_index|the boundary test]].

Write v_i=w_i+v_i,perp relative to span_R L. The pointwise price theorem
[[theory/g1_tower/L11763_pointwise_dual_price/_index|L11763]] proves that these two fibers contain contacts of
log norm o(kT) if and only if, for both i along the same cofinal sequence,

    log2(1+||v_i,perp||+nu(w_i,L))=o(kT).

The factor sqrt(2pi)(4k+40) costs only O(log k) bits. Integral
representatives attaining each minimum exist because each affine lattice
is discrete. No hypothesis of diagonal normality or a pencil is needed
after the displayed top image is granted. A paid separating pair need not
lie in these two fibers, so no converse from calibrated separation is claimed.

## A conditional algebraic supplier for the top image

Under the N/PC premises of [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|the integral Padé coordinates]] and
[[theory/g1_tower/L11757_complete_pencil_dual/_index|the complete pencil code]], let delta=Delta(U_1,U_2),
d=|delta|/2, g=H(1,X)^t, and det H a unit modulo d. Write (m_1,n_1)
for H's second column. It is jointly primitive modulo EVERY composite d:
a prime dividing d and both entries would divide det H. The full code

    L_b=d Z^(2b)+{p g:deg p<=b-2}

therefore has leading half-coordinate image

    Lambda_infinity=d Z^2+Z(m_1,n_1),
    covol(Lambda_infinity)=d.

If M has columns tau(U_1),tau(U_2), then det M=delta and the map to
actual tops is (2/delta)M. Its absolute determinant is 2/d, so the
integer top image has index two. Every contact top lies in P_2: modulo
two, G=(1+X^T)/(1+X), Q=(1+X)Q' and R=Q', hence q_h=r_(h-1).
The top image must equal P_2. This is conditional on PC, not a proof of
cofinal PC or of any cheap lift of a projected leading point.

## Complete rounding identity

For a row basis b_i of L let b_i^* be its Gram--Schmidt vectors,
d_i=||b_i^*||^2 and b_i=sum_(j<=i)mu_ij b_j^*, mu_ii=1. For a lift v,
put y_i=<v,b_i^*>/d_i. Backward nearest-plane rounding chooses integers z_i
nearest to y_i-sum_(j>i)z_j mu_ji. Set

    e_i=y_i-sum_(j>=i)z_j mu_ji, |e_i|<=1/2.

Orthogonality gives the exact full coefficient price

    ||v-sum z_i b_i||^2=||v_perp||^2+sum_i e_i^2 d_i.

This constructs finite lifts and bounds their norms, but is not an
asymptotic estimate. A bound on every d_i is sufficient; the pointwise phase
formula permits other ways to estimate precisely these fibers. The cofinal
top image, real-lift price and phase estimate remain separate open inputs.
