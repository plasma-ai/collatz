---
name: theory/g0_cycles/L2113_forcing_covariant_half_cell_descent
desc: "Half-cell descent fails for integer 3x+d sources even with integral unit-normalized differences, values above 5d, and prime forcing."
tags: []
sources: []
id: L2113
statement: |
  For every positive odd d, let x_i be a primitive positive odd integer
  cycle of x -> (3x+d)/2^v_2(3x+d), with length 2t and exponent total 2a,
  a<2t, and all x_i>5d. Put h_i=sum_(j<t)e_(i+j)-a,
  m_i=min(h_i,0), D=2^a-3^t and M=2^a+3^t. Suppose |h_i| is
  nonconstant, gcd(d,M)=1, and all unit-normalized differences
  U_i=2^(-m_i)*(x_i-2^h_i*x_(i+t))/d are ordinary integers.
  Then the same 3x+d map has a positive odd integer cycle represented
  by a word of length t and total a.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T12:54:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2113_forcing_covariant_half_cell_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_refutation|_refutation]]: Two exact source cycles have integer normalized differences, while a cycle-product bound and exhaustive short iteration exclude every half-cell target.

[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/_index|evidence/]]: Exact source lists, coupled equations and complete minimum-bounded iteration certify two empty half cells despite integral unit differences.

***

The [refutation](_refutation.md) gives two exact ordinary source cycles:

| Forcing d | Primitive source totals (2t,2a) | Source minimum | Empty target cell | Target minimum bound |
|---|---|---|---|---|
| 125 | (74,118) | 899>7d | (37,59) | z_min<6221 |
| 251, prime | (50,80) | 1445>5d | (25,40) | z_min<7986 |

Both have integral U in the literal unit normalization. The sum coordinate
S in that normalization has denominator exactly d at every phase. The
first source also has only one small sign-change seed per half period.
The second shows that requiring squarefree or prime forcing does not
repair the assertion.

**Standing.** Author-recorded refutation, tier 0. The finite exclusions
check every possible target minimum after an exact product bound; they are
not limited orbit searches. Required witnesses and checks are retained in
[evidence](evidence/_index.md). There is no independent review.

This refutes a forcing-covariant supplier, not the literal positive integer
3x+1 selector. Division of the source values by d gives a literal +1
rational cycle, with ordinary U but nonordinary S. It is not an ordinary
integer source for that selector. The [research analysis](../../../research/g0_cycles/coupled_height_excursions/half_cell_occupancy.md)
states exactly which premise a repaired argument must retain.

## Roadmap

The stated refutation of forcing-covariant half-cell descent is closed at author standing (tier 0; no independent review or Lean formalization). Retaining the ordinary sum-coordinate premise for the literal $3x+1$ selector remains open as documented in the linked half-cell occupancy analysis.
