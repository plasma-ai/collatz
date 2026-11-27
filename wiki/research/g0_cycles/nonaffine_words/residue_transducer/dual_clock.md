---
name: research/g0_cycles/nonaffine_words/residue_transducer/dual_clock
desc: "A tested reversed-clock convolution and its refined integer guard, with the joint target supplier still open."
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:30:00Z
---

# research/g0_cycles/nonaffine_words/residue_transducer/dual_clock

[[theory/g0_cycles/L2795_dual_clock_spacing_descent/_index|L2795 proves the reversed-clock transport and its conditional descent guard]].
The variable z_j=-2x_(-j)-1 follows z_(j+1)=(2z_j+1)/3^v_j,
where v is the reversed shortcut binary word. Thus the prefix base
is three, the multiplier is two, and target exponents must stay in
{0,1}. Positive original phases correspond to negative z, so their
crossing formula uses a convergent future tail, not a positive-z
convexity argument.

The decoded target is the weighted original source average minus E/2.
One primitive ordinary shortcut cycle has distinct integer phases,
none divisible by three; its maximum is 2 modulo three. Consequently
its r-th largest phase is at most M_T-floor(3r/2), giving the exact
guard

\[
 -E_j/2-\sum_t\omega_{j,t}\lfloor3\operatorname{rank}(x_{-(j-t)})/2\rfloor<1.
\]

Carry span three suffices because the adverse crossing correction is
at most 15/16. At forcing d the correction becomes -d E/2. The
multiplier-five version has span-three bound 35/32, so the controls do
not inherit the same consumer unchanged.

## Exact first tests

The [[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|retained assets carry three complete certificates]],
including all coefficients and integer carry lifts. Their exact rows,
full conductor and signed crossing identities are rechecked without
using the numerical discovery method.

| Source | Carry span | Refined unit guard, approximately | Consequence |
| --- | ---: | ---: | --- |
| Forcing-five period-17 high normalization | 2320 | 363.635 | Admissible positive coefficients, guard fails |
| Binary (1,1,2,2,1,2,2,2) | 79 | 0.405726 | Conditional ordinary guard passes; actual source rational |
| Prime-186793 source | 207 | -6.16484 | Denominator becomes 13, actual primitive odd period becomes five |

The period-17 span and guard are properties of the saved certificate,
not optimality statements. The binary certificate fails the weaker
spacing-one ordered test (about 2.50119) but passes the missing-multiples
refinement. This tests that the new spacing information changes the
admitted set. It does not make a rational source ordinary.

**Open link.** Select a nonrotation target, positive full-conductor
coefficients and an accepted guard jointly for every hypothetical least
ordinary source, or exclude the source when those constraints fail.
Fixed-target inversion tests only a supplied mate. No universal dual
supplier or comparison with every non-affine operation is proved.
