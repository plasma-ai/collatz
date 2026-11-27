---
name: theory/g1_tower/L3860_mass_preserving_norm_loss/_proof
desc: Proof and exact scope of L3860.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3860_mass_preserving_norm_loss/_proof

The [[theory/g1_tower/L3860_mass_preserving_norm_loss/_index|claim card]] states the complete hypotheses and standing.

The identity is the difference-of-powers formula, since 4-3=1.
Every coordinate of the original primitive row is supported on 2 and 3,
and its full gcd is one. Thus W=1 and H=4^r. For the shortcut cycle
starting at x=1, each pair consists of an odd letter then an even letter.
In the x+1 chart its source is 2*3^r and its even-letter contributions
are 2*4^i*3^(r-1-i). Its endpoint is 2*4^r and its full gcd is two.

Assign the source to the first output and every toll to the second.
All original column sums are one, the source is unsplit, and all
coefficients are zero or one. Expanded mass stays 4^r. The complete
new relation is (3^r,4^r-3^r,-4^r), with full gcd one. The residual
is odd and prime to three. Its outside part is exactly 4^r-3^r, so

    R_new=4^r/(4^r-3^r),
    D=log2(R_old/R_new)=2r+log2(1-(3/4)^r)=2r+o(1).

All residual coordinates and heights are retained. This is a
counterexample to a mass-only implication, not to an implication that
also uses sparse actual H1 geometry. It neither refutes L527 nor closes
the search for an H1-specific complete-norm estimate.
