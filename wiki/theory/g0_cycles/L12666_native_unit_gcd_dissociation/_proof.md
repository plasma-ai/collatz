---
name: theory/g0_cycles/L12666_native_unit_gcd_dissociation/_proof
desc: "A native binary source with gcd(rho,D)=1 has additively dissociated normalized quotients. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12666_native_unit_gcd_dissociation/_proof

***

The q=1 dissociation assertion follows from u_0>0. For q>=2 use
the matrix in the statement. The exact normalized recurrence gives
M u=c 1 and det M=D. Put N=adj(M)1, so u=N/G.

Every cofactor of the cyclic bidiagonal matrix is a signed monomial in
two and three. In particular it is a unit modulo D. Each N_j is
(rho_j-D)/(2*3^(s_j-1)), where rho_j is the rotated original content at
the j-th one cut. Rotation changes gcd(rho_j,D) by units only. Therefore
gcd(N_j,D)=G. Also M N=D1 implies gcd_j N_j divides D; hence gcd_j N_j=G.

Write B=adj(M^T). Modulo D its rows are unit multiples lambda_j C of
one row C: the two-term equations B M^T=0 propagate this proportionality,
and a cofactor entry is a unit. Their sum is N^T, so N^T=kappa C mod D,
where kappa=sum lambda_j. Since every entry of C is a unit modulo D,
gcd(kappa,D)=G. If N dot epsilon=0, it follows that D/G divides
C dot epsilon, and therefore every entry of B epsilon. Thus
z=B epsilon/D has each denominator dividing G.

Furthermore z^T M u=c sum z=epsilon dot u=0, so sum z=0.
For G=1, z is integral. A nonzero integral cyclic vector of sum zero
has an index i with z_i>0 and z_(i+1)<=0. At that index

    epsilon_i=2^(2s_i-1)z_i-3^s_i z_(i+1)>=2,

contradicting |epsilon_i|<=1. This proves dissociation.

The cofactor argument gives precisely a denominator dividing G, not
an integer dual without G=1. On the retained 40-row source G=124585
and the relation's dual has denominator exactly 124585. Ordinary c=1
allows the entire determinant G=D. Appending a congruence modulo D to
a subset count costs D additional boxes; the ordinary volume argument
does not pay that extra condition.
