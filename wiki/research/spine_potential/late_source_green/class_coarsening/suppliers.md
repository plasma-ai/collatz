---
name: research/spine_potential/late_source_green/class_coarsening/suppliers
desc: "The all-interval weighted estimate and the finite priced signed-support construction remain open."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# research/spine_potential/late_source_green/class_coarsening/suppliers

***

The notation is fixed in
[[research/spine_potential/late_source_green/class_coarsening/definitions|the definitions]].
Both suppliers below are sufficient quantitative statements; neither is
known necessary for L529. Finite certificates do not provide the family.

## Weighted supplier CS

[[theory/spine_potential/L11981_weighted_class_coarsening_supplier/_index|L11981]]
asks for S_m(N)<=27/20 for every real N>=512 and every integer m>=1.
[[theory/spine_potential/L11980_class_coarsening_consumer/_index|L11980]]
proves its complete conditional consumer. All image pools and source
classes retain their full actual futures.

## Priced signed-support supplier RC

For each real N>=512 choose a finite integer h>=1. For every original
x in the union of the actual pools set p_x=H_h(x), w_x=f_h(x),
z_x=T^h(x). For each active M set

```text
A_M=q_M 3^M sum_(x in A_M(N))p_x,   D_M=sum_(x in O_M(N))p_x,
alpha_M(z)=q_M 3^M sum_(x in A_M(N),z_x=z)w_x,
d_M(z)=sum_(x in O_M(N),z_x=z)w_x.
```

Here A_M without an argument denotes a scalar prefix; A_M(N) is the
selected source-image set. The two are distinct and explicitly indicated.
Equal terminal integers have one shared tail variable u_z. Partition
the finite terminal support into singleton groups for z<=1024 and
class-band groups I=B_J intersect X for z>1024. Set

```text
C_{ {1} }=g1, C_{ {2} }=g2,
C_{ {z} }=256 for 3<=z<=1024,
C_I=beta_X(2^J+1) for nonbase class-band groups,
beta=(70,95,95,129), g1=(1+b)/(1-ab), g2=(1+a)/(1-ab).
```

The **full** prices are used. In an earlier-time induction they bound
the actual vector by u_z>=0 and sum_(z in I)u_z<=C_I. For nonbase I,
this follows from B_J subset J_(2^J+1), restricting the positive class
sum to the finite support. It is a conditional earlier-time price,
not an already proved unconditional Green bound.

RC asks for h and nonnegative rational eta_M such that

```text
S_m(N)<=27/20 for all integers 1<=m<h,
sum_M eta_M<=27/20,
A_M-eta_M D_M
 +sum_I C_I max(0,max_(z in I)[alpha_M(z)-eta_M d_M(z)])<=0
                                          for every active M.       (RC)
```

Every item of a single certificate is finite. Negative signed
coefficients are retained before taking the group maximum. No prior
bound on the stopping time, no fixed h/log N, no killed future and
no resampling of an original is imposed.

[[theory/spine_potential/L11988_uniform_priced_coarsening_supplier/_index|L11988]]
is the open universal assertion that these certificates exist for every
real N>=512. [[theory/spine_potential/L11987_priced_signed_support_consumer/_index|L11987]]
proves the earlier-time induction from RC to L529 and a polynomial
bound. [[theory/spine_potential/L11989_finite_coarsening_certificates/_index|L11989]]
provides two exact finite packets. All positive signed directions in
these packets are within the known finite base; they do not show
uniform payment of positive nonbase directions.

The missing input is an arithmetic construction of h and eta for every
N, or a proved replacement constraint on the actual terminal vector
with its full earlier-time price. A larger finite census alone cannot
supply this input. The construction survives its stated first tests,
while its uniform termination and price bound remain unknown.
