---
name: theory/g2_divergence/L11808_source_conditioned_paid_joins
title: Source-conditioned paid joining classes
desc: Three exact binary and ternary source classes have positive smaller originals with literal
  common futures, including a later pivot and a mixed inverse repair.
tags: []
sources: []
id: L11808
statement: 'Use T(x)=(3x+1)/2 on odd positive x and x/2 on even x. Each following pair of source
  congruences gives the stated positive integer m<n and literal join for every positive n in
  the class: (i) n=91 mod256 and n=819 mod2187, m=(2048n+117)/2187, T^19(m)=T^8(n), with source
  word 11011101 and output word 1111111101010011100; (ii) n=91 mod128 and n=10 mod81, m=(64n-73)/81,
  T^13(m)=T^7(n), with source word 1101110 and output word 1110101101110, in fact T^6(m)=n;
  (iii) n=91 mod128 and n=247131 mod94143178827, m=(68719476736n-130833463059)/94143178827,
  T^43(m)=T^7(n), with source word 1101110 and output word 1110110111111011101110111010010001011100110.
  Literal witnesses (n,m,meeting value) are respectively (263259,246527,749675), (10459,8263,19858),
  and (247131,180391,469165). The statements acquire no branch for an arbitrary unchanged original
  or arbitrary H2 source.'
status: proved
tier: 0
depends_on: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Source-conditioned paid joining classes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11808_source_conditioned_paid_joins/_proof|_proof]]: Full affine identities, nested odd divisibility, positivity and original price prove each supplied literal join.

[[theory/g2_divergence/L11808_source_conditioned_paid_joins/evidence/_index|evidence/]]: Complete source congruences, affine joins, positive intermediates and literal witnesses.

***

These are source-conditioned constructions with exact original payment and
literal common futures. A discount relative to another affine output is not
used as a joining certificate.

**Standing.** Proved, author-recorded (tier 0), by the affine identities and
complete integer checks in the [[theory/g2_divergence/L11808_source_conditioned_paid_joins/_proof|proof]]
and local evidence. No independent review or Lean warrant is claimed.
The examples are ordinary positive integers; no divergent example is asserted.

[[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/_index|The pure-run obstruction proves that the first-return mixed examples escape a restricted inverse selector]].
This is contextual use; the joining identities themselves do not depend on
that obstruction.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter supplies the whole-target setting for common-future descent]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|source-conditioned sketch identifies the missing unchanged-original supplier]].

## Roadmap

The three specified classes and their joins are closed. Their union is not
asserted to contain an arbitrary divergent H2 minimum.
