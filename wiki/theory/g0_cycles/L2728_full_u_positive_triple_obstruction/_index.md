---
name: theory/g0_cycles/L2728_full_u_positive_triple_obstruction
desc: "An all-odd primitive full-U cycle defeats every positive (2,1,1) cut; three mixed physical/S forms have strict paired bounds at all six surviving roots."
tags: []
sources: []
id: L2728
statement: "Let w be the exponent word in evidence/assets/word.json, t=82, a=130, D=2^a-3^t, M=2^a+3^t, x_i=rho(rotation_i(w))/(DM), h_i=sum_{j<t}w_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), S_i=2^ell_i*x_i+2^r_i*x_{i+t}, and U_i=2^ell_i*x_i-2^r_i*x_{i+t}, with indices modulo 164. The word is primitive, has length 164 and total 260, all exponents are odd, 3^t<2^a<4^t, 116<min_i x_i<117, and the absolute-height set is {2,4,6,8,10,12}. All U_i are integers and every x_i has reduced denominator D>1; no S_i is integral. For H6(z)=|z||z|_2|z|_3 on nonzero rationals, the minimum of H6(2*x_i+x_j+x_k), allowing repeated indices, is 42777368376730355897641146245439327763/D>1. It is attained at (i,j,k)=(109,121,129). For the standard minimum-root upper bound U_r defined in _proof.md, only roots 27,28,45,82,136,137 survive U_r>=3. At each of them one of (9*x_48-x_55-16*x_137)/2^17, (9*x_48-x_54-16*x_136)/2^18, (x_54+16*x_136-9*x_103)/2^18 has paired coefficient bound U_r*|A|+|B|<3/1000 when written A*x_r+B. All three are nonzero fully smooth-normalized mixed x/S forms."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:26:26Z
---

# theory/g0_cycles/L2728_full_u_positive_triple_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_proof|_proof]]: Exact full-U positive-triple obstruction, the complete finite decision, and its mixed all-root repair.

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence/_index|evidence/]]: Exact word, full positive-triple exhaustion, separate complete residue decision and mixed all-root certificates.

***

This exact finite result is author-recorded. The [_proof.md](_proof.md)
and local evidence disprove positive-triple supply from full U alone.
Ordinary S is absent, so neither the ordinary conjunction nor the
least-source half-target implication is refuted.

[[research/g0_cycles/full_u_weighted_selection/cut_selection|The cut sketch retains mixed x/S forms after this positive-family failure]].
The mixed repair here covers every surviving minimum root, not just the
closed point. The full word has 164 letters; it is distinct from the
82-letter forward-bound and pair-norm controls.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence/main.py`.
It reconstructs the source from the defining cyclic sums, checks the two
conductors, exhausts all 2,218,920 positive-triple presentations, compares
with a separate complete residue decision, and verifies all-root mixed
bounds. Expect under a minute and 512 MiB; it writes no files.

## Roadmap

The stated obstruction and repairs are complete at author standing.
Uniform mixed selection from the joint ordinary S/U equations remains open.
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|The one-exception block argument excludes ordinary S on an infinite family containing this input]].
