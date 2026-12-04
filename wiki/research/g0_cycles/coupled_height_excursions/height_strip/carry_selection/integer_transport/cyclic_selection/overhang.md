---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/overhang
desc: "Widening the target strip changes the U coefficient seam and makes source-zero blocks inhomogeneous; nine exact controls retain both changes."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/overhang

***

Allow -b<=q_i<=H_i+b for an integer width b>=0. Set
Z_i=2^b*R_i and q'_i=q_i+b, so 0<=q'_i<=H_i+2b. Against the
reference 2^b*f*P and original unit U, write

```text
k=Z-2^b*f*P=A*U+eta,  0<=eta<abs(U).
```

For a closed target the exact seams are eta_t=eta_0 and
A_t=-A_0-2^b*f. Using 2^b*U instead restores A'_t=-A'_0-f,
but changes the remainder modulus. One cannot keep the old coefficient
seam and old modulus simultaneously. The positive envelope is
0<Z<2^(2b)*f*S, because the complementary forcing is
f*(2^(2b)*(1+2^H)-2^q')>0.

On a source-zero block with r edges, alpha-total c, and prefix totals A_j,
the exact inhomogeneous difference equation is

```text
2^c*k_e=3^r*k_i+f*B,
B=sum_(j<r) 3^(r-1-j)*2^A_j*(2^q'_j-2^b).
```

The entrance congruence becomes k_i=-f*B*3^(-r) modulo 2^c.
It is necessary for the endpoint division; the full branch cylinder of
[[theory/g0_cycles/L2715_exact_literal_branch_cylinder/_index|L2715]]
still checks every literal valuation. At b=1 a source-zero phase permits
q'=0,1,2 with forcing defects -f,0,2f. Homogeneous zero-block transport
cannot be retained after widening.

For the ordinary local paired data P=(15,23,35), Q=(3,5,8),
alpha=(1,1), H=(0,0,3), the widened entrance interval is 1<=Z<72.
The exact union of branch cylinders has 49 accepted entrances in 23
occupied branches. Independent literal iteration gives the same set.
These local ordinary paths are not a closed source cycle.

## Nine retained global controls

The input words define full-U changed-forcing sources with nonconstant
height and minimum above f. The least width over every coprime half target,
all target rotations and all constant height offsets is one in each row.
The half-target cells are complete by the minimum bound; the claim is
explicitly restricted to targets coprime to f.

| f | Source minimum | Half totals (t,a) |
|---|---:|---|
| 2113 | 4855 | (24,39) |
| 2279 | 23801 | (27,43) |
| 2483 | 13261 | (25,40) |
| 2495 | 14617 | (20,32) |
| 3493 | 17147 | (30,48) |
| 3607 | 61289 | (34,54) |
| 3725 | 5707 | (26,42) |
| 3725 | 9931 | (26,42) |
| 3781 | 4247 | (38,62) |

Each lifted target is checked through every inverse phase, both choices
of U modulus, and the widened seam. These are explicit inputs, not a
coverage statement over all sources. The checked counterexamples in
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113's refutation]]
have empty entire half cells. These witnesses rule out a forcing-uniform
theorem that some finite widening always supplies a target; the refuted
supplier statement is not a premise. The ordinary source implication remains
open.
