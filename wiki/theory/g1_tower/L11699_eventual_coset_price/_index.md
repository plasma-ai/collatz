---
name: theory/g1_tower/L11699_eventual_coset_price
desc: |
  An eventual subquadratic bound on the specified coupled coset would
  exclude the nonlinear unit-gap grammar; the estimate is open.
tags: []
sources: []
id: L11699
statement: |
  Use Xi_r, m=3r, n=2r, E, z and W of L11697 and set
  b_r=max(0,E-mn-c_(m+1-n)-18(m+1)),
  R_r=2^(mn)z^n 2^b_r/3^(mn).
  There exist a function epsilon(r)>=0 with epsilon(r) tending to zero
  and an integer r_0>=1 such that, for every integer r>=r_0,
  inf_(a in Xi_r) W(a)<=2^[epsilon(r)r^2]max(1,R_r).
status: open
depends_on: [L11697]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:41:54Z
---

# theory/g1_tower/L11699_eventual_coset_price

[[theory/g1_tower/_index|..]]

***

This is an open arithmetic price estimate for a specified family of
affine integer lattices. No verification tier or weaker-keystone standing
is claimed. A generic determinant or rank estimate does not prove it.

**Dependency roles.** [[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]] supplies Xi_r and the exact
primitive price T_r=E-(log2 3)[n(m+17)+1]. Eventually b_r>0 and R_r>1,
and direct cancellation gives

    T_r-log2 R_r=c_(r+1)+18(r+1)-log2 3.

The claimed estimate would therefore give gain r^2/2-o(r^2), and the
nonroot guard in L11697 would exclude one ordinary integer realizing all
rows of d_i=16+i+floor(sqrt(i)). The standard inequality
0<|Au+B|<=max(|A|,|B|)(|u|+1) supplies that conditional contradiction.

The [[theory/g1_tower/L11698_sharp_coset_cover/_index|stronger all-order sharp bound]] is false at r=1.
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|exact cover tests]] pass the sharp bound
at the other eight retained orders, which supplies no asymptotic warrant.
Even a proof here would not supply the construction for arbitrary actual
H1 carries needed by L527.

## Roadmap

Bound a weighted covering basis or the particular coset distance using
the simultaneous binary tail constraints and ternary functional. The
uncoupled coordinate bound loses a negative quadratic term, so it cannot
prove this estimate. A proof must exploit relations between coordinates
or find a different priced coset representative. The next test is the
exact dual and successive-minimum structure of these coupled lattices,
with an analytic bound whose constants survive increasing order.
