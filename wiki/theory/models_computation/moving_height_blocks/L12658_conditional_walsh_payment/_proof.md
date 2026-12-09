---
name: theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment/_proof
desc: |
  L12658: Author argument at its exact native and conditional scope.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment/_proof

***

The complete argument is the Walsh expansion and exact constant-controlled
implication in the two sections below.
It expands each actual reveal increment in nonempty characters,
uses the assumed square-root bound, and retains both first-word families.
For fixed t their total population is at most
binom(h-1,t-1)+binom(h-1,t-2)=binom(h,t-1).
Two applications of Cauchy-Schwarz bound the label sum without a
native lower-entropy assumption. Exact constants give

    P_p/L_p<14(2h+3)(h+1)(199/200)^h<1, h>=4200.

The last bound is checked at4200 by an integer power comparison and
then decreases. The arithmetic evidence checks constants and complete
finite character domains; the infinite implication uses this written proof.
It does not prove the character hypothesis.

**Verification record.** Author-recorded argument and exact finite checks; no independent review. This page holds the complete argument. [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment|The Walsh payment page]] keeps the finite tests and the qualifications.

## Conditional theorem

Use the
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|unchanged native population and p-moment constants]].
A label l=(t,A,H) has actual population n_l and
M_0(l)=a(3^t/2^A)^s lambda^H. For actual proper second bits put
chi_i=(-1)^b_i and F_l(T)=sum_(x in l) product_(i in T)chi_i(x).

At any h>=4200 suppose every actual label and nonempty T subset[H] satisfy

    F_l(T)^2<=4h n_l.                              (W)

Then P_p=sum_r(sum_Ah d_r^p)_+ < L_p.
The hypothesis W remains open. Through
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|the conditional moment normalization]],
uniform W would give HIGH for h>=4200, leaving71<=h<4200 and all later
block obligations unpaid. No Y conclusion follows.

## Proof

The exact identity M_(r-1)=M_0 product_(i<r)(1-delta chi_i) gives

    Delta_r=-delta sum_(l:H>=r) M_0(l)
                 sum_(T subset[r],r in T)(-delta)^(|T|-1)F_l(T).

Expand the product; no random-bit law is involved. Taking absolute
values under W and summing the geometric series gives

    P_p<=2sqrt(h) sum_l sqrt(n_l)M_0(l)[(1+delta)^H-1].

Write L=log2(3), z=2^(sL^2). Native labels have A>=h+1,
t<=h+1, and H<tL, the last by x<2^(h+1), A>=h+1.
Since lambda(1+delta)=(3/2)^s,

    M_0(l)(1+delta)^H<=a 2^(-s(h+1))z^t.

The native power guard bounds A by2h+2, and H<tL<2h+2. For fixed t
there are at most(2h+3)^2 possible(A,H) labels. Both first families
are essential. The
[[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|native word bijection]] (the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only)
gives

    sum_(labels with t)n_l
      <=binom(h-1,t-1)+binom(h-1,t-2)=binom(h,t-1).

No lower population or entropy estimate is assumed. Twice applying
Cauchy-Schwarz yields

    sum_l sqrt(n_l)z^t
      <=(2h+3)z sqrt(h+1)(1+z^2)^(h/2).

Set gamma=2^-s sqrt(1+z^2)/(2lambda^2) and divide by
L_p=2^(h-2)lambda^(2h):

    P_p/L_p <=8(az/v)(2h+3)sqrt(h(h+1))gamma^h
             <14(2h+3)(h+1)(199/200)^h.

Rational logarithm and root enclosures certify
z<491/200, a<1, z/v<7/4, gamma<199/200.
At h4200 the final bound is below0.355512 by
14*8403*4201*199^4200<200^4200. Its successive ratio is

    (199/200)(2h+5)(h+2)/[(2h+3)(h+1)]<1

for h>=4200; each variable factor decreases. This proves the implication.
Numerically gamma is about0.9932682645; the proof uses the rational bound.
