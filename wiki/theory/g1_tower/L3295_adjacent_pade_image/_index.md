---
name: theory/g1_tower/L3295_adjacent_pade_image
desc: |
  The actual adjacent partial-Pade image has rank four and an integral
  projection-kernel sequence reducing escape to a smaller second minimum.
tags: []
sources: []
id: L3295
statement: |
  Fix h>=1, r>=1, n-r>=h+2 and k>=0. Put q=3/2,
  phi(hb+s)=hb(b+1)/2+s(b+1), H(w)=sum_(j>=0)q^(-phi(j))w^j,
  R(w)=sum_(s<h)(w/q)^s, w_j=2q^(-j-1), and rho=-H(w_0)/3.
  Let Gamma(n,r) be the integer Q of degree <=n for which
  P=[QH]_(<=n) has ord_0(QH-P)>=n+r+1. Define A_0=1,B_0=0,
  A_(j+1)=A_j(w_j/q)^h, B_(j+1)=B_j+A_j R(w_j), and the raw
  coefficient pair E_j(Q)=(-B_j Q(w_j)-A_j P(w_j),-3Q(w_j)).
  Let s(n,r,j)>0 be the unique rational scaling making the image
  J(n,r,j)=s(n,r,j)E_j(Gamma(n,r)) integral with total coefficient
  gcd one. Choose any positive integers alpha_0,alpha_1, and set
  I={(alpha_0 s(n,r,k)E_k(Q),alpha_1 s(n,r,k+1)E_(k+1)(Q)):Q in Gamma(n,r)}.
  Then rank I=4. Under first-pair projection pi,
  pi(I)=alpha_0 J(n,r,k) and
  ker(pi|I)={0}^2 x gamma J(n-1,r+1,k+1), where
  gamma=-alpha_1 s(n,r,k+1)2^(k+2)/(3s(n-1,r+1,k+1)).
  The latter scaled image is integral without saturation, and
  det I=alpha_0^2 gamma^2 det J(n,r,k) det J(n-1,r+1,k+1).
  In coefficient 1-norm, with P0=pi(I) and K0 its vertical lattice,
  lambda_3(I)<=lambda_1(P0)+lambda_2(K0), and I contains a row
  (a,b,c,d) with ad-bc!=0 and norm <=lambda_1(P0)+2lambda_2(K0).
status: proved
tier: 0
depends_on:
  - L3294
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:41:47Z
---

# theory/g1_tower/L3295_adjacent_pade_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3295_adjacent_pade_image/_proof|_proof]]: Kink minors give rank, Gauss's lemma identifies the integral vertical
kernel, and reduction in a parallelogram bounds an escaping row.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/g1_tower/L3294_phase_kink_pade/_index|L3294]] for the full-rank
cancellation minors. The integral common-factor argument and covering
estimate are given in full. No independent examination is recorded.

For value alignment, let V_j be the least value order in J(n,r,j)
at rho, set V=max(V_k,V_(k+1)), and alpha_i=2^(V-V_(k+i)).
If rho=M is an ordinary integer, an escaping row satisfies

    2^V <= max(1,abs(M)) (abs(a)+abs(b)+abs(c)+abs(d)).

Thus a cofinal saving in the stated bound for the escaping norm would
exclude an integer realizer. No such saving is asserted. The smaller
single-point image's second minimum remains an arithmetic input.

The [shared evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/_index.md)
checks saturated source kernels, unsaturated evaluated images, exact
integral kernel and projection HNFs, and retained escaping witnesses.
The finite (h,n,r)=(5,10,5) image is also checked directly; it lies
outside the displayed sufficient rank range.

**Controls and integrality.** These are images of the specified source
kernel, without odd saturation or separate normalization of its rows.
The covering estimate is on four evaluated coefficients, and gives
no inexpensive polynomial-coefficient inverse into another family.
Only the displayed closing inequality uses an ordinary integer M.
The multiplier and sign versions preserve the source factor and roots;
the rational cyclic control is described in the research argument.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|adjacent-image argument]]
states the exact minimum gap and its generic integer-root countermodel.
[[theory/g1_tower/L3296_permanent_defect_transfer/_index|L3296]]
transports any supplied short escaping pair through one permanent
depth defect, paying its full affine change of bank.
