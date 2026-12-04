---
name: theory/models_computation/L9593_dyadic_scale_minimax
title: "L9593: exact dyadic scale minimax for supplied cycles"
desc: "A supplied same-slope pair has an exact Chebyshev scale and two neighboring dyadic candidates; an optional offset congruence selects an exponent class."
id: L9593
statement: "Fix an alignment of two positive native mx+s cycles of the same slope p/k, with m,s odd and s nonzero. Over their common odd length let Delta_j be the cumulative target-minus-source gap difference, n_j the source odd label, and A_j=2^Delta_j y_j for target odd label y_j. For t>0 define f(t)=max_j |n_j-t A_j|. Its unique real minimizer t_* has value R_*=max_(i,j) |n_i A_j-n_j A_i|/(A_i+A_j). The minimum over t=2^e, e integral, occurs at the two neighboring powers around t_*. If additionally (n_j-2^e A_j)/s must be dyadic at every phase, admissible exponents are empty or one class modulo ord_(|s|/g)(2), where g=gcd(n_0,|s|)=gcd(y_0,|s|); the two neighboring powers in that class suffice. If |s|/g=1 there is no congruence restriction. All alignments are finite, so these formulas give a complete optimization for the supplied pair, not existence of a target."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:50:53Z
---

# L9593: exact dyadic scale minimax for supplied cycles

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9593_dyadic_scale_minimax/_proof|_proof]]: Intersection of intervals yields the exact radius; monotonicity and a finite multiplicative-order congruence remove every scale cutoff.

***

**Standing.** Author-recorded. Both cycles are inputs. This theorem
removes a scale cutoff; it does not supply a second native cycle.

The [proof](_proof.md) separates the physical error from the stronger
requirement that its quotient by s be dyadic. They coincide for s=1.
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/calibration|exact calibrations]]
show that this distinction is material at nonunit offsets.

## Verification

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/main.py

## Roadmap

- [x] Real optimum and complete dyadic candidate reduction.
- [x] Exact offset congruence and fixed supplied-pair certificates.
- [ ] Obtain target existence from one unit source.
