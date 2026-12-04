---
name: theory/g0_cycles/L2704_full_u_local_spacing_supplier
desc: "Full integer U and minimum above one do not force either a real phase gap below two or a useful cut at equal signed states."
tags: []
sources: []
id: L2704
statement: |
  Every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant absolute half-height H, entire integer
  unoriented U and minimum physical phase greater than one has
  either two distinct physical phases at real distance less than two,
  or distinct phases i,j with (h_i,U_i)=(h_j,U_j) whose mixed core
  abs(x_j-x_i)/(2^v_2(x_j-x_i)*3^v_3(x_j-x_i)) is less than one.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:57:30Z
---

# theory/g0_cycles/L2704_full_u_local_spacing_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2704_full_u_local_spacing_supplier/_refutation|_refutation]]: A denominator-499 source has minimum real gap 1114/499 and both equal-state mixed cores 1853/499, while unrelated cuts give 17/499.

***

The [denominator-499 counterexample](_refutation.md) violates both
alternatives. An arbitrary pair of cuts still succeeds on that source.
**Standing:** author-recorded refutation, tier 0. The source lacks ordinary
unit S and is not globally least at its own reduced forcing.

**Coordinates.** Physical indices are modulo 2t. Put
h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i), U_i=2^ell_i*x_i-2^r_i*x_(i+t), and
S_i=2^ell_i*x_i+2^r_i*x_(i+t). Valuations are the usual rational
p-adic valuations; all phase denominators are prime to six.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
reconstructs every phase, tests every equal-state pair and checks the
successful unrestricted cut and a shorter changed-forcing cycle.

## Roadmap

The disjunction is false. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|arbitrary-cut supplier]]
remains open on the admitted ordinary least-source domain. Neither
restriction refuted here is a necessary part of that stronger operation.
