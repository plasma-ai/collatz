---
name: theory/spine_potential/L1570_dyadic_defect_source_exclusion
desc: A four-function integer certificate pays a dyadic Rudin-Shapiro defect series at all three native binary ratios, including every fixed suffix and finite alteration.
tags: []
sources: []
id: L1570
statement: |
  Put r_j=(-1)^popcount(j&(j>>1)), R(X)=sum r_j X^j,
  S(X)=R(-X), and G(X)=sum_(k>=0)(X^(9*2^k)-X^(15*2^k)).
  Let q=2^a, a>=1, and let p>q be odd. If q^128>p^111,
  the four 2-adic values 1,R(q/p),S(q/p),G(q/p) are linearly
  independent over Q. Write s_j=r_j-2[X^j]G; thus s_j is r_j
  with its sign reversed at 9*2^k and 15*2^k.
  For any such p,q, either sigma in {-1,1}, any fixed suffix
  of (sigma*s_j), and any finite alteration of that suffix,
  no infinite integer chain q*y_(j+1)=p*y_j+(p-q)*(1+sign_j)/2
  exists. In particular this holds at (p,q)=(9,8),(243,128),
  and (2187,2048).
  Without assuming q^128>p^111, a finite integer chain using
  sign_j=sigma*s_j through 64t steps, t=2^n with n>=1, satisfies
  q^(64t)<=2*p*(abs(y_0)+3)*H*p^(111t/2),
  where H=1533730103496608512.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:20:00Z
updated: 2026-10-29T16:53:22Z
---

# theory/spine_potential/L1570_dyadic_defect_source_exclusion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/_proof|_proof]]: A complete four-function contact basis gives a same-source nonzero minor whose binary precision exceeds its entire odd denominator.

[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/evidence/_index|evidence/]]: Exact four-function contact and determinant identities, same-source divisibility and full height, native intermediate guards, and negative controls.

***

The [proof](_proof.md) gives an explicit four-row polynomial certificate,
its complete odd denominator, a nonzero minor at the same original source,
and its binary precision. No transcendence or lifting theorem is imported.
The finite integer coefficient data are retained in
[contact_rows.json](evidence/assets/contact_rows.json).

The correction series is retained as an additional recurrence state.
This supplies a priced construction outside
[[theory/spine_potential/L1569_prefix_correction_prices/_index|L1569's
polynomial and rational correction spaces]] on this particular infinite
defect family. It is a comparison of constructions, not a dependency on
L1569 or a contradiction of its exact conductor statements.
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|L1568]]
supplies the contextual three-function method; the equations and the
four-function certificate needed here are proved in full.

## Scope and verification

Author-recorded, tier 0. The exact evidence checks the retained polynomial
identities, complete normalized and native integer paths, every source
minor, and all factors in the size bound. Its finite positive sources
change with the maximum prefix length. The infinite conclusion uses a
single fixed source in the written proof, not that family of realizers.

The [evidence instructions](evidence/_index.md) give the full command.
Every arithmetic check remains active under optimized Python.

This excludes the specified ordering of each native binary pair, including
its two codings and fixed suffixes. It does not exclude the whole binary
languages, acquire such an ordering from an arbitrary orbit, or resolve
L526, L527, L528 or the Collatz conjecture. It carries no claim of strict
weakness or independent verification.

## Roadmap

The stated certificate and its restricted conclusions are complete.
The broader [[research/frontiers|divergence frontier]] still needs
arbitrary-source acquisition with a paid nonzero value. A source-built
recurrence must be justified on that entire source; a finite prefix
interpolant does not supply its infinite recurrence.
