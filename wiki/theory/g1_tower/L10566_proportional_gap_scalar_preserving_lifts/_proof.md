---
name: theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_proof
desc: "Explicit degree-four lifts preserve two positive-margin scalar directions while changing the original inputs and paying their full new prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10566_proportional_gap_scalar_preserving_lifts/_proof

***

## Exact construction and original-source interpretation

Use [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562's five-row rational-parameter matrix, specialization and integral-source conversion]],
at $a=3,h=12,d=4$, $x_0=2^{13}/3^{10}$. Its source forms and their
valuation normalization are those of
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693's safe asymmetric windows]].
The required exact polynomial tuples are the two `x12_scalar_fiber`
rows of `assets/scalar_fibers/evaluation_witnesses.json` in the
proportional-gap evidence. Coefficients are ordered by window, basis
coordinate $t^e$, and polynomial degree $s=0,\ldots,4$.

For each held primitive scalar pair $(p_1,p_0)$, impose the five
coefficientwise polynomial equations and just the scalar-line condition

```text
p0 Phi_A(U)(x0)-p1 Phi_C(U)(x0)=0.                        (1)
```

The five-row coefficient matrix has 465 independent rows on 600
coefficients. Adding (1) gives rank 466; adding $\Phi_A$ gives rank 467.
All ranks have modular lower certificates and the stated row-count upper
bounds. In each of two retained 506-column subspaces these ranks remain
466 and 467, respectively. Thus its rational kernel has dimension 40
and one nonzero evaluated scalar direction. Integer saturation and
weighted coefficient reduction provide the retained witnesses. The
existence proof consists of their direct exact verification, so it does
not rely on reproducing that search.

For a tuple $U$, convert to safe-source inputs by

```text
v_delta=(F_delta(1)/s_delta) U_delta(x0),
```

then clear the common coordinate denominator and divide the whole input's
gcd. This is the primitive integer version of the common integral scale
in L10562. The source input is changed; it is not assumed to inherit the
held input's shorter norm.

## Complete finite prices

The checker evaluates the actual integral source sum $(A,C)$, verifies
all five scalar-descent identities, forms $\pi A,\pi C$, and divides
by their **complete** gcd, including its dyadic and odd parts. Write
$H=\operatorname{bitlength}(|c_1|+|c_0|)$ for the resulting pair and
$V=v_2(c_1\rho-c_0)$ for its exact compatible-bank value.

| Quantity | First tuple | Second tuple |
| --- | --- | --- |
| Polynomial degree bound | 4 | 4 |
| Coefficient bit length | 555 | 554 |
| Weighted coefficient 1-norm bit length | 563 | 562 |
| Original weighted-input bit length | 723 | 722 |
| Full scalar-content bit length | 581 | 586 |
| $V$ | 2564 | 2561 |
| $H$ | 2558 | 2555 |
| $V-H$ | 6 | 6 |
| Triangle height after content division | 2571 | 2565 |

The two primitive scalar pairs equal the corresponding held pairs in
`assets/phase_polynomial/paid_pair_h12_a3.json`, **up to a common sign
within each pair**. Their determinant is nonzero. The new original
inputs are each checked not to be proportional to the corresponding
held input, by a nonzero two-coordinate minor. Therefore this
construction is outside the fixed-input hypotheses of L10565's
$2^{993}$ lower bound.

The triangle heights above are the complete prices of the new inputs.
They must not be replaced by the held input's triangle heights or its
141/142-bit weighted-input figures. The finite positive primitive
margins already belonged to the held scalar directions; what is supplied
here is a simultaneous polynomial representative with its full price,
and an explicit way around the fixed-input obstruction.

## Remaining link and verification status

No cofinal inequality follows from two tuples at one order. A useful
supplier must bound degree, integer coefficient height and two independent
scalar directions for unbounded $h$, retaining the actual source metric
and any content it consumes. This result uses only exact finite gcds;
it consumes no cofinal content comparison from L10558.

All equations, coefficient norms, full contents, bank residues,
nonzero determinant and changed-input minors are replayed exactly.
The bank residue is calculated beyond the claimed valuation; a zero
residue at the finite cutoff is a failure, not evidence of infinite
precision. The result is author-recorded, without independent review.

The offset sign changes $C$ and the bank together, leaving these metrics
unchanged. The finite construction supplies no assertion for $a=5$,
whose useful allowance is negative, and no exclusion of bounded cycles
of either control. The intended consumer concerns the same original
positive integer at every prefix. These polynomials, rational source
inputs before clearing, and dyadic approximations are not that integer.
