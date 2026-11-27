---
name: theory/g0_cycles/L2722_full_u_physical_pair_obstruction
desc: "An exact primitive even-even full-U rational cycle defeats every physical-difference cut; weighted differences and positive sums still detect it."
tags: []
sources: []
id: L2722
statement: "For the exact positive exponent word in evidence/assets/word.json, the length is 612 and the total is 970. Put t=306, a=485, D=2^a-3^t, M=2^a+3^t, x_i=rho(rotation_i(w))/(DM), h_i=sum_{j=0}^{t-1}w_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), U_i=2^ell_i x_i-2^r_i x_{i+t}, and S_i=2^ell_i x_i+2^r_i x_{i+t}, with cyclic indices. The word is primitive, 3^t<2^a<4^t, 7656<min_i x_i<7657, and min_i |h_i|=0<10=max_i |h_i|. Every U_i is an integer, every x_i and S_i has reduced denominator D>1, min_{i<j} H6(x_i-x_j)=1, and every nonzero S_i-S_j has H6 greater than 3. Here H6(z)=|z||z|_2|z|_3. Nevertheless 0<H6(x_315-4x_520)<1/2 and 0<H6(x_23+x_461)<1/3."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:35:00Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2722_full_u_physical_pair_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_proof|_proof]]: Exact full-U physical-pair obstruction, its interval consequence, and strict weighted and positive-sum repairs.

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence/_index|evidence/]]: Exact author replay of the complete 612-letter input, full U, all physical and S differences, strict repairs, and integer controls.

***

This is an author-recorded finite result. The [_proof.md](_proof.md) gives
the defining formulas, exact witnesses, and consequences for physical-pair
envelopes. The evidence reconstructs the source from its complete exponent
word; no search output is used as a proof certificate.

Full U, positivity, primitivity, the even-even cell and changing absolute
half-height do not supply a strict physical-difference cut, even with the
complete 2- and 3-parts removed. The same word defeats every root-interval
envelope whose only expressions are those physical differences, and its
paired coefficient upper bounds. It also defeats unweighted S differences.

The ordinary S hypothesis is missing. This is not an ordinary positive unit
cycle and does not refute the least-source half-target implication. The two
displayed repairs prevent the obstruction from being extended to all weighted
pairs or to positive coefficient patterns (2,1,1), where repeated indices
are allowed.

The wider role of normalized integer cuts is explained in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|the certificate sketch, whose unweighted and weighted families have different scopes]].
For comparison, [[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057 defeats the complete weighted family on a different rational domain]];
its result is not a premise of this finite check.

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|The enlarged-family construction additionally defeats P differences and positive physical pairs]],
while keeping explicit strict weighted and three-point repairs. The
[[research/g0_cycles/full_u_weighted_selection/_index|same-source selection sketch]]
records the remaining uniform gap and the corrected half-track seam.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence/main.py`.
The exact arithmetic check takes under a minute and uses less than 512 MiB.
It checks all physical pairs, all nonzero half-period S differences, the
displayed repairs, both closure identities, the actual minimum-root bound,
and native sign and multiplier controls. It writes no files.

## Roadmap

The finite obstruction and its displayed repairs are complete at author
standing. Uniform weighted selection under the same-source ordinary S/U
hypotheses remains open; the example neither supplies nor refutes it.
