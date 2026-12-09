---
name: theory/models_computation/growing_burst_arithmetic/L11608_residue_wrap_source_ray
title: "All charged high-precision wraps give the source ray"
desc: "All charged high-precision wraps give the source ray."
tags: []
sources: []
id: L11608
statement: "Let coprime integers p>q>=2, c=p-q and one positive integer path satisfy q y_(j+1)=p y_j+c e_j with literal e_j in {0,1}. At b=N+1, L=floor(3N/4), let K be the integer kernel of e_(b+t-i), 0<=t<L,0<=i<b, and f(a)=sum a_i y_(b-i)/q^L. For h>=1 set alpha_u=[-c q^u p^(-u-1)]_(q^h), W_h(j)=floor(sum_(u<h) alpha_u e_(j+u)/q^h) and Q_h(j)=floor(y_j/q^h). Then 0<=W_h<=h-1, and for every t>=0 with h+t<=L, sum_i a_i(Q_h(b+t-i)-W_h(b+t-i))=p^t q^(L-h-t)f(a) on K. Consequently all charged wrap rows for which q^h exceeds every source coordinate in their window add combined rank at most one to the digit matrix, and exactly one if the family is nonempty and f!=0. The quotient recurrence has carry a_h(j)=[p rho_h(j)+c e_j-q rho_h(j+1)]/q^h, where rho_h=y mod q^h and -q<a_h<p. At h=1 it is (p-1)e_j-(q-1)e_(j+1), so the binary carry alphabet is not generally preserved. In the proper GE chart p=243,q=128,y0=42320696565383753730142410189463477631, the first three h=18 quotients are 0,0,1 with carries 0,128, on a fully guarded 20-block original positive source."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# All charged high-precision wraps give the source ray

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11608_residue_wrap_source_ray/_proof|_proof]]: Complete author argument at the stated scope.

***

Let coprime integers p>q>=2, c=p-q and one positive integer path satisfy q y_(j+1)=p y_j+c e_j with literal e_j in {0,1}. At b=N+1, L=floor(3N/4), let K be the integer kernel of e_(b+t-i), 0<=t<L,0<=i<b, and f(a)=sum a_i y_(b-i)/q^L. For h>=1 set alpha_u=[-c q^u p^(-u-1)]_(q^h), W_h(j)=floor(sum_(u<h) alpha_u e_(j+u)/q^h) and Q_h(j)=floor(y_j/q^h). Then 0<=W_h<=h-1, and for every t>=0 with h+t<=L, sum_i a_i(Q_h(b+t-i)-W_h(b+t-i))=p^t q^(L-h-t)f(a) on K. Consequently all charged wrap rows for which q^h exceeds every source coordinate in their window add combined rank at most one to the digit matrix, and exactly one if the family is nonempty and f!=0. The quotient recurrence has carry a_h(j)=[p rho_h(j)+c e_j-q rho_h(j+1)]/q^h, where rho_h=y mod q^h and -q<a_h<p. At h=1 it is (p-1)e_j-(q-1)e_(j+1), so the binary carry alphabet is not generally preserved. In the proper GE chart p=243,q=128,y0=42320696565383753730142410189463477631, the first three h=18 quotients are 0,0,1 with carries 0,128, on a fully guarded 20-block original positive source.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11608_residue_wrap_source_ray/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated high-precision wrap rank-one theorem and quotient carry recurrence are closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal bounded-price estimate in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remains open.
