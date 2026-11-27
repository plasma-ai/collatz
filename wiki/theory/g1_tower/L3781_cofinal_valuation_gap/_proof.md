---
name: theory/g1_tower/L3781_cofinal_valuation_gap/_proof
desc: Exact even-letter correction and contraction of the nonnegative bank potential.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3781_cofinal_valuation_gap/_proof

***

Use a=log_2(3) and the complete-stretch conventions on the card. Starting
from zero in y=x+1 coordinates, the stretch has numerator A. During its
construction, with g letters and o odd letters processed, maintain
A/3^o<2^(g-o). The first even letter gives 1<2. An odd letter leaves
both sides unchanged. An even letter adds 2^g/3^o<=2^(g-o) to the left
and doubles the right. Thus

```text
A_i < 3^o_i 2^h_i,       nu_i < o_i+h_i/a.            (1)
```

For the actual orbit, multiplying the y maps over the same stretch gives

```text
lambda_i=log_2(1+A_i/(3^D_i m_i))
        =sum_(even t in the stretch)log_2(1+1/y_t),
log_2 m_(i+1)-log_2 m_i
        =a d_i+(a-1)G_i-a h_i-d_(i+1)+lambda_i.       (2)
```

On a divergent positive integer orbit, eventually every y_t>=512.
Since ln(2)>1/2, each summand is less than 1/256. The exit inequality
from L1453 therefore gives

```text
0<lambda_i<h_i/256<=G_i/256<3d_(i+1)/512.             (3)
```

Set V_i=log_2(m_i)+d_i/12 and rho=(5-3a)/2. If h_i>=19d_i/20,
substitution in (2) and G_i<3d_(i+1)/2 gives

```text
V_(i+1)-V_i
 < (a/20-1/12)d_i+(1/12-rho)d_(i+1)+lambda_i.
```

The exact comparisons 3^12>2^19 and 3^5<2^8 give 19/12<a<8/5.
Consequently a/20-1/12<-1/300 and 1/12-rho<-1/60. Combining (3)
with 3/512<1/120 proves the claimed contraction.

Positive integral banks have m_i>=1, so V_i>=0. All sufficiently late
resets cannot satisfy the contraction antecedent: its positive decrements
would eventually make V negative. Thus h_i<19d_i/20 cofinally. At each
such index (1) and a>19/12 imply

```text
nu_i-o_i < 19d_i/(20a) < 3d_i/5,
D_i-nu_i > 2d_i/5.
```

H1 gives d_i tending to infinity. Hence V_i>=d_i/12 also tends to
infinity, its minima on future tails are attained, and these future-minimum
indices are cofinal. At one of them V_(i+1)>=V_i, so the high-even-count
case is impossible once (3) holds. This proves the precise selector too.

The actual original orbit supplies every bank in this nonnegative real
potential. A compatible 2-adic word has no such guarantee, and a family
of independently chosen finite sources is not an infinite example. No
joining bank is reset to a fresh small integer.

The finite evidence checks the integer form of the weaker non-strict
contraction, m_(i+1)^600 2^(55d_(i+1))<=m_i^600 2^(48d_i), on the
documented actual intervals. The strict infinite argument rests on (1)-(3).
For shortcut 5x+1, the actual interval 527,1318,659 has chart y=3x+1,
depths 1,1, banks 791,989 and G=h=1. It satisfies 4*989=5*791+1 and
the local size and clearance hypotheses, but the bank grows. The ternary
coefficient rho is essential to the contraction. The negative-toll map
does not have the positive-toll estimates used by the whole sketch.
