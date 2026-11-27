---
name: theory/g1_tower/L3324_matching_reflection_images
desc: |
  Matching Thue reflection contacts have two directions at every order,
  an exact one-bit congruence image and uniformly positive real matrices.
tags: []
sources: []
id: L3324
statement: |
  Put q=2/3, tau(k)=s_2(k) mod 2 and
  e_k=k(k+1)/2-sum_(0<=r<k)tau(r). For h>=1 let the contact space
  consist of rational polynomial pairs (A,B), both of degree at most h,
  with B+A Y_f=O(z^h) at zero and B+A Y_b=O(1) at infinity,
  where Y_f=-sum_(k>=1)q^e_k z^k/2 and
  Y_b=1/2+sum_(k>=1)q^e_k z^(-k)/2. This space has dimension two.
  Its endpoint solutions L,R for A, with endpoints (1,0),(0,1),
  satisfy R(z)=z^h L(1/z). For A_+=L-R and A_-=L+R and their
  unique B_+,B_-, the cross polynomial is
  A_+ B_- - A_- B_+=-s_h z^h, where s_h is an odd unit of Z_(2).
  The matrices K_h=(q^e_|r-s|)_(0<=r,s<=h) satisfy
  (8/5265) I <= K_h <= 5 I over the reals.
  Define d_j=6+j+tau(j), S_0=T_0=E_0=0,
  S_(j+1)=S_j+d_j, T_(j+1)=T_j+1+d_(j+1),
  E_(j+1)=3^d_j E_j+2^T_j, and
  rho=-sum_(j>=0)2^T_j/3^S_(j+1) in Z_2.
  At i=4^t, t>=0, and 1<=h<=i, evaluate z=3q^d_i and form
  (U,V)=(3^S_i A(z), E_i A(z)+2^(T_i-d_i) B(z))
  for both characters. Clear denominators and divide each row's
  complete integer gcd. The resulting primitive rows have odd first
  coordinate and exact residual order W=T_i+d_i(h-1)-1 at rho.
  Their determinant has dyadic order W+1 and their odd-saturated
  integer span is
  E_h={(u,v) in Z^2: v=(-rho+2^W)u mod 2^(W+1)}.
  For Lambda_W(rho)={(u,v):u rho+v=0 mod 2^W} one has
  2 Lambda_W(rho) subset E_h subset Lambda_W(rho).
  Consequently P_W(rho)<=P(E_h)<=2 P_W(rho), where each price is
  the minimum u+v over its integer points with u>0 and v>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:10:52Z
---

# theory/g1_tower/L3324_matching_reflection_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3324_matching_reflection_images/_proof|_proof]]: A dyadic unit pivot, a monomial cross determinant and a finite
Fourier bound prove the matching reflection image and its scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) covers
every stated order and cut. Its two Laurent templates specify finite
contact equations; the actual past is used only inside its available
finite block. No ordinary integer realization of the infinite word is
assumed or proved.

**Scope.** This is the matching Thue two-contact family. It is not a
rank theorem for L3000's original aligned lattice, an L3002 squarefree
supplier, or a proof of L1467 or L527. Complementary contact states
have different arithmetic: at order two their two coefficient
characters can have the same evaluated direction.

The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/_index|literal reflection construction]]
explains the full-prefix normalization and the separate price problem.
The sandwich identifies that problem to within one bit; it supplies
no cofinal upper bound for the price.
[[theory/g1_tower/L3321_fixed_value_filtration/_index|L3321 characterizes the remaining intrinsic price escape]]
through exclusion of a negative rational total value, with the sign
convention translated by alpha=-rho.

The unit-matrix rank argument applies at q=2/a for every odd positive
a. It does not itself distinguish multiplier three from multiplier
five. The real spectral bound here is stated only for q=2/3.
The positive consumer still requires one ordinary positive integer:
if rho=M>0, then every legal positive form gives
$2^W\le uM+v\le M(u+v)$. Cyclic roots are retained.

**Verification.** The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/evidence/_index|exact finite evidence]]
checks endpoint identities, both characters, actual source evaluations,
full prefixes, complete contents and odd lifts. These finite checks
support the calculations; the infinite quantifiers follow from the
written proof, without an independent review claim.

## Roadmap

The stated image and spectral conclusions are complete. Cofinal
ordinary price control and transfer to arbitrary actual H1 sources
remain open in the linked construction.
