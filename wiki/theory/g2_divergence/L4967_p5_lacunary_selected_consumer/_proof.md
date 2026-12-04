---
name: theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_proof
title: "Lacunary label entropy pays for selected block contraction"
desc: |
  Distinct literal bands preserve both coordinate exclusions;
  their geometric spacing reduces the initial pair and triple mass.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# Lacunary label entropy pays for selected block contraction

***

This proves [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|the conditional pair and triple consumers]].
Write (n)_r for the falling factorial, which is zero when 0<=n<r.

## Occupancy and the signed polynomial

If F_(b_i) intersect P_(b_i) is nonempty, choose one literal integer
z_i in the intersection. Its zero edge (z_i,z_i) is selected at every
modulus. For each ordered r-tuple of occupied labels these edges are
counted by M_r(m). This proves

```text
(H_J)_r <= M_r(m).                                    (1)
```

The bands are disjoint, so the future coordinates in such a tuple are
pairwise distinct, as are the past coordinates. More generally every
term of M_r is an actual matching across distinct bands. Several
different hits in one band do not give several occupied labels.

For q>=2 set

```text
a_j(t)=e_j(m)+t(q e_j(qm)-e_j(m)),       A(t)=sum_j a_j(t),
P_(2,q)(t)=A(t)^2-sum_j a_j(t)^2,
P_(3,q)(t)=A(t)^3-3A(t)sum_j a_j(t)^2+2sum_j a_j(t)^3.
```

These are exactly the sums of products over ordered distinct labels.
Consequently

```text
P_(r,q)(0)=M_r(m),             P_(r,q)(1)=q^r M_r(qm). (2)
```

For a selected edge write k=(a-p)/(4m). Its individual factor is
1+t(q 1_(q divides k)-1). Summing products of these factors gives
the same polynomial. Thus the coefficients retain the actual zero
phase and its signs. No independence of residues is used.

## Initial mass and geometric labels

The full-word estimate in
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958]]
gives |F_b||P_b|<=C 2^(alpha b), uniformly, where

```text
alpha=log2(theta)+log_3(phi)<17/30,
theta^4=theta+1,                 phi^3=phi+1.
```

Since e_j(4)<=|F_(b_j)||P_(b_j)|, the largest r labels control every
product. If j=J-k, then b_j<=(2/3)^k(B+1). Hence their sum is at
most c_r(B+1), with c_2=5/3 and c_3=19/9. For J>=r,

```text
M_r(4)<=C^r J^r 2^(alpha c_r(B+1)).                  (3)
```

For J<r both M_r and (H_J)_r vanish. These cases cause no asymptotic
exception.

## Paths and the exact remaining error

At each step the definition of epsilon_s gives

```text
M_r(m_(s+1))<=q_s^(-(r-1)) M_r(m_s)+epsilon_s.
```

Iterating, using (1), and ending at m_T>=Q_r yields

```text
(H_J)_r <= (4/m_T)^(r-1) M_r(4)+E_r
          <= C_r J^r 2^(-delta_r B)+E_r.             (4)
```

Indeed

```text
19/20-(5/3)(17/30)=1/180,
2(3/5)-(19/9)(17/30)=1/270.
```

The initial factor 4^(r-1), the ceiling and the bounded +1 in (3)
are absorbed into C_r. A path that becomes empty earlier must still
be extended to the cut before this exponential estimate is applied.
The endpoint need not resolve every nonzero translation: (1) holds
at every intermediate modulus too.

If E_r=o(J^r), equation (4) implies H_J=o(J). If instead each step
has epsilon_s<=A J^(r-1), then, since every q_s>=9,

```text
E_2 <= (9/8) A J,           E_3 <= (81/80) A J^2.
```

Equation (4) now gives H_J=O(J^(1-1/r)). The exponentially decaying
first term is harmless because B grows geometrically with J.

Finally
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 for one fixed infinite positive P5 source]]
gives nonempty intersections in every sufficiently large band.
It implies H_J>=J-O(1), contradicting either conclusion. This is the
only orbit implication used. An unrestricted-H2 orbit has not been
shown to satisfy the same selected-band occupancy condition.
