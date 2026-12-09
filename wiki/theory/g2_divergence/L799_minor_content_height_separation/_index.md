---
name: theory/g2_divergence/L799_minor_content_height_separation
desc: |
  L799: a literal actual low-collision jump at r=12288 has
  common-minor quotient above 2^(5r), while an explicit integral
  family spans its entire rational kernel below 2^((9/2)r).
tags: []
sources: []
id: L799
statement: |
  Let r=12288 and let a_0,...,a_(3r) be the literal signs in
  evidence/assets/signs.txt. Set M[i,k]=a_(2r+1+i-k) for
  0<=i<r, 0<=k<=2r, and g_n=a_n-a_(n-1), n>=2.
  Over F_5 the finite difference complexities are
  L_g(24574)=12287 and L_g(24575)=12288, so this is an actual
  jump with r=ceil(24575/2). Moreover rank M=r and
  rank [M;ones]=r+1 over F_5. For beta=log_2(243/128),
  the maximum E_r of 7R-beta(i+k) over both signed interval
  agreements in [1,3r] satisfies E_r<11494/250<r/10.
  The gcd g of all maximal minors of M is 2^(r-1).
  For the pivot I={r+1,...,2r},
  2^64270<=|det M_I|/g<2^64271, and therefore
  D/g>2^(5r), where D is the largest absolute maximal minor.
  Every common-content-normalized circuit from this pivot
  has height above 2^(5r). Nevertheless the congruence
  construction of L784 produces 24576 integral vectors
  spanning all ker_Q M, each of height below 2^41602 and
  hence at most 2^((9/2)r). This is a single finite
  qualifying input, not an asymptotic or optimal-height
  statement.
status: proved
tier: 0
depends_on: [L784]
created: 2026-10-20T20:15:55Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L799_minor_content_height_separation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L799_minor_content_height_separation/_proof|_proof]]: Mathematical reduction of the literal sign input to actual jump
qualification, common-minor content and a full integral kernel span.
The finite arithmetic obligations are checked by the adjacent evidence.

[[theory/g2_divergence/L799_minor_content_height_separation/evidence/_index|evidence/]]: Deterministic exact arithmetic for the literal r=12288 signed window:
actual jump, two modular ranks, every signed agreement, normalized
cofactors, integral congruence lifts and both height comparisons.

***

This decides the all-level common-minor estimate on an input
that satisfies every local hypothesis of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|common-content
height investigation]]. It also demonstrates why a large
circuit is not an all-witness lower bound: an alternative
full integral span is short on the very same window.

The constants in the exact certificate are:

| Quantity | Value or bound |
| --- | --- |
| Prime and actual jump index N_1 | 5 and 24574 |
| Window ranks | 12288 and 12289 |
| Maximum 1750R-231(i+k) | 11494 at (i,k,R,sigma)=(3,23,10,-1) |
| Maximal signed runs, both signs | 339752633 |
| Longest signed run | 28 |
| Normalized pivot determinant d | 2^64270<=d<2^64271 |
| Character content h and free anchor j_0 | 1 and 0 |
| Largest pair coordinate T_0 | T_0<2^32142 |
| Largest pair 1-norm S_0 | S_0<2^32143 |
| Congruence lattices and lifted vectors | 12288 and 24576 |
| Predetermined spanning height rate | c=9/2 |

For a short check of the displayed height, r<2^14 and
the L784 bound give

```text
S_0 r^(r/2)/(2^(r-1)d)
  < 2^(32143+7r-(r-1)-64270)
  = 2^41602
  < 2^55296 = 2^((9/2)r).
```

The free coefficients are smaller still. The pairs have
independent free-coordinate projections; this is a bound
on an entire rational span, not one vector or the
geometric mean of a basis's heights.

**Standing and verification.** Author-recorded mathematics
by Plasma AI, tier 0. The [proof](_proof.md) supplies the
elementary reductions, including the exact integral lift
from [[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_index|L784]].
The [evidence](evidence/_index.md) checks the retained
literal input in exact arithmetic. Author checks confer
no independent review. No external height theorem or
unheld source is a premise.

## Scope and remaining question

The displayed D/g bound fails for every proposed rate
c<=5 at this level. Other pivots, primitive normalization
of individual circuits, and other spanning constructions
are not excluded. The successful integral family
explicitly rules out interpreting this finite failure
as a lower bound for every witness.

A single finite level does not decide whether, for each
infinite source in the consumer's class, an unbounded
set of actual qualifying levels has a short full span.
Even an unspecified eventual common-minor estimate
remains distinct from the all-level estimate refuted
here. The research sketch states that quantifier gap
and the same-level SM interface.

## Roadmap

The stated finite level-12288 common-minor failure and alternative short integral span are closed at author standing (tier 0; no independent review or Lean formalization). Deciding whether every infinite source in the consumer class admits unbounded qualifying levels with a short full span in [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|the minor-content selection sketch]] remains open.
