---
name: theory/g0_cycles/L2707_proper_arc_center_supplier/_refutation
desc: "Full integer U and normalized size do not force any nonfixed ordinary proper-arc center, even on an occupied half strip."
tags: []
sources: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:19:42Z
---

# theory/g0_cycles/L2707_proper_arc_center_supplier/_refutation

***

Use the primitive word

```text
e=(1,1,1,1,3,1,1,1, 2,1,2,1,5,1,1,3),
(t,a)=(8,13), D=1631, M=14753, f=233,
min(x)=1015/233,
H=(3,2,2,1,1,1,1,1), U=(-1,1,3,3,5,1,1,1).
```

Exact reconstruction verifies all ordinary forcing-233 phases, every
valuation, closure and primitivity, as well as the full unit U path.
For each of 16 starting indices and each length 1 through 15, compute
rho(A) and K_A. Exactly 131 rooted arcs have K_A>0. Five of them are
constant words; every other one has nonintegral 233*rho(A)/K_A.
The finite check traverses every arc, not only equal-state returns.

For an arc from i to j the exact identity is

```text
rho(A)/K_A=x_i+2^c*(x_j-x_i)/K_A.
```

Hence on an ordinary unit source an integral center needs
K_A|(x_j-x_i); integer U does not assert that divisibility. A constant
word is a fixed point at any forcing where its center is integral, even
if its exponent differs from two, and all such words are excluded here.

The strip is nevertheless occupied at its actual gate D/f=7. Complete
enumeration gives 84 legal q and 12 targets, none among its nine legal
boundary words. One interior target is

```text
q=(0,0,1,0,0,0,0,0), v=(2,2,1,1,4,1,1,1),
R=(4681,3569,5470,4219,6445,1223,1951,3043,4681).
```

Every target edge and the literal half seam are checked independently.
Thus widening return-center selection to every proper source arc is
insufficient; genuinely changed exponent words can succeed. Ordinary unit
S and global leastness are absent from this control, so the original
ordinary-source implication remains open.

**Verification standing:** author-recorded argument and exact finite checks.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|retained checker]] uses corpus inputs only;
its successful execution is not independent review.
