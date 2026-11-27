---
name: theory/g0_cycles/L2723_full_u_expanded_cut_obstruction
desc: "A primitive full-U rational cycle defeats physical, P, and S differences and positive physical pairs, while weighted and positive three-point cuts survive."
tags: []
sources: []
id: L2723
statement: "Let w be the positive exponent list in evidence/assets/word.json, t=306, a=485, D=2^a-3^t, M=2^a+3^t, x_i=rho(rotation_i(w))/(DM), h_i=sum_{j=0}^{t-1}w_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), P_i=2^ell_i x_i, Q_i=2^r_i x_{i+t}, S_i=P_i+Q_i, and U_i=P_i-Q_i, with indices modulo 612. The word is primitive of length 612 and total 970, 3^t<2^a<4^t, 4394<min_i x_i<4395, min_i |h_i|=0 and max_i |h_i|=9. All U_i are integers; all x_i and S_i have reduced denominator D>1. With H6(z)=|z||z|_2|z|_3 for z nonzero, the minimum H6 over nonzero physical differences and over nonzero P differences is one; every nonzero S difference has H6>7; and every positive pair x_i+x_j, allowing i=j, has H6>1. Nevertheless 0<H6(x_372-2x_225)<1/3 and 0<H6(2x_520+x_512+x_355)<1/2. Also S_61-3S_219=(128/243)(x_372-2x_225)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T19:30:15Z
---

# theory/g0_cycles/L2723_full_u_expanded_cut_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_proof|_proof]]: Exact enlarged-family counterexample, its weighted repairs, and the scope of its interval consequence.

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence/_index|evidence/]]: All-pair exact checks of the enlarged full-U obstruction and its strict weighted and three-point repairs.

***

This finite result is author-recorded. Its [_proof.md](_proof.md) and
exact evidence supply an enlarged-family obstruction to a cut supplier
from full U alone. Ordinary S is absent. The result does not refute the
ordinary S/U conjunction or the least-source half-target implication.

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_index|L2722 isolates the failure of physical and unweighted S differences]];
the word here additionally defeats P differences and positive physical pairs.
These are differences within each point family, not cross comparisons of
different families. Arbitrary weights and positive three-point forms are
not covered by the obstruction and have the displayed strict repairs.

[[research/g0_cycles/full_u_weighted_selection/_index|The selection sketch keeps those repairs separate from the open uniform supplier]].

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence/main.py`.
It reads the complete word, evaluates the defining closed sum at every
rotation, checks both same-source closure identities, and exhausts the
four finite pair families. All comparisons are exact. Runtime is under a
minute and memory below 512 MiB; no files are written.

## Roadmap

The stated finite obstruction and repairs are complete at author standing.
[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|The same-type smooth-weight pair supplier fails even on a full-U rational source]].
The union including positive three-point or mixed x/S forms remains open
on that larger domain. Selection from the joint ordinary S/U equations
also remains open; neither rational example refutes it.
