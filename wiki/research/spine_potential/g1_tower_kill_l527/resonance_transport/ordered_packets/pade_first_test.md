---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/pade_first_test
desc: "An exact finite Padé-kernel test on a ramp, one defect and persistent perturbations, with all denominator and height costs retained."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/pade_first_test

This is a finite first test of a determinant construction separate
from ordered record matching. It supplies no general H1 theorem.
The question is whether adapting a Padé denominator to the actual
depth coefficients avoids the defect cost measured in the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ladder_deviations|fixed
linear-ladder forms]].

For a gap-one depth sequence put s_l=sum_(i=1)^l d_i, s_0=0 and

```
t_l=2^(l+s_l)/3^s_l,    F(z)=sum_(l>=0) t_l z^l.
```

The infinite gap-one identity, if one fixed integer realizes the
sequence, is F(1)=-3^d_0 M_0 in Q_2. For n=2,4,6,8 set m=n-1
and solve the homogeneous system

```
sum_(j=0)^n q_j t_(k-j)=0,   k=m+1,...,m+n.          (1)
```

With Q(z)=sum q_j z^j, let P be the degree-m initial part of QF.
Clear every denominator of P and Q, evaluate at z=1, and divide
the resulting integer pair (A,B)=(P(1),Q(1)) by its gcd. Changing
the simultaneous sign makes B positive. The test retains the full
homogeneous kernel: q_0=1 cannot always be imposed.

The three input families are d_i=2+i, the same with only d_2=3,
and d_i=2+i+(popcount(i) mod 2). The middle family begins
2,3,3,5,6,... and is eventually an exact ramp; its integer exclusion
is already available by rebasing the linear-ladder argument. The
third family has persistent defects.

All twelve matrices in (1) have rank n and kernel dimension one.
The single-defect case n=2 has q_0=0; its evaluated pair is
(A,B)=(27,11). The checker includes it instead of assuming a
nonzero constant coefficient. Write

```
V=v2(B*F(1)-A),   H=max(|A|,3^d_0*|B|).
```

The exact valuation is certified from the partial sum through
L=4n+12: its nonzero residual has valuation V strictly below
v2(B)+L+1+s_(L+1). Since all later term valuations strictly
increase, the omitted tail cannot change V. The resulting table
lists V and the bit length of H:

| n | Exact ramp | One defect | Persistent defects |
| ---: | ---: | ---: | ---: |
| 2 | 19, 15 | 12, 7 | 23, 11 |
| 4 | 50, 39 | 49, 53 | 58, 58 |
| 6 | 93, 77 | 92, 111 | 96, 131 |
| 8 | 148, 126 | 147, 200 | 161, 254 |

These integer pairs and all certificates are reconstructed by the
[evidence entry point](evidence/_index.md). Negative margins for
one defect at n>=4 and persistent defects at n=6,8 show that these
particular adapted kernels do not uniformly preserve the ramp's
height saving even at bank one. Positive margins in the other cells
do not establish an asymptotic inequality or pay for an arbitrary
original bank. The eventual-ramp exclusion also shows why this is
not a barrier to all determinant forms.

A separate determinant approach could test structured preconditioning
or rebasing before taking (1), with the coefficient changes charged.
The first discrimination is to preserve the ramp control while
obtaining a growing positive paid margin on the persistent-defect
family. No such repair is constructed here.
