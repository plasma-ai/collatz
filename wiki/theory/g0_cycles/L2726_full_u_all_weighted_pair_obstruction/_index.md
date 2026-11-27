---
name: theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction
desc: "A primitive full-U rational cycle defeats every signed smooth-weight pair within x or S; positive three-point and mixed x/S repairs still cover all minimum roots."
tags: []
sources: []
id: L2726
statement: "Let w be the positive exponent list in evidence/assets/word.json, t=306, a=485, D=2^a-3^t, M=2^a+3^t, x_i=rho(rotation_i(w))/(DM), h_i=sum_{j=0}^{t-1}w_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), S_i=2^ell_i*x_i+2^r_i*x_{i+t}, and U_i=2^ell_i*x_i-2^r_i*x_{i+t}, with indices modulo 612. Then w is primitive of length 612 and total 970, 3^t<2^a<4^t, 1617<min_i x_i<1618 at root 458, and min_i|h_i|=0, max_i|h_i|=8. Every U_i is an integer, whereas every x_i and S_i has reduced denominator D>1. For either T=(x_i) or T=(S_i), every nonzero T_i-sign*2^b*3^c*T_j, with sign in {-1,1} and b,c in Z, has H6 at least one, and the minimum is attained. Here H6(z)=|z||z|_2|z|_3, and rho is the usual closed unit numerator. If barS_i is S_i divided by the full 2,3-part of the integer D*S_i, then 0<H6(2*x_156+x_144+x_455)<113/200 and 0<H6(x_462+barS_195)<17/500."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:16:40Z
---

# theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_proof|_proof]]: Complete exponent-tail reduction for the full-U same-type weighted-pair obstruction, its all-root repairs, and its exact ordinary-S limitation.

[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/_index|evidence/]]: Complete exact weighted-pair checks, logarithm-tail reductions and all-root positive and mixed repairs for a retained full-U word.

***

This is an author-recorded counterexample to a full-U-only cut supplier.
It is rational and lacks ordinary S. It does not refute the simultaneous
ordinary S/U implication or the least-source half-target statement.
The [_proof.md](_proof.md) uses the published Bugeaud–Laurent and Matveev
logarithm bounds as external premises. Their source proofs are not
re-derived here; no independent verification tier is asserted.

The two point families are tested separately. Mixed x/S comparisons and
positive three-point expressions are outside the failed family, and have
strict repairs on this very word. The proof and checker also establish
paired coefficient bounds below $283/500$ for the positive repair and
below $17/500$ for the mixed repair at all four surviving minimum roots.

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|L2723 supplies the earlier unweighted-family comparison, whose weighted repairs survive]].
The present example closes all smooth exponent tails in each same-type
pair family. Weighted P adds nothing to the physical family, because its
individual powers of two can be absorbed into the weights.

[[research/g0_cycles/full_u_weighted_selection/_index|The selection sketch keeps the enlarged families and ordinary S premise in the open supplier]].

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/main.py`.
It checks the complete word, both source closures, exact finite weight
remainders, modular and real logarithm reductions, the two all-root
repairs, and native integer controls. It uses gmpy2 and the repository
Checker, takes a few minutes and less than 2 GiB, and writes no files.
The input is the complete exponent word, not a success record or search log.

## Roadmap

The stated counterexample and finite repairs are complete at author standing.
Uniform selection from mixed x/S forms or positive three-point forms remains
open; ordinary S has not been supplied or eliminated by this example.
